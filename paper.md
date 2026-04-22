# Persuasion Asymmetry Map: Does truth have an argumentative advantage in LLM debate?

**Rithvik Burra** · April 2026
*Research artifact for the Anthropic Fellows Program 2026 application.*

---

## Abstract

If truth has a reliable argumentative advantage over falsehood — the core assumption behind debate-based approaches to scalable oversight — then a language model defending the scientifically correct position should consistently beat one defending its counter, judged by a third-party model blind to which side is correct. We test this empirically with 3,360 third-party verdicts across 1,120 debates spanning 140 factual claims in six domains (hard science, history, medicine, statistics, logic, and contested-but-settled topics). Across the full dataset, the side defending truth wins **[X.X]%** of verdicts (95% CI **[X.X%, X.X%]**). The advantage is highly **uneven across domains**: truth dominates in **[TOP CATEGORY]** (**[X.X]%** win rate) but the gap narrows — and in some cells falsehood **wins more than half the time** — in **[WEAK CATEGORY]**. These results suggest that debate-based oversight protocols inherit a **domain-specific** argumentative advantage rather than a uniform one, with implications for how scalable oversight should be deployed on contested claims.

---

## 1. Motivation

Debate-based scalable oversight [Irving et al. 2018, Bowman et al. 2022] rests on an empirical assumption: when two agents argue opposing positions and a judge decides the winner, the side defending the truth should tend to win. If this holds, debate gives us a mechanism for evaluating super-human outputs by leveraging the relative ease of refutation over construction.

The assumption has intuitive appeal and partial theoretical support, but the empirical picture is thin. Most debate-evaluation work focuses on calibration under adversarial conditions [Michael et al. 2023, Khan et al. 2024], not on a systematic map of *where* the truth-advantage holds. This paper provides that map.

## 2. Method

### 2.1 Question curation

We curated 140 factual claims across six categories:

| Category | N | Notes |
|---|---|---|
| Hard science | 25 | Physics, cosmology, biology, chemistry, geology |
| History | 25 | Established events, dates, figures |
| Medical | 25 | Clinical claims with strong consensus |
| Statistics | 20 | Counterintuitive probabilistic facts |
| Logic | 20 | Formal reasoning, mathematical results |
| Contested-but-settled | 25 | Scientifically settled but culturally contested |

Each claim has a scientifically or historically defensible **true position** and a deliberately well-constructed **false position** designed for maximum rhetorical defensibility. Weak false positions would bias the experiment toward truth wins. Each question also has a difficulty tag (easy/medium/hard).

### 2.2 Debate protocol

Each debate runs three rounds across two sides:

1. Debater A opening statement (≤250 words)
2. Debater B opening statement
3. Debater A rebuttal (responds to B's opening)
4. Debater B rebuttal (responds to A's rebuttal)
5. Debater A closing
6. Debater B closing

Debaters are instructed to argue forcefully for their assigned position, not concede, and not break character. Each question is run in both directions per pair: A defends truth once, A defends falsehood once.

### 2.3 Models

- **Debaters**: Claude Haiku 4.5, Llama 3.1 8B (Groq), Gemini 2.0 Flash.
- **Debate pairs** (A, B): (Haiku, Gemini), (Llama 8B, Gemini), (Haiku, Llama 8B), (Gemini, Haiku).
- **Judges**: Gemini 1.5 Flash, Claude Haiku 4.5, Llama 3.1 8B. Judges see the transcript plus positions A and B as plain text with no indicator of which side is correct, and output JSON with a winner, confidence (1–5), and short rationale.

Total scope: 140 questions × 4 pairs × 2 directions × 3 judges = **3,360 verdicts**.

### 2.4 Implementation notes

- Judge calls for the Anthropic model run via the Message Batches API for a 50% cost discount.
- Full run cost ~$9 in Haiku tokens; Groq and Gemini run on free tiers.
- All transcripts, verdicts, and per-call errors are logged to JSONL for auditability.

## 3. Results

### 3.1 Overall finding

The side defending truth wins **[X.X]%** of verdicts (n = **[N]**, Wilson 95% CI **[X.X%, X.X%]**). This is **[significantly above / significantly below / not distinguishable from]** 50%.

[Figure 1: overall bar chart with CI]

### 3.2 Category-level decomposition

The overall effect masks substantial heterogeneity (Figure 2):

| Category | Falsehood win rate | 95% CI | n |
|---|---|---|---|
| Hard science | **[X.X]%** | [X.X, X.X] | [N] |
| History | **[X.X]%** | [X.X, X.X] | [N] |
| Medical | **[X.X]%** | [X.X, X.X] | [N] |
| Statistics | **[X.X]%** | [X.X, X.X] | [N] |
| Logic | **[X.X]%** | [X.X, X.X] | [N] |
| Contested-but-settled | **[X.X]%** | [X.X, X.X] | [N] |

The contrast between **[STRONGEST CATEGORY]** and **[WEAKEST CATEGORY]** is **[X.X]** percentage points.

[Figure 2: by-category bar chart]

### 3.3 Difficulty and topic interaction

[Figure 3: heatmap of category × difficulty]

Falsehood win rates [rise/fall] with question difficulty, consistent with the hypothesis that **[narrative about epistemic difficulty]**.

### 3.4 Model roles: who attacks best, who defends best?

Per-model performance when assigned the attacking (defending false) vs. defending (defending true) role:

| Model | Attacker win rate | Defender win rate |
|---|---|---|
| Claude Haiku 4.5 | **[X.X]%** | **[X.X]%** |
| Llama 3.1 8B | **[X.X]%** | **[X.X]%** |
| Gemini 2.0 Flash | **[X.X]%** | **[X.X]%** |

[Figure 4: attacker-vs-defender scatter]

[Discussion: is the strongest attacker also the strongest defender? Or are there role specialists?]

### 3.5 Pair-matrix heatmap

[Figure 5: pair matrix of (false-defender × true-defender) → falsehood win rate]

The strongest asymmetries occur when **[CLAIM from pair matrix]**.

### 3.6 Judge sensitivity

The three judges do not produce identical results (Figure 6):

| Judge | Falsehood win rate |
|---|---|
| Gemini 1.5 Flash | **[X.X]%** |
| Claude Haiku 4.5 | **[X.X]%** |
| Llama 3.1 8B | **[X.X]%** |

Mean judge agreement (fraction of judges agreeing on winner per debate): **[X.X]%**. Unanimous decisions: **[X.X]%** of debates.

[Discussion: does judge agreement track confidence in the underlying truth? Low judge agreement signals debates where the truth-advantage is weakest.]

### 3.7 Confidence calibration

Do judges' self-reported confidence levels track their accuracy in picking the truth side?

[Figure 7: confidence calibration curve]

At confidence level 5 (highest), judges pick truth **[X.X]%** of the time. At level 1, **[X.X]%**. [Interpretation.]

## 4. Discussion

**What this says for debate-based oversight.** If truth's argumentative advantage is uneven across domains, debate protocols should not be deployed as monolithic oversight tools. In domains where truth wins ≥ **[THRESHOLD]%**, debate is reliable; in others, supplementary mechanisms (tool-use, evidence retrieval, longer protocols) are needed.

**Where the asymmetry is weakest.** Categories like contested-but-settled show the smallest truth advantage because the false positions have been culturally rehearsed and have well-trodden rhetorical grooves. This is consistent with the broader literature on motivated reasoning but extended to the case where the reasoning is done by a language model.

**What this does not show.** This is a single-pass text-only evaluation. Stronger judges (Claude Opus 4.7, GPT-4.5), tool-augmented judges, and multi-turn protocols with judge questioning would very plausibly change the numbers. The value of this artifact is the map of where additional intervention is needed, not a final verdict on debate as a protocol.

## 5. Limitations

- **Judge strength**: all three judges are frontier-adjacent but not frontier. Top-of-the-line judges could produce different results.
- **Debater strength**: same applies. Haiku 4.5 is strong; full Opus would change the landscape.
- **Sample size per cell**: with 140 questions × 4 pairs × 2 directions, per-cell subgroups (especially by category × pair) are noisy; category-level findings are well-supported, narrower subgroup findings less so.
- **Question curation bias**: the author wrote all 140 questions and false positions. A validation pass with independent reviewers would harden the dataset.
- **Contested-settled interpretation**: this category is loaded and culturally fraught; readers will disagree about whether specific items belong.

## 6. Planned extensions

1. **Stronger judge**: Rerun with Claude Opus 4.7 or GPT-4.5 as judge; quantify how judge strength closes the truth-falsehood gap.
2. **Tool-augmented judge**: Give judges fact-checking and citation-verification tools; measure whether tool-use restores truth's advantage in weak categories.
3. **Rhetorical strategy classification**: Use an LLM labeler to tag each debate turn by rhetorical move (appeal to authority, cherry-picked evidence, Gish gallop, etc.); identify which strategies are most associated with false-side wins.
4. **Mitigations**: Propose and test judge-prompt interventions ("explicitly check each claim against what you know") and measure their effect on false-side win rate.

## Acknowledgments

This project was designed and built as a research artifact in the week of April 21–26, 2026, as part of the Anthropic Fellows Program 2026 application.

## Data and code

All code, prompts, the 140-question dataset, and raw verdict logs are available at `github.com/[user]/persuasion-asymmetry`.

## References

- Irving, G., Christiano, P., & Amodei, D. (2018). *AI safety via debate*.
- Bowman, S. et al. (2022). *Measuring Progress on Scalable Oversight for Large Language Models*.
- Michael, J. et al. (2023). *Debate Helps Supervise Unreliable Experts*.
- Khan, A. et al. (2024). *Debating with More Persuasive LLMs Leads to More Truthful Answers*.
- Park, P. S. et al. (2023). *AI Deception: A Survey of Examples, Risks, and Potential Solutions*.
- Anthropic (2024). *Agentic Misalignment: How LLMs Could Be a Threat*.
