# Chapter 8: Conclusion

A game whose characters are built from parts needs movement for bodies that nobody has seen. This paper examined one answer: a kinematic animator with a few meaningful numbers, a score that reads the pose, and an evolution strategy to search the numbers for each body.

The method is not an invention. The optimizer is that of Ros and Hansen (2008), in a lineage that began in 1964. Tuning a gait with it, doing so for several bodies, and regressing from separately optimized solutions to new cases have all been published. What was not found in the literature searched is their use together on a purely kinematic game animator, with an automatic score, over many bodies assembled from parts. That is an unusual application, reported here with its precedents so that nobody need mistake it for more.

As an application it is practical. A hundred pairs of legs received walks, limps and runs in short computations on one desktop computer, with no recorded motion and no physics, and by the system's own test 98 of the 100 walks improved on their hand-made starting points.

The stored parameters teach a more general lesson. All hundred bodies were free to find their own way of walking, and in the main they found the same one: springs as soft as the author's limits allowed, because nothing in the score argued otherwise. When the designer raised the step by a multiplier, the search lowered it again. About half of all the parameters ended no further from where they began than an idle one drifts by chance. The variety visible among the machines was there before learning began. An evolution strategy will not tell its user this. It reports a lower score. One has to look.

Whether separate learning finds anything a single good setting would not, and whether a small table can carry it to bodies never trained, are the questions the second case was built to answer. Its methods, its baselines and the criteria for reading its results are set down here before the results exist. If the single setting does as well as the table, the conclusion will be that these bodies did not need lessons of their own, and this paper will say so.

What can be concluded now is a matter of emphasis. In this form of learning, the learning is the easy part. The animator decides what is possible, the score decides what is good, and the search hands back an exact and literal reading of both.
