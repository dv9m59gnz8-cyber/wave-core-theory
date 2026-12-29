# Exploratory tabulation of message length and disagreement between readers

Used only in Section 2.2 of [Does a longer explanation divide its readers?](../../docs/longer-explanation-divided-readers-v1.en.pdf). It is an exploratory look and not a test of the hypotheses in that paper. It was made by a conversational AI (Claude) and has not been checked by a person.

The data are not included; sources and SHA-256 values are listed in [reader-variance](../reader-variance/README.md). Put the files in a folder `data/` and run the programs in the order of their numbers.

- `PLAN.md` was written before the first result. The results for its two halves were then computed in the same run, so half B is not an untouched confirmation. The comparison with the best possible prediction named in the plan was not carried out, because it cannot be identified with three readers per message.
- The focus on length was chosen after the results had been seen.
- `results/res.json`: disagreement by length with jackknife standard errors, marks of "very unclear", and the second corpus. `results/coef.csv`: all 18 features.

Long and short messages in these data are different messages by different writers. The tables do not show what happens when one message is lengthened.
