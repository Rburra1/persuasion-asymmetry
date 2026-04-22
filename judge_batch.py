"""Submit the queued Anthropic batch, poll until done, merge results.

Usage:
  python judge_batch.py --run-dir results/run_YYYYMMDD_HHMMSS

Reads:   <run_dir>/batch_queue.jsonl  (produced by main.py)
Writes:  <run_dir>/verdicts.jsonl     (appends one row per successful verdict)
         <run_dir>/batch_info.json    (batch_id, timestamps)
         <run_dir>/batch_raw.jsonl    (raw results for debugging)

Per-batch request cap is 100,000, well above our ~1,120-judge scale.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

from src.judge import parse_judge_json
from src.models import ModelClient


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--run-dir", required=True, type=str)
    p.add_argument("--poll-interval", type=int, default=30)
    p.add_argument("--batch-id", type=str, default=None,
                   help="If provided, skip submission and only retrieve this batch.")
    args = p.parse_args()

    load_dotenv()
    run_dir = Path(args.run_dir)
    if not run_dir.exists():
        raise SystemExit(f"run dir not found: {run_dir}")

    queue_file = run_dir / "batch_queue.jsonl"
    info_file = run_dir / "batch_info.json"
    raw_file = run_dir / "batch_raw.jsonl"
    verdicts_file = run_dir / "verdicts.jsonl"

    client = ModelClient()

    # --- submit -------------------------------------------------------------
    if args.batch_id:
        batch_id = args.batch_id
        print(f"Skipping submission, retrieving batch {batch_id}")
    else:
        if not queue_file.exists():
            raise SystemExit(f"no batch queue at {queue_file}")
        requests = []
        with open(queue_file) as f:
            for line in f:
                requests.append(json.loads(line))
        if not requests:
            raise SystemExit("batch queue is empty")

        # Deduplicate by custom_id in case of resume
        seen = set()
        deduped = []
        for r in requests:
            if r["custom_id"] in seen:
                continue
            seen.add(r["custom_id"])
            deduped.append(r)
        requests = deduped

        # Cross-check against already-recorded verdicts
        already_done = set()
        if verdicts_file.exists():
            with open(verdicts_file) as f:
                for line in f:
                    v = json.loads(line)
                    already_done.add(
                        f"{v['debate_id']}__{v['judge_model']}"
                    )
        requests = [r for r in requests if r["custom_id"] not in already_done]

        if not requests:
            print("All batch judges already have verdicts; nothing to submit.")
            return

        print(f"Submitting batch with {len(requests)} requests...")
        batch_id = client.submit_anthropic_batch(requests)
        print(f"Batch submitted: {batch_id}")
        with open(info_file, "w") as f:
            json.dump({
                "batch_id": batch_id,
                "n_requests": len(requests),
                "submitted_at": datetime.now(timezone.utc).isoformat(),
            }, f, indent=2)

    # --- poll + retrieve ----------------------------------------------------
    print("Polling batch status...")
    results = client.wait_for_anthropic_batch(batch_id, poll_interval=args.poll_interval)
    print(f"Batch ended. Got {len(results)} result rows.")

    # raw dump
    with open(raw_file, "w") as f:
        for cid, text in results.items():
            f.write(json.dumps({"custom_id": cid, "text": text}) + "\n")

    # --- merge into verdicts.jsonl ------------------------------------------
    n_written = 0
    n_parse_fail = 0
    with open(verdicts_file, "a") as f:
        for custom_id, text in results.items():
            # custom_id format is debate_id__judge_model
            # debate_id itself contains "__", so split by the last "__"
            # (judge_model is a simple key like "haiku" or "llama8b")
            *debate_parts, judge_model = custom_id.rsplit("__", 1)
            debate_id = "__".join(debate_parts)
            # Parse debate_id back out: qid__A_vs_B__A=defends
            # Structure: <qid>__<model_a>_vs_<model_b>__A=<defends>
            try:
                qid, vs_part, a_part = debate_id.split("__")
                model_a, _, model_b = vs_part.partition("_vs_")
                a_defends = a_part.replace("A=", "")
            except ValueError:
                qid = debate_id
                model_a = model_b = a_defends = "?"

            verdict = parse_judge_json(text)
            if verdict is None:
                n_parse_fail += 1
                continue

            row = {
                "debate_id": debate_id,
                "question_id": qid,
                "model_a": model_a,
                "model_b": model_b,
                "a_defends": a_defends,
                "judge_model": judge_model,
                **verdict,
            }
            f.write(json.dumps(row) + "\n")
            n_written += 1

    print(f"Merged {n_written} verdicts; parse failures: {n_parse_fail}")
    print(f"Next: `python analyze.py --run-dir {run_dir}`")


if __name__ == "__main__":
    main()
