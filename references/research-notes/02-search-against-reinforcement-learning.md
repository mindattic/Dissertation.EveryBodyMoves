# Research note 02: Evolution strategies against reinforcement learning

Prepared 30 December 2026. Levels follow Appendix B. DOIs were checked against their Crossref records. Page numbers are those of the copy read.

### Duan2016
- Duan, Y., Chen, X., Houthooft, R., Schulman, J., & Abbeel, P. (2016). Benchmarking deep reinforcement learning for continuous control. In *Proceedings of the 33rd International Conference on Machine Learning*. https://arxiv.org/abs/1604.06778
- Verification: Full text read in the parts named (abstract, algorithm descriptions, Section 6 and Table 1).
- Content: Gradient-free methods degrade quickly as dynamics become more complicated; the cross-entropy method outperforms CMA-ES; CMA-ES runs out of memory on the full humanoid (p. 7).
- Use: Section 2.4. Evidence against.

### GodinDubois2026
- Godin-Dubois, K., Yaman, A., & Kononova, A. V. (2026). *Benefits of low-cost bio-inspiration in the age of overparametrization*. arXiv. https://arxiv.org/abs/2604.20365
- Verification: Full text read in the parts named (abstract, contributions, setup and results summary).
- Content: For small controllers of one robot, CMA-ES performs better overall than proximal policy optimization when efficiency is considered (p. 2); networks trained with it do worse as they grow (p. 7).
- Use: Section 2.4.

### Henderson2018
- Henderson, P., Islam, R., Bachman, P., Pineau, J., Precup, D., & Meger, D. (2018). Deep reinforcement learning that matters. *Proceedings of the AAAI Conference on Artificial Intelligence, 32*(1). https://doi.org/10.1609/aaai.v32i1.11694
- Verification: Full text read in the parts named (introduction and experimental analysis).
- Content: Reported results depend heavily on seeds, hyperparameters, environments and codebases (pp. 1–2).
- Use: Section 2.4 and 7.1.

### Mania2018
- Mania, H., Guy, A., & Recht, B. (2018). *Simple random search provides a competitive approach to reinforcement learning*. arXiv. https://arxiv.org/abs/1803.07055
- Verification: Full text read in the parts named (abstract and introduction).
- Content: Random search over linear policies matches state-of-the-art sample efficiency on MuJoCo locomotion and is at least 15 times more computationally efficient than the fastest competing model-free method (pp. 1–2).
- Use: Section 2.4 and 3.8.

### MilanoNolfi2022
- Milano, N., & Nolfi, S. (2022). Qualitative differences between evolutionary strategies and reinforcement learning methods for control of autonomous agents. *Evolutionary Intelligence, 17*(2), 1185–1195. https://doi.org/10.1007/s12065-022-00801-3
- Verification: Abstract or publisher page read (abstract of the preprint, arXiv 2205.07592).
- Content: The characteristics of the reward function have a strong effect that differs by algorithm.
- Use: Section 2.4.

### Pagliuca2020
- Pagliuca, P., Milano, N., & Nolfi, S. (2020). Efficacy of modern neuro-evolutionary strategies for continuous control optimization. *Frontiers in Robotics and AI, 7*, Article 98. https://doi.org/10.3389/frobt.2020.00098
- Verification: Full text read in the parts named (abstract, introduction).
- Content: Reward functions optimized for reinforcement learning are not necessarily effective for evolution strategies and vice versa, so comparisons to date are biased (p. 1).
- Use: Section 2.4.

### Salimans2017
- Salimans, T., Ho, J., Chen, X., Sidor, S., & Sutskever, I. (2017). *Evolution strategies as a scalable alternative to reinforcement learning*. arXiv. https://arxiv.org/abs/1703.03864
- Verification: Full text read in the parts named (abstract, introduction, Section 2, Table 1).
- Content: 1,440 workers solve a 3D humanoid in under 10 minutes; 3 to 10 times as much data as A3C on most Atari environments; no more than 10 times as much as TRPO on MuJoCo (pp. 1–2).
- Use: Section 2.4. Evidence on both sides.

### Such2017
- Such, F. P., Madhavan, V., Conti, E., Lehman, J., Stanley, K. O., & Clune, J. (2017). *Deep neuroevolution: Genetic algorithms are a competitive alternative for training deep neural networks for reinforcement learning*. arXiv. https://arxiv.org/abs/1712.06567
- Verification: Full text read in the parts named (abstract and introduction).
- Content: A plain genetic algorithm is competitive with gradient methods; random search beats some of them on some Atari games (pp. 1–2).
- Use: Section 2.4 and 3.8.

### Suh2022
- Suh, H. J. T., Simchowitz, M., Zhang, K., & Tedrake, R. (2022). Do differentiable simulators give better policy gradients? In *Proceedings of the 39th International Conference on Machine Learning*. https://arxiv.org/abs/2202.00817
- Verification: Full text read in the parts named (abstract and introduction).
- Content: At discontinuities the first-order gradient estimator is biased while the zeroth-order one remains unbiased (p. 2).
- Use: Section 2.4 and 3.2.

### Wong2026
- Wong, A., de Nobel, J., Bäck, T., Plaat, A., & Kononova, A. V. (2026). Solving deep reinforcement learning tasks with evolution strategies and linear policy networks. *ACM Transactions on Evolutionary Learning and Optimization*. Advance online publication. https://doi.org/10.1145/3831362
- Verification: Abstract or publisher page read (abstract of the preprint, arXiv 2402.06912).
- Content: Evolution strategies find effective linear policies for many benchmark tasks where deep reinforcement learning needed much larger networks, which suggests the benchmarks are easier than assumed.
- Use: Section 2.4.

### Xu2022
- Xu, J., Makoviychuk, V., Narang, Y., Ramos, F., Matusik, W., Garg, A., & Macklin, M. (2022). Accelerated policy learning with parallel differentiable simulation. In *International Conference on Learning Representations*. https://arxiv.org/abs/2204.07137
- Verification: Abstract or publisher page read (abstract and part of the introduction).
- Content: Substantial improvements in sample efficiency and wall-clock time over reinforcement learning and earlier differentiable-simulation methods.
- Use: Section 2.4. Evidence against.

## Corrections to the draft

- None of these works concerns open-loop tuning of a kinematic animator. An early draft leaned on them as support; the text now says that little transfers.

## Synthesis notes

The evidence is mixed and confounded by reward design. It supports two things the paper needs: random search is a serious baseline, and derivative-free search suits small vectors and discontinuous scores. It does not support a claim that evolution beats reinforcement learning.
