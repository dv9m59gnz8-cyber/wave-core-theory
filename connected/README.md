# Everything seems connected, or it was obvious all along

When people learn a new way of looking at things, some feel that everything is suddenly connected, and others say that it was obvious. This folder contains a record that you can keep for yourself, a page for writing out the steps between two events, and the calculations of the paper. Everything runs on your own computer, and nothing is sent.

## A record for yourself

Copy [record.md](record.md) and fill it in for six weeks. It takes a few minutes a day. It answers three questions that a feeling cannot answer:

1. Has the way in which you describe situations changed since the first day?
2. How many of the connections that you noticed did you have to correct later?
3. Are your judgments about the future better than the usual expectation?

## The steps between two events

[steps.md](steps.md) is a page for one event, for example a delay or a fault. For every step it asks what came out, what it met, what changed, what else had to be true, and where the effect could have ended. It can be filled in by one person, by several people, or together with an AI system.

![From a branch on a road to a talk about bees: four steps, each with the reason why it went on and the case in which it would have ended](../figures/connected-steps.png)

## How many judgments are needed?

Write each judgment down before the event, and write the usual expectation next to it. If the usual expectation is right in 60 percent of the cases, the following numbers of correct judgments would be unusual for someone who merely follows it (probability of 5 percent or less).

| Judgments written down | Correct judgments needed |
|---|---|
| 30 | 23 |
| 50 | 37 |
| 100 | 69 |

## The calculations of the paper

```
python3 learn.py
python3 test_learn.py
```

`learn.py` uses only the standard library of Python. All values are assumed, and no people took part. It shows that the strength of the feeling can differ by a factor of three between two people who end at almost the same level, that the same number of reported connections can contain more or fewer correct ones, that a connection can exist without being important, and that ten people who know the same steps know no more than one. Change the values at the end of the file to try other cases. `results.json` contains all results.

- Paper: [Everything seems connected, or it was obvious all along: predictions about what people may experience while learning Wave-Core Theory, and how to test them](../docs/connected-or-obvious-v1.en.pdf) (not peer reviewed; no experiment has been carried out)

If ordinary events begin to look like messages meant for you personally, if you hardly sleep for several days without feeling tired, or if the experience frightens you, please stop and talk to a doctor.
