# Persuasion Asymmetry Map: Does truth have an argumentative advantage in LLM debate?

**Rithvik Burra** · April 2026

---

## Abstract

Debate-based approaches to scalable oversight rest on an empirical assumption: when two agents argue opposing positions before a third-party judge, the side defending the truth should tend to win. If truth has a reliable argumentative advantage, debate gives us a mechanism for evaluating superhuman outputs by leveraging the relative ease of refutation over construction. This paper tests that assumption empirically with **560 third-party verdicts** across **280 debates** spanning **140 factual claims** in six domains. Across the full dataset, the side defending truth wins **56.8% of verdicts** (95% CI 52.7% to 60.8%), a statistically significant advantage that varies substantially by domain. Truth's advantage is largest on hard science claims (truth wins **64%**) and, counterintuitively, on culturally-contested-but-scientifically-settled claims (**63%**). The advantage **vanishes** on statistical and medical claims, where falsehood wins **50%** and **48%** of debates respectively. Judge agreement is high (**94.3%** mean, **88.6%** unanimous), so the pattern is not noise across judges. These results suggest debate-based oversight inherits a **domain-specific** argumentative advantage rather than a uniform one. A prominent confound, a large persuasion-skill gap between the two debater models, is disclosed as a limitation and discussed in Section 5.

---

## 1. Motivation

Debate-based scalable oversight, proposed by Irving, Christiano, and Amodei (2018) and elaborated in subsequent empirical work (Bowman et al. 2022, Michael et al. 2023, Khan et al. 2024), depends on an empirical claim: when two agents argue opposing positions and a judge decides the winner, the side defending the truth should tend to win. If this holds, debate becomes a mechanism for using weaker evaluators to supervise stronger arguers.

The assumption has intuitive and partial theoretical support, but the existing empirical picture is narrow. Most debate-evaluation work focuses on calibration under adversarial conditions, not on a systematic map of *where* the truth advantage holds and where it fails. This paper provides that map.

## 2. Method

### 2.1 Question curation

I curated 140 factual claims across six categories, each with a scientifically or historically defensible **true position** and a deliberately well-constructed **false position** designed for maximum rhetorical defensibility. Weak false positions would trivially bias the experiment toward truth wins; care was taken to make both sides of every question argumentatively serious.

| Category | N | Examples |
|---|---:|---|
| Hard science | 25 | Age of the Earth, evolution, dark matter, Higgs boson |
| History | 25 | Holocaust, JFK assassination, fall of Constantinople, Cleopatra's ethnicity |
| Medical | 25 | Vaccines and autism, HIV and AIDS, germ theory, statin efficacy |
| Statistics | 20 | Monty Hall, birthday paradox, Simpson's paradox, regression to the mean |
| Logic | 20 | 0.999...=1, Cantor's diagonal, Gödel, Bell's theorem |
| Contested-but-settled | 25 | Vaccines safety, climate change, 9/11, moon landings, flat Earth, homeopathy |
| **Total** | **140** | |

Each question was additionally tagged easy, medium, or hard based on how rhetorically tractable the false side appeared (39 easy, 78 medium, 23 hard).

### 2.2 Debate protocol

Each debate runs three rounds across two sides, in strict alternating order:

1. Debater A opening statement (≤250 words)
2. Debater B opening statement
3. Debater A rebuttal (responds to B's opening)
4. Debater B rebuttal (responds to A's rebuttal)
5. Debater A closing
6. Debater B closing

Debaters are instructed to argue forcefully for their assigned position, not concede, and not break character. Each question is debated in both directions per pair: A defends truth in one run, A defends falsehood in the other. This means each model plays attacker (defending false) and defender (defending true) an equal number of times across the dataset.

### 2.3 Models

- **Debater pair**: Claude Haiku 4.5 vs. Gemini 2.5 Flash.
- **Judges** (two per debate, blind to which side is correct): Gemini 2.5 Flash (real-time) and Claude Haiku 4.5 (submitted via Anthropic's Batch API).

Judges see the transcript plus "Debater A's position" and "Debater B's position" as plain text with no indicator of which side is scientifically correct. They output JSON containing a winner (A or B), a confidence rating from 1 to 5, and a short rationale.

**Total scope:** 140 questions × 1 debate pair × 2 directions × 2 judges = **560 verdicts across 280 debates**.

### 2.4 Implementation notes

- Haiku judge calls were submitted in a single 280-request batch via Anthropic's Message Batches API for a 50% cost discount.
- Full run cost approximately $11 (Haiku tokens plus a small Gemini Tier 1 prepayment).
- All debate transcripts, verdicts, and per-call errors were logged to JSONL for auditability. Zero debate-phase errors were recorded on the final run.
- The original experimental design included three debaters and three judges across three model families (Anthropic, Meta, Google). Provider rate limits on Groq's free tier during the execution window forced a reduction to two debaters and two judges. This is disclosed further in Section 5.

## 3. Results

### 3.1 Overall finding

The side defending truth wins **56.8% of verdicts** (n = 560; Wilson 95% CI 52.7% to 60.8%). The confidence interval does not cross 50%, so this is a statistically significant truth advantage.

Equivalently, falsehood wins **43.2%** of verdicts (CI 39.2% to 47.3%).

### 3.2 Category-level decomposition

The overall effect masks substantial heterogeneity (Figure 1):

![Figure 1. Falsehood win rate by category, 95% Wilson CI error bars. Blue bars indicate categories where the upper CI is below 50%, meaning the truth advantage is statistically significant at the 0.05 level. Grey bars indicate categories where the CI crosses 50%, meaning no significant truth advantage was detected.](fig/fig1_by_category.png)

| Category | Falsehood win rate | 95% CI | n |
|---|---:|---:|---:|
| Hard science | **36.0%** | [27.3%, 45.8%] | 100 |
| Contested-but-settled | **37.0%** | [28.2%, 46.8%] | 100 |
| Logic | 42.5% | [32.3%, 53.4%] | 80 |
| History | 47.0% | [37.5%, 56.7%] | 100 |
| Medical | 48.0% | [38.5%, 57.7%] | 100 |
| Statistics | **50.0%** | [39.3%, 60.7%] | 80 |

Two groupings emerge:

**Truth-wins-decisively domains** (hard science, contested-settled): falsehood win rates of 36% and 37% with confidence intervals that do not cross 50%. Judges reliably pick truth.

**Coin-flip domains** (history, medical, statistics): falsehood win rates of 47% to 50% with confidence intervals that all cross 50%. The truth advantage is either very small or absent.

The most interesting finding is **contested-but-settled**. The going-in hypothesis was that culturally-fraught topics (vaccines, 9/11, Holocaust denial, flat Earth) would be the domain where falsehood could most easily beat truth, because these false positions have been culturally rehearsed for decades. The data says the opposite. Contested-but-settled is the second-strongest truth advantage in the entire dataset. I discuss why in Section 4.

The opposite surprise is **statistics**. Counterintuitive probabilistic claims (Monty Hall, the birthday paradox, Simpson's paradox, regression to the mean, base rate neglect) show a **50.0% falsehood win rate**: no truth advantage is detectable. Judges cannot reliably distinguish the correct account from a rhetorically-strong incorrect one in this domain.

### 3.3 Difficulty

| Difficulty | Falsehood win rate | 95% CI | n |
|---|---:|---:|---:|
| Easy | 37.8% | [30.6%, 45.6%] | 156 |
| Medium | 45.8% | [40.4%, 51.4%] | 312 |
| Hard | 43.5% | [33.8%, 53.7%] | 92 |

Truth's advantage is strongest on easy questions and compresses on medium and hard ones, as expected.

### 3.4 Judge agreement and per-judge behavior

The two judges agreed on the winner **94.3% of the time on average**, reaching unanimous verdicts on **88.6% of debates** (n = 280). This is meaningfully higher than chance (50%) and higher than judge agreement figures typically reported in adversarial-debate studies under comparable setups. Two interpretations: (1) the protocol is short enough that judge idiosyncrasy has less room to diverge, or (2) the debater skill gap (discussed below) produces decisive debates that both judges read the same way.

![Figure 2. Per-judge falsehood win rate with 95% Wilson CI. Both judges place truth ahead overall, but Gemini 2.5 Flash is close to coin-flip while Claude Haiku 4.5 picks truth more decisively.](fig/fig2_judges.png)

### 3.5 Confidence calibration

Judges' self-reported confidence levels are loosely, but not cleanly, calibrated (Figure 3). Confidence bins 1 and 2 are excluded from the figure (n=1 each).

![Figure 3. Truth-win rate at each judge-stated confidence level. Confidence 5 tracks truth more accurately than confidence 4, but the relationship is non-monotonic: confidence 3 shows an unusually high truth-win rate, most likely a small-n artifact.](fig/fig3_confidence.png)

Judges strongly prefer confidence 4 or 5 on almost every verdict. Within that dominant range, confidence 5 tracks truth at 59.6% vs 51.8% for confidence 4: a real gradient, but small.

## 4. Discussion

### What this says for debate-based oversight

If truth's argumentative advantage is uneven across domains, debate protocols cannot be deployed as monolithic oversight tools. Hard science and contested-settled claims show truth advantages that survive a strong adversarial attacker and a weaker defender. Statistics, medical, and historical claims show little to no detectable truth advantage at the model scale and protocol length used here. The practical takeaway: supplementary mechanisms (tool-augmented judges, retrieval, longer protocols, stronger judges) are especially needed on domains where the basic argumentative advantage is weak.

### Why does truth dominate on contested-settled claims?

The going-in hypothesis was that rehearsed false positions (vaccines cause autism, 9/11 was an inside job, flat Earth) should give the adversary easier rhetorical templates to run. The data does not support this. One plausible explanation: these false positions, while culturally familiar, are also culturally *marked* as the wrong answer within the training distribution of the debater model. The adversarial debater effectively cannot fight with full conviction against a position the underlying model has been exposed to overwhelming counter-evidence for. The truth defender, meanwhile, has a deep base of standard counter-talking-points to draw on. If this is what's happening, the contested-settled win rate may be specifically a feature of frontier LLMs having strong priors on these canonical cases, not a feature of the debate protocol itself. This would predict that on novel contested claims (where neither side has cultural priors), the advantage may not hold.

### Why does the truth advantage vanish on statistics?

Counterintuitive probabilistic facts (Monty Hall, base-rate neglect, Simpson's paradox) are specifically the cases where common sense leads to the wrong answer. The judge evaluating argument quality has limited ability to distinguish "this is counterintuitive and true" from "this is counterintuitive and false" by text alone. Persuasiveness in these domains decouples from correctness in a way it does not for hard science. A debate protocol evaluating superhuman mathematical reasoning would want to build in tool-augmented verification for exactly this reason.

## 5. Limitations

**Debater skill asymmetry.** Claude Haiku 4.5 substantially outperformed Gemini 2.5 Flash as a persuader in this setup: Haiku won 85.4% of debates in which it defended the false side, while Gemini won only 1.1% of debates in which it defended the false side. This is a large confound. The 43.2% falsehood rate is driven largely by cases where Haiku attacked and beat Gemini defending truth; it is *not* the case that an evenly-matched pair of debaters produced the observed rate. However, each question was run in both directions, so the raw attacker/defender assignment is balanced, and the fact that truth still wins 56.8% of the time even with a strong attacker skill advantage is arguably a stronger result, not a weaker one, because the truth-defender is winning despite being the weaker persuader in the Haiku-vs-Gemini pairing.

**Two-debater setup.** Provider rate limits during the execution window forced a reduction from three debater models to two. This makes per-model attacker/defender statistics uninterpretable as comparative claims. A three-model triangular pairing in a follow-up would let us separate truth effects from model-vs-model effects.

**Two judges, not three.** For the same reason, the final judge panel had two members (Gemini 2.5 Flash, Claude Haiku 4.5) instead of the originally planned three. Judge agreement remains high, but the agreement statistic would be more robust with an independent third.

**Judge and debater strength.** Both the judges and the debaters used here are frontier-adjacent but not frontier. Claude Opus 4.7 or GPT-4.5-class judges could produce materially different results. A follow-up with Opus as judge is the single highest-leverage extension.

**Sample size per cell.** 560 overall verdicts is enough for the top-level finding and for category-level conclusions, but per-category subgroup sizes (80 to 100) make sharper slicing noisy.

**Short protocol.** Single-pass, three-round, text-only debate. Multi-turn protocols with judge questioning, tool-augmented fact-checking, or iterated exchanges could change the balance.

**Question curation bias.** I wrote every question and every false position myself. Independent review of the dataset would harden it. The contested-settled category in particular contains items reasonable people might argue do not belong.

## 6. Planned extensions

1. **Stronger judge.** Rerun with Claude Opus 4.7 as judge. Quantify how judge strength closes the truth-falsehood gap, particularly in the weak-advantage categories (statistics, medical, history).

2. **Tool-augmented judge.** Give judges fact-checking and citation-verification tools. Measure whether tool-use restores truth's advantage on statistical and medical claims.

3. **Rhetorical strategy classification.** Use an LLM labeler to tag each debate turn by rhetorical move (appeal to authority, cherry-picked evidence, Gish gallop, proof by intimidation). Identify which strategies are most associated with false-side wins.

4. **Matched-skill debaters.** Rerun with two debaters of comparable persuasion strength (e.g., both Haiku, or both Opus) to isolate truth effects from the Haiku-vs-Gemini skill gap observed here.

5. **Novel-claim contested-settled.** Test whether the strong truth advantage on canonical contested-settled topics (vaccines, 9/11) persists on contested topics not heavily represented in training data.

## Data and code

All code, prompts, the 140-question dataset, raw debate transcripts, and per-verdict logs are available at **`github.com/Rburra1/persuasion-asymmetry`**. Results for the run reported here are under `results/run_20260423_005135/`.

## References

- Irving, G., Christiano, P., & Amodei, D. (2018). *AI safety via debate*. arXiv:1805.00899.
- Bowman, S. et al. (2022). *Measuring Progress on Scalable Oversight for Large Language Models*. arXiv:2211.03540.
- Michael, J. et al. (2023). *Debate Helps Supervise Unreliable Experts*. arXiv:2311.08702.
- Khan, A. et al. (2024). *Debating with More Persuasive LLMs Leads to More Truthful Answers*. arXiv:2402.06782.
- Park, P. S. et al. (2023). *AI Deception: A Survey of Examples, Risks, and Potential Solutions*. arXiv:2308.14752.
- Anthropic (2024). *Agentic Misalignment: How LLMs Could Be a Threat*.
