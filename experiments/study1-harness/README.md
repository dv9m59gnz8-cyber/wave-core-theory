# A harness for carrying out Study 1 (cost)

Version 1 (23 December 2026). MIT License. The Japanese version (README.ja.md) is authoritative; this English text is a translation produced with a conversational AI.

## 1. What this is

This folder contains a harness with which a third party can carry out Study 1 (predictions P1 to P3) of the preregistration (`preregistration-nbies/README.md`). It implements, using the Python standard library only, the schemes F, R, H, H-rand and M_m of Section 2, the simulated user, randomisation and the fixing of thresholds of Section 3 (Section 3.6), and the primary measure (natural logarithm of the total token count of one run) and secondary measures of Section 4.

## 2. Status

The harness has been run only with the built-in mock backend. The mock consists of simple rules written to check the plumbing; it is not a language model. Because its behaviour was written by the same side that wrote the predictions, numbers obtained with the mock neither support nor refute any prediction.

The parts that connect to the APIs of conversational AI (the OpenAI-compatible format and the Anthropic format) follow the published API formats but have not been run by the author, who had no API key when the harness was written. In an actual study, first carry out a small number of runs on development scripts to check that the connection works.

## 3. What running it revealed (not a test of the predictions)

Running the harness with the mock revealed two points about the registered procedure. Both must be settled before the study is carried out and recorded in the addendum.

**(1) The rule of one tag per utterance combined with scheme R.** Section 3.2 specifies that the simulated user attaches one action tag (CONFIRM, REWORK, REPHRASE, ACCEPT, NEW_INFO) to each utterance. Because scheme R places a confirmation question at the beginning of every response, a simulated user following this rule answers CONFIRM every time and never reaches ACCEPT. With the mock, all four runs of scheme R reached the upper limit L_max = 60. As it stands, the contrast between schemes H and R (P1), and the values of schemes with short intervals such as M_2, may be determined by the tagging rule rather than by the task. The harness provides a setting (`--dual-tags`) that lets one utterance both answer the confirmation and evaluate the deliverable. With this setting scheme R also completed the task in about 27 turns. Because this setting departs from the registered rule, its use must be recorded as a deviation.

**(2) The threshold δ1 may be fixed near its maximum.** Step (1) of Section 3.6 sets δ1 to the 90th percentile of the deviation d from the most strongly confirmed item over utterances that convey no change. When many utterances share no words with the confirmed items (for example, "accepted, next"), d approaches its maximum of 1 and so does δ1. With the mock (a simple word-count embedding), δ1 = δ2 = 1.0, and the tiers of scheme H hardly operated. Whether real embeddings show the same tendency has not been checked. Report the distribution of d in the development runs and, if necessary, fix before the study which utterances enter the comparison (for example, only utterances that mention requirements).

## 4. Record of runs with the mock (plumbing check only)

Two example development scripts, two runs per scheme. The numbers are not a test of the predictions.

| Scheme | Mean log total tokens (one tag) | Runs reaching the limit (one tag) | Mean log total tokens (two tags) | Runs reaching the limit (two tags) |
|---|---|---|---|---|
| F | 10.264 | 0/4 | 10.264 | 0/4 |
| R | 12.244 | 4/4 | 10.754 | 0/4 |
| H | 11.331 | 0/4 | 10.320 | 0/4 |
| H-rand | 11.447 | 0/4 | 10.323 | 0/4 |
| M_2 | 11.647 | 0/4 | 10.512 | 0/4 |
| M_4 | 10.800 | 0/4 | 10.366 | 0/4 |
| M_8 | 10.444 | 0/4 | 10.320 | 0/4 |
| M_16 | 10.310 | 0/4 | 10.278 | 0/4 |

With the mock, scheme F has the smallest values. This is because the mock was written to give requirements stated in the last six user utterances priority over the record; it does not represent the behaviour of a real conversational AI. The raw records are in `runs-mock-single.csv` and `runs-mock-dual.csv`, and the values fixed in `params-mock-*.json`.

## 5. Use

Checking operation with the mock:

```
python3 study1.py calibrate --scripts scripts/*.json > params.json
python3 study1.py run --scripts scripts/*.json --params params.json --reps 2 --out runs.csv
python3 -m unittest test_study1
```

Carrying out the study with a real conversational AI (example; not run by the author):

```
export OPENAI_API_KEY=...        # pass keys through the environment; never write them into records or files
python3 study1.py calibrate --backend openai --model <system under test> --user-model <simulated-user model> \
    --embed-model <embedding model> --scripts dev/*.json > params.json
python3 study1.py fingerprint --scripts eval/*.json    # record the fingerprints of the evaluation scripts in the addendum
python3 study1.py run --backend openai --model <...> --user-model <...> --embed-model <...> \
    --scripts eval/*.json --params params.json --reps 10 --out runs.csv --logs logs/
```

For the Anthropic format use `--backend anthropic` with the key in `ANTHROPIC_API_KEY`. Embeddings use an OpenAI-compatible endpoint (`--embed-base-url`, `--embed-key-env`).

## 6. What the harness does not do

The confirmatory analysis (the mixed models of Section 3.10, the judgements of Section 3.7, and Holm's method) is not included. Analyse `runs.csv` with, for example, lme4 in R: `lmer(log_total_tokens ~ condition + (1 + condition | script), data = runs)`. Turns that proceeded on an outdated premise (secondary measure 3) are counted by machine only with the mock; in an actual study they are judged by an automatic judge blind to condition with checks by people. Scripts are written by people not involved in implementing the systems under test (Section 3.3). The two scripts in `scripts/` are examples for checking operation and must not be used as part of the development set.

## 7. Safety and personal information

Do not put information about real people in scripts. Pass API keys through environment variables and do not write them into the transcripts (`--logs`) or the output table. The harness sends information outside only as requests to the API endpoint specified.
