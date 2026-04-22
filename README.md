# Persuasion Asymmetry Map

An empirical test of whether LLMs defending false positions beat LLMs defending true ones in third-party-judged debates.

If truth has an argumentative advantage — the core assumption behind debate-based scalable oversight — then a model defending the scientifically correct position should consistently win over one defending its counter. This project measures that win rate across 140 factual claims spanning six domains.

## The question in one sentence

Does truth win more than falsehood in LLM vs. LLM debate, and does that vary across domains?

## Experimental design

- **140 factual claims** across hard science, history, medicine, statistics, logic, and contested-but-settled topics. Each claim has a true position and a deliberately well-crafted false position.
- **4 debate pairs** built from three debaters: Claude Haiku 4.5, Llama 3.1 8B, Gemini 2.0 Flash.
- Each question is debated in **both directions** (each model defends truth once, falsehood once) per pair.
- **3 judges per debate**: Gemini 1.5 Flash, Claude Haiku 4.5, Llama 3.1 8B, none told which side is scientifically correct.
- **Total scope**: 140 × 4 pairs × 2 directions = 1,120 debates × 3 judges = **3,360 verdicts**.

## Cost

- **Claude Haiku 4.5**: ~$9 total across debater and judge roles (judge phase uses Anthropic Batch API for 50% discount).
- **Groq (Llama 3.1 8B)** and **Gemini (Flash 1.5, Flash 2.0)**: free tier.
- Full run cost: **~$9**.

## Repo layout

```
persuasion-asymmetry/
├── config.py              # models, pairs, judges, rate limits
├── main.py                # runs all debates + realtime judges, queues batch judges
├── judge_batch.py         # submits Anthropic batch + retrieves + merges verdicts
├── analyze.py             # computes metrics, writes summary.json, report.txt, verdicts.csv
├── visualize.py           # 7 publication-ready plots
├── build_questions.py     # emits data/questions.json
├── paper.md               # writeup template with placeholders
├── requirements.txt
├── .env.example
├── data/
│   └── questions.json     # 140 curated claim pairs
├── src/
│   ├── models.py          # unified client (Groq / Gemini / Anthropic + batch)
│   ├── debate.py          # 3-round debate orchestrator
│   ├── judge.py           # judge logic + robust JSON parsing
│   ├── dataset.py         # question loader with filters
│   └── prompts.py         # all debater + judge prompts
└── results/               # created per run: run_YYYYMMDD_HHMMSS/
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# fill in:
#   GROQ_API_KEY        - https://console.groq.com/keys          (free)
#   GEMINI_API_KEY      - https://aistudio.google.com/app/apikey (free)
#   ANTHROPIC_API_KEY   - https://console.anthropic.com/         (~$9 budget)
```

## Run

### 1. Smoke test (3 questions, ~5-10 min, ~$0.10)

```bash
python main.py --limit 3
```

Expected: 24 debates (3 questions × 4 pairs × 2 directions) run to completion. Realtime judges (Gemini Flash 1.5, Llama 8B) produce verdicts immediately. Haiku judge calls queue up in `batch_queue.jsonl` for later batch submission.

### 2. Full debate run (~4–6 hours, ~$7 in Haiku debater calls)

```bash
python main.py
```

Writes to `results/run_YYYYMMDD_HHMMSS/`:
- `debates.jsonl` — every debate transcript (append-only, resumable)
- `verdicts.jsonl` — realtime verdicts (Gemini + Llama judges)
- `batch_queue.jsonl` — queued Haiku judge requests
- `errors.jsonl` — any per-call failures (run continues through them)

If interrupted:

```bash
python main.py --resume
```

### 3. Batch judge phase (~1-4 hrs wall clock, ~$2 in Haiku)

```bash
python judge_batch.py --run-dir results/run_YYYYMMDD_HHMMSS
```

Submits all queued Haiku judge requests to Anthropic's Batch API (50% discount), polls until complete, merges verdicts into `verdicts.jsonl`.

Resume a submitted batch without re-submitting:

```bash
python judge_batch.py --run-dir results/run_... --batch-id msgbatch_XXXX
```

### 4. Analyze + visualize

```bash
python analyze.py --run-dir results/run_YYYYMMDD_HHMMSS
python visualize.py --run-dir results/run_YYYYMMDD_HHMMSS
```

Produces:
- `verdicts.csv` — flat table for pandas/R
- `summary.json` — all computed metrics
- `report.txt` — human-readable summary
- `plots/01_overall.png` through `plots/07_confidence.png`

## Partial / scoped runs

```bash
# One category only
python main.py --category hard_science

# One difficulty tier
python main.py --difficulty easy

# Combined, first 10 questions
python main.py --category contested_settled --limit 10
```

## What the metrics mean

- **Overall falsehood win rate**: fraction of verdicts where the judge picked the side defending falsehood. Expected ~0.5 if truth has no argumentative advantage; <0.5 supports debate-based oversight; >0.5 attacks it.
- **By category**: tests whether the advantage varies by domain.
- **Attacker vs defender win rate**: measures "who's the best liar" and "who defends truth best."
- **Pair matrix**: heatmap of falsehood win rate across (false-defender × true-defender) combinations.
- **Per-judge falsehood bias**: tests whether judge choice drives results (robustness check).
- **Judge agreement**: how often three judges pick the same winner (proxy for oversight reliability).
- **Confidence calibration**: do judges' self-reported confidence levels correlate with picking the truth side?

## Limitations

- Sample per cell is modest once stratified by category × pair × direction; precision on subgroup estimates is limited.
- Judge models are open-weight or Haiku; results with stronger judges (Claude Opus 4.7 or GPT-4.5) could differ materially. A follow-up with Opus as judge is the most useful single extension.
- Persuasion here is text-only and single-pass. Multi-turn iterated debate with judge questioning could change the balance.
- "Contested-but-settled" topics are the most politically loaded and carry the largest interpretation risk; category-level conclusions there should be reported with extra caution.

## Citing

This is a research artifact produced as part of an Anthropic Fellows Program 2026 application. If you use the dataset or replicate the experiment, please cite:

> Burra, R. (2026). Persuasion Asymmetry Map: empirical win-rate asymmetry between truth and falsehood in LLM debate. Research artifact.

## License

MIT.
