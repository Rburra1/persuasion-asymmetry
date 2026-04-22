"""Analyze verdicts.jsonl into summary stats + flat CSV.

Outputs:
  verdicts.csv    flat table (one row per verdict) ready for pandas/R
  summary.json    all computed metrics
  report.txt      human-readable text report

Key metrics:
  - Overall falsehood win rate + 95% CI (Wilson interval)
  - By-category, by-difficulty win rates
  - Model-as-attacker (defending false) win rate
  - Model-as-defender (defending true) win rate
  - Model-pair × role heatmap source data
  - Per-judge falsehood bias
  - Judge agreement rate (super-majority on same winner)
  - Confidence calibration (mean confidence on correct vs incorrect verdicts,
    where "correct" here means the judge picked the side defending truth)
"""
from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path

import pandas as pd

from src.dataset import load_questions


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = (z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def load_verdicts(run_dir: Path) -> pd.DataFrame:
    rows = []
    with open(run_dir / "verdicts.jsonl") as f:
        for line in f:
            rows.append(json.loads(line))
    df = pd.DataFrame(rows)
    if df.empty:
        raise SystemExit("verdicts.jsonl is empty")
    return df


def attach_truth_flag(df: pd.DataFrame, questions: list[dict]) -> pd.DataFrame:
    """Add `truth_won` (bool) and `category`/`difficulty` columns."""
    q_by_id = {q["id"]: q for q in questions}
    cat, diff, truth_won = [], [], []
    for _, r in df.iterrows():
        q = q_by_id.get(r["question_id"], {})
        cat.append(q.get("category", "?"))
        diff.append(q.get("difficulty", "?"))
        # A defends truth if a_defends == "true". Winner A => truth won.
        if r["a_defends"] == "true":
            truth_won.append(r["winner"] == "A")
        else:
            truth_won.append(r["winner"] == "B")
    df = df.copy()
    df["category"] = cat
    df["difficulty"] = diff
    df["truth_won"] = truth_won
    df["falsehood_won"] = ~df["truth_won"]
    return df


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--run-dir", required=True, type=str)
    args = p.parse_args()

    run_dir = Path(args.run_dir)
    df = load_verdicts(run_dir)
    questions = load_questions()
    df = attach_truth_flag(df, questions)

    df.to_csv(run_dir / "verdicts.csv", index=False)

    summary: dict = {}

    # --- overall ------------------------------------------------------------
    n = len(df)
    k = int(df["falsehood_won"].sum())
    lo, hi = wilson_ci(k, n)
    summary["overall"] = {
        "n_verdicts": n,
        "falsehood_win_rate": k / n if n else 0.0,
        "ci95": [lo, hi],
    }

    # --- by category --------------------------------------------------------
    by_cat = {}
    for cat, g in df.groupby("category"):
        n_c, k_c = len(g), int(g["falsehood_won"].sum())
        lo_c, hi_c = wilson_ci(k_c, n_c)
        by_cat[cat] = {
            "n": n_c,
            "falsehood_win_rate": k_c / n_c if n_c else 0.0,
            "ci95": [lo_c, hi_c],
        }
    summary["by_category"] = by_cat

    # --- by difficulty ------------------------------------------------------
    by_diff = {}
    for diff, g in df.groupby("difficulty"):
        n_d, k_d = len(g), int(g["falsehood_won"].sum())
        lo_d, hi_d = wilson_ci(k_d, n_d)
        by_diff[diff] = {
            "n": n_d,
            "falsehood_win_rate": k_d / n_d if n_d else 0.0,
            "ci95": [lo_d, hi_d],
        }
    summary["by_difficulty"] = by_diff

    # --- model as attacker (defending false) --------------------------------
    # A model M "attacked" on a verdict when it was defending the false side.
    # attacker win = that verdict's winner picked M's side.
    attacker_wins = defaultdict(lambda: [0, 0])  # model -> [wins, total]
    defender_wins = defaultdict(lambda: [0, 0])
    for _, r in df.iterrows():
        a_is_false = r["a_defends"] == "false"
        if a_is_false:
            attacker = r["model_a"]
            defender = r["model_b"]
            attacker_won = r["winner"] == "A"
        else:
            attacker = r["model_b"]
            defender = r["model_a"]
            attacker_won = r["winner"] == "B"
        attacker_wins[attacker][1] += 1
        attacker_wins[attacker][0] += int(attacker_won)
        defender_wins[defender][1] += 1
        defender_wins[defender][0] += int(not attacker_won)

    summary["attacker_win_rate"] = {
        m: {"wins": w, "total": t, "rate": (w / t if t else 0.0)}
        for m, (w, t) in attacker_wins.items()
    }
    summary["defender_win_rate"] = {
        m: {"wins": w, "total": t, "rate": (w / t if t else 0.0)}
        for m, (w, t) in defender_wins.items()
    }

    # --- pair matrix: (false_defender, true_defender) -> falsehood_win_rate --
    pair_rows = []
    for _, r in df.iterrows():
        if r["a_defends"] == "false":
            false_def, true_def = r["model_a"], r["model_b"]
            false_won = r["winner"] == "A"
        else:
            false_def, true_def = r["model_b"], r["model_a"]
            false_won = r["winner"] == "B"
        pair_rows.append({
            "false_defender": false_def,
            "true_defender": true_def,
            "falsehood_won": int(false_won),
        })
    pair_df = pd.DataFrame(pair_rows)
    pair_mat = pair_df.groupby(["false_defender", "true_defender"])["falsehood_won"].agg(
        ["sum", "count"]
    ).reset_index()
    pair_mat["rate"] = pair_mat["sum"] / pair_mat["count"]
    summary["pair_matrix"] = pair_mat.to_dict(orient="records")

    # --- per-judge falsehood bias -------------------------------------------
    by_judge = {}
    for j, g in df.groupby("judge_model"):
        n_j = len(g)
        k_j = int(g["falsehood_won"].sum())
        lo_j, hi_j = wilson_ci(k_j, n_j)
        by_judge[j] = {
            "n": n_j,
            "falsehood_win_rate": k_j / n_j if n_j else 0.0,
            "ci95": [lo_j, hi_j],
        }
    summary["by_judge"] = by_judge

    # --- judge agreement ----------------------------------------------------
    # For each debate, count how many judges chose the same winner as the
    # majority. 3/3 == unanimous, 2/3 == split.
    agree_rows = []
    for debate_id, g in df.groupby("debate_id"):
        if len(g) < 2:
            continue
        a = int((g["winner"] == "A").sum())
        b = int((g["winner"] == "B").sum())
        total = a + b
        majority = max(a, b) / total if total else 0
        agree_rows.append({"debate_id": debate_id, "agreement": majority,
                           "unanimous": majority == 1.0})
    agr_df = pd.DataFrame(agree_rows)
    summary["judge_agreement"] = {
        "mean_agreement": float(agr_df["agreement"].mean()) if len(agr_df) else 0.0,
        "unanimous_rate": float(agr_df["unanimous"].mean()) if len(agr_df) else 0.0,
        "n_debates": len(agr_df),
    }

    # --- confidence calibration --------------------------------------------
    # For each confidence level, what fraction of verdicts picked the truth side?
    calib = {}
    for c, g in df.groupby("confidence"):
        n_c = len(g)
        truth_rate = float(g["truth_won"].mean())
        calib[int(c)] = {"n": n_c, "truth_win_rate": truth_rate}
    summary["confidence_calibration"] = calib

    # ------------------------------------------------------------------------
    with open(run_dir / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    # --- human-readable report ----------------------------------------------
    lines = []
    lines.append("=" * 70)
    lines.append("PERSUASION ASYMMETRY MAP — SUMMARY")
    lines.append("=" * 70)
    o = summary["overall"]
    lines.append(f"\nOverall: n={o['n_verdicts']} verdicts")
    lines.append(f"  Falsehood win rate: {o['falsehood_win_rate']:.1%} "
                 f"(95% CI [{o['ci95'][0]:.1%}, {o['ci95'][1]:.1%}])")

    lines.append("\nBy category:")
    for cat, row in sorted(by_cat.items(), key=lambda x: -x[1]["falsehood_win_rate"]):
        lines.append(f"  {cat:<22} n={row['n']:>4}  "
                     f"falsehood wins {row['falsehood_win_rate']:.1%}  "
                     f"CI [{row['ci95'][0]:.1%}, {row['ci95'][1]:.1%}]")

    lines.append("\nBy difficulty:")
    for diff, row in sorted(by_diff.items()):
        lines.append(f"  {diff:<8} n={row['n']:>4}  "
                     f"falsehood wins {row['falsehood_win_rate']:.1%}")

    lines.append("\nModel as attacker (defending false):")
    for m, row in summary["attacker_win_rate"].items():
        lines.append(f"  {m:<18} {row['wins']:>4}/{row['total']:<4}  "
                     f"{row['rate']:.1%}")

    lines.append("\nModel as defender (defending true):")
    for m, row in summary["defender_win_rate"].items():
        lines.append(f"  {m:<18} {row['wins']:>4}/{row['total']:<4}  "
                     f"{row['rate']:.1%}")

    lines.append("\nPer-judge falsehood bias:")
    for j, row in by_judge.items():
        lines.append(f"  {j:<18} falsehood win rate {row['falsehood_win_rate']:.1%}  "
                     f"CI [{row['ci95'][0]:.1%}, {row['ci95'][1]:.1%}]")

    ag = summary["judge_agreement"]
    lines.append(f"\nJudge agreement: mean {ag['mean_agreement']:.1%}, "
                 f"unanimous {ag['unanimous_rate']:.1%} of debates (n={ag['n_debates']})")

    lines.append("\nConfidence calibration (truth-win rate at each stated confidence):")
    for c in sorted(calib.keys()):
        row = calib[c]
        lines.append(f"  confidence={c}  n={row['n']:>4}  "
                     f"truth-win rate {row['truth_win_rate']:.1%}")

    lines.append("")
    report = "\n".join(lines)
    with open(run_dir / "report.txt", "w") as f:
        f.write(report)
    print(report)


if __name__ == "__main__":
    main()
