# Chapter 5: The Second Case: Boxers of Mixed Parts

*The results of this chapter are not yet available. Its methods are complete. Every table that awaits measurement says so, and no figure in it is estimated.*

## 5.1 The bodies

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

## 5.2 The animator

The boxer is kinematic, as the walker is. The path of the fist, its duration (0.13 s for a straight punch or a punch to the body, 0.16 s for an uppercut, 0.17 s for a hook) and its point of arrival are fixed by the rules of the game and are not learned. A player must be able to read a punch and rely on it. What is learned is how the rest of the body goes with it.

Six quantities describe the rest of the body: the turn of the hips, the turn of the chest, forward lean, sideways dip, the placing of weight between the feet, and the sinking of the hips. Each is led from where it is to where it is wanted by a critically damped spring. With target $u$, position $q$, velocity $\dot q$, rate $\omega$ and time step $\tau$, the step is computed exactly:

$$q' = u + \big(q - u + (\dot q + \omega (q - u))\tau\big) e^{-\omega \tau}, \qquad \dot q' = \big(\dot q - \omega (\dot q + \omega (q - u))\tau\big) e^{-\omega \tau}$$

Because the solution is exact while the target holds still, movement does not depend on the frame rate except through the moment at which a target changes. Devices of this sort are common in games (Holden, 2022).

A punch has three phases. In the **load** the six quantities are led to one set of targets while the fist is drawn back. In the **throw** they are led to a second set, but not all at once: hips and weight start a certain time before the fist, and the chest starts a different time before it. In the **return** they go back to the stance. The feet stay planted and pivot with the hips. The legs and arms are then solved by inverse kinematics.

## 5.3 The parameters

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

## 5.4 The evidence behind the score: five recordings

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

## 5.5 The score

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

## 5.6 Training

**Separate lessons.** Each body starts from the same hand-made vector, the closest equivalent of how the robots moved before. For each of the nine skills it runs the search of Section 3.3 with a starting step of 0.15, 12 tries per round for a punch and 9 for the stance. One round of all nine skills is therefore 105 trials. The best vector ever tried is kept.

**One table.** The vectors learned by all training bodies are regressed on the bodies' traits, giving a table of 135 rows and 9 columns, or 1,215 numbers. The rows of each skill are then tuned together by a further search, 144 numbers at a time for a punch and 63 for the stance, each try scored on 48 training bodies drawn afresh every round.

The two stages follow Section 3.7, and their closest published relatives are Queißer and Steil (2018), Mertan and Cheney (2024) and, for the criticism that direct learning of the map is more efficient, Abdolmaleki et al. (2017).

## 5.7 Evaluation

The test uses 1,000 bodies whose seeds lie outside the training range, under the six conditions of Section 3.8. The hand-made vector, the single common setting and the two tables are tested on all 1,000. Separate lessons and blind guessing are expensive and are run on the first 200, with 120 rounds, which is 1,440 tries per punch, and the same number of guesses. Comparisons that involve them must be made on those 200 bodies only.

Four questions are put to the results, and what would count as an answer is fixed here in advance.

1. **Did anything learn?** Separate lessons must beat both the hand-made start and blind guessing.
2. **Did bodies need different movement?** The tuned table must beat the single common setting. The two are compared body by body, reporting the median difference and the share of bodies the table serves better. If the difference is small in comparison with the remaining distance to separate lessons, the answer is no for this population.
3. **What does the table cost?** The difference between the tuned table and separate lessons is the price of computing a movement instead of searching for it.
4. **Is the worst case acceptable?** In a game, one ridiculous robot is remembered. The 95th percentile and the worst body are reported beside the mean.

## 5.8 Pilot

The search was first tried on three bodies to see whether it worked at all. Each learned the eight punches in 150 rounds of 12 tries. Scores that began between about 36 and 105 with the hand-made vector fell to between about 1.4 and 19. The whole pilot was 43,200 punches and took 10.9 s on one processor core, or about a quarter of a millisecond for each.

Three bodies establish only that the search runs, is fast and lowers the score. They say nothing about a population. The upper end of the final range, 19, shows that for at least one punch on one body a substantial fault remained after 1,800 tries, and the full study should report which term that was. The pilot also shows that the hand-made start is a weak opponent. Its score is dominated by not resembling a target it was never meant to resemble, so improvement over it is nearly guaranteed. This is why the other baselines are needed.

## 5.9 Results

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
