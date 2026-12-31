# Research note 04: Movement shared among many bodies

Prepared 30 December 2026. Levels follow Appendix B. DOIs were checked against their Crossref records. Page numbers are those of the copy read.

### Abdolmaleki2017
- Abdolmaleki, A., Price, B., Lau, N., Reis, L. P., & Neumann, G. (2017). Contextual covariance matrix adaptation evolutionary strategies. In *Proceedings of the Twenty-Sixth International Joint Conference on Artificial Intelligence* (pp. 1378–1385). https://doi.org/10.24963/ijcai.2017/191
- Verification: Full text read in the parts named (abstract, Sections 1 and 2).
- Content: Calls optimizing contexts independently and then regressing a standard approach, and "time consuming and inefficient in terms of the number of needed training samples" (p. 2).
- Use: Section 2.7, 5.6 and 6.4. Evidence against the two-stage plan.

### Chen2018
- Chen, T., Murali, A., & Gupta, A. (2018). Hardware conditioned policies for multi-robot transfer learning. In *Advances in Neural Information Processing Systems 31*. https://arxiv.org/abs/1811.09864
- Verification: Abstract or publisher page read (abstract).
- Content: A universal policy conditioned on a vector representing the hardware.
- Use: Section 2.7.

### Cully2015
- Cully, A., Clune, J., Tarapore, D., & Mouret, J.-B. (2015). Robots that can adapt like animals. *Nature, 521*(7553), 503–507. https://doi.org/10.1038/nature14422
- Verification: Full text read in the parts named (main text, arXiv copy pp. 1–6).
- Content: A map of about 13,000 gaits (p. 2) made in runs of 40 million iterations (p. 6) lets a damaged robot adapt.
- Use: Section 2.7.

### daSilva2012
- da Silva, B. C., Konidaris, G., & Barto, A. G. (2012). Learning parameterized skills. In *Proceedings of the 29th International Conference on Machine Learning*. https://arxiv.org/abs/1206.6398
- Verification: Full text read in the parts named (abstract, Sections 1 to 3).
- Content: Learns policies for sample tasks and regresses from task to policy parameters, over several charts because the solutions may lie on separate pieces (pp. 1–2).
- Use: Section 1.3, 2.7 and 3.7.

### Digumarti2014
- Digumarti, K. M., Gehring, C., Coros, S., Hwangbo, J., & Siegwart, R. (2014). Concurrent optimization of mechanical design and locomotion control of a legged robot. In *Mobile Service Robotics* (pp. 315–323). World Scientific. https://doi.org/10.1142/9789814623353_0037
- Verification: Abstract or publisher page read (abstract, author copy).
- Content: Optimizes the build and the control of a quadruped together.
- Use: Section 2.7.

### Gupta2022
- Gupta, A., Fan, L., Ganguli, S., & Fei-Fei, L. (2022). MetaMorph: Learning universal controllers with transformers. In *International Conference on Learning Representations*. https://arxiv.org/abs/2203.11931
- Verification: Full text read in the parts named (abstract, introduction, Section 5).
- Content: One transformer trained on 100 modular robots matches networks trained for each, "an approximate upper bound" (p. 6), and generalizes to unseen bodies (p. 1).
- Use: Section 2.7.

### Gupta2021
- Gupta, A., Savarese, S., Ganguli, S., & Fei-Fei, L. (2021). Embodied intelligence via learning and evolution. *Nature Communications, 12*, Article 5721. https://doi.org/10.1038/s41467-021-25874-z
- Verification: Abstract or publisher page read (abstract of the preprint, arXiv 2102.02202).
- Content: Bodies evolve while each learns control in its lifetime.
- Use: Section 2.7.

### Ha2019
- Ha, D. (2019). Reinforcement learning for improving agent design. *Artificial Life, 25*(4), 352–365. https://doi.org/10.1162/artl_a_00301
- Verification: Abstract or publisher page read (abstract of the preprint, arXiv 1810.03779).
- Content: Learns a body's design together with its policy.
- Use: Section 2.7.

### Hecker2008
- Hecker, C., Raabe, B., Enslow, R. W., DeWeese, J., Maynard, J., & van Prooijen, K. (2008). Real-time motion retargeting to highly varied user-created morphologies. *ACM Transactions on Graphics, 27*(3), 1–11. https://doi.org/10.1145/1360612.1360626
- Verification: Full text read in the parts named (abstract, Sections 1, 2, 4.2 and 5).
- Content: Animates "characters whose morphologies are unknown at the time the animation is created" (p. 1) with morphology-independent authoring, an inverse kinematics solver and a gait synthesizer (pp. 2, 6).
- Use: Section 1.1 and 2.9. Evidence that no learning is needed.

### Huang2020
- Huang, W., Mordatch, I., & Pathak, D. (2020). One policy to control them all: Shared modular policies for agent-agnostic control. In *Proceedings of the 37th International Conference on Machine Learning*. https://arxiv.org/abs/2007.04976
- Verification: Abstract or publisher page read (abstract).
- Content: The same small network at every actuator, with messages between modules.
- Use: Section 2.7.

### Johansen2009
- Johansen, R. S. (2009). *Automated semi-procedural animation for character locomotion* [Master's thesis, Aarhus University].
- Verification: Full text read in the parts named (abstract (p. 2), Section 1.3, Chapter 8 in part).
- Content: Adjusts example motions by inverse kinematics so that feet step correctly on arbitrary ground, for characters with any number of legs. No search.
- Use: Section 1.1.

### MertanCheney2024
- Mertan, A., & Cheney, N. (2024). Towards multi-morphology controllers with diversity and knowledge distillation. In *Proceedings of the Genetic and Evolutionary Computation Conference* (pp. 367–376). ACM. https://doi.org/10.1145/3638529.3654013
- Verification: Full text read in the parts named (abstract, introduction, discussion and conclusion).
- Content: Specialized controllers evolved with their bodies are distilled into one, which generalizes to unseen bodies (pp. 1, 8). Simulated soft robots in two dimensions (p. 8).
- Use: Section 2.7, 2.9 and 5.6. The nearest precedent for the second case's plan.

### MouretClune2015
- Mouret, J.-B., & Clune, J. (2015). *Illuminating search spaces by mapping elites*. arXiv. https://arxiv.org/abs/1504.04909
- Verification: Abstract or publisher page read (abstract).
- Content: Fills a map of behaviours with the best solution found for each.
- Use: Section 2.7.

### Passault2016
- Passault, G., Rouxel, Q., Fabre, R., N'Guyen, S., & Ly, O. (2016). Optimizing morphology and locomotion on a corpus of parametric legged robots. In *Biomimetic and Biohybrid Systems* (Lecture Notes in Computer Science, pp. 227–238). Springer. https://doi.org/10.1007/978-3-319-42417-0_21
- Verification: Full text read in the parts named (introduction, Sections 5 and 6, author copy).
- Content: A corpus of parametric robots optimized with a restarting CMA-ES in a physics engine (pp. 1, 7); "over-tuned running robots" that look unrealistic (p. 10).
- Use: Section 2.7 and 2.9.

### QueisserSteil2018
- Queißer, J. F., & Steil, J. J. (2018). Bootstrapping of parameterized skills through hybrid optimization in task and policy spaces. *Frontiers in Robotics and AI, 5*, Article 49. https://doi.org/10.3389/frobt.2018.00049
- Verification: Full text read in the parts named (abstract, introduction, Section 3).
- Content: Policy parameters optimized for each task with CMA-ES and mapped from the task by ridge regression, the map then starting the next optimization (pp. 2, 7, 9).
- Use: Section 1.3, 2.7, 2.9, 5.6 and 6.1. The nearest precedent for the second case's algorithm.

### Wang2022
- Wang, Z., Benes, B., Qureshi, A. H., & Mousas, C. (2022). *Co-design of embodied neural intelligence via constrained evolution*. arXiv. https://arxiv.org/abs/2205.10688
- Verification: Abstract or publisher page read (abstract).
- Content: Evolves the body of an agent together with its trained control, within limits.
- Use: Section 2.7.

### WonLee2019
- Won, J., & Lee, J. (2019). Learning body shape variation in physics-based characters. *ACM Transactions on Graphics, 38*(6), Article 207. https://doi.org/10.1145/3355089.3356499
- Verification: Full text read in the parts named (abstract, results and discussion).
- Content: Policy conditioned on body shape; 2 to 4 days of training (p. 8); fails for some shapes that a dedicated controller manages (p. 11).
- Use: Section 2.7.

## Corrections to the draft

- Won and Lee (2019) had been noted only as a success for shared control. Their discussion reports shapes for which it failed, and the text now says so.

## Synthesis notes

The two-stage plan of the second case is well precedented: Queißer and Steil (2018) for the algorithm, Mertan and Cheney (2024) for the idea applied to bodies. Abdolmaleki et al. (2017) give the best argument against it. Whether a shared map loses anything depends on how varied the bodies are, and here they vary little.
