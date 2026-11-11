# AI reviewer round 4 (three independent agents, read-only)

Scores: Methodology 3/5 (conf. 4), Domain 3/5 (conf. 4), Devil's Advocate 3/5 (conf. 4).
All three now agree the execution and robustness are strong for a short paper; the remaining objection is conceptual:
the target gap is partly implied by the remaining-spread value measure, and its novelty over increment predictors and
remaining-cost schedulers is modest. No further experiment can remove that objection; it is a framing/venue judgement.

| Point (reviewers) | Action |
|---|---|
| SEISMIC overclaimed; final output uses H→∞ while value stops at H (M, DA) | Renamed "SEISMIC-style" in abstract and Finding 1. New check: truncating the final output at H changes values by ≤ 0.2 points (S10.7), so the 11–20 point gap is not a horizon artifact. |
| Headline measured against the weakest rule (DA) | Finding 1 now states aligned simple rules (HOaRC-style, V̂−N, last hour) come within 1.6 points of the full queue model: the cost is in the target, not the learner. |
| Decay scenario reported selectively (DA) | Main text now adds that V̂−N matches R̂ under decaying effects. |
| Known final size beats learned remaining on rumour sources (DA) | Kept, shortened. |
| Heuristic: injected errors independent of N/age (M, DA) | Not done this round (candidate: errors correlated with age/size). |
| Author/week-clustered X bootstrap (M) | Not possible: no author ids in the released panel; temporal splits reported instead. |
| Text/note/rater/network inputs; harm-weighted value; α from literature (D, DA) | Not done: ethics scope / unverified sources. |
| Uncited bib entries (D) | Unused entries are not printed by BibTeX; not an issue for the PDF. |
