# AI reviewer round 3 (three independent agents, read-only) and how each point was handled

Scores: Methodology 3/5 "leaning accept" (conf. 4), Domain 3/5 (conf. 4), Devil's Advocate 3/5 "leaning 2" (conf. 4).
Remaining shared objection: the target gap is partly implied by the remaining-spread value measure; its size depends on review delay.

| Point (reviewers) | Action |
|---|---|
| Subtraction heuristic is post hoc, n = 4 (M, D, DA) | New controlled test (`diag_synth.py`): known multiplicative errors injected on X, all Twitter, all Weibo; 9 noise levels × 3 draws × 4 budgets = 324 cells. Spearman −0.77; median recovery 88–96% below ratio 0.5, ~61% at 0.5–1, none above 1. Abstract, Finding 2, S10.6. |
| Note effect decays with age (D) | New queue scenario (`queue_rev.py decay`): effect half-life 6/12/24 h. 10% target gap widens to 10.68–13.35, feature gap ≤ 1.62; at 2% velocity beats the full model for 6/12 h. Results + S10.8. |
| Queue residual stated as precise (M, DA) | Recipe now gives the refit interval next to the residual. |
| Known final size beats learned remaining on rumour sources (DA) | Finding 2 now says so. |
| "never-noted" vs "never-displayed" (M) | Unified to "never-displayed". |
| Stale DiagN macro (6 vs 4) (DA) | Fixed (4). |
| S10.5 numbers differ from Table 2 (DA) | S10.5 states rows are the reimplementation, within 0.6 points of Table 2. |
| X bootstrap ignores author/time clustering (M) | Temporal splits (S10.8) give 9.38–12.64 points per split (12 splits), wider than the post-level bootstrap; author ids are not in the released panel, so author-clustered resampling was not run. |
| Displayed-post selection bias on X (M, D) | Not addressed (scope item 5). |
| Content/note/rater inputs; harm-weighted value (D, DA) | Not addressed: ethics scope; listed in Evidence scope (1). |
