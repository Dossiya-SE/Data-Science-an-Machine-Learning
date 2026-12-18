# Stage 4 — Latent covariance and decorrelation
Analytical record | 2026-12-18

## 1. Assumptions
Centered X ∈ ℝ^(n×p), n ≥ 2, rank r, 1 ≤ k < r, strict boundary gap σₖ > σₖ₊₁. S = XᵀX/(n−1) = VᵣΛᵣVᵣᵀ. Retained eigenvalues λ₁ ≥ … ≥ λₖ > 0. Stage 3 optimal tied family Wₑ = QVₖᵀ, W𝒹 = VₖQᵀ, Q ∈ O(k). Both full-column-rank and rank-deficient data are covered by that family.

## 2. Task 4.1 — Latent covariance
Z = XWₑᵀ = XVₖQᵀ is centered. Its covariance S_z = ZᵀZ/(n−1) = QVₖᵀSVₖQᵀ = QΛₖQᵀ. Orthogonal similarity preserves eigenvalues, trace and determinant but need not preserve diagonality. Orthogonal weights alone do not imply uncorrelated coordinates.

## 3. Task 4.2 — Exact decorrelation
Define R(Q) = ‖offdiag(S_z)‖²_F. Orthogonal invariance yields R(Q) = Σⱼ λⱼ² − Σᵢ(Σⱼ qᵢⱼ²λⱼ)², with all indices from 1 to k. R ≥ 0 by definition. Q = Iₖ gives S_z = Λₖ and R = 0. Hence exact decorrelation is compatible with the optimal reconstruction.

## 4. Task 4.3 — Identifiability
If retained eigenvalues are distinct and R = 0, then QΛₖQᵀ = D diagonal. Therefore ΛₖQᵀ = QᵀD. Each column of Qᵀ is a unit eigenvector of Λₖ, hence a signed coordinate vector. Orthogonality makes these vectors distinct up to sign. Thus Q is a signed permutation matrix, and conversely each signed permutation gives diagonal covariance. There are 2^k k! possibilities. Ordering variances in descending order removes permutations, leaving 2^k sign choices.
For repeated eigenvalues, partition Λₖ into distinct-eigenvalue blocks with multiplicities m₁,…,mℓ. The same eigenvector equation forces each column of Qᵀ to lie in the eigenspace corresponding to its diagonal entry in D. After reordering coordinates, Q is block orthogonal with blocks in O(mⱼ). Conversely any such block transformation and coordinate permutation diagonalizes S_z. Continuous dimension is Σⱼ mⱼ(mⱼ−1)/2. Ordering removes inter-block permutations but not within-block orthogonal freedom.

## 5. Task 4.4 — Regularized reconstruction
For arbitrary tied weights W𝒹 = Wₑᵀ define Jβ = ‖X − XWₑᵀW𝒹ᵀ‖²_F + β‖offdiag(ZᵀZ/(n−1))‖²_F, Z = XWₑᵀ, β > 0. Stage 2 gives J ≥ J_min = Σ_{j=k+1}^r σⱼ² and the penalty is nonnegative. The PCA-aligned tied pair Wₑ = Vₖᵀ, W𝒹 = Vₖ attains J_min and zero penalty. Hence min Jβ = J_min. Equality requires both J = J_min and zero penalty because β > 0. Stage 3 and Task 4.3 therefore characterize every global minimizer. No optimization convergence claim follows.

## 6. Analytical acceptance and limitations
Four tasks proved. Dimensions: Z n×k; S p×p; S_z, Λₖ, Q and D k×k. Covariance is positive definite in the optimal latent space because k < r. For full column rank and distinct retained eigenvalues continuous freedom decreases from k² (untied) to k(k−1)/2 (tied) to zero (decorrelated). Discrete ambiguities remain. Decorrelation means zero sample cross-covariance, not statistical independence or whitening. Results concern linear bias-free models and exact global optima; no training, new datasets, numerical experiments or independent peer review.

## 7. Research log and provenance
2026-12-18: Stage 4 analytical execution. Source: Stage 3 record STAGE_03.md, blob f4c79f6515a6268ff37fd3f436964d9d3a83d222. Chosen penalty is squared Frobenius norm of off-diagonal sample covariance, with positive coefficient and tied weights. No novelty claim. Stage 5 not initiated. Existing research branch retained; no main-branch edits.
