# Chapter 4: The First Case: A Hundred Pairs of Legs

## 4.1 The bodies

The first system animates two-legged walking machines in a war game. A machine's legs are one interchangeable unit among several, and there are 100 of them. Fifty bend at the knee as people do. Fifty are bird-legged, with a high ankle, or hock, that bends the other way and adds a bone. Twenty-four were specified bone by bone. The other 76 were each generated from a single row of traits, among them leg length, build, temper, share of the thigh, stance, crouch and lift, which a common rule turns into bone lengths and an initial manner of walking. The machines they carry weigh between 2.1 and 18.0 tonnes, with a median of 6.35. The legs' reach from hip to ground runs from 1.70 to 4.22 m, with a median of 2.79 m.

## 4.2 The animator

The walker is kinematic. Nothing in it is simulated that could fall over. Its order of work is the reverse of a physical walker's: feet lead and the body follows.

1. **A step is chosen before the foot lifts.** Up to 80 places are tried around the one wished for, with 15 points of height sampled under each. Bare edges, tilt, height and reach decide. If no place will do, the machine stops.
2. **A planted foot does not move.** It may roll about its toe or its heel, and the edge it rolls on stays where it is.
3. **The swinging foot clears what is under it,** rising before it advances when a step is near.
4. **The pelvis is carried between the two feet** along smooth curves. It drops before a leg would be overstretched.
5. **The joints are solved from pelvis and feet,** and everything above the pelvis rides on damped springs.

The system advances in ticks of 1/120 s and is deterministic for a given course. Because step 2 holds by construction, foot sliding, the fault singled out in Section 2.8, can arise only where the solver cannot reach.

## 4.3 The eighteen numbers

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

## 4.4 The score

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

## 4.5 Training

Each leg set was trained separately by the search of Section 3.3, starting from its current walk. Every round draws four courses from a cycle of 400 and tries all 14 variations on the same four, so that candidates are compared on equal ground, and the ground changes each round so that no course is learned by heart. The run was limited by time and not by rounds: the documented setting is 540 seconds for all 100 leg sets on half of a desktop computer's processor cores. The number of rounds each received was printed but not kept, and it would differ on another machine.

Afterwards the learned walk and the style were both scored on 12 further courses, numbered far outside the training cycle. The learned walk was kept only where its mean total was lower.

## 4.6 Limps, runs, arms and the overlay

Three further skills were learned with the second search (Section 3.4).

- **The limp**: nine numbers, such as how briefly the hurt leg carries the body, how short a step the good leg dares and how far the body tilts. It was learned on the left leg and mirrored for the right. Its score adds penalties for standing on the bad leg more than 30% of single-support time and for being too even, so that the limp must look like one.
- **The run**: six multipliers on a run set by hand. Its score asks for a set share of the time off the ground, which falls with weight from 22% of the run toward none, and for a gain in speed over the walk that is largest for the light.
- **The arms**: thirteen numbers for each of 100 arms, each tried on a light, a middling and a heavy body.

One more layer complicates the reading of all results. After the walk was first trained, a hand-set **overlay** was added to make the machines look heavier. It multiplies the learned numbers before they are used: lift by 1.3, stride by 1.18, toe and heel angle by 1.4, roll by 0.1, and so on. The final training ran *through* the overlay, so the search was tuning numbers whose effect had already been altered. Three consequences were found by reading the code:

- Width had no effect at all in the final training, because the overlay replaces it.
- Roll has a tenth of its nominal effect.
- For all 48 human-kneed sets with a learned walk, the multiplied Stand reaches its ceiling, so that differences in it no longer show.

The first was not intended, and turns out to be useful (Section 4.8.3).

## 4.7 What was recorded

The first case was built for a game and not for a study, and its records are thin. They support the following and no more.

**The walk.** Of 100 leg sets, 98 had a lower mean score with the learned walk than with the style on the 12 test courses, and kept it. Two kept their style. The size of the improvement was printed at the time and not stored. It is not given here.

This figure has a selection bias, and also a bias the other way. The same 12 courses decided which walk to keep and supply the evidence that the kept walk is better, so some of the 98 may owe their win to those courses. The proper test would use a third set. Against that, the total includes Stray, which is zero for the style by definition and cost the learned walks a median of 0.55, so each win was achieved while carrying a handicap. With 98 wins of 100 the direction is not in doubt. Its size is.

**The run.** The record states that the run was learned for all 100 leg sets on open and rough ground; that by an automatic check none ran badly; that they were 27 to 63% faster than at a walk; and that they spent 3 to 19% of the time in the air, depending on weight. The check had three parts: finishing courses the walk finishes, sliding and sinking no more than a set margin beyond the walk, and being at least 10% faster. It was made on six courses not used in training. All of these are properties the score asked for. A hand-set run existed, and the comparison with it was printed but not recorded, so the record does not show that learning improved on the hand.

**The limp and the arms.** All 100 of each are in use. No outcome figures were recorded.

**Repetition.** The full set of walks was trained four times as the legs' shapes and the overlay changed, and one further round of retraining was reverted. A search tied so closely to a body has to be repeated whenever the body changes.

## 4.8 What the learning changed

The stored parameters say more than the stored outcomes. For the 98 learned walks the style vector and the learned vector are both available, and so are the vectors left by each earlier training. The following analysis was made for this paper.

### 4.8.1 The common direction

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

### 4.8.2 Whose preference is this?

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

### 4.8.3 What an idle parameter does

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

### 4.8.4 The limp and the run

The learned limps also moved together. The duration of the hurt leg's own step rose from its starting 1.25 in all 100 leg sets, to a median of 1.61. The good leg's hurried step shortened in 95, from 0.55 to a median of 0.43. No parameter ended at a bound.

The run gives the one case where learned values visibly track the body. The multiplier for time in the air falls with mass, with a rank correlation of −0.88: a median of 0.83 for machines of up to 6 tonnes, 0.60 between 6 and 9, and 0.39 above. The other five multipliers show no such relation (rank correlations between −0.08 and 0.26). But the score asked for exactly this, by a formula in which the wanted share of flight falls with mass. The search complied with an instruction. It did not discover that heavy machines should stay near the ground.

## 4.9 What the first case shows

The method worked in the sense that mattered to its user. In minutes, on one computer, with no recorded motion, a hundred bodies received walks that the system's own measure preferred to hand-made ones in 98 cases, that cross stairs and rubble, and that are used in a game.

It also shows the method's limits. The evidence is an internal score, not a viewer's judgment. No baseline was kept beyond the starting point: whether one common vector would have done as well was never tested, and Table 4.5 suggests it might nearly have. The search leaned on what the score left unpriced, and quietly undid a change its designer had made on purpose. The second case was designed with these gaps in view.
