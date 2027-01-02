# Did it arise between you and the AI?

Something came out of a conversation with an AI system, and neither side seemed to have it before. This folder helps you to find out whether the exchange was needed for it. `between.py` uses only the standard library of Python, runs on your own computer, and sends nothing.

## One result: ask the AI without you

Open new conversations, ask the original question again without your later input, and count how often the result appears.

```
python3 between.py check --runs 30 --hits 0
```

If it never appears in 30 conversations, the AI system would produce it in at most 9.5 percent of such conversations (95 percent confidence). If it does appear, the AI system reaches it without you. Someone who does not know which conversation is which should decide whether two results are the same.

## A study: four arms

In every arm the AI system receives the person's first statement as the task, the total time of the person is the same, and at the end the person chooses from everything that was said.

| Arm | The person reads the AI system | The AI system reads what the person says later |
|---|---|---|
| `apart` | no | no |
| `person_reads` | yes | no |
| `ai_reads` | no | yes |
| `both` | yes | yes |

The exchange itself added something only if `both` is better than each of the other three.

```
python3 between.py analyse data.csv
python3 between.py analyse data.csv --reference reference.csv
```

`data.csv` has the columns `unit,arm,value` (one row per person; a larger value is better). To count new ideas, use the columns `unit,arm,item` (one row per idea; the same idea has the same code) together with a `reference.csv` with the columns `run,item` from sessions of the AI system alone. This count excludes only what the AI system reached alone. To count ideas that neither side reached alone, first remove from `data.csv` the ideas that the same person also had when working alone. The output gives three comparisons with standard errors:

- `level2_both_minus_apart`: working together added something.
- `level3_both_minus_best_other`: the exchange was better than each of the other three arms. Check the three differences under `both_minus` as well.
- `level4_more_than_the_sum`: the two directions support each other. Do not use this value alone. It can be positive although the exchange is worse than another arm.

## The calculations of the paper

```
python3 between.py simulate image --gap 1.0 --proposals 16
python3 between.py simulate image --attempts 5
python3 between.py simulate ideas --overlap 0.0
```

All values are assumed, and neither people nor AI models take part. In the first calculation, the exchange helped when the two sides developed ideas in different ways. In the second, it helped when one side could judge what it could not state and the other could propose what it could not judge. It did not help when the person could state the aim, or when judging cost as much effort as several attempts. `results.json` contains all results, and `run_all.py` repeats them in about ten minutes.

- Paper: [Recognized but not yet said: what may arise between a person and an AI system, how to test it, and eight possibilities of Wave-Core Theory](../docs/recognized-not-yet-said-v1.en.pdf) (not peer reviewed)
- To record who decided, see [decision-record](../decision-record/README.md). To see who used which word first, see [first-use](../first-use/README.md).

Results are welcome in the [issues](https://github.com/dv9m59gnz8-cyber/wave-core-theory/issues), also if they contradict the paper.

Author: Masatsune Mekaru, independent researcher. Code and text were written with a conversational AI (Claude). MIT License.
