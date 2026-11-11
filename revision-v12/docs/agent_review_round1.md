# AI reviewer round 1 (three independent agents, read-only) and how each point was handled

Scores: Methodology 3/5 (conf. 4), Domain 3/5 (conf. 4), Devil's Advocate 3/5 (conf. 4).

## Devil's Advocate
| Point | Action |
|---|---|
| Strawman: nobody ranks flagged posts by final size | New experiment: SEISMIC, a published final-popularity predictor. Ranking by its own final-popularity output instead of its expected remaining spread costs 11–20 points (Tw 54.0 vs 73.6, Wb 68.4 vs 79.4, X 70.5 vs 86.9). Finding 1 + abstract + S10.7. |
| Past exposure valued at zero | New α sweep, value = R + αN(t): final-size ranking wins only for α ≥ 0.17–0.27. Results paragraph + S10.7. |
| "At most 2" overstated | Abstract now "in the primary settings"; clock maxima in S10.2; capacity dependence in Finding 3. |
| Error-to-remaining test overclaimed | Reworded "tracks"; queue ratio now cross-fitted on pre-2024 posts only; correlation restricted to 4 non-overlapping settings and labelled descriptive (S10.6). |
| Feature-gap upper bounds not reported | Finding 1 now prints the Twitter/Weibo refit intervals. |
| Two-input model below its own input at 2% | One sentence in Finding 3; the log-loss explanation was later tested and rejected (round 2: Poisson loss gives 86.9 vs velocity 91.8). |
| Retransformation control hidden | Finding 2 points to S2.2. |
| Hyperparameter tuning unclear | §3 states fixed defaults; new target-specific tuning on X (S10.8). |

## Methodology
| Point | Action |
|---|---|
| Points and intervals from different pipelines | §3 states refit replicates are an independent reimplementation; their mean gaps lie within 0.88 points of the primary estimates. |
| S10.2 C0 does not reproduce Table 1 | Labelled as reimplementation in S10.2/S10.1 text. |
| Missing V̂₂ cell | Added (S10.7): R̂₂ − V̂₂ = 5.8–7.9 points. |
| Diagnostic: non-independent settings, queue uses test outcomes | Fixed as above. |
| Imputation may favour trajectory models | New observed-path-only queue replay (S10.5). |
| Only nominal hyperparameters fixed | New per-target tuning on X (S10.8). |
| 30 queue replicates | Rerun with 100. |
| Selective reporting of boundary-post sensitivity | Scope (3) reports the max over all rules (1.37). |
| GRU unmatched | Now compared with the matched-draw GBT. |
| Inconsistent conversion shares / precision across queue | Finding 2 avoids mixing pipelines; precision claim restricted to X/Twitter/Weibo. |

## Domain
| Point | Action |
|---|---|
| No point-process baseline | SEISMIC-style estimator added (above). |
| Feature space narrow | Scope (1) and abstract scope sentence. |
| Twitter K = 58 | All-cascade Twitter refit intervals in Finding 2 / S10.6. |
| Missing related work | Added Mishra et al. CIKM'16 and Pröllochs ICWSM'22 (DOIs verified). |
| Target gap by decision age | S10.7: 1.76 points for 1–6 h reviews vs 11.91 for ≥6 h on X. |
| Diagnostic stable across budgets? | Not run (only 10% reported). |
