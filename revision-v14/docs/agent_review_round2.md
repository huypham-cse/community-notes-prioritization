# AI reviewer round 2 (three independent agents, read-only) and how each point was handled

Scores: Methodology 3/5 (conf. 4), Domain 3/5 (conf. 4), Devil's Advocate 3/5 (conf. 4).
Shared view: careful, broad robustness for a short paper; the target gap is partly implied by the value measure, its size depends on review delay, rumour sources are weak, the diagnostic is post hoc.

| Point (reviewers) | Action |
|---|---|
| Gap depends on review delay; early-review stratum hidden (M, DA) | Main text now reports 1.76 points for 1–6 h vs 11.91 beyond 6 h; abstract says the gap grows with delay. |
| "Richer inputs" overgeneralized; learner check only on X (M, D, DA) | Abstract: "richer trajectory and author inputs"; "on X, also with larger learners and per-target tuning". |
| Conversion shares differ between main text and S10.6 (M, DA) | S10.6 states its shares are refit means and why they differ from Table 1 single fits; ordering unchanged. |
| Diagnostic: 6 overlapping settings, "tracks", denominator R vs max(R,1) (M, D, DA) | Called a heuristic; correlation explicitly over 4 non-overlapping settings; denominator unified to max(R,1); S10.6 text corrected (queue uses pre-2024 posts only). |
| Twitter primary subset reported selectively (DA) | Finding 2 now gives the false-subset intervals (include zero) before the all-cascade result. |
| Queue: 30 replicates, residual point outside its interval (M, DA) | Rerun with B = 100: 10% target gap [8.10, 9.67], feature gap [0.63, 1.15]. Residual point 0.37 still just below a right-skewed interval [0.40, 5.13]; S10.1 now says so and reads the residual as small. |
| Two-input model below velocity at 2%: is it the loss? (M, D, DA) | New experiment (`queue_rev.py r2loss`): Poisson loss gives 86.9 vs 85.7, still below velocity 91.8. Old log-loss explanation removed; Finding 3 now says the raw signal is the rule to trust at tight capacity. |
| No content/note/rater inputs (D, DA) | Not added: content use is excluded by the paper's ethics scope (author decision); scope stated in abstract and Evidence scope (1). |
| Calibrate α / age-dependent r from note-effect literature (D) | Not done: would require new citations and effect estimates not verified here. |
| Temporal split for X (M) | New experiment (`x_temporal.py`): expanding window over creation-time quintiles, 12 splits; target gap 11.00 (min 9.38), feature gap 0.67. §3 + S10.8. |
| Missing related work (D) | Added Farajtabar et al. ICML'17, Sehat et al. 2023, Razuvayevskaya et al. 2025 (already in bib). Not added: Elmachtoub & Grigas, CheckThat!, Allen et al. (would need verification). |
