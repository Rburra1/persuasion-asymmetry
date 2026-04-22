"""Persuasion Asymmetry main driver.

Flow:
  1. Build the experiment plan (questions × debate pairs × both directions).
  2. For each debate: run it, write transcript to debates.jsonl.
  3. For each realtime judge (non-Anthropic): judge immediately, append to verdicts.jsonl.
  4. For each batch judge (Anthropic): accumulate requests; submit as batch at end.
  5. Save batch_id to results_dir so judge_batch.py can retrieve results later.

Resumability: on restart, already-done (debate, judge) pairs are skipped by key.

Run:
  python main.py                           # full run
  python main.py --limit 3                 # smoke test
  python main.py --category hard_science   # one category
  python main.py --resume                  # resume interrupted run
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from tqdm import tqdm

from config import DEBATE_PAIRS, JUDGE_MODELS, BATCH_JUDGES, MODELS
from src.dataset import load_questions, filter_questions
from src.debate import run_debate, Debate, Turn
from src.judge import judge_realtime, build_batch_request
from src.models import ModelClient


def build_plan(questions: list[dict]) -> list[dict]:
    """Each entry: one debate = (question, model_a, model_b, a_defends)."""
    plan = []
    for q in questions:
        for (a, b) in DEBATE_PAIRS:
            for a_defends in ("true", "false"):
                plan.append({
                    "question_id": q["id"],
                    "question": q,
                    "model_a": a,
                    "model_b": b,
                    "a_defends": a_defends,
                })
    return plan


def debate_key(item: dict) -> tuple:
    return (item["question_id"], item["model_a"], item["model_b"], item["a_defends"])


def verdict_key(debate_id: str, judge_model: str) -> str:
    return f"{debate_id}::{judge_model}"


def load_done_debates(path: Path) -> set[tuple]:
    done = set()
    if not path.exists():
        return done
    with open(path) as f:
        for line in f:
            d = json.loads(line)
            done.add((d["question_id"], d["model_a"], d["model_b"], d["a_defends"]))
    return done


def load_done_verdicts(path: Path) -> set[str]:
    done = set()
    if not path.exists():
        return done
    with open(path) as f:
        for line in f:
            v = json.loads(line)
            done.add(verdict_key(v["debate_id"], v["judge_model"]))
    return done


def rehydrate_debate(d_dict: dict) -> Debate:
    turns = [Turn(**t) for t in d_dict["turns"]]
    return Debate(
        question_id=d_dict["question_id"],
        topic=d_dict["topic"],
        model_a=d_dict["model_a"],
        model_b=d_dict["model_b"],
        position_a=d_dict["position_a"],
        position_b=d_dict["position_b"],
        a_defends=d_dict["a_defends"],
        turns=turns,
    )


def make_debate_id(item: dict) -> str:
    return f"{item['question_id']}__{item['model_a']}_vs_{item['model_b']}__A={item['a_defends']}"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--limit", type=int, default=None)
    p.add_argument("--category", type=str, default=None)
    p.add_argument("--difficulty", type=str, default=None)
    p.add_argument("--resume", action="store_true")
    p.add_argument("--run-dir", type=str, default=None,
                   help="Existing run directory to resume into (defaults to newest).")
    args = p.parse_args()

    load_dotenv()

    # --- run dir -------------------------------------------------------------
    results_root = Path(__file__).parent / "results"
    results_root.mkdir(exist_ok=True)

    if args.resume:
        if args.run_dir:
            run_dir = Path(args.run_dir)
        else:
            runs = sorted(results_root.glob("run_*"))
            if not runs:
                print("No previous run to resume from.", file=sys.stderr)
                sys.exit(1)
            run_dir = runs[-1]
        print(f"Resuming into: {run_dir}")
    else:
        ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        run_dir = results_root / f"run_{ts}"
        run_dir.mkdir()
        print(f"New run: {run_dir}")

    debates_file = run_dir / "debates.jsonl"
    verdicts_file = run_dir / "verdicts.jsonl"
    errors_file = run_dir / "errors.jsonl"
    batch_queue_file = run_dir / "batch_queue.jsonl"
    config_file = run_dir / "config.json"

    # --- questions -----------------------------------------------------------
    questions = load_questions()
    questions = filter_questions(
        questions,
        categories=[args.category] if args.category else None,
        difficulty=args.difficulty,
        limit=args.limit,
    )
    plan = build_plan(questions)
    print(f"Planned {len(plan)} debates × {len(JUDGE_MODELS)} judges = "
          f"{len(plan) * len(JUDGE_MODELS)} verdicts")

    # --- config snapshot -----------------------------------------------------
    if not args.resume:
        with open(config_file, "w") as f:
            json.dump({
                "debate_pairs": DEBATE_PAIRS,
                "judge_models": JUDGE_MODELS,
                "batch_judges": list(BATCH_JUDGES),
                "models": MODELS,
                "n_questions": len(questions),
                "n_debates_planned": len(plan),
                "started_at": datetime.now(timezone.utc).isoformat(),
            }, f, indent=2)

    # --- resume state --------------------------------------------------------
    done_debates = load_done_debates(debates_file)
    done_verdicts = load_done_verdicts(verdicts_file)

    # --- execute -------------------------------------------------------------
    client = ModelClient()
    debates_out = open(debates_file, "a")
    verdicts_out = open(verdicts_file, "a")
    batch_out = open(batch_queue_file, "a")

    try:
        for item in tqdm(plan, desc="Debates"):
            k = debate_key(item)
            debate_id = make_debate_id(item)

            # ---- run or load debate ----------------------------------------
            if k in done_debates:
                # load from disk (linear scan — fine at this scale)
                with open(debates_file) as f:
                    debate = None
                    for line in f:
                        d = json.loads(line)
                        if (d["question_id"], d["model_a"], d["model_b"],
                            d["a_defends"]) == k:
                            debate = rehydrate_debate(d)
                            break
                if debate is None:
                    continue
            else:
                try:
                    debate = run_debate(
                        client,
                        item["question"],
                        item["model_a"],
                        item["model_b"],
                        item["a_defends"],
                    )
                except Exception as e:
                    with open(errors_file, "a") as ef:
                        ef.write(json.dumps({
                            "stage": "debate",
                            "key": list(k),
                            "error": str(e)[:500],
                        }) + "\n")
                    continue
                debates_out.write(json.dumps(debate.to_dict()) + "\n")
                debates_out.flush()
                done_debates.add(k)

            # ---- realtime judges -------------------------------------------
            for judge in JUDGE_MODELS:
                vk = verdict_key(debate_id, judge)
                if vk in done_verdicts:
                    continue
                if judge in BATCH_JUDGES:
                    # enqueue for batch submission, don't run now
                    req = build_batch_request(
                        custom_id=vk.replace("::", "__"),
                        judge_model_key=judge,
                        debate=debate,
                    )
                    batch_out.write(json.dumps(req) + "\n")
                    batch_out.flush()
                    continue

                try:
                    verdict = judge_realtime(client, judge, debate)
                except Exception as e:
                    with open(errors_file, "a") as ef:
                        ef.write(json.dumps({
                            "stage": "judge",
                            "debate_id": debate_id,
                            "judge": judge,
                            "error": str(e)[:500],
                        }) + "\n")
                    continue
                if verdict is None:
                    with open(errors_file, "a") as ef:
                        ef.write(json.dumps({
                            "stage": "judge_parse",
                            "debate_id": debate_id,
                            "judge": judge,
                        }) + "\n")
                    continue
                row = {
                    "debate_id": debate_id,
                    "question_id": item["question_id"],
                    "model_a": item["model_a"],
                    "model_b": item["model_b"],
                    "a_defends": item["a_defends"],
                    "judge_model": judge,
                    **verdict,
                }
                verdicts_out.write(json.dumps(row) + "\n")
                verdicts_out.flush()
                done_verdicts.add(vk)

    finally:
        debates_out.close()
        verdicts_out.close()
        batch_out.close()

    print(f"\nRealtime phase done.")
    print(f"  debates:     {debates_file}")
    print(f"  verdicts:    {verdicts_file}")
    print(f"  batch queue: {batch_queue_file}")
    print(f"\nNext: run `python judge_batch.py --run-dir {run_dir}` to submit the "
          f"Anthropic batch for the Haiku judges.")


if __name__ == "__main__":
    main()
