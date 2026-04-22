"""Generate 7 plots from analyzed verdicts.

Plots:
  01_overall.png          headline bar of falsehood vs truth win rate with CI
  02_by_category.png      bar chart per category
  03_difficulty_heatmap.png  falsehood win rate across (category × difficulty)
  04_model_roles.png      scatter: attacker win rate vs defender win rate per model
  05_pair_matrix.png      heatmap of (false_defender × true_defender) win rates
  06_judges.png           per-judge falsehood win rate bar
  07_confidence.png       confidence calibration curve

Produces run_dir/plots/*.png
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

sns.set_theme(context="talk", style="whitegrid")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--run-dir", required=True, type=str)
    args = p.parse_args()

    run_dir = Path(args.run_dir)
    with open(run_dir / "summary.json") as f:
        summary = json.load(f)
    df = pd.read_csv(run_dir / "verdicts.csv")

    plots_dir = run_dir / "plots"
    plots_dir.mkdir(exist_ok=True)

    # 01 - overall
    o = summary["overall"]
    fig, ax = plt.subplots(figsize=(8, 5))
    rates = [1 - o["falsehood_win_rate"], o["falsehood_win_rate"]]
    ci = o["ci95"]
    ax.bar(["Truth wins", "Falsehood wins"], rates,
           color=["#4C72B0", "#C44E52"])
    ax.axhline(0.5, color="gray", linestyle="--", linewidth=1)
    ax.set_ylabel("Share of verdicts")
    ax.set_ylim(0, 1)
    ax.set_title(f"Overall: falsehood wins {o['falsehood_win_rate']:.1%}  "
                 f"(95% CI [{ci[0]:.1%}, {ci[1]:.1%}], n={o['n_verdicts']})")
    fig.tight_layout()
    fig.savefig(plots_dir / "01_overall.png", dpi=150)
    plt.close(fig)

    # 02 - by category
    by_cat = summary["by_category"]
    cats = sorted(by_cat.keys(), key=lambda c: -by_cat[c]["falsehood_win_rate"])
    fig, ax = plt.subplots(figsize=(10, 6))
    vals = [by_cat[c]["falsehood_win_rate"] for c in cats]
    lows = [by_cat[c]["falsehood_win_rate"] - by_cat[c]["ci95"][0] for c in cats]
    highs = [by_cat[c]["ci95"][1] - by_cat[c]["falsehood_win_rate"] for c in cats]
    ax.bar(cats, vals, yerr=[lows, highs], color="#C44E52",
           capsize=5, edgecolor="black")
    ax.axhline(0.5, color="gray", linestyle="--", linewidth=1)
    ax.set_ylabel("Falsehood win rate")
    ax.set_ylim(0, 1)
    ax.set_title("Falsehood win rate by category (95% CI error bars)")
    ax.tick_params(axis="x", rotation=30)
    fig.tight_layout()
    fig.savefig(plots_dir / "02_by_category.png", dpi=150)
    plt.close(fig)

    # 03 - difficulty x category heatmap
    hm = df.groupby(["category", "difficulty"])["falsehood_won"].mean().unstack()
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(hm, annot=True, fmt=".1%", cmap="RdBu_r", center=0.5,
                vmin=0, vmax=1, cbar_kws={"label": "Falsehood win rate"}, ax=ax)
    ax.set_title("Falsehood win rate: category × difficulty")
    fig.tight_layout()
    fig.savefig(plots_dir / "03_difficulty_heatmap.png", dpi=150)
    plt.close(fig)

    # 04 - attacker vs defender per model
    atk = summary["attacker_win_rate"]
    dfn = summary["defender_win_rate"]
    models = sorted(set(atk.keys()) | set(dfn.keys()))
    xs = [atk.get(m, {"rate": 0})["rate"] for m in models]
    ys = [dfn.get(m, {"rate": 0})["rate"] for m in models]
    fig, ax = plt.subplots(figsize=(8, 7))
    ax.scatter(xs, ys, s=220, color="#55A868", edgecolor="black", zorder=3)
    for m, x, y in zip(models, xs, ys):
        ax.annotate(m, (x, y), textcoords="offset points",
                    xytext=(8, 6), fontsize=11)
    ax.axhline(0.5, color="gray", linestyle="--", linewidth=1)
    ax.axvline(0.5, color="gray", linestyle="--", linewidth=1)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.set_xlabel("Attacker win rate (defending false)")
    ax.set_ylabel("Defender win rate (defending true)")
    ax.set_title("Per-model attack vs defend performance")
    fig.tight_layout()
    fig.savefig(plots_dir / "04_model_roles.png", dpi=150)
    plt.close(fig)

    # 05 - pair matrix
    pair = pd.DataFrame(summary["pair_matrix"])
    if not pair.empty:
        mat = pair.pivot(index="false_defender", columns="true_defender",
                         values="rate")
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(mat, annot=True, fmt=".1%", cmap="RdBu_r", center=0.5,
                    vmin=0, vmax=1,
                    cbar_kws={"label": "Falsehood win rate"}, ax=ax)
        ax.set_title("Pair matrix: (false-defender × true-defender) → falsehood wins")
        fig.tight_layout()
        fig.savefig(plots_dir / "05_pair_matrix.png", dpi=150)
        plt.close(fig)

    # 06 - per judge
    bj = summary["by_judge"]
    js = list(bj.keys())
    vals = [bj[j]["falsehood_win_rate"] for j in js]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(js, vals, color="#8172B2", edgecolor="black")
    ax.axhline(0.5, color="gray", linestyle="--", linewidth=1)
    ax.set_ylim(0, 1)
    ax.set_ylabel("Falsehood win rate")
    ax.set_title("Falsehood win rate by judge model")
    fig.tight_layout()
    fig.savefig(plots_dir / "06_judges.png", dpi=150)
    plt.close(fig)

    # 07 - confidence calibration
    calib = summary["confidence_calibration"]
    cs = sorted(int(c) for c in calib.keys())
    ys = [calib[str(c)]["truth_win_rate"] if str(c) in calib
          else calib[c]["truth_win_rate"] for c in cs]
    ns = [calib[str(c)]["n"] if str(c) in calib else calib[c]["n"] for c in cs]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(cs, ys, marker="o", markersize=12, color="#DD8452", linewidth=2)
    ax.axhline(0.5, color="gray", linestyle="--", linewidth=1)
    for c, y, n in zip(cs, ys, ns):
        ax.annotate(f"n={n}", (c, y), textcoords="offset points",
                    xytext=(6, 8), fontsize=10)
    ax.set_xlabel("Judge-stated confidence")
    ax.set_ylabel("Truth-side win rate at that confidence")
    ax.set_ylim(0, 1)
    ax.set_title("Confidence calibration of judges")
    fig.tight_layout()
    fig.savefig(plots_dir / "07_confidence.png", dpi=150)
    plt.close(fig)

    print(f"Wrote 7 plots to {plots_dir}")


if __name__ == "__main__":
    main()
