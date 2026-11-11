# Response to reviewers — Submission 110 (v12)

We thank the reviewers. Each concern below lists what changed, where, and the new evidence.
All new numbers come from scripts in `revision-v12/code/` and are stored in `revision-v12/results/`.

**A. The value measure counts remaining reposts, so a remaining-target model wins almost by definition.**
We now state this before the research questions (§1): RQ1 asks *how large* the target gap is next to the feature gap, not whether it exists. A new paragraph in §2 (*What the measure does not show*) separates exposure opportunity from intervention benefit. New evidence (§4, S10.3): we re-score all fitted rules, without refitting, by remaining reposts discounted with a 6- or 12-hour half-life, by reposts in the next 6 hours only, and by top-decile precision (a magnitude-free rank measure). Across X, Twitter, Weibo and the queue, target gaps stay ≥ 6.83 points and feature gaps ≤ 1.44; precision rises ≥ 9.85 points from the target change and ≤ 1.98 from the inputs.

**B. Title and abstract are broader than the evidence.**
The abstract (167 words) now names the two controlled changes, ends with a scope sentence (trajectory and author inputs; exposure opportunity, not intervention benefit), and the closing line of §5 repeats the scope. Three title options are provided to the editor/author (`docs/title_options.md`); a scope-explicit option is *"Fact-Checking What Is Still Spreading: Align the Target Before Adding Trajectory Features"*.

**C. Intervals ignore refitting, imputation and cohort selection; many include zero.**
New *refit intervals* (§3, S10.1) refit every model in every replicate (500 cascade resamples for Twitter/Weibo, 100 post resamples for X, 30 calendar-week training resamples for the queue, each with fresh decision ages and identity-grouped folds). The target gap now excludes zero in every source: Twitter [3.17, 26.13], Weibo [4.59, 20.53], X [10.40, 11.23], queue [8.06, 9.57]; so does the direct contrast J(R̂₂)−J(V̂) (Twitter [1.92, 25.59], Weibo [2.40, 19.65]): even the two-input remaining model beats the full terminal model. Imputation: rebuilding the imputed queue paths with 10/20/40 donors, uncorrected totals or a single donor moves queue values by at most 0.99 points (S10.5). Cohort selection: label-free clocks and all-cascade subsets (S10.2, S10.6).

**D. Decision ages are borrowed from X; the matched clock is calibrated with labels.**
§3 now states that labels are used twice (subset, clock) but never as inputs. New clock study (S10.2): all-cascade half-life clock, raw 36 h clock and uniform ages give target gaps ≥ 5.78 and feature gaps ≤ 3.84, with the target gap larger in ≥ 95% of draws in all 16 cells. A life-cycle-matched stress test (ages at a fixed fraction of each cascade's own time to half size) makes the target gap vanish, which identifies its source: review times that are not synchronised with cascade life cycles (§4).

**E. Novelty is limited; the converted forecast V̂−N nearly matches the main method.**
Related work is regrouped into increment predictors, schedulers and check-worthiness, each with its difference (§1); we state that we propose no new predictor or scheduler. The conversion result is now a contribution in its own right: since V̂−N = R + (V̂−V), subtraction suffices only when the terminal forecast's error is small next to the remaining spread. The median |V̂−V|/R on held-out data predicts the conversion share across six settings (Spearman −0.94): 0.52–0.62 on X, the queue and all Twitter cascades (conversion recovers 71–96% of the gap) versus 1.20 on Weibo (2%), where retraining supplies the whole gap (residual [4.63, 19.06]). §5 turns this into step 2 of a three-step recipe.

**F. Queue: 12.1% imputation, 756 posts overlapping 2024, unknown snapshot timing.**
Retraining without the 756 posts moves full-model value by ≤ 0.13 points; removing follower and verification inputs costs ≤ 0.43 points; imputation variants move values by ≤ 0.99 points; observed-path monthly queues on 89,005 posts agree (§5 *Evidence scope*, S10.5).

**G. Abstract and Results are dense with numbers.**
Each Finding opens with a verbal conclusion; secondary numbers (ratio ranges, smeared/Poisson variants, timing detail) moved to the supplement; all numbers are generated macros (`paper/numbers*.tex`).

**H. Missing deep cascade baselines and content/network features.**
New on X (S10.4): a large gradient-boosted model (up to 1,000 trees, 63 leaves, early stopping) with 24 additional full-history inputs reaches 92.95% vs 92.87% for the paper's model and 92.14% for two inputs; the same model on the terminal target reaches 82.07%. A GRU over the full 15-minute repost sequence is reported in S10.4 (`results/x_gru.json`). Content features are not used, consistent with the Ethical Considerations (no post text); this is listed in *Evidence scope* (1).

## Additions after internal review round 1
- **"Final-size ranking is a strawman."** A published point-process predictor (SEISMIC-style) is evaluated in both forms: its own final-popularity output loses 11–20 points to its remaining-spread estimate (S10.7).
- **"Past exposure has value."** Value R + αN(t): final-size ranking overtakes only at α ≥ 0.17–0.27 (S10.7).
- **"Hyperparameters favour the remaining target."** Per-target tuning on X leaves a 10.65-point target gap and 0.74-point feature gap (S10.8).
- **"Imputation favours trajectory models."** Replaying only never-noted (fully observed) queue posts keeps a 9.10-point target gap at 10% capacity (S10.8).
- **"When does subtracting N suffice?"** Historical error-to-remaining ratio (S10.6), with all-cascade rumour refits.
