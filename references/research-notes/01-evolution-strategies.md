# Research note 01: Evolution strategies and their variants

Prepared 30 December 2026. Levels follow Appendix B. DOIs were checked against their Crossref records. Page numbers are those of the copy read.

### AkimotoHansen2020
- Akimoto, Y., & Hansen, N. (2020). Diagonal acceleration for covariance matrix adaptation evolution strategies. *Evolutionary Computation, 28*(3), 405–435. https://doi.org/10.1162/evco_a_00260
- Verification: Abstract or publisher page read (arXiv copy).
- Content: Combines a quickly adapted diagonal with the full covariance matrix, to get the speed of the separable form without losing the ability to learn correlations.
- Use: Section 2.2, as the natural variant to test against.

### BeyerSchwefel2002
- Beyer, H.-G., & Schwefel, H.-P. (2002). Evolution strategies: A comprehensive introduction. *Natural Computing, 1*(1), 3–52. https://doi.org/10.1023/A:1015059928466
- Verification: Full text read in the parts named (history, pp. 4–6).
- Content: Founded by students at the Technical University of Berlin; "experimentum crucis" of June 1964 on a jointed plate in turbulent air; continuous variables and Gaussian changes; first dissertation 1971.
- Use: Section 1.3 and 2.1. Also the source through which Rechenberg (1973) and Schwefel (1975) are cited.

### deBoer2005
- de Boer, P.-T., Kroese, D. P., Mannor, S., & Rubinstein, R. Y. (2005). A tutorial on the cross-entropy method. *Annals of Operations Research, 134*(1), 19–67. https://doi.org/10.1007/s10479-005-5724-z
- Verification: Full text read in the parts named (algorithm and Remark 3.3 on smoothed updating (copy p. 16)).
- Content: The method, elite selection and smoothing of parameters between rounds.
- Use: Section 2.3 and 3.4.

### Hansen2016
- Hansen, N. (2016). *The CMA evolution strategy: A tutorial*. arXiv. https://arxiv.org/abs/1604.00772
- Verification: Full text read in the parts named (pp. 5–24, Appendix A, Section B.5).
- Content: Update equations and default constants; aimed at rugged landscapes (p. 7); invariance to order-preserving transformations of the objective (p. 24); larger populations search more globally and more slowly (p. 32); simple repair of points outside the bounds "not recommended", penalized repair recommended (p. 35, eq. 63).
- Use: Section 2.1, 3.3 and 3.6.

### HansenOstermeier2001
- Hansen, N., & Ostermeier, A. (2001). Completely derandomized self-adaptation in evolution strategies. *Evolutionary Computation, 9*(2), 159–195. https://doi.org/10.1162/106365601750190398
- Verification: Full text read in the parts named (abstract, introduction and algorithm).
- Content: Covariance matrix adaptation and cumulative control of the step size.
- Use: Section 2.1.

### MullerGlasmachers2018
- Müller, N., & Glasmachers, T. (2018). Challenges in high-dimensional reinforcement learning with evolution strategies. In *Parallel Problem Solving from Nature – PPSN XV* (Lecture Notes in Computer Science, pp. 411–423). Springer. https://doi.org/10.1007/978-3-319-99259-4_33
- Verification: Full text read in the parts named (abstract and introduction).
- Content: Observes that the controller design problems on which covariance adaptation was recommended are rather low-dimensional compared with deep networks (p. 1).
- Use: Section 2.2.

### RosHansen2008
- Ros, R., & Hansen, N. (2008). A simple modification in CMA-ES achieving linear time and space complexity. In *Parallel Problem Solving from Nature – PPSN X* (Lecture Notes in Computer Science, pp. 296–305). Springer. https://doi.org/10.1007/978-3-540-87700-4_30
- Verification: Full text read in the parts named (whole paper, author copy).
- Content: Restricts the covariance matrix to its diagonal; learning rate multiplied by (n+2)/3 (p. 4); better on separable functions, and on Rosenbrock above about 100 dimensions (p. 2); not rotationally invariant (p. 4); worse on rotated functions (p. 7).
- Use: Section 1.3, 2.2 and 3.3. The optimizer used in both cases.

### StulpSigaud2012
- Stulp, F., & Sigaud, O. (2012). Path integral policy improvement with covariance matrix adaptation. In *Proceedings of the 29th International Conference on Machine Learning*. https://arxiv.org/abs/1206.4621
- Verification: Full text read in the parts named (abstract, introduction and Section 2).
- Content: Demonstrates that the cross-entropy method is a special case of CMA-ES, by setting certain parameters to extreme values (p. 1).
- Use: Section 2.3 and 3.4.

### SzitaLorincz2006
- Szita, I., & Lőrincz, A. (2006). Learning Tetris using the noisy cross-entropy method. *Neural Computation, 18*(12), 2936–2941. https://doi.org/10.1162/neco.2006.18.12.2936
- Verification: Abstract or publisher page read (abstract, in the Crossref record).
- Content: The method "often converges to suboptimal policies"; noise prevents early convergence; the resulting policy outperformed previous reinforcement learning on Tetris by almost two orders of magnitude.
- Use: Section 2.3 and 3.4.

## Corrections to the draft

- The step-damping constant of the first case looks simplified, but equals the standard one at its size, because the omitted term is zero for 18 parameters and 14 tries. It is not described as a deviation.
- The first case's search omits the test that stalls the variance path after a long step. Recorded in Table 3.1.

## Synthesis notes

The optimizer is standard. The one choice open to criticism is the separable form at 16 to 18 parameters, where the full matrix is affordable and the parameters probably interact. The cross-entropy variant is a member of the same family, and its spread floor addresses a known weakness.
