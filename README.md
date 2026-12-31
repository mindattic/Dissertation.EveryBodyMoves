# Every Body Moves

*Learning to Walk and to Punch by Evolution Strategy in Animated Bodies Built from Interchangeable Parts*

**Author:** MindAttic.
**Status:** Working draft. The second case (Chapter 5) has its methods and a small pilot; its results await measurement and are marked so. 15,001 words of body text across eight chapters (17,496 with the front matter and Appendices A and B; the reference list, about 1,600 more, is not counted). Citations are APA 7, with verification levels recorded in Appendix B. (Counted 30 December 2026 by `Measure-Words.ps1`.)

## The argument in one paragraph

Games that build characters from interchangeable parts make more bodies than anyone can animate. One answer is a kinematic animator governed by a few meaningful numbers, a score that reads the finished pose, and an evolution strategy that searches the numbers for each body. The method is not new, and the paper names the closest precedent for every element of it. What was not found in the literature searched is their combination: a purely kinematic game animator, scored automatically, tuned over many bodies assembled from parts. Two cases are studied. In the first, a hundred pairs of mechanical legs learned to walk, limp and run, and 98 learned walks replaced the hand-made ones by the system's own test. Their stored parameters show that the search learned mostly what the score rewarded, undid a change its designer had made, and added little that was particular to each body. The second, boxing robots scored against timings from motion capture, is designed to answer what the first left open: whether each body needed lessons of its own.

## Read it

- **Exports:** `exports/Every Body Moves.pdf`, `.docx` and `.md`
- **By chapter:** `chapters/`

| File | Contents |
|---|---|
| `00-front-matter.md` | Abstract, statement on authorship and method, abbreviations |
| `01-introduction.md` | Chapter 1: Introduction |
| `02-literature.md` | Chapter 2: Literature Review |
| `03-method.md` | Chapter 3: The Method |
| `04-walking.md` | Chapter 4: The First Case: A Hundred Pairs of Legs |
| `05-boxing.md` | Chapter 5: The Second Case: Boxers of Mixed Parts (results awaited) |
| `06-discussion.md` | Chapter 6: Discussion |
| `07-limitations.md` | Chapter 7: Limitations |
| `08-conclusion.md` | Chapter 8: Conclusion |
| `80-references.md` | References |
| `85-appendix-data-availability.md` | Appendix A: Data Availability |
| `90-appendix-verification-ledger.md` | Appendix B: Source Verification Ledger |

`analysis/` holds the walk parameters behind Section 4.8 and the script that computes Tables 4.3 to 4.5.

## Toolset

Conventions, export and word count come from [Dissertation.Tools](https://github.com/mindattic/Dissertation.Tools), cloned beside this repo (its `DESIGN.md` is the convention of record).

```powershell
powershell -File scripts\export.ps1                  # export into exports\bundles
powershell -File ..\Dissertation.Tools\scripts\Publish-Exports.ps1 -ProjectRoot . -NoWeb   # copy it into exports\ and docs\
powershell -File ..\Dissertation.Tools\scripts\Measure-Words.ps1 -ProjectRoot .
python analysis\walk_parameters.py                   # Tables 4.3 to 4.5
```

`export.ps1 -Publish` does both and also uploads the PDF to the public site.

Never hand-edit an export: edit the chapters, then export again.

## Verification

No source is cited as verified unless it was read at the level recorded in Appendix B. `references/VERIFICATION.md` and `references/UNRETRIEVED.md` track status and gaps, and `references/research-notes/` holds the notes on each source.

## License

This repo has no LICENSE file. All rights reserved.
