# Plan fixed before any result was computed (29 December 2026)
Question: which visible features of a short message go with disagreement between two readers about its valence (positive / none / negative)?
Data: GoEmotions raw ratings, as in the earlier paper. Ratings marked very unclear removed.
Outcome (main): two readers give different valence. Secondary: (a) one reads zero and the other a direction; (b) opposite directions.
Features (fixed list, definitions in feat.py): length (log2 words), question mark, exclamation mark, emoji or emoticon, laughter word, thanks word, apology word, swear word, word in capitals, ellipsis, final full stop, contrast word (but/though/however), negation, second person, hedge (maybe, i think...), positive word, negative word, both positive and negative word.
Positive/negative word lists: short, written before the analysis; frozen.
Split: messages divided at random by a hash of the id into two halves. Half A is for looking, half B for the reported estimates. The feature list is not changed after looking at half A. A sign that differs between A and B is reported.
Model: linear regression of pair disagreement on all features together, one weight of 1 per message; SE by jackknife over readers plus jackknife over 40 message groups.
Also: how well can any text model predict disagreement on held-out messages, against the best possible given three readers.
