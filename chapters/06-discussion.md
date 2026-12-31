# Chapter 6: Discussion

## 6.1 Is this a new form of learning?

No. The answer to the first half of RQ1 is that every component has a published precedent, many of them more than a decade old, and that a reader familiar with the optimization of simulated characters would recognize the first case as a relative of Wang et al. (2009) with the physics taken out, and the second as a relative of Queißer and Steil (2018) with bodies in place of tasks. A person who arrived at the method independently would have arrived at a well-travelled place.

The second half of the question asks what is unusual. Three things are, in decreasing order of confidence.

**The object being tuned is a kinematic game animator.** Nearly all the precedents tune a controller inside a simulator. Among the works read, two tune something kinematic: Henshall et al. (2018), with human raters and one species of creature, and Suim Chagas et al. (2025), with a robot's gait model that is then judged on a robot. Replacing physics by a written score, and people by the same score, makes trials cheap enough to give each of a hundred bodies its own search in minutes.

**The bodies come from an assembly kit.** Precedents with many bodies are concerned with controlling robots or simulated creatures. In a game with interchangeable parts the need is different. The bodies are given, they are not to be improved, and each should move *like itself*.

**The target of the second case is a small set of measured timings.** Learning systems that use motion capture usually imitate whole clips. Here recordings supply eight numbers for each punch, two of them common to all. That discards nearly all the information in the data. In return, the target can be asked of a body with quite different proportions, with no retargeting, and it can be read and argued with by a person who knows boxing.

These are unusual in combination, as far as the search reported in Section 2.9 could tell. The word for that is application.

## 6.2 Why it works, where it works

Four conditions make this an easy optimization problem, and they can be used to judge in advance whether another one would suit.

1. **Few parameters,** each with a meaning and a sensible range.
2. **A starting point that already works.** Most difficulty in learning to walk lies in getting from falling to not falling. Here that part is done by the programmer.
3. **Cheap trials,** so that wasting most of them does not matter.
4. **A score that can rank two attempts reliably.** Only the ranking is used.

The corollary is unflattering but should be stated. The programmer, not the search, teaches these bodies to walk. The animator knows to plant a foot, to look for a foothold, to keep the knee under the hip and to clear a stair. What the search supplies is *manner*, the last tenth of the work, which happens to be the part most tedious to do a hundred times. To say that the machines "learned to walk" is fair in the sense in which a person who already walks learns to march.

## 6.3 The score is the design

Both cases put the difficulty in the same place. A simulator supplies constraints whether or not anybody thought of them. A kinematic animator supplies those that were programmed, and the score those that were written down. Everything else is unconstrained and will be used.

Chapter 4 found the search pressing one parameter to the edge of its range, where the score left it unpriced, and cancelling another that a designer had raised on purpose. Neither was found by looking at the score, which improved, nor by a failure, since none occurred. They were found by reading the parameters. This suggests a routine that costs almost nothing and that the paper recommends to anyone using such a method:

- **List the parameters at their bounds after every training run.** Each is a question to the author: is the range wrong, or is the score missing a term?
- **Test the direction of each parameter across bodies.** If all bodies moved the same way, the change is a property of the score. Move the default instead of learning it again for every body.
- **Include a parameter that does nothing.** Its movement is the size of the noise.
- **Put the designer's wishes in the score or the style, not after the search.** A search that runs through a later adjustment will work against it.
- **Report terms, not only totals.** A total that falls because jerk fell, while the feet dragged, is not an improvement most viewers would recognize.

The idle parameter is the least familiar of these, and in the first case it was an accident. It is also the most informative. Without it, the 98 vectors look like 98 individual solutions. With it, about half of their parameters show nothing beyond the style they started from and some noise.

A more ambitious remedy is to learn the score as well, from people's preferences among pairs of animations. Henshall et al. (2018) used people directly as the score. A hybrid would use the written score for the many trials and people for the few comparisons that calibrate its weights.

## 6.4 The case against learning for each body

The reader should weigh four arguments against the approach, none of which this paper can yet refute.

**A good rule may be enough.** Coros et al. (2010) needed no tuning for each character even in simulation. The nondimensional units of the first case already do part of this work, and the uniformity of its learned changes suggests that a single revised default would have captured most of the gain.

**One common setting may be enough.** The first case did not test it. The second will, on a population whose limbs vary by only a few percent.

**Sharing may be better than separating.** Learning each body alone wastes what bodies have in common. Abdolmaleki et al. (2017) made this argument, and it is a strong one: a table could be learned directly from the start, with no separate stage. The defence of the two-stage plan is practical. Separate lessons run in parallel without coordination, they provide the upper bound against which the table is judged, and each can be watched by a player as one robot practising. Whether they also make the final table better than direct learning would is not tested by the planned comparison. It could be, by tuning a second table from the hand-made start with the same total number of trials.

**Recorded motion may simply look better.** Holden et al. (2017) and Peng et al. (2018) set a standard of naturalness that neither case here has been compared with. Where bodies are few and recordings exist, they are the better choice.

What can be said for learning in this manner is that it asks for no recordings of walking, no graphics processor and no network in the game; that its result is a page of numbers a designer can read and change; and that when a body changes it can be repeated in minutes. These are engineering virtues. They are real, and they are not evidence of quality.

## 6.5 A separable search on a coupled problem

Both cases use the diagonal form of covariance adaptation at sizes where the full form is affordable. If parameters interact, as stride and hip height must, the diagonal form follows a slanted valley in small steps. The learned walks were trained for a fixed time and may not have converged, and the round counts that would tell were not kept. The comparison is cheap: the same budget, the same bodies, four searches (separable, full, cross-entropy, random), several seeds each. Its result would matter little to the games. It would tell others what to use.
