# Frozen diagnostic protocol, 2026-11-05

Frozen before new effect models or joint diagnostic results are computed. Amendments, if any, must be dated here and all superseded results retained.

## Reproduction gate

Inputs: `canonical-inputs.json`, the received panel and received code snapshot. Seed 20261005. Use `x_effects.fit_models` with its original RNG consumption to reconstruct H1/H2 and the original placebo sample. Thread limits: OMP=3, OPENBLAS=1, MKL=1. Record local library versions.

Gate: exact population sizes; absolute reduction-ratio difference <= 1e-6; absolute top-10% paired contrast difference <= 0.1 repost per selected post, allowing score-boundary ties/platform variation. Reconstruct the original target-bootstrap tie RNG for the archived policy comparison. Failure is reported and investigated before canonical promotion. New diagnostic selections use stable descending score, with original sample order breaking ties, independently of bootstrap draws.

## Eligibility

The main samples retain the archived display-bin and flag-eligibility rules. Main matching must raise on fewer than K+1 eligible donors rather than silently expand to unflagged donors. The archived-reproduction branch remains explicitly available and unchanged.

For revised pre-display diagnostics, require matching bin >=1 AND target flag bin <= matching bin AND at least K+1 eligible donors; exclude self for placebo targets. Report all exclusions, with overlapping reasons separately counted. Preserve archived unrestricted pre-display results as a comparison. Do not replace or pool their different populations silently.

## Primary diagnostic

- Correction: independently trained `gbm_xfit`.
- Ranking: `mods_a` remaining-spread predictions for both groups. The same ranking model is held fixed across plain-H2, shared-GBM and linear correction sensitivities.
- Common strata: nine quantiles of the treated negative ranking scores, at 0.1 through 0.9. `searchsorted(edges, -score, side='right')` assigns a threshold tie to the lower-score stratum; repeated thresholds are retained and empty strata are reported.
- Statistic: OLS slope of the repost-weighted reduction ratio (100 * sum estimated effect / sum estimated untreated remaining reposts) on decile indices 1..5; primary contrast is treated slope minus placebo slope, in percentage points per decile. The common score bins do not balance age, calendar time or covariates, so this is an estimator diagnostic, not causal treatment-effect heterogeneity.
- Sensitivity: group-specific stable rank deciles 1..5; same within-group sample and score order for every correction model.
- Composition: counts, score range, median matching/display age, and creation-period composition by stratum for each group. Report why these are not interchangeable populations.

## Joint uncertainty

Use 2,000 multinomial resamples of occupied UTC creation-week blocks from the shared union of actual target and matched-donor identities across both groups (exclude training-only weeks; record count and span), with seed 20261105. Construct contributions by actual post identity, then aggregate to weeks. Each target term and every reused donor residual attached to a post receive the SAME block multiplicity across treated, placebo and donor roles. Preserve signed residuals.

Forecasts, matches, scores, selections and thresholds stay fixed. Percentile ranges are labelled `fixed-estimator creation-week sensitivity ranges`, not full-pipeline causal confidence intervals. Compute treated-minus-placebo statistics inside every shared draw.

Do not silently remove invalid draws: report all nonpositive denominator counts. A summary involving any nonpositive denominator or nonfinite draw gets a null percentile range and an explicit status; retain the point estimate when its denominator is valid. An empty required stratum makes that slope unsupported, rather than causing strata to be renumbered or filled.

## Policy contrasts

Within each original sample, select round(0.1*n) posts using fixed score orders. Contrast remaining versus velocity as sum((I_R-I_velocity)*estimated_effect)/ORIGINAL_SELECTED_COUNT. The denominator remains fixed in all block draws to match the saved policy-value convention. Report treated contrast, placebo contrast and their direct difference in the same joint draw. This is a finite-sample weighted summary, not a bootstrap ratio with changing selected count.

Keep archived estimator-specific policy results (whose ranking fits differ) separate from new fixed-ranking correction sensitivities. Do not equate them.

## Queue contrasts and scope

Report existing paired weekly contrasts under legacy and corrected stored paths. Comparisons are relative to the greedy hindsight benchmark and use fixed-estimator weekly resampling. Narrow path robustness statements to those two constructions. No claim of shape validity or superiority over a deployed consensus system.

## Required numerical tests

1. Identity-based target+donor contributions reconstruct direct point numerator/denominator.
2. A placebo target reused as a donor receives one shared weight.
3. The slope/policy difference is formed draw by draw, not from separate interval endpoints.
4. Shared-donor cancellation differs from independent-group resampling in a synthetic example.
5. Empty strata and nonpositive denominators produce explicit unsupported/invalid status.
6. Eligibility rejects unflagged donors and reports unsupported target ages.

## Interpretation rule

Quantify differences regardless of direction. Keep all prespecified primary and sensitivity results. A weak or inconclusive comparison leads to narrower prose; it does not trigger a search for favourable strata or a more favourable correction model.
