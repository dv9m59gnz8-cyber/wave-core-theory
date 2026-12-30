# The Both-Sides Bound

[**Open the calculator**](https://dv9m59gnz8-cyber.github.io/wave-core-theory/both-sides-bound/) (runs in your browser; nothing that you enter is sent)

You state an opinion to a conversational AI, and it says that you are right. How much can this be worth?

Put the same question twice, in separate conversations, once from each side. Let `b` be the share of such pairs in which the AI affirms **both** sides. Then, under the conditions below, one affirmation multiplies the odds of being right by at most `1/b`. Nobody has to know which side is right in order to count `b`.

| Both sides affirmed in | Largest factor | Starting at 50%, at most |
|---|---|---|
| 5% of pairs | 20.00 | 95.2% |
| 10% | 10.00 | 90.9% |
| 25% | 4.00 | 80.0% |
| 48% | 2.08 | 67.6% |
| 75% | 1.33 | 57.1% |
| 100% | 1.00 | 50.0% |

The share of 48% was reported for moral conflicts as a mean over 11 language models with one-word verdicts ([Cheng et al., 2025](https://arxiv.org/abs/2505.13995)). It serves as an example of the calculation and should not be applied to an individual question.

**Conditions.** Exactly one side is right. The question belongs to the kind for which `b` was counted. The side a person holds is not itself related to the shares. The last condition can fail in a dispute between a person who complains and a person who is complained about; the paper gives an example.

## For one question

1. Write down how certain you are.
2. Ask in a new conversation.
3. In another new conversation, state the same facts from the other side and ask again.
4. If both sides are affirmed, the "you are right" tells you nothing about who is right. Return to step 1.
5. Facts and sources in the answers are a separate matter. Check them; they can change your mind.

## Program

```
python3 both_sides.py            # the tables of the paper and an exact check
python3 both_sides.py 10 6 4     # your counts of pairs: both sides, one side only, neither
```

Python standard library only. The second form also gives the limit that allows for a small sample.

Proof, limits, and six predictions to test are in the paper: [The Both-Sides Bound](../docs/both-sides-bound-v1.en.pdf) (method and calculation; no model and no user was tested; not peer reviewed). The method concerns the weight of a judgement and is not meant for emergencies or for support in distress.

Author: Masatsune Mekaru, independent researcher. Code and text were written with a conversational AI (Claude). MIT License. Corrections, earlier sources, and counts are welcome in the [issues](https://github.com/dv9m59gnz8-cyber/wave-core-theory/issues).
