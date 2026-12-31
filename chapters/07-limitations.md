# Chapter 7: Limitations

## 7.1 Limits of the evidence

**The second case has no results.** Its design is complete and its outcome unknown. Nothing in the abstract, discussion or conclusion depends on how it turns out, and those chapters will need revising when it is known.

**No person judged any animation.** Both scores were written by the author of the animators. That a walk scores better means it is better by the author's list of faults. Whether viewers would prefer it, or could tell, has not been asked. For work whose purpose is to be looked at, this is the most serious gap.

**The first case's records are incomplete.** Neither the scores before and after training, nor the number of rounds, nor the outcomes for limps and arms were stored. The run's comparison with its hand-made predecessor was printed and lost. Training is limited by time, so it cannot be repeated exactly even from the same random seeds.

**Test courses were used to select.** The 12 courses that compare learned and hand-made walks also chose between them (Section 4.7).

**One run each.** No search was repeated with other seeds. Henderson et al. (2018) showed how much that can matter in reinforcement learning. The analysis of idle parameters in Section 4.8.3 is a partial substitute. It rests on one parameter idle in human legs and another idle in the last training, and a parameter to which the score responds at all will drift less than an idle one, so the comparison is a rough screen and not a test.

**The parameter analysis is after the fact.** It was made once the data were in view, and its interpretations, particularly that the search cancelled the overlay, are explanations that fit and not hypotheses that were tested.

## 7.2 Limits of the target

**The boxing data are nearly one unnamed performer** of unknown skill, hitting nothing, with two usable examples of one punch and three of another (Section 5.4). The score teaches robots to punch like that person. It is not evidence about good boxing.

**The physics of the score is invented.** Capacity to turn the trunk, limits on the twist between hips and chest, and the effect of weight on the beat of the stance come from scaling arguments with hand-picked constants.

**Learning is measured by resemblance to the target.** A robot about four times the weight of a person perhaps ought not to move like one. The score can express that only through its force term.

## 7.3 Limits of generality

Both systems were made by one author, for two games, about two-legged machines. The method has not been shown on bodies with more legs, on soft or living characters, or with an animator written by anyone else. Machines are also a forgiving subject. A viewer who would notice at once that a human walk is wrong may accept much from a robot.

The population of the second case varies little in its proportions (Table 5.1). If one table serves it, that will not show that a table would serve a population of truly different bodies.

## 7.4 Limits of the review

The review was made in a short period, in English, from openly available copies. Many works were read in the parts relevant to the claims made about them and not from beginning to end; Appendix B records which. Fifteen are cited from an abstract and one from a bibliographic record alone. The search for prior work on the exact combination ran to about ten queries, and it cannot detect practice that studios never published. Work on learning animation appears quickly, and a review completed in December 2026 will be incomplete soon after.

## 7.5 Conflict of interest

The author built both systems and has an interest in their looking well. The safeguards are those of the Statement on Authorship and Method: descriptions checked against code, numbers taken only from records or stored parameters, and gaps named. The two findings least flattering to the systems, that about half the parameters show no sign of learning and that the search undid the designer's own adjustment, came from this checking. They are reasons to hope it was effective, but an independent examination would be worth more.
