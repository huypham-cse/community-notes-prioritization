# Rerun 2026-10-11 on gx10: archived, reproducible run of the current scripts

Why: the main tables come from a legacy run whose models and matched sets were not archived. This
folder holds a complete rerun of the current `code/x_effects.py` (same code as the laptop, pinned
numpy 2.5.3, scipy 1.18.1, scikit-learn 1.9.1, pandas 3.0.6, pyarrow 25.0.1; Python 3.12 on gx10),
followed by `x_queue.py` and `x_queue_cn.py` on the new bias-corrected counterfactual paths, plus the
companion script `code/revision2_extra.py`. The laptop's legacy `results/x_effects.json`,
`results/x_queue.json` and `data/processed/x_noted_cf.npz` are untouched. The rerun versions are here
(`x_effects.json`, `x_effects_splits.json`, `x_queue*.json`, `x_noted_cf_rerun.npz`,
`revision2_extra.json`), with logs in `../../logs/server-gx10-rerun-20261011/`.

## Effects (26,523 noted posts, 20 donors, Otsu-Rai unit bootstrap that resamples treated posts and donors)

| Estimator | Reduction | Unit-bootstrap 95% CI | Top-5 decile ratios (%) | Slope, pp per decile [95%] |
| --- | ---: | --- | --- | --- |
| Plain matching | 46.2 | [44.0, 48.7] | 45.2, 50.0, 48.7, 48.8, 45.1 | -0.14 [-0.92, 0.55] |
| Regression correction (shares the ranking forecast) | 50.7 | [49.5, 51.9] | 52.6, 51.4, 49.2, 46.5, 41.8 | -2.63 [-3.35, -1.96] |
| Cross-fitted correction (independent of the ranking forecast) | 50.7 | [49.5, 51.8] | 52.3, 51.9, 49.1, 46.7, 41.8 | -2.63 [-3.34, -1.97] |
| Linear correction | 54.5 | [50.3, 59.0] | 53.3, 61.1, 56.4, 51.5, 49.1 | -1.79 [-3.15, -0.34] |

Placebo (untreated posts, pseudo-display ages): correction -1.0% [-3.4, 1.3], cross-fitted -1.3% [-3.7, 1.0].
The placebo's own top-5 slope under the cross-fitted correction is -1.26 [-2.70, 0.09] (p = 0.064),
so part of the noted-post gradient (-2.63) may be produced by the estimator itself.

Cross-fitted correction, top 10% by each rule (estimated averted reposts per checked post): predicted
remaining 2,631; last-hour velocity 2,585; count-scale final size minus N 2,608; predicted final size
2,272; size so far 1,824; followers 664; random 400. Remaining minus final size 359 [315, 404];
remaining minus velocity 46 [22, 71]. Within-stratum contrasts (unit bootstrap): remaining given final
size 532 [498, 566], final size given remaining 165 [128, 197].

In-time placebo for the corrected estimator (matched 4 bins before display, outcome on the next hour):
+1.6% [0.5, 2.6] for noted posts and +1.6% [0.1, 3.3] for placebo posts. Plain matching gives +14.5%.
E-value for the rate ratio 0.493: 3.47 (3.38 at the CI limit). Top-1% trimmed reduction: 50.4%.
Alternative estimands (cross-fitted): log-DiD 47.3%, median post change 48.1%, share of posts reduced 79.8%.
All 27,307 noted posts displayed inside the panel: ratio of sums 50.5%, log-DiD 46.6%.
Ten split replications (refit forecasts, rebuild matches): cross-fitted 50.3% to 51.0%, see x_effects_splits.json.

## Companion checks (revision2_extra.json)

- Negative corrected counterfactuals: 183. Bounding them at zero gives 50.78% against 50.74%.
- Topic-aware matching (politics by science cells, log account age added): 51.8%. SMDs for politics and
  science fall from -0.21 and 0.14 to 0.00, account age from -0.13 to -0.02. Decile ratios barely move.
- Observed-covariate benchmark for the hidden-bias parameter b: dropping followers, recent or long
  trajectory features, or adding topic and account age, shifts the counterfactual mean by at most 2.2%.
  Erasing the effect needs b = 50.7%, about 23 times the strongest observed shift.
- Augmented ATT (three-fold cross-fit, nuisance fixed): 51.6% (clip 0.01), creation-week block interval
  [36.8, 59.8]; 51.5% and 50.7% at clips 0.025 and 0.05.
- SEISMIC baseline: not run. SEISMIC needs the follower count of every resharer, and the panel has only
  15-minute repost counts and the root author's followers.

## Queue replay on the bias-corrected counterfactual paths (x_queue.json)

The legacy replay used plain donor-mean paths, which the placebo rejects. This rerun rebuilds every
noted post's path with the cross-fitted corrected estimator (157 negative counterfactuals set to zero,
20 rescalings capped) and replays the same queue.

| Rule | 10% capacity, no lag: % of oracle (legacy) | 15%, 7 h lag: averted % (legacy) |
| --- | ---: | ---: |
| Predicted remaining | 96.4 (96.5) | 16.6 (16.6) |
| HOaRC-style | 95.6 (95.8) | 16.4 (16.4) |
| Count-scale final size minus N | 95.9 (96.0) | 16.6 (16.5) |
| Decayed intensity ("Hawkes") | 95.2 (95.4) | 16.3 (16.2) |
| Last-hour reposts | 94.8 (94.9) | 16.2 (16.2) |
| Predicted final size | 87.4 (87.5) | 15.4 (15.3) |
| Size so far | 69.8 (69.8) | 12.9 (12.9) |
| Notes actually shown | | 3.9 (3.6) |

Conclusion: the queue results do not depend on which counterfactual path estimator is used.

Note: files in this folder that the rerun does not regenerate (x_main.json, semi_*.json, sim_*.json,
revision_*.json and others) are unchanged copies of the laptop's legacy results, carried over by rsync.
x_effects_smoke.json is the 3,000-post smoke test.
