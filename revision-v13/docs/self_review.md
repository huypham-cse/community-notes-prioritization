# Self-review against the reviewer issues (Task 4.5)

| Issue | Addressed? | Evidence in the paper |
|---|---|---|
| A. Metric defined on remaining reposts | Yes | §1 para 3 (how large, not whether); §2 *What the measure does not show*; §4 *The ordering is not an artifact of the value measure*; S10.3 |
| B. Title/abstract broader than evidence | Yes (title pending author) | Abstract last sentence; §5 closing line; Evidence scope (1); `docs/title_options.md` |
| C. Intervals omit refitting/imputation/cohort | Yes | §3 *Uncertainty* (refit intervals defined); §4 Finding 1 and 2 refit intervals; Fig. 2 whiskers; Evidence scope (2); S10.1, S10.5, S10.6 |
| D. Borrowed decision ages, label-calibrated clock | Yes | §3 *Cascade sources* (labels used twice, never as inputs); §4 *Labels do not drive the result*; S10.2 |
| E. Limited novelty; V̂−N close to main method | Yes | §1 related-work grouping and contributions (i)–(iii); §4 Finding 2 error-to-remaining test; §5 recipe step 2; S10.6 |
| F. Queue imputation, 2024 overlap, snapshot timing | Yes | §5 Evidence scope (2)–(4); S10.5 |
| G. Dense abstract/Results | Yes | 167-word abstract; verbal opening sentence for each Finding; details moved to S2/S10 |
| H. Deep cascade baseline, content/network features | Partly (content intentionally excluded) | §4 *The small feature gap is not a weak-learner artifact*; S10.4 (large GBT, full history, GRU); Evidence scope (1); Ethics (no post text) |

Checks: 4 content pages + references (5 pages); 0 overfull boxes; no undefined references or `??`;
PDF author metadata empty; `codespell` clean on `main.tex` and `supp_v12.tex`; baseline check 36/36 within 0.05.
