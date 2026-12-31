# Chapter 3: The Method

This chapter states the method once, in terms that cover both cases. Chapters 4 and 5 give the particulars.

## 3.1 Statement of the problem

Let $b$ be a body: a finite list of lengths, widths, masses and joint types. Let $c$ be a situation: a stretch of ground and a route over it, or a kind of punch and a target. An **animator** is a fixed program $A$ that takes a body, a situation and a parameter vector $x \in [0,1]^n$ and returns a sequence of poses. Each component of $x$ is mapped linearly to a physical range set by the author.

A **score** $S$ reads the sequence of poses and returns a nonnegative number, zero for a movement without fault. For one body the goal is

$$x^*(b) = \arg\min_{x \in [0,1]^n} \; \mathrm{E}_{c}\left[ S\big(A(x, b, c),\, b\big) \right] + R(x, b)$$

where $R$ is a term that depends on the parameters alone (Section 3.5). For many bodies there are two versions of the problem. In the **separate** version $x^*(b)$ is found again for each body. In the **shared** version a map $g_W$ with parameters $W$ is found such that $g_W(b)$ scores well on average over a population of bodies, including bodies never seen.

The score is minimized, so lower is better everywhere in this paper.

## 3.2 Why a kinematic animator changes the problem

Most work reviewed in Chapter 2 places a simulator between the parameters and the pose. The animator here places the body directly. Four consequences follow.

1. **There is no falling.** In physical locomotion most of the parameter space is worthless, since the character is on the floor. Here every vector in range yields a complete, recognizable movement. The search starts from something acceptable and improves it.
2. **A trial is cheap.** No contact is solved. Evaluating a punch costs a few dozen small steps of arithmetic.
3. **The parameters can be few,** because the program supplies everything that is the same in all solutions: feet that stay planted, legs that reach their footholds, a fist that lands where and when it was aimed.
4. **Nothing enforces plausibility.** A simulated body that asks for an impossible torque does not get it. A kinematic body does. Physical limits enter only as penalties somebody thought to write.

The first three make the search easy. The fourth moves the difficulty to the score. A physical simulator is, among other things, a very large set of constraints that nobody has to remember. Giving it up means having to remember them.

The score is also discontinuous in $x$. A slightly longer stride may put a foothold on the next stair, and the whole of the walk after it changes. That, and not any general superiority, is the reason for a method that needs no gradient. A smooth relaxation of the animator might be differentiated, and the evidence of Section 2.4 suggests this could be much faster. It was not attempted.

## 3.3 The main search: separable covariance matrix adaptation

The search keeps a mean $m$ of $n$ numbers, a step size $\sigma$, a variance $v$ for each number, and two paths $p_\sigma$ and $p_c$, initially zero. Products, quotients, squares and roots of vectors below are taken element by element. In each round:

**Sample.** For $k = 1, \dots, \lambda$ draw a vector $z_k$ of independent standard normal numbers, set $y_k = \sqrt{v}\, z_k$ and try $x_k = m + \sigma y_k$.

**Rank.** Order the tries by score and keep the best $\mu = \lambda/2$, with weights $w_i \propto \ln(\mu + \tfrac12) - \ln i$ summing to one. Let $\mu_{\mathrm{eff}} = 1/\sum w_i^2$ and $\bar y = \sum_i w_i\, y_{i:\lambda}$.

**Move.** $m \leftarrow m + \sigma \bar y$.

**Adapt the step.** With $\chi_n$ the expected length of a vector of $n$ standard normal numbers, and $|p_\sigma|$ the length of the path,

$$p_\sigma \leftarrow (1 - c_\sigma)\, p_\sigma + \sqrt{c_\sigma (2 - c_\sigma)\, \mu_{\mathrm{eff}}}\; (\bar y / \sqrt{v})$$

$$\sigma \leftarrow \sigma \exp\left( \frac{c_\sigma}{d_\sigma} \left( \frac{|p_\sigma|}{\chi_n} - 1 \right) \right)$$

If successive moves agree in direction, the path is longer than chance and the step grows; if they cancel, it shrinks.

**Adapt the variances.**

$$p_c \leftarrow (1 - c_c)\, p_c + h \sqrt{c_c (2 - c_c)\, \mu_{\mathrm{eff}}}\; \bar y$$

$$v \leftarrow (1 - c_1 - c_\mu)\, v + c_1\, p_c^2 + c_\mu \sum_i w_i\, y_{i:\lambda}^2$$

The rates $c_1$ and $c_\mu$ are those of the full method multiplied by $(n+2)/3$ (Ros & Hansen, 2008, p. 4). The switch $h$ is 0 when $p_\sigma$ is unusually long, which stops the variances from inflating while the step size is still catching up.

Table 3.1 compares the two implementations. Both were written for their games, each in about a hundred lines or fewer, and not taken from a library. They are standard in all that matters; the differences are recorded because an examiner would otherwise have to find them.

**Table 3.1.** The two implementations of the main search.

| | First case (walk) | Second case (one skill of one body) | Second case (shared table) |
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

## 3.4 The second search: a cross-entropy variant

The limp, the run and the arms of the first case were learned by a simpler relative. It keeps a mean and one spread $s_i$ for each parameter. A round tries the mean itself and 11 samples around it, each clamped to $[0,1]$, and keeps the best 4. With $\bar x$ and $\mathrm{sd}$ the mean and standard deviation of those 4,

$$m \leftarrow m + 0.6\,(\bar x - m), \qquad s_i \leftarrow \max\big(0.02,\; 0.7\, s_i + 0.4\, \mathrm{sd}_i\big)$$

This is a cross-entropy method with smoothing (de Boer et al., 2005) and a floor against early convergence, whose need is documented (Szita & Lőrincz, 2006). The two spread coefficients sum to more than one, which also slows contraction. For the arms the constants are 0.72, 0.35 and a floor of 0.012.

The first case therefore used two algorithms and not one. They are members of one family (Stulp & Sigaud, 2012), and nothing suggests the difference mattered, but no comparison between them was recorded.

## 3.5 Staying near a style

Left alone, a search over the same score would tend to drive bodies of similar build to similar walks. A term

$$R(x, b) = \rho \sum_{i=1}^{n} \big( x_i - x_i^{\mathrm{style}}(b) \big)^2$$

holds each body near a style given to it in advance, by hand or by a rule. In the first case $\rho = 1.2$ for the walk and 0.5 for the limp and run. A weight of 1.2 means that moving one parameter across half of its permitted range costs 0.3 points.

Statistically this is ridge regularization toward a prior guess instead of toward zero. Artistically it is the place where a designer's intention enters. The second case has no such term. Its target is the same measured boxer for everyone, and variety is expected to come from the bodies alone. Whether it does is one of the measurements outstanding (Section 5.8).

## 3.6 Bounds

Tries can fall outside $[0,1]$. Hansen (2016, p. 35) advises against merely clamping such points and recommends evaluating the clamped point and adding a penalty for its distance from the original. Both cases do this in the main search, with penalties of $5|o|^2$ and $40|o|^2$, where $o$ is the overshoot. The cross-entropy variant clamps only, which for that method slightly concentrates samples on the boundary.

A bound that the search presses against is informative. It says that the score wants more of something than the author was willing to allow. Either the author was right and the score lacks a term, or the score was right and the range is too narrow. Section 4.8 finds spring frequency at such an edge.

## 3.7 From many bodies to one table

The separate version costs a search for each body, which is acceptable for 100 bodies trained once and impossible for a body a player finishes building this minute. The shared version replaces the search with a multiplication. Let $t(b)$ be a list of $q$ numbers, the traits of the body, standardized over the population and clipped, with a leading 1. The table $W$, of $n$ rows and $q$ columns, gives

$$g_W(b) = \mathrm{clip}_{[0,1]}\big( W\, t(b) \big)$$

It is found in two stages.

**Fit.** Train each of $N$ bodies separately, giving vectors $x^*(b_j)$. Solve the ridge regression

$$W_0 = \arg\min_W \sum_{j=1}^{N} | W t(b_j) - x^*(b_j) |^2 + \alpha N \sum_{k > 1} | W_{k} |^2$$

with $\alpha = 0.05$, $W_k$ column $k$ of the table, and the constant column unpenalized.

**Tune.** Treat $W_0$ as the starting mean of another evolution strategy, whose tries are whole tables and whose score is the mean over a random batch of training bodies.

The second stage matters because the first optimizes the wrong thing. Regression minimizes the distance between parameter vectors, but what counts is the score of the resulting movement. If two different vectors do equally well for a body, separate searches will return one or the other by chance, and their average may be worse than both. This is the difficulty that led da Silva et al. (2012) to piecewise models. Tuning the table directly on the score partly avoids it: a table that lands between two good solutions is scored as the poor one it is. It cannot supply curvature that a linear map does not have.

## 3.8 What must be compared with what

A claim that learning helped needs a baseline, and a claim that learning *for each body* helped needs a stronger one. The method calls for six conditions on bodies used in no part of training:

1. the hand-made start, the same for every body;
2. one learned setting for all, the median of the separately learned vectors;
3. the table as fitted;
4. the table as tuned;
5. a separate search on the test body itself;
6. as many blind random guesses as condition 5 had tries, keeping the best.

Condition 2 is easily left out, and matters most. If it does nearly as well as condition 4, the bodies did not need different movement and the table is decoration. Condition 6 guards against a different illusion. In a small space with a forgiving score, trying a thousand things at random and keeping the best can look like learning. Mania et al. (2018) and Such et al. (2017) both showed that random search is a stronger opponent than expected.

The first case, built earlier, recorded only conditions 1 and 5. The second records all six.
