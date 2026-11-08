# Proofs

Notation. A cascade starts with a root post at time 0. `N(t)` is the number of reshares up to
age `t`, `V = N(∞)` the final size, and `R(τ) = V − N(τ)` the remaining spread at age `τ`.

## Model B (branching cascade)

Every event `e` (the root included), born at time `s_e`, begets children as a Poisson process
on `(s_e, ∞)` with intensity `μ_e φ(t − s_e)`, independently of everything else. `φ` is a
probability density on `(0, ∞)` with survival function `Φ̄`. The root has an arbitrary mean
`μ_0 ≥ 0`. The marks `μ_e` of non-root events are i.i.d. with mean `m < 1` and are independent
of the past. This is the cluster representation of a marked Hawkes process and includes a
continuous-time Galton–Watson tree. `F_τ` is the history up to age `τ`, marks included.

Intervention `(τ, ρ)`, `0 < ρ ≤ 1`: for `t > τ` every intensity is multiplied by `1 − ρ`.
`V^ρ` is the final size under the intervention.

## Lemma 1 (effect is proportional to remaining spread; Lemma 2.1 in the paper)

Let `A_τ = Σ_{e: s_e ≤ τ} μ_e Φ̄(τ − s_e)`. Under Model B,

    E[R(τ) | F_τ] = A_τ / (1 − m),
    E[V − V^ρ | F_τ] = κ(ρ, m) · E[R(τ) | F_τ],     κ(ρ, m) = ρ / (1 − (1 − ρ) m).

In particular the expected uplift depends on the history only through the expected remaining
spread, and `ρ ≤ κ ≤ 1` for `m < 1`, with `κ = ρ` when `m = 0`, `κ = 1` exactly when `ρ = 1` (removal), and `κ → 1` as `m → 1`.

Proof. Split the events born after `τ` into generations. `G_1` holds the children of pre-`τ`
events that are born after `τ`, and `G_{k+1}` holds the children of the events in `G_k`.
Given `F_τ`, the children of a pre-`τ` event `e` that fall in `(τ, ∞)` form a Poisson process
with total mass `μ_e ∫_τ^∞ φ(t − s_e) dt = μ_e Φ̄(τ − s_e)`. These processes are independent, so
`|G_1|` is Poisson with mean `A_τ`. An event of `G_k` is born after `τ`, so all its children
are born after `τ` and their number has conditional mean equal to its mark, whose mean is
`m`. By the tower property `E[|G_{k+1}| | F_τ] = m E[|G_k| | F_τ]`, and summing the geometric
series gives `E[R(τ) | F_τ] = A_τ Σ_{k≥0} m^k = A_τ / (1 − m)`.
Under the intervention each post-`τ` intensity is `(1 − ρ) μ_e φ`, so the same argument holds
with `A_τ` replaced by `(1 − ρ) A_τ` and `m` by `(1 − ρ) m`; pre-`τ` events are unchanged.
Hence

    E[V − V^ρ | F_τ] = A_τ [ 1/(1 − m) − (1 − ρ)/(1 − (1 − ρ)m) ]
                     = A_τ ρ / ((1 − m)(1 − (1 − ρ)m)) = κ E[R(τ) | F_τ],

because `(1 − (1 − ρ)m) − (1 − ρ)(1 − m) = ρ`. ∎

Remark (non-branching exposure model). If reshares arrive as an inhomogeneous Poisson
process whose rate is multiplied by `1 − ρ` after `τ` (no self-excitation), the same
computation with `m = 0` gives uplift `ρ R(τ)`. The real-cascade analysis uses this
conservative `κ = ρ` version because `m` is not identified from event times alone.

## Proposition 2 (exponential memory: crossover delay; stated in Section 2 of the paper)

Let `φ(t) = β e^{−βt}` and `θ = β(1 − m)`.
(a) `E[R(τ) | F_τ] = λ(τ)/θ`, where `λ(τ) = Σ_{e: s_e ≤ τ} μ_e β e^{−β(τ − s_e)}` is the current
intensity. Given `λ(τ)`, the size so far `N(τ)` carries no further information on the effect.
`λ(τ)` depends on the unobserved marks and is latent; the recent reshare rate is an observable proxy.
(b) For fixed `μ_0`, `E N(t) = V̄ (1 − e^{−θt})` with `V̄ = μ_0 / (1 − m)`, so
`E R(τ) = V̄ e^{−θτ}` and `E[V − V^ρ] = κ V̄ e^{−θτ}`.
(c) Take two cascades with `V̄_i > V̄_j` and delays `τ_i, τ_j`. Cascade `j` has the larger
expected uplift if and only if

    ln(V̄_i / V̄_j) < (θ_i τ_i − θ_j τ_j) + ln(κ_j / κ_i).

With a common delay `τ` and common `κ` this happens exactly when `θ_i > θ_j` and
`τ > τ* = ln(V̄_i / V̄_j) / (θ_i − θ_j)`.

Proof. (a) `Φ̄(u) = e^{−βu}`, so `A_τ = λ(τ)/β` and Lemma 1 gives `λ(τ)/(β(1 − m))`.
(b) Let `g(t) = E λ(t)`. Conditioning on the root's children and on the intensity each event
adds, `g(t) = μ_0 β e^{−βt} + ∫_0^t m β e^{−β(t−s)} g(s) ds`. Differentiating gives
`g' = −βg + mβg = −θ g` with `g(0) = μ_0 β`, so `g(t) = μ_0 β e^{−θt}` and
`E N(t) = ∫_0^t g = V̄(1 − e^{−θt})`. Then `E R(τ) = V̄ e^{−θτ}`, and Lemma 1 with the tower
property gives the uplift. (c) Compare `κ_i V̄_i e^{−θ_i τ_i}` with `κ_j V̄_j e^{−θ_j τ_j}` and
take logarithms. ∎

## Proposition 3 (log-normal value of size ranking; supplementary, mentioned in Section 2)

Consider a population of cascades. Write `ℓ = ln V` (under Proposition 2, with `V` replaced by its mean `V̄`, `d = θτ − ln κ`) and let `Δ > 0` be the uplift, with
log-attenuation `d = ℓ − ln Δ`. Assume `(ℓ, ln Δ)` is
bivariate normal with standard deviations `σ_ℓ, σ_Δ` and correlation `r`, so that
`r σ_Δ = σ_ℓ − Cov(ℓ, d)/σ_ℓ`. A rule treats a fraction `q` of cascades; let `z_q = Φ^{-1}(1 − q)`.
The oracle treats the top-`q` by `Δ`. Then:

(i) a randomly drawn pair of cascades is ordered oppositely by `V` and by `Δ` with
probability `1/2 − arcsin(r)/π`;

(ii) ranking by `V` (or by any increasing function of `V`) captures the share
`C_V(q) = Φ(r σ_Δ − z_q) / Φ(σ_Δ − z_q)` of the oracle's uplift;

(iii) every rule whose treated set is a function of `V` alone captures at most
`Φ(|r| σ_Δ − z_q) / Φ(σ_Δ − z_q)`. Its regret relative to the oracle is therefore at least
`1 − Φ(|r| σ_Δ − z_q)/Φ(σ_Δ − z_q)`, which is positive whenever `|r| < 1`;

(iv) ranking by `V` is no better than random selection (share `q/Φ(σ_Δ − z_q)`) if and only if
`r ≤ 0`, that is, `Cov(ℓ, d) ≥ Var(ℓ)`.

Proof. (i) For a bivariate normal pair with correlation `r`, Kendall's tau equals
`(2/π) arcsin r` (Greiner's relation), and the discordance probability is `(1 − tau)/2`.
(ii) Let `X = ln Δ` and `Y = ℓ`. For jointly normal `(X, Y)` and any set `B`,
`E[e^X 1{Y ∈ B}] = E[e^X] · P(Y + Cov(X, Y) ∈ B)` (exponential tilting: under the measure with
density `e^X / E e^X`, `Y` is normal with the same variance and mean shifted by `Cov(X, Y)`).
With `B = {Y > μ_Y + σ_Y z_q}` this gives `E[Δ 1{top-q by V}] = E[Δ] Φ(r σ_Δ − z_q)`. Taking
`Y = X` gives the oracle value `E[Δ] Φ(σ_Δ − z_q)`.
(iii) A rule that sees only `V` chooses a set `B` with `P(ℓ ∈ B) = q` and obtains
`E[E[Δ | ℓ] 1{ℓ ∈ B}]`. `E[Δ | ℓ] = exp(a + r (σ_Δ/σ_ℓ) ℓ)` for a constant `a`, which is monotone
in `ℓ`, increasing if `r > 0` and decreasing if `r < 0`. The best `B` is therefore the upper
(lower) `q`-tail of `ℓ`, whose value is `E[Δ] Φ(|r| σ_Δ − z_q)` by (ii) applied to `±ℓ`.
(iv) Random selection obtains `q E[Δ] = Φ(−z_q) E[Δ]`, and `Φ(r σ_Δ − z_q) ≤ Φ(−z_q)` iff
`r ≤ 0`. Finally `r σ_Δ σ_ℓ = Cov(ℓ, ℓ − d) = Var(ℓ) − Cov(ℓ, d)`. ∎

Scope. Proposition 3 is exact under joint log-normality. Real remaining spread has a point mass
at zero (finished cascades), so on data the formula is used only as an approximation, with
`ln(1 + R)` in place of `ln Δ`, and with `r` and `σ_Δ` taken as in-sample moments of the posts
being evaluated. Its prediction is reported next to the measured value, and it is not a bound
on data: on the two small curated datasets the measured capture exceeds it.

Remark on ties. Part (i) of Proposition 3 counts every pair. On data, pairs tied in `R` (two finished cascades)
are reported both ways: excluded (rate among strictly ordered pairs) and counted as not
inverted (rate among all pairs).

## Numerical checks

`code/theory_check.py` verifies Lemma 1 and Proposition 2 (the general crossover with the
`ln(κ_j/κ_i)` term, since the two example types have different branching ratios) by simulating
Model B with common random numbers and Proposition 3 by Monte Carlo; `code/simulate_families.py` repeats the Lemma 1
check on three diffusion families, including one (independent cascade on a finite graph) that
violates Model B. Outputs are in `results/theory_check.json` and `results/sim_families.json`.
