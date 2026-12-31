# Research note 03: Optimizing character movement, and fighting

Prepared 30 December 2026. Levels follow Appendix B. DOIs were checked against their Crossref records. Page numbers are those of the copy read.

### Babadi2018
- Babadi, A., Naderi, K., & Hämäläinen, P. (2018). Intelligent middle-level game control. In *2018 IEEE Conference on Computational Intelligence and Games* (pp. 1–8). IEEE. https://doi.org/10.1109/CIG.2018.8490407
- Verification: Full text read in the parts named (abstract, introduction and low-level controller).
- Content: CMA-ES online in a rolling horizon controls a simulated humanoid in a martial arts game (pp. 1, 4).
- Use: Section 2.6.

### Coros2010
- Coros, S., Beaudoin, P., & van de Panne, M. (2010). Generalized biped walking control. *ACM Transactions on Graphics, 29*(4), 1–9. https://doi.org/10.1145/1778765.1781156
- Verification: Full text read in the parts named (abstract, introduction).
- Content: A controller that generalizes across proportions and "requires no character-specific or motion-specific tuning" (p. 1).
- Use: Section 2.5 and 6.4. Evidence against.

### Gehring2014
- Gehring, C., Coros, S., Hutter, M., Bloesch, M., Fankhauser, P., Hoepflinger, M. A., & Siegwart, R. (2014). Towards automatic discovery of agile gaits for quadrupedal robots. In *2014 IEEE International Conference on Robotics and Automation* (pp. 4243–4248). IEEE. https://doi.org/10.1109/ICRA.2014.6907476
- Verification: Full text read in the parts named (Section IV on the search, results figures).
- Content: CMA-ES tunes gait parameters; chosen for discontinuities, noise and local optima (p. 4).
- Use: Section 2.5.

### Geijtenbeek2013
- Geijtenbeek, T., van de Panne, M., & van der Stappen, A. F. (2013). Flexible muscle-based locomotion for bipedal creatures. *ACM Transactions on Graphics, 32*(6), 1–11. https://doi.org/10.1145/2508363.2508399
- Verification: Full text read in the parts named (Sections 5 and 6, Table 4).
- Content: CMA-ES, step size 1, population 20 (p. 6); 500 to 3,000 generations, 2 to 12 hours (p. 7); a variety of bipedal creatures (p. 9).
- Use: Section 1.3, 2.5 and 2.9.

### Henshall2018
- Henshall, G. I., Teahan, W. J., & ap Cenydd, L. (2018). Virtual reality's effect on parameter optimisation for crowd-sourced procedural animation. *The Visual Computer, 34*(9), 1255–1268. https://doi.org/10.1007/s00371-018-1501-2
- Verification: Full text read in the parts named (abstract, Sections 2 and 3).
- Content: A genetic algorithm with people as raters tunes a procedural dolphin of 33 parameters (pp. 1, 5).
- Use: Section 2.5, 2.9, 6.1 and 6.3. The nearest precedent for evolving a kinematic animator.

### HodginsPollard1997
- Hodgins, J. K., & Pollard, N. S. (1997). Adapting simulated behaviors for new characters. In *Proceedings of the 24th Annual Conference on Computer Graphics and Interactive Techniques* (pp. 153–162). ACM. https://doi.org/10.1145/258734.258822
- Verification: Abstract or publisher page read (abstract, ACM SIGGRAPH History Archives).
- Content: Scales control parameters by size, mass and moment of inertia, then fine-tunes a subset by simulated annealing.
- Use: Section 2.5 and 4.3.

### Holden2022
- Holden, D. (2022, February 7). *Fitting code driven displacement*. The Orange Duck. https://theorangeduck.com/page/fitting-code-driven-displacement
- Verification: Full text read in the parts named (opening sections of the web article).
- Content: Extracts the parameters of critically damped springs from motion capture data for a game character. Gray literature.
- Use: Section 2.5, 2.9 and 5.2.

### Holden2017
- Holden, D., Komura, T., & Saito, J. (2017). Phase-functioned neural networks for character control. *ACM Transactions on Graphics, 36*(4), Article 42. https://doi.org/10.1145/3072959.3073663
- Verification: Full text read in the parts named (abstract and introduction).
- Content: A network trained on motion capture controls a character in real time, in milliseconds and a few megabytes (p. 2).
- Use: Section 2.5 and 6.4.

### Kovar2002
- Kovar, L., Schreiner, J., & Gleicher, M. (2002). Footskate cleanup for motion capture editing. In *Proceedings of the 2002 ACM SIGGRAPH/Eurographics Symposium on Computer Animation* (pp. 97–104). ACM. https://doi.org/10.1145/545261.545277
- Verification: Full text read in the parts named (abstract and introduction).
- Content: Calls feet that move when they ought to be planted a "particularly distracting" artifact (p. 1).
- Use: Section 2.8.

### Peng2018
- Peng, X. B., Abbeel, P., Levine, S., & van de Panne, M. (2018). DeepMimic: Example-guided deep reinforcement learning of physics-based character skills. *ACM Transactions on Graphics, 37*(4), Article 143. https://doi.org/10.1145/3197517.3201311
- Verification: Full text read in the parts named (abstract, Section 10).
- Content: Simulated characters imitate clips from public motion capture libraries, including retargeted ones (pp. 1, 10, 12).
- Use: Section 2.5 and 6.4.

### Sims1994
- Sims, K. (1994). Evolving virtual creatures. In *Proceedings of the 21st Annual Conference on Computer Graphics and Interactive Techniques* (pp. 15–22). ACM. https://doi.org/10.1145/192161.192167
- Verification: Full text read in the parts named (introduction).
- Content: Evolves bodies and controllers together; notes earlier optimization of controllers for fixed bodies (p. 1).
- Use: Section 2.5.

### Starke2021
- Starke, S., Zhao, Y., Zinno, F., & Komura, T. (2021). Neural animation layering for synthesizing martial arts movements. *ACM Transactions on Graphics, 40*(4), 1–16. https://doi.org/10.1145/3450626.3459881
- Verification: Record located (Crossref record).
- Content: Not read. The title and authors were confirmed.
- Use: Section 2.6, named only, with its status stated in the text.

### SuimChagas2025
- Suim Chagas, F., López-Flores, M. M., Peregrino de Farias, L. D., & Ferreira Rosa, P. F. (2025). Automated evolutionary gait tuning for humanoid robots using inverse kinematics and genetic algorithms. *Automation, 6*(4), Article 80. https://doi.org/10.3390/automation6040080
- Verification: Full text read in the parts named (abstract and introduction).
- Content: A genetic algorithm tunes a kinematic gait model, validated in simulation and on hardware (pp. 1–2).
- Use: Section 2.5 and 6.1.

### Wang2009
- Wang, J. M., Fleet, D. J., & Hertzmann, A. (2009). Optimizing walking controllers. *ACM Transactions on Graphics, 28*(5), 1–8. https://doi.org/10.1145/1618452.1618514
- Verification: Full text read in the parts named (whole paper, author copy).
- Content: Weights of the objective "extremely difficult" to find (p. 3); CMA worked best of several optimizers, 19 samples, 1,000 iterations in about 3 hours on 19 processors (p. 4); different body shapes optimized (pp. 1, 6).
- Use: Section 1.3, 2.5, 2.8, 2.9 and 6.1. The closest ancestor of the first case.

### Wang2010
- Wang, J. M., Fleet, D. J., & Hertzmann, A. (2010). Optimizing walking controllers for uncertain inputs and environments. *ACM Transactions on Graphics, 29*(4), 1–8. https://doi.org/10.1145/1778765.1778810
- Verification: Full text read in the parts named (abstract, Sections 1 to 3).
- Content: Maximizes expected return over random disturbances and environments with CMA (pp. 1–3).
- Use: Section 2.5 and 2.9.

### Wen2026
- Wen, J., Shi, Q., LiKamWa, R., & Turaga, P. (2026). *Learning martial arts motion skills for animating opponents in VR sparring games*. arXiv. https://arxiv.org/abs/2611.23825
- Verification: Abstract or publisher page read (abstract).
- Content: Reinforcement learning with adversarial style rewards on captured Tang Soo Do.
- Use: Section 2.6.

### Won2021
- Won, J., Gopinath, D., & Hodgins, J. (2021). Control strategies for physically simulated characters performing two-player competitive sports. *ACM Transactions on Graphics, 40*(4), Article 146. https://doi.org/10.1145/3450626.3459761
- Verification: Full text read in the parts named (abstract, introduction).
- Content: Simulated boxing and fencing by deep reinforcement learning, from minutes of one boxer practising alone (p. 2).
- Use: Section 2.6.

### Yin2007
- Yin, K., Loken, K., & van de Panne, M. (2007). SIMBICON: Simple biped locomotion control. *ACM Transactions on Graphics, 26*(3), Article 105. https://doi.org/10.1145/1276377.1276509
- Verification: Full text read in the parts named (Sections 2 to 4).
- Content: A state machine with balance feedback; manual design is investigated first "before resorting to more complex schemes" (p. 4).
- Use: Section 2.5.

## Corrections to the draft

- Geijtenbeek et al. (2013) was first noted as using an unspecified evolutionary method; the text confirms CMA-ES (p. 6).
- The two works by Wang and colleagues are cited separately: body shape in 2009, random environments in 2010.

## Synthesis notes

Wang et al. (2009) is the first case with physics. Henshall et al. (2018) is the nearest work that evolves a kinematic animator, with people as the score. Coros et al. (2010) is the strongest evidence that search for each body may be unnecessary. No work was found that scores punches by a few measured timings.
