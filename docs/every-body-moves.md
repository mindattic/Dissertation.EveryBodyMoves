# Every Body Moves

**Download:** [PDF](https://raw.githubusercontent.com/mindattic/Dissertation.EveryBodyMoves/main/exports/Every%20Body%20Moves.pdf) &middot; [Word](https://raw.githubusercontent.com/mindattic/Dissertation.EveryBodyMoves/main/exports/Every%20Body%20Moves.docx)
### Learning to Walk and to Punch by Evolution Strategy in Animated Bodies Built from Interchangeable Parts

_by MindAttic_

## Abstract

*Draft, 30 December 2026. The results of the second case, in Chapter 5, await measurement and are marked as such.*

Games that let characters be assembled from interchangeable parts create more bodies than anyone can animate. This paper examines one way to give each of them a movement of its own: write a kinematic animator whose behaviour is fixed by a small vector of numbers, write a score that reads the finished pose and says what is wrong with it, and let an evolution strategy search the numbers for each body. It describes two systems built in this way. The first gives a walk, a limp and a run to 100 pairs of mechanical legs on random uneven ground. The second, still being measured, gives eight punches and a stance to boxing robots assembled at random from parts, scores them against timings and angles recovered from motion capture of boxers, and compresses what many bodies learned into one linear table from body traits to movement, so that a body nobody has trained can be animated at once.

The paper makes no claim to a new learning algorithm. The optimizer is a published one, separable covariance matrix adaptation, with a cross-entropy variant used for part of the first case. Optimizing a character's gait by covariance matrix adaptation, optimizing many bodies one at a time, and regressing from a description of the problem to separately optimized parameters are each established in the literature, and the review cites the closest precedents for each. What the searches made for this paper did not find is the combination: a purely kinematic game animator, scored automatically from the pose, tuned by such a strategy over many part-built bodies. The paper calls that an unusual application and not an invention, and it reviews evidence against the approach with the same care as evidence for it.

From the first case the recorded results are limited, and the paper reports only those. The learned walk replaced the hand-specified one in 98 of 100 leg sets by the system's own test, a test that has a mild selection bias, described here. Reading the learned vectors shows what the score totals do not. In every set the search lowered the frequency of the body's springs, in half of them to the edge of the permitted range, because nothing in the score argued against it. It undid a multiplier that the designer had added to raise the step. And about half of the parameters ended no further from their hand-made values than an idle parameter wanders by chance. The conclusion drawn is that in this method the learning is the easy part. The work, and the risk, lie in the animator and in the score.

**Keywords:** evolution strategies; covariance matrix adaptation; sep-CMA-ES; cross-entropy method; procedural animation; kinematic animation; character locomotion; modular characters; parameterized skills; motion capture; boxing; reward misspecification

## Statement on Authorship and Method

This paper, *Every Body Moves* (subtitled *Learning to Walk and to Punch by Evolution Strategy in Animated Bodies Built from Interchangeable Parts*), was written by its author with the assistance of large language models, which drafted text and prepared research notes under the verification rule below. The thesis, the decision to pursue it, and the final judgment on every claim belong to the author. This statement is the paper's only account of how it was written; Section 1.5 describes the research method.

The author also built the two systems studied. That is a conflict of interest, and the paper handles it in two ways. Every statement about what a system does was checked against its source code, and every number about how well it does was either taken from a record made when the system was trained or computed from the parameters it stored. Where no record exists the text says so and gives no estimate.

The verification rule is that no source is cited as checked unless it was. Every work in the reference list is recorded in Appendix B at the level at which it was read: full text read in the relevant parts, abstract or publisher page read, or record located. Claims attributed to works read only at the abstract level are confined to what the abstract establishes. Historical works that were not opened are cited only through a secondary source that was read, in the form "as cited in". Quotations appear only where the exact text was seen. Page numbers are those of the copy that was read, which for some works is an author's or preprint copy; Appendix B says which.

## Abbreviations and Terms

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

## Chapter 1 — Introduction

### 1.1 The problem of too many bodies

A character in a game is usually animated for the body it has. An animator poses a skeleton, or an actor is recorded and the recording is fitted to it, and the result belongs to that skeleton. The arrangement breaks when the player, or a random generator, assembles the character from parts. A few dozen interchangeable legs, torsos and arms give more combinations than could be animated by hand, and most of them will not exist until somebody builds them.

The problem has been met before. *Spore*, a game in which players designed creatures of nearly arbitrary shape, had to animate "characters whose morphologies are unknown at the time the animation is created" (Hecker et al., 2008, p. 1), and its developers answered with a system for authoring motion in a form independent of the body, a purpose-built inverse kinematics solver and a gait synthesizer (pp. 1–2, 6). Johansen (2009, p. 2) described a system that adjusts example motions by inverse kinematics so that feet step correctly on uneven ground, for characters with any number of legs. Neither learned anything from trial. Both show that a well-built procedural animator can go a long way on arbitrary bodies with no search at all, and that fact should be kept in view through what follows.

What a procedural animator leaves behind is parameters. How long is a step in proportion to the leg? How high does the foot rise? How far before the fist do the hips turn? A single set of answers makes every body move alike. Separate answers for each body have to come from somewhere. They can be set by hand, one body at a time; they can be computed from a rule; or they can be searched for.

### 1.2 The approach

This paper studies the third choice in a particular form. It has three parts.

1. **An animator with few numbers.** A program that moves a body directly, without simulating forces, and whose manner is governed by a vector of between 6 and 18 numbers for each skill.
2. **A score read from the pose.** A function that watches the finished movement, measures faults an eye would notice (a foot that slides, a knee that snaps, hips that turn after the fist instead of before it), and returns one number.
3. **An evolution strategy.** A search that tries a dozen or so variations of the vector in each round, ranks them by score, and moves its next guesses toward the better ones.

A round takes no gradient, no neural network and no physics engine. Nothing the search finds needs to run in the game: what is shipped is the animator and a vector for each body, or one small table that computes the vector from the body.

Two systems have been built this way. In the first, 100 pairs of mechanical legs learned to walk, limp and run over random ground. In the second, boxing robots assembled from random parts learn how the whole body should go with a punch, against measurements taken from motion capture of boxers, and one table is then fitted to serve every body the parts can make. The first is finished and in use. The second is being measured as this draft is written.

### 1.3 What is claimed, and what is not

The author did not invent this form of learning and does not claim to have done so. Evolution strategies date from the 1960s (Beyer & Schwefel, 2002, pp. 4–6). The particular strategy used here was published by Ros and Hansen (2008). Its use to tune a walking character was published by Wang et al. (2009), who also optimized it separately for bodies of different shape (p. 6), as did Geijtenbeek et al. (2013). The two-stage recipe of the second case, optimize many instances separately and then regress from the instance's description to its parameters, was described by da Silva et al. (2012), and with this very family of optimizer and ridge regression by Queißer and Steil (2018).

The question worth asking is therefore not whether the method is new but whether it is a good one for this job, what exactly is unusual in this use of it, and where it goes wrong. The paper argues four points.

- **The method is a sensible fit for kinematic animation, for reasons that can be stated in advance.** The search space is small, a usable starting point always exists, one trial is cheap, and the score is discontinuous. These are conditions under which the literature reports derivative-free search doing well (Section 2.5). Where they fail, so does the case for the method.
- **What is unusual is the combination.** Precedents almost all use physical simulation, where the difficulty is to keep the character from falling. Removing the physics removes that difficulty, and with it the safeguard: a kinematic body will do anything it is told. The burden shifts from the controller to the score.
- **The search finds what the score says, not what its author meant.** The first case shows this in its own stored parameters, down to a change its designer made that the search undid (Section 4.8).
- **Whether separate learning for each body is worth its cost, compared with one good setting or one rule, is an empirical question that this kind of work usually leaves open.** The first case leaves it open. The second is designed to answer it (Section 5.7), and its answer is not yet known.

### 1.4 Research questions

- **RQ1.** What is the relation of this method to earlier work, and what, if anything, about its use here is new?
- **RQ2.** When each of many bodies learns separately by this method, what does the learning change relative to a hand-specified style, and do the changes reflect the bodies or the score?
- **RQ3.** Can what separately trained bodies learned be compressed into a small map from body traits to movement that serves bodies never trained, and how much is lost by comparison with training each one?
- **RQ4.** What are the characteristic failures of the method, and how can they be detected?

RQ1 is answered in Chapters 2 and 6. RQ2 is answered in part, from stored parameters, in Chapter 4. RQ3 is the subject of Chapter 5, whose results are outstanding. RQ4 is taken up in Chapters 4, 6 and 7.

### 1.5 Research method

The paper combines a literature review, a description of two systems checked against their source code, and an analysis of the parameters the first system stored. The review searched for work in five areas: evolution strategies and their variants; their comparison with reinforcement learning; optimization of simulated and kinematic character movement; control shared among many bodies; and failures of objective functions and of evaluation. For each area it looked deliberately for evidence against the approach. A further set of about ten searches looked for the specific combination used here; Section 2.9 reports what they found and what their silence is worth.

No system was run or retrained for this paper. Numbers about the first case come from the record of its training or were computed from its stored parameter vectors. For the second case the paper gives methods, a three-body pilot labelled as a pilot, and empty tables that state exactly what is to be measured.

### 1.6 Outline

Chapter 2 reviews the literature. Chapter 3 states the method formally. Chapter 4 presents the walking case and Chapter 5 the boxing case. Chapter 6 discusses what the two show together and what is unusual about them. Chapter 7 sets out limitations and Chapter 8 concludes. Appendix A lists where every described behaviour can be checked. Appendix B records how far each source was read.

## Chapter 2 — Literature Review

This chapter places the method in five bodies of work: evolution strategies as optimizers; their rivalry with reinforcement learning; the optimization of character movement; movement shared among many bodies; and the ways objectives and evaluations mislead. Each section ends on what it implies for the method, including where it counts against it.

### 2.1 Evolution strategies

An evolution strategy searches for good values of a vector of real numbers by repeating three steps: sample variations around a current guess, rank them by a score, and move the guess toward the ones that ranked best. In their history of the field, Beyer and Schwefel (2002, pp. 4–6) trace the idea to students at the Technical University of Berlin, whose decisive experiment, in June 1964, set the shape of a jointed plate in a turbulent air flow by random change and selection. Rechenberg's rule for adjusting the size of the mutations by the share that succeed, and Schwefel's extension to several parents and offspring, followed (Rechenberg, 1973; Schwefel, 1975; both as cited in Beyer & Schwefel, 2002). The approach is thus some sixty years old and began with real hardware and few parameters, which is closer to the setting of this paper than to that of modern deep learning.

The size of the mutations is the central difficulty. Steps too large rarely succeed; steps too small take forever. Different parameters also need different step sizes, and parameters that interact need correlated steps. Hansen and Ostermeier (2001) answered both with covariance matrix adaptation: the search keeps a full covariance matrix, updates it from the successful steps, and controls the overall step size separately by comparing the length of the path the mean has travelled with the length expected of a random walk. Hansen (2016) is the standard tutorial account. Two of its remarks bear on this paper. The method uses only the ranking of the scores and not their values, so any increasing transformation of the score leaves the search unchanged (p. 24). And it is aimed at landscapes that are rugged, with discontinuities, sharp ridges or local optima (p. 7), a description that fits a foot that either finds the stair or does not.

### 2.2 The separable variant

Learning a full covariance matrix means learning on the order of $n^2/2$ numbers, which takes many evaluations. Ros and Hansen (2008) restricted the matrix to its diagonal, so that each parameter has its own step size and no correlations are learned. Since there is less to learn, the learning rate can be raised, by a factor of $(n+2)/3$ (p. 4). The resulting sep-CMA-ES runs in linear time and memory. On separable functions it "significantly outperforms CMA-ES", and in dimensions above about a hundred it needed fewer evaluations even on the nonseparable Rosenbrock function (p. 2).

The price is stated just as plainly. The variant is no longer invariant to rotation of the search space (p. 4), and on rotated functions its performance deteriorates (p. 7). Whether a gait's parameters are separable is an empirical question nobody has asked for the animators in this paper, and there is reason for doubt: stride length and hip height interact, because a long stride on straight legs overstretches the trailing knee. With 16 to 18 parameters the full matrix would have been affordable. Choosing the separable form for problems this small was a choice for simplicity of code, not one that the comparison in Ros and Hansen (2008) recommends. Akimoto and Hansen (2020) later combined the two, learning a diagonal quickly and the full matrix at the normal rate, and that variant would be the natural one to test against.

For problems in many thousands of dimensions, Müller and Glasmachers (2018, p. 1) observed that the controller design problems on which covariance matrix adaptation earned its reputation were rather low-dimensional. The present cases sit at that low end, and nothing in this paper bears on the method's use with large networks.

### 2.3 The cross-entropy method

A close relative appears in part of the first case. The cross-entropy method samples from a Gaussian, takes the best few samples, and refits the Gaussian to them, usually with smoothing between rounds (de Boer et al., 2005). It weights the chosen samples equally and has no separate path-based step size. Stulp and Sigaud (2012, p. 1) showed that its updates are a special case of those of CMA-ES. A known weakness is that the spread shrinks before the search has finished. Szita and Lőrincz (2006) reported, in the abstract that was read, that the method "often converges to suboptimal policies" and that adding noise to the spread prevents early convergence; on the game Tetris the change improved on earlier reinforcement learning by almost two orders of magnitude. The spread floor used in the first case (Section 3.4) serves the same purpose by simpler means.

### 2.4 Evolution strategies against reinforcement learning

Reinforcement learning with neural networks is now the more visible way to make a character move. The comparison between the two families has been made often, and it does not have one answer.

**Evidence for derivative-free search.** Salimans et al. (2017) trained networks with an evolution strategy on simulated locomotion and Atari games. They stressed how well it parallelizes: with 1,440 workers a three-dimensional humanoid was solved in under ten minutes (p. 1). Mania et al. (2018, pp. 1–2) found that a simple random search over linear policies matched state-of-the-art sample efficiency on standard locomotion tasks and was at least 15 times as computationally efficient as the fastest competing model-free method. Such et al. (2017, pp. 1–2) reported that a plain genetic algorithm was competitive with gradient methods on Atari, and that pure random search beat some of them on some games. Wong et al. (2026, preprint p. 1) found that evolution strategies could find effective linear policies for many benchmark tasks on which deep reinforcement learning needed much larger networks, and concluded that the benchmarks were easier than had been assumed. For small controllers in particular, Godin-Dubois et al. (2026, p. 2) concluded that CMA-ES performed better overall than proximal policy optimization when efficiency was considered.

**Evidence against it.** Salimans et al. (2017) themselves needed between 3 and 10 times as much data as one reinforcement learning method to match it on most Atari games, and up to 10 times as much as another on simulated locomotion (pp. 1–2). Duan et al. (2016, p. 7) benchmarked continuous control and found that the performance of gradient-free methods degraded quickly as the dynamics became more complicated; the cross-entropy method did better than CMA-ES, which ran out of memory on the full humanoid. Where the simulator can be differentiated, gradients can win by a wide margin: Xu et al. (2022) trained policies through a parallel differentiable simulator and reported large gains over reinforcement learning in both samples and wall-clock time. Suh et al. (2022) qualified that result. At discontinuities first-order gradient estimates can be biased while zeroth-order estimates are not, so the advantage depends on the landscape.

**Evidence that the comparison is confounded.** Pagliuca et al. (2020, p. 1) showed that reward functions optimized for reinforcement learning are not necessarily effective for evolution strategies, and the reverse, so that comparisons made to that date were biased toward one or the other. Milano and Nolfi (2022, preprint p. 1) also found that the form of the reward function had a strong effect, different for each algorithm. Henderson et al. (2018, pp. 1–2) documented how strongly reported results in deep reinforcement learning depend on random seeds, hyperparameters and codebases.

What transfers to this paper is limited. Nearly all of this evidence concerns closed-loop policies in physical simulation: the controller must react, moment by moment, to a body that may fall. The problem here has no policy in that sense. The parameters are chosen once and the animator does the reacting. That makes it a problem in black-box optimization of a small vector, the setting for which the original methods were built. It also means the paper can claim nothing about which family is better for control.

### 2.5 Optimizing the movement of a character

**The physical line.** Sims (1994) evolved the bodies and neural controllers of simulated creatures together, and noted earlier work that evolved the control of fixed bodies (p. 1). The controller of Yin et al. (2007) reduced biped walking to a small state machine with a simple balance rule and, before turning to anything more elaborate, set its parameters by hand (p. 4). That controller became the substrate for optimization. Wang et al. (2009) used CMA-ES on a modified version of it, with an objective built from biomechanical observations, starting from a hand-tuned walker that was unstable but roughly right (p. 1). They tried other optimizers and found CMA to work best; 1,000 iterations took about three hours on 19 processors (p. 4). They varied body shape and optimized each one (p. 6). This is the closest ancestor of the first case in this paper, and the family resemblance is strong: few parameters, a weighted sum of named faults, a hand-made start, one run for each body. A year later the same authors optimized the *expected* score over random environments (Wang et al., 2010, p. 1), which is the reason the first case changes its ground every round.

Geijtenbeek et al. (2013) went further along the same line. They optimized muscle attachments and control for a variety of two-legged creatures with CMA-ES, a step size of 1 and a population of 20 (p. 6), over 500 to 3,000 generations taking 2 to 12 hours (p. 7). On physical robots, Gehring et al. (2014, p. 4) used CMA-ES to tune the gait parameters of a quadruped, choosing it because it copes with discontinuities, noise and local optima. Suim Chagas et al. (2025) tuned a humanoid robot's kinematic gait model with a genetic algorithm and validated it on hardware, a case where the *model* is kinematic though the target is a real machine.

**Evidence that search for each body is unnecessary.** Coros et al. (2010, p. 1) built a walking controller that "requires no character-specific or motion-specific tuning" and generalizes across proportions. That a physical controller published in 2010 needed no search for each body, in a harder setting than ours, is a direct challenge to the premise of this paper. Hodgins and Pollard (1997) took an intermediate position: scale the parameters by the sizes, masses and moments of inertia of the old body and the new, then fine-tune a subset by simulated annealing (abstract). Scaling rules first and search second is a cheaper recipe than search for every body, and the nondimensional units of the first case (Section 4.3) are a scaling rule of this kind already built in.

**The learned line.** Peng et al. (2018) trained physically simulated characters to imitate motion clips, including retargeted ones, with deep reinforcement learning. The clips come partly from the same public library as this paper's punches (p. 10). Holden et al. (2017) trained a network on motion capture to walk over rough ground at run time in milliseconds and a few megabytes (p. 2). These systems reach a naturalness that no hand-written animator is likely to match. They need recorded data for the body in question, or a retargeting of it.

**The kinematic line.** Kinematic animators have been tuned by evolution before. Henshall et al. (2018) tuned the 33 parameters of a procedural dolphin with a genetic algorithm in which people rated the animations (pp. 1, 5). They began from the difficulty this paper also faces: that the result is subjective and the process hard to automate (p. 1). Their answer was to keep people in the loop. The answer here is to write the judgment down as a score, which is far faster and only as good as what was written. In industrial practice, Holden (2022) described fitting the parameters of critically damped springs, the same device that carries the boxer of Chapter 5, to motion capture data. That is a tutorial article, not a peer-reviewed study, but it shows that matching a procedural animator's parameters to recordings is a familiar idea among practitioners.

### 2.6 Fighting

Boxing has been animated by learning. Won et al. (2021) trained physically simulated boxers and fencers with deep reinforcement learning, first imitating a performer and then competing; minutes of one boxer practising alone were enough for the first stage (p. 2). Babadi et al. (2018, pp. 1, 4) used CMA-ES online, in a rolling horizon, to drive a physically simulated humanoid in a martial arts game. Starke et al. (2021) synthesized martial arts movements by layering neural animation; only the bibliographic record of that work was located here. Wen et al. (2026) used reinforcement learning with motion capture of Tang Soo Do practitioners to animate opponents in virtual reality sparring.

Apart from the layering work, which was not read, each of these simulates physics or learns from full motion clips, and none reports fighters of varied build. None of those read scores a punch by the timing and size of a handful of measured quantities.

### 2.7 Many bodies

**One controller for all.** Several groups have trained a single policy over many bodies. Chen et al. (2018) conditioned a policy on a vector describing the robot's hardware. Huang et al. (2020) gave every actuator the same small network and let the modules pass messages. Gupta et al. (2022) trained a transformer on 100 robots assembled from modules; it matched the average reward of networks trained for each body, "an approximate upper bound", and generalized to unseen bodies without further training (pp. 1, 6). For animation, Won and Lee (2019) conditioned a walking policy on body shape. Their report is candid in a way that matters here. Training took two to four days (p. 8), and for some shapes the shared controller could not walk stably while a controller dedicated to that shape could (p. 11). A shared map can therefore lose something that separate learning keeps, and RQ3 asks how much.

**Learn separately, then combine.** The alternative is to optimize a number of cases one at a time and then fit a map. Da Silva et al. (2012, p. 1) called the result a parameterized skill, a map from task to policy parameters, and used nonlinear regression over pieces of a manifold because similar tasks can have dissimilar solutions. Queißer and Steil (2018) optimized each task with CMA-ES and fitted the map by ridge regression, using the growing map to start each new optimization closer to its goal (pp. 2, 7, 9). Abdolmaleki et al. (2017, p. 2) described this plan, optimizing several contexts independently and then regressing, as a standard approach, and criticized it: such methods are "time consuming and inefficient in terms of the number of needed training samples", because the two stages are independent and data from one context cannot help another. They proposed instead a contextual form of CMA-ES that learns the map directly. The second case uses the two-stage recipe, and then a direct tuning of the map. So it takes both sides of that argument, and must accept the criticism of the first.

The same shape has been applied to bodies instead of tasks. Mertan and Cheney (2024) evolved bodies with a specialized controller for each, then distilled the controllers into one that generalized to unseen bodies without further training (p. 1). Their bodies are simulated soft robots and their distilled controller a neural network. In outline, it is the same two-stage plan as Chapter 5.

**Bodies in quantity.** Passault et al. (2016) generated a corpus of parametric legged robots and optimized body and gait for them with a restarting variant of CMA-ES in a physics engine (pp. 1, 7). They reported that optimizing for forward distance produced "over-tuned" running robots that looked unrealistic (p. 10), a warning repeated in Section 2.8. Gupta et al. (2021), Ha (2019), Digumarti et al. (2014) and Wang et al. (2022) optimized body and control together. That is a different problem: here the body is given, and changing it to suit the gait would defeat the purpose. A different idea again is to keep many solutions for one body: Mouret and Clune (2015) described an algorithm that fills a map of different behaviours with the best example of each, and Cully et al. (2015) used it to give a robot some 13,000 gaits to choose from when damaged (p. 2). In animation, variety is a goal in itself, and a method that seeks it directly may suit the purpose better than one that finds a single optimum and is then restrained from making everything alike.

### 2.8 Misleading scores and misleading tests

Every method in this chapter returns what its objective rewards, and writing the objective is hard. Wang et al. (2009, p. 3), building a weighted sum of faults much like the ones used here, reported that finding suitable weights was "extremely difficult" in practice, and replaced plain quadratic terms with ones that cost nothing below a threshold. Lehman et al. (2020) collected accounts of evolution exploiting objectives. In one, creatures scored on ground velocity grew tall and rigid and fell over (preprint, pp. 6–7). They call the class misspecified fitness functions. The same hazard in reinforcement learning is discussed by Amodei et al. (2016, pp. 1–2) as reward hacking. In physical simulation the exploit is often ridiculous and so easily noticed. In a kinematic animator, whose output is always a passable walk, the exploit may be only a slightly worse walk with a better score, and it can pass. Section 4.8 shows a likely example.

Tests mislead too. Cobbe et al. (2019, p. 1) trained agents on generated levels, tested them on others, and found overfitting to surprisingly large training sets, large enough that a system trained on a few hundred random courses cannot be presumed safe. Tobin et al. (2017) showed the positive side: with enough random variation in training, the real world can look like one more variation (p. 1). Both support the practice, followed in both cases here, of training on random situations and testing on others. Neither excuses choosing between candidates on the test set and then reporting the test score, a fault the first case has in a mild form (Section 4.7).

In animation there is one fault whose importance is widely agreed. A planted foot that slides is "particularly distracting" (Kovar et al., 2002, p. 1), and a whole literature removes it afterwards. The first case makes it impossible by construction and penalizes it as well.

### 2.9 What was looked for and not found

Taken one at a time, the elements of the method are all precedented. Table 2.1 lists the nearest precedent for each.

**Table 2.1.** Elements of the method and their nearest precedents.

| Element | Nearest precedent read | How the present use differs |
|---|---|---|
| The optimizer | Ros and Hansen (2008) | It does not, apart from details in Section 3.3 |
| Tuning a gait's parameters by CMA-ES | Wang et al. (2009) | Physics there; none here |
| One run for each of several bodies | Wang et al. (2009); Geijtenbeek et al. (2013); Passault et al. (2016) | More animated bodies here; far cheaper trials |
| Random ground, expected score | Wang et al. (2010) | Kinematic footholds, not disturbance to balance |
| Evolving a procedural animator | Henshall et al. (2018) | Written score in place of human raters |
| Fitting a procedural animator to motion capture | Holden (2022) | An evolution strategy over whole-body punch timing |
| Learn separately, then ridge regression | Queißer and Steil (2018) | The context is a body, not a task |
| Learn for each body, then one map for unseen bodies | Mertan and Cheney (2024) | Linear table and kinematic body, not a network and physics |
| Arbitrary bodies in a game | Hecker et al. (2008) | Authored motion there; searched motion here |

About ten searches were made in December 2026 for work combining these: a kinematic game animator, an automatic score read from the pose, a covariance-adapting evolution strategy, and a large set of bodies assembled from parts. None was found. Nor was any work found that scores a punch by its hip, chest and fist timing against motion capture and regresses the learned parameters on body traits. This is weak evidence. The searches were few and in English. Game studios seldom publish, and a studio that tuned its walk by random search one weekend would have no reason to write a paper. The claim made in this paper is accordingly limited to this: *the combination was not found in the published work searched*. It is a gap in the record, and it may be a small one.

## Chapter 3 — The Method

This chapter states the method once, in terms that cover both cases. Chapters 4 and 5 give the particulars.

### 3.1 Statement of the problem

Let $b$ be a body: a finite list of lengths, widths, masses and joint types. Let $c$ be a situation: a stretch of ground and a route over it, or a kind of punch and a target. An **animator** is a fixed program $A$ that takes a body, a situation and a parameter vector $x \in [0,1]^n$ and returns a sequence of poses. Each component of $x$ is mapped linearly to a physical range set by the author.

A **score** $S$ reads the sequence of poses and returns a nonnegative number, zero for a movement without fault. For one body the goal is

$$
x^*(b) = \arg\min_{x \in [0,1]^n} \; \mathrm{E}_{c}\left[ S\big(A(x, b, c),\, b\big) \right] + R(x, b)
$$

where $R$ is a term that depends on the parameters alone (Section 3.5). For many bodies there are two versions of the problem. In the **separate** version $x^*(b)$ is found again for each body. In the **shared** version a map $g_W$ with parameters $W$ is found such that $g_W(b)$ scores well on average over a population of bodies, including bodies never seen.

The score is minimized, so lower is better everywhere in this paper.

### 3.2 Why a kinematic animator changes the problem

Most work reviewed in Chapter 2 places a simulator between the parameters and the pose. The animator here places the body directly. Four consequences follow.

1. **There is no falling.** In physical locomotion most of the parameter space is worthless, since the character is on the floor. Here every vector in range yields a complete, recognizable movement. The search starts from something acceptable and improves it.
2. **A trial is cheap.** No contact is solved. Evaluating a punch costs a few dozen small steps of arithmetic.
3. **The parameters can be few,** because the program supplies everything that is the same in all solutions: feet that stay planted, legs that reach their footholds, a fist that lands where and when it was aimed.
4. **Nothing enforces plausibility.** A simulated body that asks for an impossible torque does not get it. A kinematic body does. Physical limits enter only as penalties somebody thought to write.

The first three make the search easy. The fourth moves the difficulty to the score. A physical simulator is, among other things, a very large set of constraints that nobody has to remember. Giving it up means having to remember them.

The score is also discontinuous in $x$. A slightly longer stride may put a foothold on the next stair, and the whole of the walk after it changes. That, and not any general superiority, is the reason for a method that needs no gradient. A smooth relaxation of the animator might be differentiated, and the evidence of Section 2.4 suggests this could be much faster. It was not attempted.

### 3.3 The main search: separable covariance matrix adaptation

The search keeps a mean $m$ of $n$ numbers, a step size $\sigma$, a variance $v$ for each number, and two paths $p_\sigma$ and $p_c$, initially zero. Products, quotients, squares and roots of vectors below are taken element by element. In each round:

**Sample.** For $k = 1, \dots, \lambda$ draw a vector $z_k$ of independent standard normal numbers, set $y_k = \sqrt{v}\, z_k$ and try $x_k = m + \sigma y_k$.

**Rank.** Order the tries by score and keep the best $\mu = \lambda/2$, with weights $w_i \propto \ln(\mu + \tfrac12) - \ln i$ summing to one. Let $\mu_{\mathrm{eff}} = 1/\sum w_i^2$ and $\bar y = \sum_i w_i\, y_{i:\lambda}$.

**Move.** $m \leftarrow m + \sigma \bar y$.

**Adapt the step.** With $\chi_n$ the expected length of a vector of $n$ standard normal numbers, and $|p_\sigma|$ the length of the path,

$$
p_\sigma \leftarrow (1 - c_\sigma)\, p_\sigma + \sqrt{c_\sigma (2 - c_\sigma)\, \mu_{\mathrm{eff}}}\; (\bar y / \sqrt{v})
$$

$$
\sigma \leftarrow \sigma \exp\left( \frac{c_\sigma}{d_\sigma} \left( \frac{|p_\sigma|}{\chi_n} - 1 \right) \right)
$$

If successive moves agree in direction, the path is longer than chance and the step grows; if they cancel, it shrinks.

**Adapt the variances.**

$$
p_c \leftarrow (1 - c_c)\, p_c + h \sqrt{c_c (2 - c_c)\, \mu_{\mathrm{eff}}}\; \bar y
$$

$$
v \leftarrow (1 - c_1 - c_\mu)\, v + c_1\, p_c^2 + c_\mu \sum_i w_i\, y_{i:\lambda}^2
$$

The rates $c_1$ and $c_\mu$ are those of the full method multiplied by $(n+2)/3$ (Ros & Hansen, 2008, p. 4). The switch $h$ is 0 when $p_\sigma$ is unusually long, which stops the variances from inflating while the step size is still catching up.

Table 3.1 compares the two implementations. Both were written for their games, each in about a hundred lines or fewer, and not taken from a library. They are standard in all that matters; the differences are recorded because an examiner would otherwise have to find them.

**Table 3.1.** The two implementations of the main search.

|  | First case (walk) | Second case (one skill of one body) | Second case (shared table) |
|---|---|---|---|
| Parameters $n$ | 18 | 16 for a punch, 7 for the stance | 144 for a punch, 63 for the stance |
| Tries $\lambda$ | 14 | 12 and 9 | 24 |
| Kept $\mu$ | 7 | 6 and 4 | 12 |
| Starting step $\sigma$ | 0.12 | 0.15 | 0.004 |
| Largest step | 0.4 | 0.5 | 0.5 |
| Switch $h$ | Always 1 | As in the standard method | As in the standard method |
| Floor on variances | $10^{-4}$ | None | None |
| Situations scored per try | 4 random courses | 1 (the punch is deterministic) | 48 random bodies |
| What is kept | The final mean, if it tests better than the start | The best try seen | The final mean |

The number of tries recommended for $n$ parameters is $4 + \lfloor 3 \ln n \rfloor$ (Hansen, 2016), which gives 12 for the walk and 18 for the 144 numbers of one punch's block of the table. Both cases use somewhat more where the score is noisy. A larger population improves global search at the price of speed (Hansen, 2016, p. 32).

What is kept deserves a word. When each round scores tries on different random courses, the best score ever seen belongs partly to a lucky set of courses, and the mean is the safer estimate. When the score is deterministic, the best try is simply the best. Each case makes the choice that suits it.

### 3.4 The second search: a cross-entropy variant

The limp, the run and the arms of the first case were learned by a simpler relative. It keeps a mean and one spread $s_i$ for each parameter. A round tries the mean itself and 11 samples around it, each clamped to $[0,1]$, and keeps the best 4. With $\bar x$ and $\mathrm{sd}$ the mean and standard deviation of those 4,

$$
m \leftarrow m + 0.6\,(\bar x - m), \qquad s_i \leftarrow \max\big(0.02,\; 0.7\, s_i + 0.4\, \mathrm{sd}_i\big)
$$

This is a cross-entropy method with smoothing (de Boer et al., 2005) and a floor against early convergence, whose need is documented (Szita & Lőrincz, 2006). The two spread coefficients sum to more than one, which also slows contraction. For the arms the constants are 0.72, 0.35 and a floor of 0.012.

The first case therefore used two algorithms and not one. They are members of one family (Stulp & Sigaud, 2012), and nothing suggests the difference mattered, but no comparison between them was recorded.

### 3.5 Staying near a style

Left alone, a search over the same score would tend to drive bodies of similar build to similar walks. A term

$$
R(x, b) = \rho \sum_{i=1}^{n} \big( x_i - x_i^{\mathrm{style}}(b) \big)^2
$$

holds each body near a style given to it in advance, by hand or by a rule. In the first case $\rho = 1.2$ for the walk and 0.5 for the limp and run. A weight of 1.2 means that moving one parameter across half of its permitted range costs 0.3 points.

Statistically this is ridge regularization toward a prior guess instead of toward zero. Artistically it is the place where a designer's intention enters. The second case has no such term. Its target is the same measured boxer for everyone, and variety is expected to come from the bodies alone. Whether it does is one of the measurements outstanding (Section 5.8).

### 3.6 Bounds

Tries can fall outside $[0,1]$. Hansen (2016, p. 35) advises against merely clamping such points and recommends evaluating the clamped point and adding a penalty for its distance from the original. Both cases do this in the main search, with penalties of $5|o|^2$ and $40|o|^2$, where $o$ is the overshoot. The cross-entropy variant clamps only, which for that method slightly concentrates samples on the boundary.

A bound that the search presses against is informative. It says that the score wants more of something than the author was willing to allow. Either the author was right and the score lacks a term, or the score was right and the range is too narrow. Section 4.8 finds spring frequency at such an edge.

### 3.7 From many bodies to one table

The separate version costs a search for each body, which is acceptable for 100 bodies trained once and impossible for a body a player finishes building this minute. The shared version replaces the search with a multiplication. Let $t(b)$ be a list of $q$ numbers, the traits of the body, standardized over the population and clipped, with a leading 1. The table $W$, of $n$ rows and $q$ columns, gives

$$
g_W(b) = \mathrm{clip}_{[0,1]}\big( W\, t(b) \big)
$$

It is found in two stages.

**Fit.** Train each of $N$ bodies separately, giving vectors $x^*(b_j)$. Solve the ridge regression

$$
W_0 = \arg\min_W \sum_{j=1}^{N} | W t(b_j) - x^*(b_j) |^2 + \alpha N \sum_{k > 1} | W_{k} |^2
$$

with $\alpha = 0.05$, $W_k$ column $k$ of the table, and the constant column unpenalized.

**Tune.** Treat $W_0$ as the starting mean of another evolution strategy, whose tries are whole tables and whose score is the mean over a random batch of training bodies.

The second stage matters because the first optimizes the wrong thing. Regression minimizes the distance between parameter vectors, but what counts is the score of the resulting movement. If two different vectors do equally well for a body, separate searches will return one or the other by chance, and their average may be worse than both. This is the difficulty that led da Silva et al. (2012) to piecewise models. Tuning the table directly on the score partly avoids it: a table that lands between two good solutions is scored as the poor one it is. It cannot supply curvature that a linear map does not have.

### 3.8 What must be compared with what

A claim that learning helped needs a baseline, and a claim that learning *for each body* helped needs a stronger one. The method calls for six conditions on bodies used in no part of training:

1. the hand-made start, the same for every body;
2. one learned setting for all, the median of the separately learned vectors;
3. the table as fitted;
4. the table as tuned;
5. a separate search on the test body itself;
6. as many blind random guesses as condition 5 had tries, keeping the best.

Condition 2 is easily left out, and matters most. If it does nearly as well as condition 4, the bodies did not need different movement and the table is decoration. Condition 6 guards against a different illusion. In a small space with a forgiving score, trying a thousand things at random and keeping the best can look like learning. Mania et al. (2018) and Such et al. (2017) both showed that random search is a stronger opponent than expected.

The first case, built earlier, recorded only conditions 1 and 5. The second records all six.

## Chapter 4 — The First Case: A Hundred Pairs of Legs

### 4.1 The bodies

The first system animates two-legged walking machines in a war game. A machine's legs are one interchangeable unit among several, and there are 100 of them. Fifty bend at the knee as people do. Fifty are bird-legged, with a high ankle, or hock, that bends the other way and adds a bone. Twenty-four were specified bone by bone. The other 76 were each generated from a single row of traits, among them leg length, build, temper, share of the thigh, stance, crouch and lift, which a common rule turns into bone lengths and an initial manner of walking. The machines they carry weigh between 2.1 and 18.0 tonnes, with a median of 6.35. The legs' reach from hip to ground runs from 1.70 to 4.22 m, with a median of 2.79 m.

### 4.2 The animator

The walker is kinematic. Nothing in it is simulated that could fall over. Its order of work is the reverse of a physical walker's: feet lead and the body follows.

1. **A step is chosen before the foot lifts.** Up to 80 places are tried around the one wished for, with 15 points of height sampled under each. Bare edges, tilt, height and reach decide. If no place will do, the machine stops.
2. **A planted foot does not move.** It may roll about its toe or its heel, and the edge it rolls on stays where it is.
3. **The swinging foot clears what is under it,** rising before it advances when a step is near.
4. **The pelvis is carried between the two feet** along smooth curves. It drops before a leg would be overstretched.
5. **The joints are solved from pelvis and feet,** and everything above the pelvis rides on damped springs.

The system advances in ticks of 1/120 s and is deterministic for a given course. Because step 2 holds by construction, foot sliding, the fault singled out in Section 2.8, can arise only where the solver cannot reach.

### 4.3 The eighteen numbers

The manner of walking is a vector of 18 numbers (Table 4.1). Lengths are given as shares of the leg's reach $r$ and times in units of $\sqrt{r/g}$, the natural time of a pendulum of that length. This lets one set of bounds serve machines of any size. It is also a scaling rule of the kind Hodgins and Pollard (1997) applied first and searched second: much of what differs between a small leg and a large one is absorbed before learning starts.

**Table 4.1.** The parameters of the walk, with their permitted range.

| Parameter | Governs | Low | High |
|---|---|---|---|
| Period | Time of a step | 1.35 | 2.40 |
| Stride | Length of a step | 0.45 | 0.95 |
| Double | Share of the step with both feet down | 0.12 | 0.40 |
| Lift | Height of the swinging foot | 0.04 | 0.24 |
| Stand | Height of the hips; straightness of the legs | 0.78 | 0.965 |
| Sway | Side-to-side travel over the standing foot | 0 | 0.8 |
| Vault | Rise and fall over the standing leg | 0.1 | 1 |
| Roll | Tilt of the body from side to side (degrees) | 0 | 9 |
| Twist | Turn of the hips with the step (degrees) | 0 | 12 |
| Lean | Forward lean (degrees) | 0 | 12 |
| Heel | Angle of the foot at landing (degrees) | 0 | 22 |
| Toe | Angle of the foot at push-off (degrees) | 0 | 40 |
| Peak | When in the swing the foot is highest | 0.34 | 0.58 |
| Frequency | Frequency of the body's springs (Hz) | 1.2 | 4.5 |
| Damping | Damping of those springs | 0.5 | 1 |
| Stomp | Sharpness of the foot's descent | 0 | 1 |
| Width | Spacing of the feet | 0.75 | 1.2 |
| Hock | Fold of the bird's hock (degrees); unused by human legs | 55 | 95 |

### 4.4 The score

A walk is scored on a **course**: gently rolling ground crossed by five obstacles drawn at random from stairs, ramps, rubble, raised platforms and open stretches, all scaled to the leg's reach, with a route over them. A number identifies each course and always generates the same one.

The score is read from the finished pose, not from the plan. Table 4.2 lists its terms.

**Table 4.2.** The score of a walk. The total is the weighted sum; lower is better.

| Term | What it measures | Weight |
|---|---|---|
| Slip | Speed of the edge a planted foot stands on | 60 |
| Short | Distance by which a leg fails to reach its foot | 60 |
| Sunk | Depth of foot or shin below the ground | 40 |
| Slow | Fraction by which stride over period falls short of the style's | 7 |
| Unfinished | 1 if the machine did not complete the course | 6 |
| Bare | Share of a planted sole with nothing under it | 2.5 |
| Late | Extra time taken over what the stride and period imply | 1.5 |
| Stray | Squared distance from the style (Section 3.5) | 1.2 |
| Knee | Mean squared rate of knee bending | 0.5 |
| Jolt | Mean squared jerk of the pelvis, capped | 0.5 |
| Snap | Mean squared acceleration of the knee, capped | 0.35 |

The terms fall into three groups. Slip, Short, Sunk and Bare are errors that make a walk look wrong. Knee, Jolt and Snap are roughness. Slow, Late, Unfinished and Stray stop the search from buying the rest too cheaply. The author's notes give the reasons for the two that are not obvious. Without Stray, all hundred would come to walk alike. Without Slow, the search purchased smoothness with a shuffle. The second remark is an observation of misspecified fitness (Section 2.8), met and patched.

There is no term for how high a foot should rise, how heavy the machine should look, or whether a watcher would like it.

### 4.5 Training

Each leg set was trained separately by the search of Section 3.3, starting from its current walk. Every round draws four courses from a cycle of 400 and tries all 14 variations on the same four, so that candidates are compared on equal ground, and the ground changes each round so that no course is learned by heart. The run was limited by time and not by rounds: the documented setting is 540 seconds for all 100 leg sets on half of a desktop computer's processor cores. The number of rounds each received was printed but not kept, and it would differ on another machine.

Afterwards the learned walk and the style were both scored on 12 further courses, numbered far outside the training cycle. The learned walk was kept only where its mean total was lower.

### 4.6 Limps, runs, arms and the overlay

Three further skills were learned with the second search (Section 3.4).

- **The limp**: nine numbers, such as how briefly the hurt leg carries the body, how short a step the good leg dares and how far the body tilts. It was learned on the left leg and mirrored for the right. Its score adds penalties for standing on the bad leg more than 30% of single-support time and for being too even, so that the limp must look like one.
- **The run**: six multipliers on a run set by hand. Its score asks for a set share of the time off the ground, which falls with weight from 22% of the run toward none, and for a gain in speed over the walk that is largest for the light.
- **The arms**: thirteen numbers for each of 100 arms, each tried on a light, a middling and a heavy body.

One more layer complicates the reading of all results. After the walk was first trained, a hand-set **overlay** was added to make the machines look heavier. It multiplies the learned numbers before they are used: lift by 1.3, stride by 1.18, toe and heel angle by 1.4, roll by 0.1, and so on. The final training ran *through* the overlay, so the search was tuning numbers whose effect had already been altered. Three consequences were found by reading the code:

- Width had no effect at all in the final training, because the overlay replaces it.
- Roll has a tenth of its nominal effect.
- For all 48 human-kneed sets with a learned walk, the multiplied Stand reaches its ceiling, so that differences in it no longer show.

The first was not intended, and turns out to be useful (Section 4.8.3).

### 4.7 What was recorded

The first case was built for a game and not for a study, and its records are thin. They support the following and no more.

**The walk.** Of 100 leg sets, 98 had a lower mean score with the learned walk than with the style on the 12 test courses, and kept it. Two kept their style. The size of the improvement was printed at the time and not stored. It is not given here.

This figure has a selection bias, and also a bias the other way. The same 12 courses decided which walk to keep and supply the evidence that the kept walk is better, so some of the 98 may owe their win to those courses. The proper test would use a third set. Against that, the total includes Stray, which is zero for the style by definition and cost the learned walks a median of 0.55, so each win was achieved while carrying a handicap. With 98 wins of 100 the direction is not in doubt. Its size is.

**The run.** The record states that the run was learned for all 100 leg sets on open and rough ground; that by an automatic check none ran badly; that they were 27 to 63% faster than at a walk; and that they spent 3 to 19% of the time in the air, depending on weight. The check had three parts: finishing courses the walk finishes, sliding and sinking no more than a set margin beyond the walk, and being at least 10% faster. It was made on six courses not used in training. All of these are properties the score asked for. A hand-set run existed, and the comparison with it was printed but not recorded, so the record does not show that learning improved on the hand.

**The limp and the arms.** All 100 of each are in use. No outcome figures were recorded.

**Repetition.** The full set of walks was trained four times as the legs' shapes and the overlay changed, and one further round of retraining was reverted. A search tied so closely to a body has to be repeated whenever the body changes.

### 4.8 What the learning changed

The stored parameters say more than the stored outcomes. For the 98 learned walks the style vector and the learned vector are both available, and so are the vectors left by each earlier training. The following analysis was made for this paper.

#### 4.8.1 The common direction

**Table 4.3.** Style and learned walks: medians, and the number of leg sets in which each parameter rose. Human-kneed sets, 48; bird-legged, 50.

| Parameter | Human style | Human learned | Rose (of 48) | Bird style | Bird learned | Rose (of 50) |
|---|---|---|---|---|---|---|
| Period | 1.837 | 1.920 | 41 | 1.716 | 1.824 | 46 |
| Stride | 0.695 | 0.743 | 44 | 0.729 | 0.786 | 48 |
| Double | 0.249 | 0.211 | 11 | 0.219 | 0.186 | 5 |
| Lift | 0.100 | 0.058 | 0 | 0.140 | 0.065 | 0 |
| Stand | 0.933 | 0.927 | 18 | 0.850 | 0.869 | 46 |
| Sway | 0.448 | 0.435 | 16 | 0.400 | 0.424 | 33 |
| Vault | 0.635 | 0.698 | 29 | 0.502 | 0.485 | 24 |
| Roll | 4.25 | 4.02 | 22 | 4.23 | 4.36 | 29 |
| Twist | 5.85 | 6.58 | 29 | 6.00 | 6.20 | 28 |
| Lean | 4.90 | 5.00 | 18 | 5.14 | 5.24 | 29 |
| Heel | 10.25 | 9.68 | 16 | 2.00 | 1.97 | 25 |
| Toe | 20.55 | 20.23 | 20 | 19.85 | 13.71 | 3 |
| Peak | 0.430 | 0.447 | 31 | 0.440 | 0.469 | 49 |
| Frequency | 2.450 | 1.203 | 0 | 2.608 | 1.242 | 0 |
| Damping | 0.650 | 0.618 | 9 | 0.641 | 0.625 | 16 |
| Stomp | 0.512 | 0.471 | 20 | 0.412 | 0.440 | 21 |
| Width (inert) | 0.905 | 0.877 | 15 | 0.899 | 0.895 | 26 |

Two parameters moved the same way almost without exception. Spring frequency fell in all 98 sets, to about half. The height of the foot fell in 97, by about half as well, and stayed the same in the last. The learned machines take longer and slower steps, with less time on both feet, on softer springs, and with their feet close to the ground.

The speed implied by stride over period hardly changed. The median ratio of learned to style is 1.012, and in 12 of the 98 it fell below one, never below 0.947. The Slow term did its job.

#### 4.8.2 Whose preference is this?

Shifts this uniform are not about bodies. Legs of 2 tonnes and of 18, bird and human, were all told the same thing. Something common to all of them did the telling, and there are three candidates: the score, the shared animator, and the overlay. The history of the training helps to separate them. The full set was trained four times, each run starting from the results of the one before. The score and the permitted ranges were identical in all four. The legs' shapes and the overlay were not. The learned vectors of every run survive.

**Table 4.4.** Four trainings of the walk: medians over the 94 leg sets with a learned walk in all of them.

| Training | What had changed | Learned lift | Overlay's multiplier | Lift as shown | Frequency (Hz) | Sets in which lift fell |
|---|---|---|---|---|---|---|
| 1 | — | 0.132 | none | 0.132 | 1.20 | — |
| 2 | Thicker legs | 0.089 | none | 0.089 | 1.22 | 77 |
| 3 | Thicker legs again; first overlay | 0.070 | 1.2 | 0.083 | 1.27 | 82 |
| 4 | Square feet; new overlay | 0.060 | 1.3 | 0.078 | 1.21 | 61 |

*Lift as shown* is the learned median times the multiplier.

The two parameters tell different stories.

**Frequency is the score's preference.** It went to the bottom of its range in the first training and stayed there through every change of body and overlay. The likely reason is the Jolt term. It punishes jerk of the pelvis, and softer springs pass on less of every footfall. Nothing in Table 4.2 pays for stiffer springs except Stray, whose price is small. In 52 of 98 sets the final value lies within a hundredth of its range from the lower limit, so the search would have gone further if allowed.

**Lift is mostly something else.** After the first training it was no lower than in the styles. It dropped when the legs were thickened, for a reason the records do not show. After that the learned value kept falling, but what appears on the screen hardly changed: 0.089, 0.083, 0.078. The overlay multiplied lift by 1.2 and then by 1.3, as part of making the machines look heavier. The search, running through the overlay, turned the number down by nearly the same factor.

This is the sharpest lesson of the first case. The designer changed the output. The search, whose score had not been told of the change, put it back. Neither knew about the other: the code reported a better score, and the overlay's setting still read 1.3. If a designer's intention is applied after the learning, and the learning is then repeated, the intention will be learned away. It has to be in the score, or in the style the search is held to, or applied where the search cannot see it.

The evidence is after the fact and rests on medians. Other changes were made between trainings, and the overlay is taken to be the default in force at the time of each. A direct test would retrain once with the multiplier and once without.

#### 4.8.3 What an idle parameter does

One parameter in the first case does nothing for half of the bodies. Hock belongs to bird legs. Human legs carry it in their vector, the search varies it, and it has no effect on pose or score, nor does the Stray term restrain it. In the final training Width was idle too, for all sets, because the overlay replaced it; it was still restrained by Stray. Whatever such parameters do is noise from the search. They give a yardstick that was not planned: how far does a number wander in one training when nothing depends on it?

The answer is about a tenth of its range. From one training to the next, the root mean square change of the idle Hock was 0.133, 0.106 and 0.105 of its range. Width, when idle, changed by 0.103.

**Table 4.5.** Net shift from style to the walks in use, as a fraction of the permitted range, over 98 leg sets.

| Parameter | Mean shift | Root mean square shift |
|---|---|---|
| Frequency | −0.368 | 0.382 |
| Lift | −0.311 | 0.339 |
| Toe | −0.085 | 0.162 |
| Stand | +0.063 | 0.150 |
| Double | −0.108 | 0.148 |
| Stride | +0.113 | 0.135 |
| Peak | +0.086 | 0.126 |
| Period | +0.098 | 0.125 |
| Width | −0.029 | 0.117 |
| Twist | +0.021 | 0.113 |
| Sway | +0.002 | 0.111 |
| Vault | +0.010 | 0.110 |
| Stomp | −0.005 | 0.101 |
| Roll | −0.001 | 0.100 |
| Lean | −0.006 | 0.100 |
| Heel | −0.013 | 0.098 |
| Damping | −0.046 | 0.096 |

The table divides cleanly. The first eight parameters moved further than an idle one wanders, and in a direction shared by most bodies. The last nine ended, after all their trainings, no further from their styles than an idle parameter goes in one, and for most of them the average shift is close to zero. (Damping is a partial exception. Its shifts are small but mostly of one sign.)

This does not mean that those nine are themselves idle. In the final training most of them changed *less* than the idle ones, between 0.06 and 0.07 of the range, so the score, the style or both were holding them. It means that there is no sign that the search found anything about them that the style did not already say.

This matters for the reading of variety. Learned and style values are strongly correlated across leg sets for most parameters, for example 0.94 and 0.95 for stride and 0.88 and 0.91 for stomp in the two families. It would be easy to report this as a hundred bodies each keeping its own learned character. The better reading is that the character was in the style from the start, given by hand or by rule, and that the regularizer kept the search from erasing it. What the search added was mostly common to all.

That answers RQ2 for this case, provisionally. The learning improved the walks by the measure it was given. Its largest effects reflect the score and the overlay more than the bodies. About half of the parameters show no evidence of having learned anything.

A stronger test would repeat the training of one body from different random seeds. A parameter truly adapted to a body should return to the same value each time.

#### 4.8.4 The limp and the run

The learned limps also moved together. The duration of the hurt leg's own step rose from its starting 1.25 in all 100 leg sets, to a median of 1.61. The good leg's hurried step shortened in 95, from 0.55 to a median of 0.43. No parameter ended at a bound.

The run gives the one case where learned values visibly track the body. The multiplier for time in the air falls with mass, with a rank correlation of −0.88: a median of 0.83 for machines of up to 6 tonnes, 0.60 between 6 and 9, and 0.39 above. The other five multipliers show no such relation (rank correlations between −0.08 and 0.26). But the score asked for exactly this, by a formula in which the wanted share of flight falls with mass. The search complied with an instruction. It did not discover that heavy machines should stay near the ground.

### 4.9 What the first case shows

The method worked in the sense that mattered to its user. In minutes, on one computer, with no recorded motion, a hundred bodies received walks that the system's own measure preferred to hand-made ones in 98 cases, that cross stairs and rubble, and that are used in a game.

It also shows the method's limits. The evidence is an internal score, not a viewer's judgment. No baseline was kept beyond the starting point: whether one common vector would have done as well was never tested, and Table 4.5 suggests it might nearly have. The search leaned on what the score left unpriced, and quietly undid a change its designer had made on purpose. The second case was designed with these gaps in view.

## Chapter 5 — The Second Case: Boxers of Mixed Parts

*The results of this chapter are not yet available. Its methods are complete. Every table that awaits measurement says so, and no figure in it is estimated.*

### 5.1 The bodies

The second system animates robots that box one another. A robot is assembled from interchangeable parts, and a generator can produce as many different robots as there are seeds to give it. A machine of this kind is not known in advance, so the first case's solution, one search per body stored in a list, will not do. Something must compute the movement from the body.

Each body is described to the learner by eight traits: the logarithm of its weight; the half-width of its shoulders; the length of its trunk, its arm and its leg; the length of its stance; the time it takes to draw back a punch; and the depth of its chest. Table 5.1 gives the constants used to standardize them, which describe the population the generator produces.

**Table 5.1.** Traits, with the center and spread used to standardize them. Standardized values are clipped to ±2.5.

| Trait | Center | Spread | Spread as share of center |
|---|---|---|---|
| Weight (from its logarithm) | about 311 kg | about 11% | 11% |
| Shoulder half-width (m) | 0.33 | 0.033 | 10% |
| Trunk length (m) | 0.45 | 0.017 | 4% |
| Arm length (m) | 0.86 | 0.037 | 4% |
| Leg length (m) | 1.05 | 0.028 | 3% |
| Stance length (m) | 0.36 | 0.037 | 10% |
| Draw time (s) | 0.60 | 0.12 | 20% |
| Chest depth (m) | 0.18 | 0.021 | 12% |

The table carries a warning. The bodies may be counted in thousands, but they are not very different. Arms and legs vary by 3 to 4%, and weight by about 11%, where the machines of Chapter 4 varied ninefold in weight. A population this narrow is easy for a linear map to serve. It may also be easy for *no* map to serve, if one setting suits everyone. The comparison with a single common setting (Section 5.7) is therefore the most important in the design.

### 5.2 The animator

The boxer is kinematic, as the walker is. The path of the fist, its duration (0.13 s for a straight punch or a punch to the body, 0.16 s for an uppercut, 0.17 s for a hook) and its point of arrival are fixed by the rules of the game and are not learned. A player must be able to read a punch and rely on it. What is learned is how the rest of the body goes with it.

Six quantities describe the rest of the body: the turn of the hips, the turn of the chest, forward lean, sideways dip, the placing of weight between the feet, and the sinking of the hips. Each is led from where it is to where it is wanted by a critically damped spring. With target $u$, position $q$, velocity $\dot q$, rate $\omega$ and time step $\tau$, the step is computed exactly:

$$
q' = u + \big(q - u + (\dot q + \omega (q - u))\tau\big) e^{-\omega \tau}, \qquad \dot q' = \big(\dot q - \omega (\dot q + \omega (q - u))\tau\big) e^{-\omega \tau}
$$

Because the solution is exact while the target holds still, movement does not depend on the frame rate except through the moment at which a target changes. Devices of this sort are common in games (Holden, 2022).

A punch has three phases. In the **load** the six quantities are led to one set of targets while the fist is drawn back. In the **throw** they are led to a second set, but not all at once: hips and weight start a certain time before the fist, and the chest starts a different time before it. In the **return** they go back to the stance. The feet stay planted and pivot with the hips. The legs and arms are then solved by inverse kinematics.

### 5.3 The parameters

A punch is governed by 16 numbers (Table 5.2). There are eight punches, namely straight, hook, uppercut and body blow, each with the lead and the rear hand. Seven more numbers set the stance: the turn of chest and hips, the lean, the sink, and the size, rate and balance of the bounce. The total is $8 \times 16 + 7 = 135$. The nine skills are learned separately, so no single search has more than 16 dimensions.

**Table 5.2.** The parameters of one punch. Angles are positive when the punching side is ahead.

| Parameter | Low | High |
|---|---|---|
| Hips, loaded (degrees) | −60 | 30 |
| Chest, loaded (degrees) | −65 | 15 |
| Lean, loaded (degrees) | −8 | 24 |
| Dip, loaded (degrees) | −3 | 16 |
| Weight, loaded (−1 rear foot, 1 front) | −1 | 1 |
| Sink, loaded (share of size) | 0 | 0.12 |
| Hips, landing (degrees) | −20 | 60 |
| Chest, landing (degrees) | 0 | 75 |
| Lean, landing (degrees) | 0 | 28 |
| Dip, landing (degrees) | −4 | 16 |
| Weight, landing | −1 | 1 |
| Sink, landing | 0 | 0.12 |
| Hips start before the fist (s) | 0 | 0.16 |
| Chest starts before the fist (s) | −0.04 | 0.12 |
| Rate of the throw (1/s) | 14 | 60 |
| Rate of the return (1/s) | 5 | 20 |

### 5.4 The evidence behind the score: five recordings

The targets of the score come from motion capture. Five recordings from the Carnegie Mellon University motion capture library contain boxing: two by its subject 13 and three by its subject 14. They were used in a conversion to a common skeleton format that states no restrictions on use (Hahne, 2010). The recordings run at 120 frames per second.

A program finds punches in them as peaks in the speed of a hand relative to the hips, and measures each. Lengths are divided by the length of the performer's leg. The direction of a punch is the horizontal line from trunk to fist at full extension, and the turns of hips and chest are measured against it. The kind of punch is assigned by the direction in which the fist travels. For each punch the program records the turn of hips and chest when loaded and at full extension, the lean, the position of the hips between the feet, and the times at which hips and chest reach their greatest turning speed relative to the greatest speed of the fist.

This found 122 punches. Nine were below a speed threshold of five leg-lengths per second and were not used for the medians, leaving 113 (Table 5.3).

**Table 5.3.** Punches used, and median angles in degrees recomputed for this paper, positive with the punching side ahead. The hips' position runs from 0 at the rear foot to 1 at the front foot.

| Punch | Used | Chest, loaded | Hips, loaded | Chest, extended | Hips, extended | Lean | Hips' position |
|---|---|---|---|---|---|---|---|
| Lead straight | 38 | −4.6 | 7.3 | 43.5 | 35.3 | 13.7 | 0.57 |
| Rear straight | 33 | −43.0 | −45.8 | 19.6 | −4.8 | 13.8 | 0.59 |
| Lead hook | 2 | −18.9 | −6.7 | 46.9 | 38.3 | 10.8 | 0.30 |
| Rear hook | 4 | −34.9 | −37.8 | 64.5 | 36.7 | 6.4 | 0.60 |
| Lead uppercut | 3 | −20.9 | −3.8 | 57.3 | 52.8 | 7.8 | 0.54 |
| Rear uppercut | 8 | −41.7 | −40.7 | 47.7 | 19.7 | 14.2 | 0.64 |
| Lead to the body | 11 | −15.3 | 9.8 | 16.6 | 25.7 | 16.7 | 0.54 |
| Rear to the body | 14 | −40.0 | −44.2 | 21.4 | −3.3 | 13.4 | 0.52 |

Across all 113, the hips turned fastest a median of 92 ms before the fist was fastest (interquartile range 67 to 125), and the chest 58 ms before (42 to 83). The hips peaked before the chest in 88 punches, together with it in 7, and after it in 18. The order hips, chest, fist is what teachers of the sport and biomechanists would lead one to expect, but it is a tendency and not a law, even here.

The basis is narrower than the count suggests.

- **It is nearly one boxer.** Of the 113 punches, 100 are by subject 14 and 13 by subject 13. The spread within the table is mostly one person's variation from punch to punch.
- **The performer's standard is unknown.** The library gives no level of skill. The word "boxer" in this chapter means a person recorded boxing.
- **Nothing was hit.** These are punches in the air. Braking a fist and driving it through a target are different tasks.
- **Some kinds are barely represented.** Two lead hooks and three lead uppercuts determine nothing. The author judged the two hooks unusable and gave the lead hook the target of the lead uppercut.
- **The targets do not all match the medians.** The score's targets, fixed earlier, agree with Table 5.3 to within a few degrees in most places. They differ by about 8 to 11 degrees in four. The chest at landing is set at 28 degrees for the rear straight, where the recount gives 19.6, and at 28 for the lead blow to the body, where it gives 16.6. The hips are set at 3 for the landing of the rear straight, where the recount gives −4.8, and at 4 for the loaded lead uppercut, where it gives −3.8. In these last two the size nearly agrees and the sign does not, which suggests a slip in transcription. The reason was not recorded. The tolerance on these terms is 10 to 14 degrees, so the effect on the score is limited, but the difference must be resolved before the results are reported.

### 5.5 The score

A punch is simulated from the stance through load, throw and return at 60 steps per second, and nine quantities are charged (Table 5.4). Most have the form of a squared difference divided by a tolerance, so that a term of 1 means "off by one tolerance".

**Table 5.4.** The score of a punch. Lower is better; the total is the plain sum.

| Term | What is charged | Source |
|---|---|---|
| Turned back | Chest and hips when loaded, against target; tolerance 12 and 14 degrees | Recordings |
| Turned in | Chest and hips at landing, against target; tolerance 10 and 12 degrees | Recordings |
| In order | Hips at greatest speed 95 ms before the fist, chest 55 ms; tolerance 30 and 25 ms | Recordings |
| Lean | Lean at landing; tolerance 5 degrees | Recordings |
| Weight | Hips' position between the feet at landing; tolerance 0.06 | Recordings |
| Force | Turning effort beyond what the body could muster | Assumption |
| Joints | Hips and chest more than 38 degrees apart; a reach the arm refuses; a foot that slips | Assumption |
| Recovery | Chest not back near the stance within 0.24 s; tolerance 0.08 s, charged at a fifth when early | Judgment |
| Smooth | Jerkiness of the head's path, relative to size | Judgment |

The first five ask for a boxer's shape and timing. They are the same for every body. If the score contained nothing else, every robot would be asked to do an identical thing, and bodies would matter only through geometry.

**Force** is where a body's mass enters. The trunk's resistance to turning is taken as $I = 0.55\,m\,(a^2 + d^2) \times 0.42$, with $m$ the weight, $a$ the shoulder half-width and $d$ the chest depth. The greatest effort available is taken as proportional to $m^{2/3}$. This is the familiar geometric argument: strength follows cross-section and so length squared, while mass follows length cubed. Turning acceleration that would need more than this is charged with the square of the excess. A heavier robot should thereby learn to start its hips earlier or turn them less sharply. The constants were chosen by hand. The robots are fictional, there is nothing to measure them against, and the term should be read as a device for making weight visible and not as biomechanics.

**Recovery** deserves a caution. The recordings give a median of 175 ms from full extension until the hand is drawn back (interquartile range 142 to 258). The score measures something else, the time until the *chest* is within 9 degrees of the stance. Its 0.24 s is a judgment and not a measurement.

The **stance** has its own score. It asks for the chest turned 20 degrees and the hips 26, a lean of 11, even weight, hips at 89% of leg length, a bounce of 5% of leg length, and a beat of $1.1\,(80/m)^{1/6}$ per second, slower for the heavy. The exponent follows if beat goes as the square root of $g$ over length and length as the cube root of mass.

One limit of resolution should be known. At 60 steps per second a time can only be a multiple of 16.7 ms. Targets of 95 and 55 ms cannot be met exactly, and the best attainable In-order term is about 0.07 and not zero.

### 5.6 Training

**Separate lessons.** Each body starts from the same hand-made vector, the closest equivalent of how the robots moved before. For each of the nine skills it runs the search of Section 3.3 with a starting step of 0.15, 12 tries per round for a punch and 9 for the stance. One round of all nine skills is therefore 105 trials. The best vector ever tried is kept.

**One table.** The vectors learned by all training bodies are regressed on the bodies' traits, giving a table of 135 rows and 9 columns, or 1,215 numbers. The rows of each skill are then tuned together by a further search, 144 numbers at a time for a punch and 63 for the stance, each try scored on 48 training bodies drawn afresh every round.

The two stages follow Section 3.7, and their closest published relatives are Queißer and Steil (2018), Mertan and Cheney (2024) and, for the criticism that direct learning of the map is more efficient, Abdolmaleki et al. (2017).

### 5.7 Evaluation

The test uses 1,000 bodies whose seeds lie outside the training range, under the six conditions of Section 3.8. The hand-made vector, the single common setting and the two tables are tested on all 1,000. Separate lessons and blind guessing are expensive and are run on the first 200, with 120 rounds, which is 1,440 tries per punch, and the same number of guesses. Comparisons that involve them must be made on those 200 bodies only.

Four questions are put to the results, and what would count as an answer is fixed here in advance.

1. **Did anything learn?** Separate lessons must beat both the hand-made start and blind guessing.
2. **Did bodies need different movement?** The tuned table must beat the single common setting. The two are compared body by body, reporting the median difference and the share of bodies the table serves better. If the difference is small in comparison with the remaining distance to separate lessons, the answer is no for this population.
3. **What does the table cost?** The difference between the tuned table and separate lessons is the price of computing a movement instead of searching for it.
4. **Is the worst case acceptable?** In a game, one ridiculous robot is remembered. The 95th percentile and the worst body are reported beside the mean.

### 5.8 Pilot

The search was first tried on three bodies to see whether it worked at all. Each learned the eight punches in 150 rounds of 12 tries. Scores that began between about 36 and 105 with the hand-made vector fell to between about 1.4 and 19. The whole pilot was 43,200 punches and took 10.9 s on one processor core, or about a quarter of a millisecond for each.

Three bodies establish only that the search runs, is fast and lowers the score. They say nothing about a population. The upper end of the final range, 19, shows that for at least one punch on one body a substantial fault remained after 1,800 tries, and the full study should report which term that was. The pilot also shows that the hand-made start is a weak opponent. Its score is dominated by not resembling a target it was never meant to resemble, so improvement over it is nearly guaranteed. This is why the other baselines are needed.

### 5.9 Results

**Status: awaiting measurements.** The tables below define what will be reported.

**Table 5.5.** Score on unseen bodies, averaged over the nine skills. *Awaiting measurement.*

| Condition | Bodies | Mean | Median | 5% | 95% | Worst |
|---|---|---|---|---|---|---|
| By hand | 1,000 | — | — | — | — | — |
| One common setting | 1,000 | — | — | — | — | — |
| Table, fitted | 1,000 | — | — | — | — | — |
| Table, tuned | 1,000 | — | — | — | — | — |
| By hand, first 200 | 200 | — | — | — | — | — |
| One common setting, first 200 | 200 | — | — | — | — | — |
| Table, tuned, first 200 | 200 | — | — | — | — | — |
| Separate lessons | 200 | — | — | — | — | — |
| Blind guesses | 200 | — | — | — | — | — |

**Table 5.6.** Mean score by skill on unseen bodies. *Awaiting measurement.*

| Condition | Lead straight | Rear straight | Lead hook | Rear hook | Lead upper | Rear upper | Lead body | Rear body | Stance |
|---|---|---|---|---|---|---|---|---|---|
| By hand | — | — | — | — | — | — | — | — | — |
| One common setting | — | — | — | — | — | — | — | — | — |
| Table, fitted | — | — | — | — | — | — | — | — | — |
| Table, tuned | — | — | — | — | — | — | — | — | — |
| Separate lessons | — | — | — | — | — | — | — | — | — |
| Blind guesses | — | — | — | — | — | — | — | — | — |

**Table 5.7.** What remains: mean of each term of the score, over all punches and unseen bodies. *Awaiting measurement.*

| Condition | Back | In | Order | Lean | Weight | Force | Joints | Recovery | Smooth |
|---|---|---|---|---|---|---|---|---|---|
| By hand | — | — | — | — | — | — | — | — | — |
| Table, tuned | — | — | — | — | — | — | — | — | — |
| Separate lessons | — | — | — | — | — | — | — | — | — |

Four further measurements will accompany them: the course of learning, as mean score by round; the scale of the training, in bodies, rounds, tries and time; the paired difference between table and common setting on each body; and the spread of results when the whole training is repeated from other random seeds.

The last of these has a special use in the light of Section 4.8.3. If the same body, trained twice, returns different vectors with equal scores, those parameters are not determined by the score, and differences in them between bodies should not be described as adaptation. An idle parameter, added on purpose this time, would give the same yardstick directly.

## Chapter 6 — Discussion

### 6.1 Is this a new form of learning?

No. The answer to the first half of RQ1 is that every component has a published precedent, many of them more than a decade old, and that a reader familiar with the optimization of simulated characters would recognize the first case as a relative of Wang et al. (2009) with the physics taken out, and the second as a relative of Queißer and Steil (2018) with bodies in place of tasks. A person who arrived at the method independently would have arrived at a well-travelled place.

The second half of the question asks what is unusual. Three things are, in decreasing order of confidence.

**The object being tuned is a kinematic game animator.** Nearly all the precedents tune a controller inside a simulator. Among the works read, two tune something kinematic: Henshall et al. (2018), with human raters and one species of creature, and Suim Chagas et al. (2025), with a robot's gait model that is then judged on a robot. Replacing physics by a written score, and people by the same score, makes trials cheap enough to give each of a hundred bodies its own search in minutes.

**The bodies come from an assembly kit.** Precedents with many bodies are concerned with controlling robots or simulated creatures. In a game with interchangeable parts the need is different. The bodies are given, they are not to be improved, and each should move *like itself*.

**The target of the second case is a small set of measured timings.** Learning systems that use motion capture usually imitate whole clips. Here recordings supply eight numbers for each punch, two of them common to all. That discards nearly all the information in the data. In return, the target can be asked of a body with quite different proportions, with no retargeting, and it can be read and argued with by a person who knows boxing.

These are unusual in combination, as far as the search reported in Section 2.9 could tell. The word for that is application.

### 6.2 Why it works, where it works

Four conditions make this an easy optimization problem, and they can be used to judge in advance whether another one would suit.

1. **Few parameters,** each with a meaning and a sensible range.
2. **A starting point that already works.** Most difficulty in learning to walk lies in getting from falling to not falling. Here that part is done by the programmer.
3. **Cheap trials,** so that wasting most of them does not matter.
4. **A score that can rank two attempts reliably.** Only the ranking is used.

The corollary is unflattering but should be stated. The programmer, not the search, teaches these bodies to walk. The animator knows to plant a foot, to look for a foothold, to keep the knee under the hip and to clear a stair. What the search supplies is *manner*, the last tenth of the work, which happens to be the part most tedious to do a hundred times. To say that the machines "learned to walk" is fair in the sense in which a person who already walks learns to march.

### 6.3 The score is the design

Both cases put the difficulty in the same place. A simulator supplies constraints whether or not anybody thought of them. A kinematic animator supplies those that were programmed, and the score those that were written down. Everything else is unconstrained and will be used.

Chapter 4 found the search pressing one parameter to the edge of its range, where the score left it unpriced, and cancelling another that a designer had raised on purpose. Neither was found by looking at the score, which improved, nor by a failure, since none occurred. They were found by reading the parameters. This suggests a routine that costs almost nothing and that the paper recommends to anyone using such a method:

- **List the parameters at their bounds after every training run.** Each is a question to the author: is the range wrong, or is the score missing a term?
- **Test the direction of each parameter across bodies.** If all bodies moved the same way, the change is a property of the score. Move the default instead of learning it again for every body.
- **Include a parameter that does nothing.** Its movement is the size of the noise.
- **Put the designer's wishes in the score or the style, not after the search.** A search that runs through a later adjustment will work against it.
- **Report terms, not only totals.** A total that falls because jerk fell, while the feet dragged, is not an improvement most viewers would recognize.

The idle parameter is the least familiar of these, and in the first case it was an accident. It is also the most informative. Without it, the 98 vectors look like 98 individual solutions. With it, about half of their parameters show nothing beyond the style they started from and some noise.

A more ambitious remedy is to learn the score as well, from people's preferences among pairs of animations. Henshall et al. (2018) used people directly as the score. A hybrid would use the written score for the many trials and people for the few comparisons that calibrate its weights.

### 6.4 The case against learning for each body

The reader should weigh four arguments against the approach, none of which this paper can yet refute.

**A good rule may be enough.** Coros et al. (2010) needed no tuning for each character even in simulation. The nondimensional units of the first case already do part of this work, and the uniformity of its learned changes suggests that a single revised default would have captured most of the gain.

**One common setting may be enough.** The first case did not test it. The second will, on a population whose limbs vary by only a few percent.

**Sharing may be better than separating.** Learning each body alone wastes what bodies have in common. Abdolmaleki et al. (2017) made this argument, and it is a strong one: a table could be learned directly from the start, with no separate stage. The defence of the two-stage plan is practical. Separate lessons run in parallel without coordination, they provide the upper bound against which the table is judged, and each can be watched by a player as one robot practising. Whether they also make the final table better than direct learning would is not tested by the planned comparison. It could be, by tuning a second table from the hand-made start with the same total number of trials.

**Recorded motion may simply look better.** Holden et al. (2017) and Peng et al. (2018) set a standard of naturalness that neither case here has been compared with. Where bodies are few and recordings exist, they are the better choice.

What can be said for learning in this manner is that it asks for no recordings of walking, no graphics processor and no network in the game; that its result is a page of numbers a designer can read and change; and that when a body changes it can be repeated in minutes. These are engineering virtues. They are real, and they are not evidence of quality.

### 6.5 A separable search on a coupled problem

Both cases use the diagonal form of covariance adaptation at sizes where the full form is affordable. If parameters interact, as stride and hip height must, the diagonal form follows a slanted valley in small steps. The learned walks were trained for a fixed time and may not have converged, and the round counts that would tell were not kept. The comparison is cheap: the same budget, the same bodies, four searches (separable, full, cross-entropy, random), several seeds each. Its result would matter little to the games. It would tell others what to use.

## Chapter 7 — Limitations

### 7.1 Limits of the evidence

**The second case has no results.** Its design is complete and its outcome unknown. Nothing in the abstract, discussion or conclusion depends on how it turns out, and those chapters will need revising when it is known.

**No person judged any animation.** Both scores were written by the author of the animators. That a walk scores better means it is better by the author's list of faults. Whether viewers would prefer it, or could tell, has not been asked. For work whose purpose is to be looked at, this is the most serious gap.

**The first case's records are incomplete.** Neither the scores before and after training, nor the number of rounds, nor the outcomes for limps and arms were stored. The run's comparison with its hand-made predecessor was printed and lost. Training is limited by time, so it cannot be repeated exactly even from the same random seeds.

**Test courses were used to select.** The 12 courses that compare learned and hand-made walks also chose between them (Section 4.7).

**One run each.** No search was repeated with other seeds. Henderson et al. (2018) showed how much that can matter in reinforcement learning. The analysis of idle parameters in Section 4.8.3 is a partial substitute. It rests on one parameter idle in human legs and another idle in the last training, and a parameter to which the score responds at all will drift less than an idle one, so the comparison is a rough screen and not a test.

**The parameter analysis is after the fact.** It was made once the data were in view, and its interpretations, particularly that the search cancelled the overlay, are explanations that fit and not hypotheses that were tested.

### 7.2 Limits of the target

**The boxing data are nearly one unnamed performer** of unknown skill, hitting nothing, with two usable examples of one punch and three of another (Section 5.4). The score teaches robots to punch like that person. It is not evidence about good boxing.

**The physics of the score is invented.** Capacity to turn the trunk, limits on the twist between hips and chest, and the effect of weight on the beat of the stance come from scaling arguments with hand-picked constants.

**Learning is measured by resemblance to the target.** A robot about four times the weight of a person perhaps ought not to move like one. The score can express that only through its force term.

### 7.3 Limits of generality

Both systems were made by one author, for two games, about two-legged machines. The method has not been shown on bodies with more legs, on soft or living characters, or with an animator written by anyone else. Machines are also a forgiving subject. A viewer who would notice at once that a human walk is wrong may accept much from a robot.

The population of the second case varies little in its proportions (Table 5.1). If one table serves it, that will not show that a table would serve a population of truly different bodies.

### 7.4 Limits of the review

The review was made in a short period, in English, from openly available copies. Many works were read in the parts relevant to the claims made about them and not from beginning to end; Appendix B records which. Fifteen are cited from an abstract and one from a bibliographic record alone. The search for prior work on the exact combination ran to about ten queries, and it cannot detect practice that studios never published. Work on learning animation appears quickly, and a review completed in December 2026 will be incomplete soon after.

### 7.5 Conflict of interest

The author built both systems and has an interest in their looking well. The safeguards are those of the Statement on Authorship and Method: descriptions checked against code, numbers taken only from records or stored parameters, and gaps named. The two findings least flattering to the systems, that about half the parameters show no sign of learning and that the search undid the designer's own adjustment, came from this checking. They are reasons to hope it was effective, but an independent examination would be worth more.

## Chapter 8 — Conclusion

A game whose characters are built from parts needs movement for bodies that nobody has seen. This paper examined one answer: a kinematic animator with a few meaningful numbers, a score that reads the pose, and an evolution strategy to search the numbers for each body.

The method is not an invention. The optimizer is that of Ros and Hansen (2008), in a lineage that began in 1964. Tuning a gait with it, doing so for several bodies, and regressing from separately optimized solutions to new cases have all been published. What was not found in the literature searched is their use together on a purely kinematic game animator, with an automatic score, over many bodies assembled from parts. That is an unusual application, reported here with its precedents so that nobody need mistake it for more.

As an application it is practical. A hundred pairs of legs received walks, limps and runs in short computations on one desktop computer, with no recorded motion and no physics, and by the system's own test 98 of the 100 walks improved on their hand-made starting points.

The stored parameters teach a more general lesson. All hundred bodies were free to find their own way of walking, and in the main they found the same one: springs as soft as the author's limits allowed, because nothing in the score argued otherwise. When the designer raised the step by a multiplier, the search lowered it again. About half of all the parameters ended no further from where they began than an idle one drifts by chance. The variety visible among the machines was there before learning began. An evolution strategy will not tell its user this. It reports a lower score. One has to look.

Whether separate learning finds anything a single good setting would not, and whether a small table can carry it to bodies never trained, are the questions the second case was built to answer. Its methods, its baselines and the criteria for reading its results are set down here before the results exist. If the single setting does as well as the table, the conclusion will be that these bodies did not need lessons of their own, and this paper will say so.

What can be concluded now is a matter of emphasis. In this form of learning, the learning is the easy part. The animator decides what is possible, the score decides what is good, and the search hands back an exact and literal reading of both.

## References

*Format: APA 7th edition. The level at which each work was verified is recorded in Appendix B. Preprints and gray literature are identified as such. Where a published work was read as a preprint or author copy, the published version is listed and page numbers in the text are those of the copy read. Works known only through a secondary source are cited in the text "as cited in" and are listed in Appendix B, Section B.3, not here.*

Abdolmaleki, A., Price, B., Lau, N., Reis, L. P., & Neumann, G. (2017). Contextual covariance matrix adaptation evolutionary strategies. In *Proceedings of the Twenty-Sixth International Joint Conference on Artificial Intelligence* (pp. 1378–1385). https://doi.org/10.24963/ijcai.2017/191

Akimoto, Y., & Hansen, N. (2020). Diagonal acceleration for covariance matrix adaptation evolution strategies. *Evolutionary Computation, 28*(3), 405–435. https://doi.org/10.1162/evco_a_00260

Amodei, D., Olah, C., Steinhardt, J., Christiano, P., Schulman, J., & Mané, D. (2016). *Concrete problems in AI safety*. arXiv. https://arxiv.org/abs/1606.06565

Babadi, A., Naderi, K., & Hämäläinen, P. (2018). Intelligent middle-level game control. In *2018 IEEE Conference on Computational Intelligence and Games* (pp. 1–8). IEEE. https://doi.org/10.1109/CIG.2018.8490407

Beyer, H.-G., & Schwefel, H.-P. (2002). Evolution strategies: A comprehensive introduction. *Natural Computing, 1*(1), 3–52. https://doi.org/10.1023/A:1015059928466

Chen, T., Murali, A., & Gupta, A. (2018). Hardware conditioned policies for multi-robot transfer learning. In *Advances in Neural Information Processing Systems 31*. https://arxiv.org/abs/1811.09864

Cobbe, K., Klimov, O., Hesse, C., Kim, T., & Schulman, J. (2019). Quantifying generalization in reinforcement learning. In *Proceedings of the 36th International Conference on Machine Learning*. https://arxiv.org/abs/1812.02341

Coros, S., Beaudoin, P., & van de Panne, M. (2010). Generalized biped walking control. *ACM Transactions on Graphics, 29*(4), 1–9. https://doi.org/10.1145/1778765.1781156

Cully, A., Clune, J., Tarapore, D., & Mouret, J.-B. (2015). Robots that can adapt like animals. *Nature, 521*(7553), 503–507. https://doi.org/10.1038/nature14422

da Silva, B. C., Konidaris, G., & Barto, A. G. (2012). Learning parameterized skills. In *Proceedings of the 29th International Conference on Machine Learning*. https://arxiv.org/abs/1206.6398

de Boer, P.-T., Kroese, D. P., Mannor, S., & Rubinstein, R. Y. (2005). A tutorial on the cross-entropy method. *Annals of Operations Research, 134*(1), 19–67. https://doi.org/10.1007/s10479-005-5724-z

Digumarti, K. M., Gehring, C., Coros, S., Hwangbo, J., & Siegwart, R. (2014). Concurrent optimization of mechanical design and locomotion control of a legged robot. In *Mobile Service Robotics* (pp. 315–323). World Scientific. https://doi.org/10.1142/9789814623353_0037

Duan, Y., Chen, X., Houthooft, R., Schulman, J., & Abbeel, P. (2016). Benchmarking deep reinforcement learning for continuous control. In *Proceedings of the 33rd International Conference on Machine Learning*. https://arxiv.org/abs/1604.06778

Gehring, C., Coros, S., Hutter, M., Bloesch, M., Fankhauser, P., Hoepflinger, M. A., & Siegwart, R. (2014). Towards automatic discovery of agile gaits for quadrupedal robots. In *2014 IEEE International Conference on Robotics and Automation* (pp. 4243–4248). IEEE. https://doi.org/10.1109/ICRA.2014.6907476

Geijtenbeek, T., van de Panne, M., & van der Stappen, A. F. (2013). Flexible muscle-based locomotion for bipedal creatures. *ACM Transactions on Graphics, 32*(6), 1–11. https://doi.org/10.1145/2508363.2508399

Godin-Dubois, K., Yaman, A., & Kononova, A. V. (2026). *Benefits of low-cost bio-inspiration in the age of overparametrization*. arXiv. https://arxiv.org/abs/2604.20365

Gupta, A., Fan, L., Ganguli, S., & Fei-Fei, L. (2022). MetaMorph: Learning universal controllers with transformers. In *International Conference on Learning Representations*. https://arxiv.org/abs/2203.11931

Gupta, A., Savarese, S., Ganguli, S., & Fei-Fei, L. (2021). Embodied intelligence via learning and evolution. *Nature Communications, 12*, Article 5721. https://doi.org/10.1038/s41467-021-25874-z

Ha, D. (2019). Reinforcement learning for improving agent design. *Artificial Life, 25*(4), 352–365. https://doi.org/10.1162/artl_a_00301

Hahne, B. (2010). *READMEFIRST: Motionbuilder-friendly BVH conversion release of the Carnegie-Mellon University Graphics Lab motion capture database* (Version 1.1) [Data set documentation]. cgspeed.

Hansen, N. (2016). *The CMA evolution strategy: A tutorial*. arXiv. https://arxiv.org/abs/1604.00772

Hansen, N., & Ostermeier, A. (2001). Completely derandomized self-adaptation in evolution strategies. *Evolutionary Computation, 9*(2), 159–195. https://doi.org/10.1162/106365601750190398

Hecker, C., Raabe, B., Enslow, R. W., DeWeese, J., Maynard, J., & van Prooijen, K. (2008). Real-time motion retargeting to highly varied user-created morphologies. *ACM Transactions on Graphics, 27*(3), 1–11. https://doi.org/10.1145/1360612.1360626

Henderson, P., Islam, R., Bachman, P., Pineau, J., Precup, D., & Meger, D. (2018). Deep reinforcement learning that matters. *Proceedings of the AAAI Conference on Artificial Intelligence, 32*(1). https://doi.org/10.1609/aaai.v32i1.11694

Henshall, G. I., Teahan, W. J., & ap Cenydd, L. (2018). Virtual reality's effect on parameter optimisation for crowd-sourced procedural animation. *The Visual Computer, 34*(9), 1255–1268. https://doi.org/10.1007/s00371-018-1501-2

Hodgins, J. K., & Pollard, N. S. (1997). Adapting simulated behaviors for new characters. In *Proceedings of the 24th Annual Conference on Computer Graphics and Interactive Techniques* (pp. 153–162). ACM. https://doi.org/10.1145/258734.258822

Holden, D. (2022, February 7). *Fitting code driven displacement*. The Orange Duck. https://theorangeduck.com/page/fitting-code-driven-displacement

Holden, D., Komura, T., & Saito, J. (2017). Phase-functioned neural networks for character control. *ACM Transactions on Graphics, 36*(4), Article 42. https://doi.org/10.1145/3072959.3073663

Huang, W., Mordatch, I., & Pathak, D. (2020). One policy to control them all: Shared modular policies for agent-agnostic control. In *Proceedings of the 37th International Conference on Machine Learning*. https://arxiv.org/abs/2007.04976

Johansen, R. S. (2009). *Automated semi-procedural animation for character locomotion* [Master's thesis, Aarhus University].

Kovar, L., Schreiner, J., & Gleicher, M. (2002). Footskate cleanup for motion capture editing. In *Proceedings of the 2002 ACM SIGGRAPH/Eurographics Symposium on Computer Animation* (pp. 97–104). ACM. https://doi.org/10.1145/545261.545277

Lehman, J., Clune, J., Misevic, D., Adami, C., Altenberg, L., Beaulieu, J., Bentley, P. J., Bernard, S., Beslon, G., Bryson, D. M., Cheney, N., Chrabaszcz, P., Cully, A., Doncieux, S., Dyer, F. C., Ellefsen, K. O., Feldt, R., Fischer, S., Forrest, S., … Yosinski, J. (2020). The surprising creativity of digital evolution: A collection of anecdotes from the evolutionary computation and artificial life research communities. *Artificial Life, 26*(2), 274–306. https://doi.org/10.1162/artl_a_00319

Mania, H., Guy, A., & Recht, B. (2018). *Simple random search provides a competitive approach to reinforcement learning*. arXiv. https://arxiv.org/abs/1803.07055

Mertan, A., & Cheney, N. (2024). Towards multi-morphology controllers with diversity and knowledge distillation. In *Proceedings of the Genetic and Evolutionary Computation Conference* (pp. 367–376). ACM. https://doi.org/10.1145/3638529.3654013

Milano, N., & Nolfi, S. (2022). Qualitative differences between evolutionary strategies and reinforcement learning methods for control of autonomous agents. *Evolutionary Intelligence, 17*(2), 1185–1195. https://doi.org/10.1007/s12065-022-00801-3

Mouret, J.-B., & Clune, J. (2015). *Illuminating search spaces by mapping elites*. arXiv. https://arxiv.org/abs/1504.04909

Müller, N., & Glasmachers, T. (2018). Challenges in high-dimensional reinforcement learning with evolution strategies. In *Parallel Problem Solving from Nature – PPSN XV* (Lecture Notes in Computer Science, pp. 411–423). Springer. https://doi.org/10.1007/978-3-319-99259-4_33

Pagliuca, P., Milano, N., & Nolfi, S. (2020). Efficacy of modern neuro-evolutionary strategies for continuous control optimization. *Frontiers in Robotics and AI, 7*, Article 98. https://doi.org/10.3389/frobt.2020.00098

Passault, G., Rouxel, Q., Fabre, R., N'Guyen, S., & Ly, O. (2016). Optimizing morphology and locomotion on a corpus of parametric legged robots. In *Biomimetic and Biohybrid Systems* (Lecture Notes in Computer Science, pp. 227–238). Springer. https://doi.org/10.1007/978-3-319-42417-0_21

Peng, X. B., Abbeel, P., Levine, S., & van de Panne, M. (2018). DeepMimic: Example-guided deep reinforcement learning of physics-based character skills. *ACM Transactions on Graphics, 37*(4), Article 143. https://doi.org/10.1145/3197517.3201311

Queißer, J. F., & Steil, J. J. (2018). Bootstrapping of parameterized skills through hybrid optimization in task and policy spaces. *Frontiers in Robotics and AI, 5*, Article 49. https://doi.org/10.3389/frobt.2018.00049

Ros, R., & Hansen, N. (2008). A simple modification in CMA-ES achieving linear time and space complexity. In *Parallel Problem Solving from Nature – PPSN X* (Lecture Notes in Computer Science, pp. 296–305). Springer. https://doi.org/10.1007/978-3-540-87700-4_30

Salimans, T., Ho, J., Chen, X., Sidor, S., & Sutskever, I. (2017). *Evolution strategies as a scalable alternative to reinforcement learning*. arXiv. https://arxiv.org/abs/1703.03864

Sims, K. (1994). Evolving virtual creatures. In *Proceedings of the 21st Annual Conference on Computer Graphics and Interactive Techniques* (pp. 15–22). ACM. https://doi.org/10.1145/192161.192167

Starke, S., Zhao, Y., Zinno, F., & Komura, T. (2021). Neural animation layering for synthesizing martial arts movements. *ACM Transactions on Graphics, 40*(4), 1–16. https://doi.org/10.1145/3450626.3459881

Stulp, F., & Sigaud, O. (2012). Path integral policy improvement with covariance matrix adaptation. In *Proceedings of the 29th International Conference on Machine Learning*. https://arxiv.org/abs/1206.4621

Such, F. P., Madhavan, V., Conti, E., Lehman, J., Stanley, K. O., & Clune, J. (2017). *Deep neuroevolution: Genetic algorithms are a competitive alternative for training deep neural networks for reinforcement learning*. arXiv. https://arxiv.org/abs/1712.06567

Suh, H. J. T., Simchowitz, M., Zhang, K., & Tedrake, R. (2022). Do differentiable simulators give better policy gradients? In *Proceedings of the 39th International Conference on Machine Learning*. https://arxiv.org/abs/2202.00817

Suim Chagas, F., López-Flores, M. M., Peregrino de Farias, L. D., & Ferreira Rosa, P. F. (2025). Automated evolutionary gait tuning for humanoid robots using inverse kinematics and genetic algorithms. *Automation, 6*(4), Article 80. https://doi.org/10.3390/automation6040080

Szita, I., & Lőrincz, A. (2006). Learning Tetris using the noisy cross-entropy method. *Neural Computation, 18*(12), 2936–2941. https://doi.org/10.1162/neco.2006.18.12.2936

Tobin, J., Fong, R., Ray, A., Schneider, J., Zaremba, W., & Abbeel, P. (2017). Domain randomization for transferring deep neural networks from simulation to the real world. In *2017 IEEE/RSJ International Conference on Intelligent Robots and Systems* (pp. 23–30). IEEE. https://doi.org/10.1109/IROS.2017.8202133

Wang, J. M., Fleet, D. J., & Hertzmann, A. (2009). Optimizing walking controllers. *ACM Transactions on Graphics, 28*(5), 1–8. https://doi.org/10.1145/1618452.1618514

Wang, J. M., Fleet, D. J., & Hertzmann, A. (2010). Optimizing walking controllers for uncertain inputs and environments. *ACM Transactions on Graphics, 29*(4), 1–8. https://doi.org/10.1145/1778765.1778810

Wang, Z., Benes, B., Qureshi, A. H., & Mousas, C. (2022). *Co-design of embodied neural intelligence via constrained evolution*. arXiv. https://arxiv.org/abs/2205.10688

Wen, J., Shi, Q., LiKamWa, R., & Turaga, P. (2026). *Learning martial arts motion skills for animating opponents in VR sparring games*. arXiv. https://arxiv.org/abs/2611.23825

Won, J., & Lee, J. (2019). Learning body shape variation in physics-based characters. *ACM Transactions on Graphics, 38*(6), Article 207. https://doi.org/10.1145/3355089.3356499

Won, J., Gopinath, D., & Hodgins, J. (2021). Control strategies for physically simulated characters performing two-player competitive sports. *ACM Transactions on Graphics, 40*(4), Article 146. https://doi.org/10.1145/3450626.3459761

Wong, A., de Nobel, J., Bäck, T., Plaat, A., & Kononova, A. V. (2026). Solving deep reinforcement learning tasks with evolution strategies and linear policy networks. *ACM Transactions on Evolutionary Learning and Optimization*. Advance online publication. https://doi.org/10.1145/3831362

Xu, J., Makoviychuk, V., Narang, Y., Ramos, F., Matusik, W., Garg, A., & Macklin, M. (2022). Accelerated policy learning with parallel differentiable simulation. In *International Conference on Learning Representations*. https://arxiv.org/abs/2204.07137

Yin, K., Loken, K., & van de Panne, M. (2007). SIMBICON: Simple biped locomotion control. *ACM Transactions on Graphics, 26*(3), Article 105. https://doi.org/10.1145/1276377.1276509

## Appendix A — Data Availability

Chapters 1 to 8 describe the two systems by what they do. This appendix says what a reader can check for themselves and what they cannot. Nothing here is part of the argument.

### A.1 The two systems

Both systems belong to unreleased games by the author. Their source code is not part of this paper's repository, so a reader cannot check the descriptions in Chapters 3 to 5 against it. The author made that check. The descriptions are of both systems as they stood on 30 December 2026. The learned walks and limps of the first case were last trained on 29 December 2026.

### A.2 The first case (Chapter 4)

The style and learned vectors of all 100 leg sets are in `analysis/walk-style-and-learned.csv` of this paper's repository. The vectors stored after each of the four trainings are in `analysis/walk-training-history.csv`. An earlier training of only the first 24 leg sets is not used. Leg sets are numbered, and a number means the same set in both files. The script `analysis/walk_parameters.py` computes Tables 4.3 to 4.5 and the other figures of Sections 4.8.1 to 4.8.3 from the two files. The figures of Section 4.8.4 come from stored parameters that are not included.

### A.3 The second case (Chapter 5)

The second case had not been trained at full scale on the date above. The data behind its results will be named here when they are reported.

### A.4 Motion capture

Recordings 13_17, 13_18, 14_01, 14_02 and 14_03 of the Carnegie Mellon University Graphics Lab Motion Capture Database, in the conversion of Hahne (2010). The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.

### A.5 Sources read

The research notes are in `references/research-notes/`, and the list of works still to obtain is `references/UNRETRIEVED.md`.

## Appendix B — Source Verification Ledger

This paper follows a strict rule: no source is cited as if it had been checked unless it was. This appendix records the level at which each of the 60 works in the reference list was verified, so that a reader can see how much weight each citation bears. The research notes, with what each source establishes and where it is used, are kept with the manuscript.

**Levels.**

- **Full text read.** The work itself was opened, and the cited content was checked against the parts named in brackets. Unless the brackets say otherwise, the rest of the work was not read.
- **Abstract or publisher page read.** Only the abstract, and in some cases a part of the introduction, was read. Claims attributed to these works are confined to what that establishes.
- **Record located.** The bibliographic record was confirmed but the content was not read.

DOIs were checked against the publisher's record at Crossref. Page numbers are those of the copy read.

### B.1 Full text read (in the parts named): 44

- Abdolmaleki et al. (2017) [abstract, Sections 1 and 2]
- Amodei et al. (2016) [abstract, introduction]
- Babadi et al. (2018) [abstract, introduction and low-level controller]
- Beyer and Schwefel (2002) [history, pp. 4–6]
- Cobbe et al. (2019) [abstract, Sections 1 to 3]
- Coros et al. (2010) [abstract, introduction]
- Cully et al. (2015) [main text, arXiv copy pp. 1–6]
- da Silva et al. (2012) [abstract, Sections 1 to 3]
- de Boer et al. (2005) [algorithm and Remark 3.3 on smoothed updating (copy p. 16)]
- Duan et al. (2016) [abstract, algorithm descriptions, Section 6 and Table 1]
- Gehring et al. (2014) [Section IV on the search, results figures]
- Geijtenbeek et al. (2013) [Sections 5 and 6, Table 4]
- Godin-Dubois et al. (2026) [abstract, contributions, setup and results summary]
- Gupta et al. (2022) [abstract, introduction, Section 5]
- Hahne (2010) [whole file]
- Hansen (2016) [pp. 5–24, Appendix A, Section B.5]
- Hansen and Ostermeier (2001) [abstract, introduction and algorithm]
- Hecker et al. (2008) [abstract, Sections 1, 2, 4.2 and 5]
- Henderson et al. (2018) [introduction and experimental analysis]
- Henshall et al. (2018) [abstract, Sections 2 and 3]
- Holden (2022) [opening sections of the web article]
- Holden et al. (2017) [abstract and introduction]
- Johansen (2009) [abstract (p. 2), Section 1.3, Chapter 8 in part]
- Kovar et al. (2002) [abstract and introduction]
- Lehman et al. (2020) [preprint pp. 6–7, arXiv 1803.03453]
- Mania et al. (2018) [abstract and introduction]
- Mertan and Cheney (2024) [abstract, introduction, discussion and conclusion]
- Müller and Glasmachers (2018) [abstract and introduction]
- Pagliuca et al. (2020) [abstract, introduction]
- Passault et al. (2016) [introduction, Sections 5 and 6, author copy]
- Peng et al. (2018) [abstract, Section 10]
- Queißer and Steil (2018) [abstract, introduction, Section 3]
- Ros and Hansen (2008) [whole paper, author copy]
- Salimans et al. (2017) [abstract, introduction, Section 2, Table 1]
- Sims (1994) [introduction]
- Stulp and Sigaud (2012) [abstract, introduction and Section 2]
- Such et al. (2017) [abstract and introduction]
- Suh et al. (2022) [abstract and introduction]
- Suim Chagas et al. (2025) [abstract and introduction]
- Wang et al. (2009) [whole paper, author copy]
- Wang et al. (2010) [abstract, Sections 1 to 3]
- Won and Lee (2019) [abstract, results and discussion]
- Won et al. (2021) [abstract, introduction]
- Yin et al. (2007) [Sections 2 to 4]

### B.2 Abstract or publisher page read: 15

- Akimoto and Hansen (2020) [arXiv copy]
- Chen et al. (2018) [abstract]
- Digumarti et al. (2014) [abstract, author copy]
- Gupta et al. (2021) [abstract of the preprint, arXiv 2102.02202]
- Ha (2019) [abstract of the preprint, arXiv 1810.03779]
- Hodgins and Pollard (1997) [abstract, ACM SIGGRAPH History Archives]
- Huang et al. (2020) [abstract]
- Milano and Nolfi (2022) [abstract of the preprint, arXiv 2205.07592]
- Mouret and Clune (2015) [abstract]
- Szita and Lőrincz (2006) [abstract, in the Crossref record]
- Tobin et al. (2017) [abstract of the preprint, arXiv 1703.06907]
- Wang et al. (2022) [abstract]
- Wen et al. (2026) [abstract]
- Wong et al. (2026) [abstract of the preprint, arXiv 2402.06912]
- Xu et al. (2022) [abstract and part of the introduction]

### B.3 Record located: 1, and works cited through another

- Starke et al. (2021) [Crossref record]
- Rechenberg (1973), *Evolutionsstrategie*, and Schwefel (1975), doctoral dissertation, Technical University of Berlin: not opened; cited in Section 2.1 as cited in Beyer and Schwefel (2002).

### B.4 Corrections made to the working draft

1. The working brief described the first case as trained throughout by separable CMA-ES. The code shows that only the walk was; the limp, the run and the arms used a cross-entropy variant (Sections 3.4 and 4.6).
2. The walk's test courses were described as unseen by training. They were, but they also chose which walks to keep. The text states the selection bias (Section 4.7).
3. Speeds and steadiness ratings of the leg sets were available but were measured before the walks were last retrained. They are not reported.
4. The motion capture sample was described as 122 punches. Nine were excluded from the medians by the speed threshold; 113 were used, and 100 of these are by one performer (Section 5.4).
5. The targets of the boxing score were described as the medians of the recordings. The recount agrees for most and differs by about 8 to 11 degrees for four of them (Section 5.4).
6. The recovery target was described as measured. The recordings measure the return of the hand and the score measures the return of the chest, so the figure is a judgment (Section 5.5).
7. A quotation from Hecker et al. (2008) in an early draft did not match the source and was replaced by the exact words of its abstract (Section 1.1).
8. A paraphrase of Abdolmaleki et al. (2017) had been set in quotation marks. It is now a paraphrase, and the words quoted are the source's (Section 2.7).
9. An early draft named a third participant in the first experiments at Berlin. The source consulted did not establish it, and the name was removed (Section 2.1).
10. An early draft explained the fall in step height as a preference of the score that a designer then corrected. The vectors stored by the earlier trainings show the reverse order: the step fell when the legs were thickened, the designer raised it by a multiplier, and the search cancelled the multiplier (Section 4.8.2).
11. An early draft used Width as an idle parameter throughout. It was idle only in the last training. Hock, idle in human legs in every training, is now the main yardstick (Section 4.8.3).

### B.5 Checks closed

1. **Prior work on the exact combination.** About ten searches on 30 December 2026 found none (Section 2.9). The result is reported as weak evidence.
2. **The description of the first case** was checked against the source code of the version recorded in Appendix A, including the constants of both searches and every weight of the score.
3. **The description of the second case** was checked against its source code as it stood on 30 December 2026. That code may still change, and the check must be repeated when results are reported.

### B.6 Items open

1. The results of the second case (Section 5.9).
2. The four differences between the boxing targets and the recount (Section 5.4).
3. Starke et al. (2021) and Hodgins and Pollard (1997) should be read in full, through a library.
4. The Carnegie Mellon motion capture site did not respond when tried, so the library's own description of subjects 13 and 14 was not seen.
