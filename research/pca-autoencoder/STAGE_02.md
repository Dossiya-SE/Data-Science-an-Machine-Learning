Stage 2 — Principal subspace recovery
Analytical record | 2026-12-18

1. Assumptions and notation
Let X ∈ ℝ^(n×p) be centered, n ≥ 2, with rank r and 1 ≤ k < r. Its compact SVD is X = UᵣΣᵣVᵣᵀ, with orthonormal columns and singular values σ₁ ≥ … ≥ σᵣ > 0. The bias-free linear encoder Wₑ ∈ ℝ^(k×p) and decoder W𝒹 ∈ ℝ^(p×k) define B = W𝒹Wₑ. Minimize J = ‖X − XBᵀ‖²_F. This is an unnormalized squared error.

2. Task 2.1 — Equivalence with truncated SVD
Theorem 1. An optimal reconstruction is Xₖ = UₖΣₖVₖᵀ, and J_min = Σ_{j=k+1}^r σⱼ².
Proof. Rank(B) ≤ k, hence rank(XBᵀ) ≤ k. Eckart–Young–Mirsky bounds J below by the squared discarded singular values. Choose Wₑ = Vₖᵀ and W𝒹 = Vₖ. Then B = Pₖ = VₖVₖᵀ, and XBᵀ = XPₖ = Xₖ. The residual is Σ_{j=k+1}^r σⱼuⱼvⱼᵀ. These rank-one matrices are orthonormal in the Frobenius inner product, so its squared norm equals the lower bound. QED.

3. Task 2.2 — Complete optimal parameter families
Assume σₖ > σₖ₊₁, ensuring uniqueness of Xₖ.
Theorem 2 (full column rank). All optimal pairs are Wₑ = AVₖᵀ, W𝒹 = VₖA⁻¹, with A ∈ GL(k).
Proof. Optimality implies X(Bᵀ − Pₖ) = 0. Full column rank implies Bᵀ = Pₖ, hence B = Pₖ. Both factors have rank k. The range of B is contained in the range of W𝒹 and both have dimension k; therefore W𝒹 = VₖM for invertible M. Multiplying VₖMWₑ = VₖVₖᵀ by Vₖᵀ gives MWₑ = Vₖᵀ. Set A = M⁻¹. Conversely, every such pair has product Pₖ and attains the optimum. QED.

Theorem 3 (rank deficient). Let V₀ ∈ ℝ^(p×(p−r)) be an orthonormal basis of ker(X). All optimal pairs are Wₑ = AVₖᵀ + CV₀ᵀ, W𝒹 = VₖA⁻¹, where A ∈ GL(k) and C ∈ ℝ^(k×(p−r)) is arbitrary.
Proof. Transpose XBᵀ = XPₖ to obtain BXᵀ = PₖXᵀ. Substitute Xᵀ = VᵣΣᵣUᵣᵀ and multiply on the right by UᵣΣᵣ⁻¹. Then BVᵣ = PₖVᵣ, so BVₖ = Vₖ. Since rank(B) ≤ k, its range is exactly span(Vₖ), and the decoder has the form VₖA⁻¹. Substituting in BVᵣ = PₖVᵣ and multiplying by AVₖᵀ gives WₑVᵣ = AVₖᵀVᵣ. Use I = VᵣVᵣᵀ + V₀V₀ᵀ to obtain Wₑ = AVₖᵀ + CV₀ᵀ, with C = WₑV₀. Conversely B = Pₖ + VₖA⁻¹CV₀ᵀ, and XV₀ = 0 implies XBᵀ = XPₖ. QED.

Identifiability. Under the strict gap, the observed reconstruction and principal subspace are unique in both cases. The full-space operator is unique only in the full-column-rank case. Encoder and decoder factors are nonunique in both cases because of invertible latent-coordinate transformations; rank deficiency adds arbitrary null-space freedom. An arbitrary orthonormal basis of the principal subspace need not be an eigenbasis.

4. Task 2.3 — Spectral gap and perturbation sensitivity
Define S = XᵀX/(n−1), with eigenvalues λⱼ = σⱼ²/(n−1) for j ≤ r and zero otherwise. Let δₖ = λₖ − λₖ₊₁.
If δₖ > 0, Eckart–Young–Mirsky uniqueness gives unique Xₖ and range(Xₖᵀ) = span(Vₖ). Basis rotations VₖQ, Q ∈ O(k), leave Pₖ invariant.
If δₖ = 0, set λ* = λₖ = λₖ₊₁. Let E_> be the sum of eigenspaces with eigenvalues greater than λ*, and E_= the eigenspace at λ*. Put a = dim(E_>), b = dim(E_=). Then 0 < k−a < b. All optimal principal subspaces are E_> ⊕ L, with L ⊂ E_= and dim(L) = k−a. Indeed, maximizing tr(PS) over rank-k orthogonal projectors requires retaining all directions above λ*, none below, and the remaining dimensions within the tied eigenspace (the eigenbasis diagonal weights lie in [0,1] and sum to k). These choices give infinitely many optimal subspaces. By the equality case of Eckart–Young–Mirsky, every optimal reconstruction is XP for one such projector P. The factor families above apply with Vₖ replaced by an orthonormal basis of its range.
For symmetric E, let Ŝ = S + E, ε = ‖E‖₂, and assume ε < δₖ/2 with δₖ > 0. Weyl's inequality gives |λ̂ⱼ − λⱼ| ≤ ε, hence δ̂ₖ ≥ δₖ − 2ε > 0. Weyl also gives λ̂ₖ − λₖ₊₁ ≥ δₖ − ε > 0, separating the leading perturbed and trailing original eigenvalues. Davis–Kahan gives ‖sin Θ(V̂ₖ,Vₖ)‖₂ ≤ ε/(δₖ − ε) ≤ 2ε/δₖ. For equal-rank orthogonal projectors, ‖P̂ₖ − Pₖ‖₂ = ‖sin Θ‖₂. A small gap weakens the guarantee; it does not imply a large realized perturbation.

5. Analytical acceptance register
Assumptions stated; truncated-SVD equivalence proved; minimum error derived; optimal factor families characterized; spectral-gap uniqueness established; perturbation bound justified; dimensions and logical consistency checked. Dimensions: X n×p; Vₖ p×k; V₀ p×(p−r); A k×k; C k×(p−r); encoder k×p; decoder p×k; B, S, E and Ŝ p×p; reconstruction n×p.

6. Sources and provenance
Study motivation: Chitta Ranjan, Build the Right Autoencoder: Tune and Optimize Using PCA Principles, Parts I and II (2019).
https://medium.com/data-science/build-the-right-autoencoder-tune-and-optimize-using-pca-principles-part-i-1f01f821999b
https://medium.com/data-science/build-the-right-autoencoder-tune-and-optimize-using-pca-principles-part-ii-24b9cca69bd6
Mathematical references: Eckart and Young (1936), The approximation of one matrix by another of lower rank; Mirsky (1960), Symmetric gauge functions and unitarily invariant norms; Davis and Kahan (1970), The rotation of eigenvectors by a perturbation. III.
This record consolidates the prior conversation's analytical proofs; it is not a verbatim transcript. The tied-eigenvalue argument is made explicit and the distinction between a subspace basis and an eigenbasis is clarified. No new research objective, dataset, training, or numerical experiment. No independent peer review or computational reproduction claimed.

7. Research log and scope closure
2026-12-18: Stage 2 mathematically completed; analytical record prepared for synchronized archival. Stage 3 not initiated. Nonlinear models, training, regularization, latent covariance constraints and dynamical-system applications remain outside scope.
