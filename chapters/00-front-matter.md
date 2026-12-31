# Abstract

*Draft, 30 December 2026. The results of the second case, in Chapter 5, await measurement and are marked as such.*

Games that let characters be assembled from interchangeable parts create more bodies than anyone can animate. This paper examines one way to give each of them a movement of its own: write a kinematic animator whose behaviour is fixed by a small vector of numbers, write a score that reads the finished pose and says what is wrong with it, and let an evolution strategy search the numbers for each body. It describes two systems built in this way. The first gives a walk, a limp and a run to 100 pairs of mechanical legs on random uneven ground. The second, still being measured, gives eight punches and a stance to boxing robots assembled at random from parts, scores them against timings and angles recovered from motion capture of boxers, and compresses what many bodies learned into one linear table from body traits to movement, so that a body nobody has trained can be animated at once.

The paper makes no claim to a new learning algorithm. The optimizer is a published one, separable covariance matrix adaptation, with a cross-entropy variant used for part of the first case. Optimizing a character's gait by covariance matrix adaptation, optimizing many bodies one at a time, and regressing from a description of the problem to separately optimized parameters are each established in the literature, and the review cites the closest precedents for each. What the searches made for this paper did not find is the combination: a purely kinematic game animator, scored automatically from the pose, tuned by such a strategy over many part-built bodies. The paper calls that an unusual application and not an invention, and it reviews evidence against the approach with the same care as evidence for it.

From the first case the recorded results are limited, and the paper reports only those. The learned walk replaced the hand-specified one in 98 of 100 leg sets by the system's own test, a test that has a mild selection bias, described here. Reading the learned vectors shows what the score totals do not. In every set the search lowered the frequency of the body's springs, in half of them to the edge of the permitted range, because nothing in the score argued against it. It undid a multiplier that the designer had added to raise the step. And about half of the parameters ended no further from their hand-made values than an idle parameter wanders by chance. The conclusion drawn is that in this method the learning is the easy part. The work, and the risk, lie in the animator and in the score.

**Keywords:** evolution strategies; covariance matrix adaptation; sep-CMA-ES; cross-entropy method; procedural animation; kinematic animation; character locomotion; modular characters; parameterized skills; motion capture; boxing; reward misspecification

# Statement on Authorship and Method

This paper, *Every Body Moves* (subtitled *Learning to Walk and to Punch by Evolution Strategy in Animated Bodies Built from Interchangeable Parts*), was written by its author with the assistance of large language models, which drafted text and prepared research notes under the verification rule below. The thesis, the decision to pursue it, and the final judgment on every claim belong to the author. This statement is the paper's only account of how it was written; Section 1.5 describes the research method.

The author also built the two systems studied. That is a conflict of interest, and the paper handles it in two ways. Every statement about what a system does was checked against its source code, and every number about how well it does was either taken from a record made when the system was trained or computed from the parameters it stored. Where no record exists the text says so and gives no estimate.

The verification rule is that no source is cited as checked unless it was. Every work in the reference list is recorded in Appendix B at the level at which it was read: full text read in the relevant parts, abstract or publisher page read, or record located. Claims attributed to works read only at the abstract level are confined to what the abstract establishes. Historical works that were not opened are cited only through a secondary source that was read, in the form "as cited in". Quotations appear only where the exact text was seen. Page numbers are those of the copy that was read, which for some works is an author's or preprint copy; Appendix B says which.

# Abbreviations and Terms

| Term | Meaning |
|---|---|
| Animator | The fixed program that turns a parameter vector, a body and a situation into a sequence of poses (Section 3.1) |
| Body | One character's skeleton and mass: lengths, widths, weight and joint type, produced by assembling parts |
| Course | One stretch of random ground with a route over it, on which a walk is tried and scored (Section 4.4) |
| Kinematic | Placing the body directly, without simulating forces; a kinematic character cannot fall unless told to (Section 3.2) |
| Leg set | One pair of legs of the first case, human-kneed or bird-hocked (Section 4.1) |
| Overlay | A fixed set of multipliers applied to a learned walk before it is shown, to make it look heavier (Section 4.6) |
| Score | The number a search minimizes; lower is better throughout this paper |
| Style | The hand-specified parameter vector a search starts from and is held near (Section 3.5) |
| Table | The linear map from a body's traits to its movement parameters (Section 3.7) |

| Abbreviation | Meaning |
|---|---|
| CEM | Cross-entropy method |
| CMA-ES | Covariance matrix adaptation evolution strategy |
| DRL | Deep reinforcement learning |
| ES | Evolution strategy |
| GA | Genetic algorithm |
| IK | Inverse kinematics |
| PPO | Proximal policy optimization |
| RL | Reinforcement learning |
| sep-CMA-ES | Separable CMA-ES, which adapts only the diagonal of the covariance matrix |
