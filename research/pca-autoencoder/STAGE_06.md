# Stage 6 — Performance and sensitivity analysis

2026-12-18 | PCA–linear autoencoder study

## Scope and design

Extend the frozen Stages 2–5 baseline without repeating its proofs or experiments. The five tasks follow the approved Stage 6 protocol. Centered synthetic matrices (12 × 5), double precision, seed 642; Python 3.13.5 and NumPy 2.3.5; OpenBLAS restricted to one thread. No optimizer training, external data or financial forecasting. Earlier results are referenced through `STAGE_02.md`–`STAGE_05.md` and `stage05/ARCHIVAL_RECONCILIATION.md`.

## 6.1 — Marginal reconstruction benefit

For a prescribed spectrum, normalized squared reconstruction error equals discarded energy divided by total energy; the incremental explained-variance gain at component k is its squared singular value divided by total energy. Compare spectra with squared singular values proportional to (25, 4, 1, 0.25, 0.0625) and (7, 6.5, 6, 5.5, 5), both normalized to unit total energy.

| k | Concentrated: explained variance | Flat: explained variance |
|---|---:|---:|
| 1 | 82.474% | 23.333% |
| 2 | 95.670% | 45.000% |
| 3 | 98.969% | 65.000% |
| 4 | 99.794% | 83.333% |

At the prespecified illustrative 90% threshold, the concentrated spectrum requires k = 2; the flat spectrum has no admissible reduced dimension k < 5. Dimension selection depends on the spectrum, not an architecture-independent component count. 12/12 checks pass.

## 6.2 — Fixed absolute spectral perturbation

Let S = diag(4, 2 + δ, 2, 1, 0.5). The only nonzero entries of E are E₂₃ = E₃₂ = ε = 10⁻⁴. The exact displacement of the rank-two projector is sin(½ atan2(2ε, δ)), obtained by diagonalizing the affected symmetric 2 × 2 block. Test the Stage 2 bound ε/(δ − ε) only when ε < δ/2.

| δ | Observed spectral-norm displacement | Bound |
|---:|---:|---:|
| 1 | 0.000100000 | 0.000100010 |
| 0.1 | 0.000999999 | 0.001001001 |
| 0.01 | 0.009998500 | 0.010101010 |
| 0.001 | 0.098537618 | 0.111111111 |
| 0.0003 | 0.289784149 | 0.500000000 |
| 0.0002 | 0.382683432 | Outside stated domain |
| 0.0001 | 0.525731112 | Outside stated domain |

All five applicable bound checks pass. At δ = 0 the unperturbed subspace is nonunique; no unique reference displacement is claimed. Fixed magnitude and direction isolate the gap effect in this construction; the observed monotonicity is not asserted for arbitrary perturbations. 14/14 checks pass.

## 6.3 — Finite-precision conditioning

Retain the Stage 2 exact equivalent factor family. Construct A = R(0.61) diag(√κ, 1/√κ) R(0.37)ᵀ, where R is the two-dimensional rotation. Compute the decoder by solving W_d A = V_k. Relative operator residual = ‖W_d W_e − P_k‖_F/‖P_k‖_F; relative data residual = ‖X(W_d W_e)ᵀ − XP_k‖_F/‖XP_k‖_F.

| Nominal κ | Operator residual | Data residual |
|---:|---:|---:|
| 1 | 1.27e−16 | 1.84e−16 |
| 1e2 | 6.43e−15 | 4.48e−15 |
| 1e4 | 3.61e−13 | 4.55e−13 |
| 1e6 | 5.19e−11 | 5.52e−11 |
| 1e8 | 2.23e−9 | 1.68e−9 |
| 1e10 | 2.80e−7 | 2.33e−7 |
| 1e12 | 4.53e−5 | 2.84e−5 |

Three cases exceed the illustrative 10⁻¹⁰ diagnostic threshold. The largest measured condition number is approximately 1.000012e12. Algebraic invariance does not guarantee finite-precision stability. These residuals depend on the chosen matrices and arithmetic; the threshold is not a universal stability bound. 16/16 design and observation checks pass; flagged residuals are retained as evidence, not treated as failed identities.

## 6.4 — Near-degenerate latent eigenvalues

For Λ = diag(1 + Δ, 1), rotation Q(θ) gives off-diagonal covariance Δ sin θ cos θ. Thus R(θ) = ‖offdiag(QΛQᵀ)‖²_F = (Δ²/2) sin²(2θ), and R″(0) = 4Δ². At θ = π/4, decreasing Δ from 1 to 10⁻⁶ reduces the penalty from 0.5 to approximately 5e−13 and curvature from 4 to 4e−12. All 18 positive-gap/rotation cases agree with the formula. Exact identifiability with distinct retained eigenvalues remains; penalty sensitivity to rotation weakens quadratically as eigenvalues approach equality. Exact repeated-eigenvalue ambiguity was already established in Stage 4 and is not repeated. 18/18 checks pass.

## 6.5 — Counterexamples

1. Reconstruction ≠ prediction. For independent symmetric Rademacher H and L, define X = (10H, L), Y = L. The first principal component explains 100/101 ≈ 99.01% of input variance; the optimal squared prediction risk given H is 1, while the risk given L is zero. These are exact finite-support expectations, not empirical forecasting performance.
2. Decorrelation ≠ independence. Let T be uniform on {−2, −1, 0, 1, 2}, Y = T² − 2. Cov(T,Y) = 0, but P(T = 0, Y = −2) = 0.2 ≠ 0.04 = P(T = 0)P(Y = −2).
3. Global optimality ≠ optimization convergence. At zero encoder and decoder, the first variation of their bilinear product vanishes, so both gradients of the squared loss are zero. The same argument applies to the tied quadratic product. Along W_e = tV_kᵀ, W_d = tV_k, the loss change is (−2t² + t⁴) times retained energy, negative for 0 < |t| < √2. The zero stationary point is not a local or global minimum. For the concentrated example at k = 2, J(0) = 1, J(0.5) ≈ 0.581443 and J_min ≈ 0.043299. No training convergence experiment is claimed.

The subspace-versus-basis distinction is referenced from Stage 2; exact-versus-finite-precision invariance is covered by 6.3. 9/9 checks pass.

## Acceptance and provenance

All five tasks executed; 69/69 checks passed (12 + 14 + 16 + 18 + 9). Identity checks use absolute-plus-relative tolerance; the small squared decorrelation penalties use absolute 1e−25 and relative 1e−8 tolerance. The gap bound is evaluated only on its sufficient-condition domain. The notebook retains observed values, analytical predictions, tolerances, design controls, failure flags and outputs. The numerical checks are evaluated by one aggregate assertion; they are not 69 independent statistical tests. No universal numerical stability or generalization claim follows from these deterministic examples.

Artifact SHA-256:
- `stage06/verification.ipynb`: d2ef98209fad4f4039dce3cad02547d73b67aac96aa3f387ba012376855c6c6a
- `stage06/results.json`: 578bdde8a1c65ab44cb180ebc5e7153a59f4e6429dd5ef809d18c0c66898fbd7

2026-12-18: Stage 6 analytical extensions and controlled computational investigations completed locally; no Stage 7 investigation initiated. Remote archive integrity must be checked against these hashes.
