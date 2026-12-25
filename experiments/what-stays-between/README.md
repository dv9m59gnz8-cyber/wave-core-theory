# Scripts for the calculations in "Reporting requirements for the claim that a relation between two changing entities is preserved"

Version 1 (25 December 2026). The Japanese version ([README.ja.md](README.ja.md)) is authoritative; this English text is a translation produced with a conversational AI and has not been checked by a person who can read the translation. The scripts are provided under the MIT License, like the other programs in this repository.

This folder holds the two scripts named in Appendix B of the paper "Reporting requirements for the claim that a relation between two changing entities is preserved: Five proposed items and their application to the interactive work Ma", version 1 ([PDF](../../docs/wave-core-what-stays-between-v1.en.pdf)). The paths `work/series.py` and `work/check_ma.js` in Appendix B are relative to this folder. No data on people are included.

| Script | Content | How to run (from this folder) | Requirements |
|---|---|---|---|
| [work/series.py](work/series.py) | Generates and judges the sequences of Sections 3.3 and 4.1 (Table 3, the cases with a different rate of closing the difference, and the choice of the three pairs in Figure 15). The random seeds are fixed | `python3 work/series.py` | Python 3 and NumPy (run with 3.13.18 and 2.5.3) |
| [work/check_ma.js](work/check_ma.js) | Executes the program of the work *Ma* ([ma.html](../../ma.html)) with stand-ins for the screen and the sound output, and compares its behaviour with Section 4.3. The random seeds are fixed. Takes about a minute | `node work/check_ma.js` | Node.js (run with 22.23.5; no additional packages) |

## Reading the output

- The output is in Japanese. In the output of `work/series.py`, 差だけが定常 is Case A, 個別に定常 is Case B, and 互いに無関係 is Case C; 共通の要因 is the case of a common factor and 一方だけの追随 is the case in which one side alone follows. それぞれの広がりの比 is the ratio of the standard deviations of the individual values, 間の広がりの比 is the same ratio for the difference, and the last two percentages are the proportions of pairs whose range of variation is within the reference, over 10 and over 300 time points. With a different version of NumPy the random numbers may differ, and the values may differ slightly.
- `work/check_ma.js` is for the revised version of ma.html of 25 December 2026 (sha256: 457c924f5495404a1dfe6d89ca84dbcc1d894586475b20bd88bfc73736219c93). To examine another file, give its path as an argument. The script stops if the behaviour does not match the description, and prints すべて成立 at the end if every point holds.
- Of the proportions in Appendix B of runs in which the pitch was limited, this script gives 1% (300 runs) and 58% (150 runs). The values 1.4%, 2.3%, 59.5%, and 61.0% come from recalculations with a different number of runs or a different implementation, and the scripts for those are not included.
