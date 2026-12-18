# Stage 5 — Controlled numerical verification
2026-12-18

## Design and acceptance
Synthetic centered 12×5 matrices, k=2, seed 42, NumPy 2.3.5, double precision. Singular spectra: (5,3,2,1,0.5), (5,3,2,0,0), and (5,5,2,1,0.5). Separate symmetric covariance perturbations use gaps 1 and 0.001. References are Stages 2–4. Identity discrepancy is the Frobenius norm (Euclidean for vectors, absolute for scalars); tolerance is 10⁻¹² + 10⁻¹⁰ times reference norm. Perturbation discrepancy is positive excess above the spectral-norm bound; tolerance 10⁻¹².

## Results and acceptance register
5.1 reconstruction error: discrepancy 0; tolerance 5.26e-10; PASS.
5.2 invertible transformation: discrepancy 7.473417450352271e-17; tolerance 1.424213562373095e-10; PASS.
5.3 null-space invariance: discrepancy 8.838122444968409e-16; tolerance 1e-12; PASS.
5.3 nonzero null-space action: discrepancy 2.220446049250313e-16; tolerance 1.1123963796102461e-10; PASS.
5.4 gap 1.0: discrepancy 0; tolerance 1e-12; PASS.
5.4 gap 0.001: discrepancy 0; tolerance 1e-12; PASS.
5.5 tied orthogonality: discrepancy 3.250341311606298e-16; tolerance 1.4242135623730953e-10; PASS.
5.5 tied reconstruction: discrepancy 1.4588189019024588e-16; tolerance 1.424213562373095e-10; PASS.
5.6 unit norms: discrepancy 0; tolerance 1.4242135623730953e-10; PASS.
5.6 nonorthogonality: discrepancy 0; tolerance 6.1e-11; PASS.
5.6 orthonormalization: discrepancy 6.506750111704393e-16; tolerance 1.4242135623730953e-10; PASS.
5.6 preserved product: discrepancy 2.119488522092825e-16; tolerance 1.424213562373095e-10; PASS.
5.7 covariance: discrepancy 2.4650951625709315e-15; tolerance 2.4255145919248043e-10; PASS.
5.8 decorrelation: discrepancy 4.854734489522991e-16; tolerance 1e-12; PASS.
5.8 error: discrepancy 0; tolerance 5.26e-10; PASS.
5.9 repeated eigenvalues: discrepancy 2.630284103665902e-15; tolerance 3.2241217326661257e-10; PASS.
5.9 reconstruction: discrepancy 1.7763568394002505e-15; tolerance 5.26e-10; PASS.
Reconstruction squared error: observed 5.25, predicted 5.25. Nonzero null-space action norm: 1.1023963796102458 versus 1.102396379610246. Unit-row example off-diagonal Gram entry: 0.6, predicted 0.6. Repeated-eigenvalue covariance: (25/11)I₂ to roundoff. Other matrix identities compare the constructed products or covariances with the analytical expressions in verify.py.
Perturbation gap 1: observed 0.03460505294605067, bound 0.1111111111111111. Gap 0.001: observed 0.0387711209980821, bound 0.11111111111111116. Both pass; relative perturbation magnitude is 0.1.

## Reproduction and limitations
Original script replayed in an isolated directory with OPENBLAS_NUM_THREADS=1. All 17 checks across nine tasks passed; maximum discrepancy 2.630284103665902e-15. Maximum norm of observation differences from archived results: zero. These are 17 numerical checks evaluated by one aggregate Python assert, not 17 separate assert statements. No new experiments, training or external data. Fixed relative perturbation and different perturbation directions do not isolate absolute-gap sensitivity. Tests illustrate selected identities, not universal proofs or optimizer convergence.
Original local SHA-256: verify.py fcef9b6148271ff871339e77492baadbadae280702ef7cec8d6fe7f0676f5d44; results.json bf650cc14a3639101b7bbe88456b68bf9f2482fe5ad962ed0a897cf61eb35426.
The script generates the full results.json; the committed acceptance CSV records all discrepancies and tolerances. Notebook is a replay wrapper, not a separately executed notebook. Stage 6 not initiated.
