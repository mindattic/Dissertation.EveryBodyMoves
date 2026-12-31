# Appendix A: Data Availability

Chapters 1 to 8 describe the two systems by what they do. This appendix says what a reader can check for themselves and what they cannot. Nothing here is part of the argument.

## A.1 The two systems

Both systems belong to unreleased games by the author. Their source code is not part of this paper's repository, so a reader cannot check the descriptions in Chapters 3 to 5 against it. The author made that check. The descriptions are of both systems as they stood on 30 December 2026. The learned walks and limps of the first case were last trained on 29 December 2026.

## A.2 The first case (Chapter 4)

The style and learned vectors of all 100 leg sets are in `analysis/walk-style-and-learned.csv` of this paper's repository. The vectors stored after each of the four trainings are in `analysis/walk-training-history.csv`. An earlier training of only the first 24 leg sets is not used. Leg sets are numbered, and a number means the same set in both files. The script `analysis/walk_parameters.py` computes Tables 4.3 to 4.5 and the other figures of Sections 4.8.1 to 4.8.3 from the two files. The figures of Section 4.8.4 come from stored parameters that are not included.

## A.3 The second case (Chapter 5)

The second case had not been trained at full scale on the date above. The data behind its results will be named here when they are reported.

## A.4 Motion capture

Recordings 13_17, 13_18, 14_01, 14_02 and 14_03 of the Carnegie Mellon University Graphics Lab Motion Capture Database, in the conversion of Hahne (2010). The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.

## A.5 Sources read

The research notes are in `references/research-notes/`, and the list of works still to obtain is `references/UNRETRIEVED.md`.
