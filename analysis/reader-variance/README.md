# Programs and results for "Consistent but small: how much of the emotion read in a short message belongs to the message, to the reader, and to the combination of the two"

Paper: [PDF](../../docs/reader-variance-perceived-emotion-v1.en.pdf), [Markdown](../../docs/reader-variance-perceived-emotion-v1.en.md). Not peer reviewed. The programs were written with a conversational AI (Claude).

## Data

The data are not included. Put the files in a folder `data/`.

| File | Source | SHA-256 |
|---|---|---|
| data/go1.csv, go2.csv, go3.csv | GoEmotions, full raw dataset, goemotions_1.csv to goemotions_3.csv (https://github.com/google-research/google-research/tree/master/goemotions) | cac049036bad5d68d1081f72b65f2cc51e4df82af05e3e22cfa747051cac1af3, f699ecc5aa425c1720c1d02475f1e41815244b680bd75b282eb770d2c76cd84d, 467f1e7191af00f2e76cc7f425885c2dc304bea8aff284b10e8c460d22f2e1af |
| data/mhs.parquet | Measuring Hate Speech (https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech, CC BY 4.0) | 6819525ce61bc24344df9fc3f7bf48270b31038273cc27c67fc225b51433b0e1 |

## Programs

Python 3 with numpy, scipy, pandas, pyarrow, scikit-learn, and matplotlib. Run them in this order in the folder that contains `data/`; later programs read the result files of earlier ones from the same folder. The folder `results/` holds a copy of the files. `mhs.py` and `mhs_se.py` write `t_mhs.csv` and `mhs_se.csv`; the copies are named mhs_all.csv and mhs_se_all.csv.

| Program | Content | Section of the paper | Result |
|---|---|---|---|
| core.py, reml.py | Data loading; restricted maximum likelihood for crossed message and reader effects | 2.2, 2.3, Appendix A | |
| 01_shares.py | Shares of variance | 3.2 | t1.csv |
| 02_standard_errors.py | Jackknife standard errors | 2.5 | jack.csv |
| 03_pair_agreement.py | Agreement of two readers, corrected for added raters | 3.1 | t2.log |
| 04_reader_specific_prediction.py | Cross-validated gains and the shuffled control | 3.4 | t3.json |
| 05_stability_and_punctuation.py | Split-half consistency; final punctuation | 3.3, 3.6 | t4_stab.json, t4.log |
| 06_simulation_and_subsets.py | Simulation of the rule for adding raters; subsets | 2.4, 3.8 | t5.log |
| 07_readers_needed.py | Number of readers for a reliability of .80 | 3.5 | t6.csv |
| 08_latent_scale_and_counts.py | Latent scale; descriptive counts | 2.1, 3.2 | t7.csv |
| 09_cue_words_and_design.py | Conventional words; precision of the proposed design | 3.2, 4.6 | t8.log |
| 10_repeated_texts.py | The same reader and the same text | 3.9 | t9.log |
| 11_rank_correlation_and_first_three.py | Rank correlations; estimates from the first three ratings | 3.3, 3.8 | t10.csv, t10.log |
| 12_prediction_words_only.py | Reader-specific weights on words and length only | 3.4 | t3_words.json |
| mhs_without_reference_comments.py | Second corpus without the 70 comments rated most often | 3.7 | nr1.log, nr2.log |
| mhs.py, mhs_se.py | Second corpus (about 5 minutes for each item) | 3.7 | mhs_all.csv, mhs_se_all.csv |
| figures.py | Figures 1 to 4 | | fig/ |

To apply the method to other data, use `reml.py`: `c = Crossed(message_codes, reader_codes); Vm, Vr, Ve = c.fit(values)`. The conditions are listed in Appendix B of the paper.

Programs: MIT License. Text and figures: CC BY 4.0.
