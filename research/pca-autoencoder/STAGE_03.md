# Stage 3 — Orthogonality and normalization
Analytical record | 2026-12-18

## 1. Assumptions
Use the Stage 2 centered matrix X = UᵣΣᵣVᵣᵀ, rank r, 1 ≤ k < r, strict gap σₖ > σₖ₊₁. Encoder Wₑ has size k×p, decoder W𝒹 has size p×k. Minimize J = ‖X − XWₑᵀW𝒹ᵀ‖²_F. Both full-column-rank and rank-deficient cases are considered.

## 2. Task 3.1 — Tied weights
Theorem: All optimal tied pairs are Wₑ = QVₖᵀ, W𝒹 = VₖQᵀ, Q ∈ O(k).
Proof: Stage 2 gives Wₑ = AVₖᵀ, W𝒹 = VₖA⁻¹ for full column rank. Tying implies VₖA⁻¹ = VₖAᵀ. Multiply by Vₖᵀ to obtain A⁻¹ = Aᵀ, hence A ∈ O(k). Conversely QᵀQ = I implies W𝒹Wₑ = VₖVₖᵀ and J_min = Σ_{j=k+1}^r σⱼ². Thus the constrained optimum equals the unconstrained optimum.
For rank deficiency Stage 2 gives Wₑ = AVₖᵀ + CV₀ᵀ and W𝒹 = VₖA⁻¹, with V₀ an orthonormal null-space basis. Tying implies VₖA⁻¹ = VₖAᵀ + V₀Cᵀ. Left multiplication by V₀ᵀ gives Cᵀ = 0; by Vₖᵀ gives A⁻¹ = Aᵀ. The same family is necessary and sufficient. QED.

## 3. Task 3.2 — Orthogonality
At every tied optimum WₑWₑᵀ = QVₖᵀVₖQᵀ = Iₖ and W𝒹ᵀW𝒹 = Iₖ. B = WₑᵀWₑ = Pₖ satisfies Bᵀ = B and B² = B. WₑᵀWₑ is not Iₚ since k < p. These identities follow from optimality and tying together, not tying alone.

## 4. Task 3.3 — Remaining non-identifiability
The admissible transformation group reduces from GL(k) to O(k). GL(k) is open in ℝ^(k×k), so its dimension is k². The tangent space of O(k) at identity consists of skew-symmetric matrices (differentiate QᵀQ = I); its dimension is k(k−1)/2. Translation by Q gives the same dimension everywhere. Continuous freedom decreases by k(k+1)/2; rank deficiency additionally loses k(p−r) null-space parameters. Rotations and reflections remain. For k = 1, O(1) = {−1,1}: no continuous freedom but sign ambiguity persists.

## 5. Task 3.4 — Normalization
Unit encoder row norms impose diag(WₑWₑᵀ) = 1ₖ. In the full-rank optimal family this is diag(AAᵀ) = 1ₖ, which does not imply AAᵀ = Iₖ for k ≥ 2. For k = 1 the conditions coincide. Example (k = 2): A has rows (1,0) and (cos θ,sin θ), 0 < θ < π. Its determinant is sin θ > 0 and AAᵀ has unit diagonal and off-diagonal cos θ. Rows are orthogonal only at θ = π/2.
For any full-row-rank encoder let G = WₑWₑᵀ ≻ 0. Define W̃ₑ = G⁻¹ᐟ²Wₑ and W̃𝒹 = W𝒹G¹ᐟ² using the symmetric positive definite square root. Then W̃ₑW̃ₑᵀ = G⁻¹ᐟ²GG⁻¹ᐟ² = Iₖ and W̃𝒹W̃ₑ = W𝒹Wₑ. Thus reconstruction is exactly preserved. In the full-column-rank optimal family orthonormal rows force A ∈ O(k). For rank deficiency orthonormalization alone preserves B, including any nonzero null-space action; it does not imply tied weights. In that case the row orthonormality condition is AAᵀ + CCᵀ = Iₖ.

## 6. Verification and scope
Four tasks analytically established. Dimensions: Q,A,G are k×k; C is k×(p−r); Vₖ is p×k; V₀ is p×(p−r); B and Pₖ are p×p. All products conform. Existence, necessity, sufficiency, reconstruction error and residual symmetry verified. No training, new data, nonlinear architectures or latent covariance regularization. No independent peer review or numerical reproduction claimed.

## 7. Provenance and research log
2026-12-18: Stage 3 analytical execution. Source: Stage 2 analytical record, STAGE_02.md, blob 832eb6b47a83960481a9a6624adf06b3daa702f4. Mathematical derivations are original to this study record; no novelty claim. Normalization interpreted as encoder row normalization and orthonormalization. Stage 4 not initiated. Archive on existing research branch; main unchanged.
