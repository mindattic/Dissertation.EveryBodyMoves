# Chapter 1: Introduction

## 1.1 The problem of too many bodies

A character in a game is usually animated for the body it has. An animator poses a skeleton, or an actor is recorded and the recording is fitted to it, and the result belongs to that skeleton. The arrangement breaks when the player, or a random generator, assembles the character from parts. A few dozen interchangeable legs, torsos and arms give more combinations than could be animated by hand, and most of them will not exist until somebody builds them.

The problem has been met before. *Spore*, a game in which players designed creatures of nearly arbitrary shape, had to animate "characters whose morphologies are unknown at the time the animation is created" (Hecker et al., 2008, p. 1), and its developers answered with a system for authoring motion in a form independent of the body, a purpose-built inverse kinematics solver and a gait synthesizer (pp. 1–2, 6). Johansen (2009, p. 2) described a system that adjusts example motions by inverse kinematics so that feet step correctly on uneven ground, for characters with any number of legs. Neither learned anything from trial. Both show that a well-built procedural animator can go a long way on arbitrary bodies with no search at all, and that fact should be kept in view through what follows.

What a procedural animator leaves behind is parameters. How long is a step in proportion to the leg? How high does the foot rise? How far before the fist do the hips turn? A single set of answers makes every body move alike. Separate answers for each body have to come from somewhere. They can be set by hand, one body at a time; they can be computed from a rule; or they can be searched for.

## 1.2 The approach

This paper studies the third choice in a particular form. It has three parts.

1. **An animator with few numbers.** A program that moves a body directly, without simulating forces, and whose manner is governed by a vector of between 6 and 18 numbers for each skill.
2. **A score read from the pose.** A function that watches the finished movement, measures faults an eye would notice (a foot that slides, a knee that snaps, hips that turn after the fist instead of before it), and returns one number.
3. **An evolution strategy.** A search that tries a dozen or so variations of the vector in each round, ranks them by score, and moves its next guesses toward the better ones.

A round takes no gradient, no neural network and no physics engine. Nothing the search finds needs to run in the game: what is shipped is the animator and a vector for each body, or one small table that computes the vector from the body.

Two systems have been built this way. In the first, 100 pairs of mechanical legs learned to walk, limp and run over random ground. In the second, boxing robots assembled from random parts learn how the whole body should go with a punch, against measurements taken from motion capture of boxers, and one table is then fitted to serve every body the parts can make. The first is finished and in use. The second is being measured as this draft is written.

## 1.3 What is claimed, and what is not

The author did not invent this form of learning and does not claim to have done so. Evolution strategies date from the 1960s (Beyer & Schwefel, 2002, pp. 4–6). The particular strategy used here was published by Ros and Hansen (2008). Its use to tune a walking character was published by Wang et al. (2009), who also optimized it separately for bodies of different shape (p. 6), as did Geijtenbeek et al. (2013). The two-stage recipe of the second case, optimize many instances separately and then regress from the instance's description to its parameters, was described by da Silva et al. (2012), and with this very family of optimizer and ridge regression by Queißer and Steil (2018).

The question worth asking is therefore not whether the method is new but whether it is a good one for this job, what exactly is unusual in this use of it, and where it goes wrong. The paper argues four points.

- **The method is a sensible fit for kinematic animation, for reasons that can be stated in advance.** The search space is small, a usable starting point always exists, one trial is cheap, and the score is discontinuous. These are conditions under which the literature reports derivative-free search doing well (Section 2.5). Where they fail, so does the case for the method.
- **What is unusual is the combination.** Precedents almost all use physical simulation, where the difficulty is to keep the character from falling. Removing the physics removes that difficulty, and with it the safeguard: a kinematic body will do anything it is told. The burden shifts from the controller to the score.
- **The search finds what the score says, not what its author meant.** The first case shows this in its own stored parameters, down to a change its designer made that the search undid (Section 4.8).
- **Whether separate learning for each body is worth its cost, compared with one good setting or one rule, is an empirical question that this kind of work usually leaves open.** The first case leaves it open. The second is designed to answer it (Section 5.7), and its answer is not yet known.

## 1.4 Research questions

- **RQ1.** What is the relation of this method to earlier work, and what, if anything, about its use here is new?
- **RQ2.** When each of many bodies learns separately by this method, what does the learning change relative to a hand-specified style, and do the changes reflect the bodies or the score?
- **RQ3.** Can what separately trained bodies learned be compressed into a small map from body traits to movement that serves bodies never trained, and how much is lost by comparison with training each one?
- **RQ4.** What are the characteristic failures of the method, and how can they be detected?

RQ1 is answered in Chapters 2 and 6. RQ2 is answered in part, from stored parameters, in Chapter 4. RQ3 is the subject of Chapter 5, whose results are outstanding. RQ4 is taken up in Chapters 4, 6 and 7.

## 1.5 Research method

The paper combines a literature review, a description of two systems checked against their source code, and an analysis of the parameters the first system stored. The review searched for work in five areas: evolution strategies and their variants; their comparison with reinforcement learning; optimization of simulated and kinematic character movement; control shared among many bodies; and failures of objective functions and of evaluation. For each area it looked deliberately for evidence against the approach. A further set of about ten searches looked for the specific combination used here; Section 2.9 reports what they found and what their silence is worth.

No system was run or retrained for this paper. Numbers about the first case come from the record of its training or were computed from its stored parameter vectors. For the second case the paper gives methods, a three-body pilot labelled as a pilot, and empty tables that state exactly what is to be measured.

## 1.6 Outline

Chapter 2 reviews the literature. Chapter 3 states the method formally. Chapter 4 presents the walking case and Chapter 5 the boxing case. Chapter 6 discusses what the two show together and what is unusual about them. Chapter 7 sets out limitations and Chapter 8 concludes. Appendix A lists where every described behaviour can be checked. Appendix B records how far each source was read.
