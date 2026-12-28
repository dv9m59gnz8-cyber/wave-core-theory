# Consistent but small: how much of the emotion read in a short message belongs to the message, to the reader, and to the combination of the two (version 1, 29 December 2026)

Author: Masatsune Mekaru (銘苅 将永, ORCID iD 0009-0005-9732-0813), independent researcher (not affiliated with a university or research institution).

## Abstract

**Background.** Two people who read the same short message often report different emotions. The difference may come from readers who are generally gloomy or generally cheerful, or from the way a particular reader takes a particular message. The two explanations call for different remedies, and the share of each is seldom reported.

**Methods.** The individual ratings of GoEmotions were reanalysed: 207,814 ratings of 58,009 English comments by 82 readers, with 27 emotion labels and "neutral". A crossed random-effects model, estimated by restricted maximum likelihood, divided the variance of single ratings into a message part, a reader part, and the rest. The consistency of each reader's tendency was measured across two random halves of the comments. A cross-validated model with reader-specific weights tested whether part of the rest is systematic. The variance shares were estimated again for ten items of a second corpus (135,556 ratings by 7,912 readers).

**Results.** For valence (positive, zero, or negative) the message accounted for 49.9% of the variance (standard error 1.8), the general tendency of the reader for 1.1% (0.2), and the rest for 49.0% (1.8). Across the 28 labels the message share ranged from 9.5% (pride) to 73.3% (gratitude), and the reader share from 0.5% to 9.9%. Reader tendencies were nevertheless highly consistent (split-half correlation .94 for valence; median .94 across labels). Giving each reader separate weights for the labels chosen by the other readers of a message and for its words improved the prediction of held-out ratings for 24 of the 28 labels, with 95% intervals above zero; the improvement disappeared when reader identities were shuffled. In the second corpus the reader share was 0.9% for sentiment, 1.0% for respect, and 1.8% for insult, but rose to 17.3% for the judgement that a comment dehumanizes. On a latent scale the reader share in GoEmotions was larger, with a median of 9.7% and a maximum of 33.8%.

**Conclusion.** For the emotion read in a short message, a reader's general tendency is consistent but small; this does not hold for every judgement about a message. A reliable average needs 2 readers for gratitude, 5 for valence, and 26 for annoyance, and a perfect adjustment for reader tendencies lowers these numbers by at most one. The larger unexplained part contains the response of a particular reader to a particular message, momentary variation, and the effect of recording a graded impression as a choice. A design with repeated ratings that would separate them is given.

**Keywords:** emotion annotation; perceived emotion; inter-rater disagreement; variance components; generalizability theory; text-based communication; human label variation; GoEmotions

## 1. Introduction

### 1.1 The question

A message of ten words can be read as friendly by one person and as cold by another. Everyday explanations of the difference often refer to the reader: one person is said to take everything badly, and another to miss every sign of anger. A second explanation refers to the message: it was unclear. A third refers to neither alone. A reader who reads most messages as others do may read one kind of message differently.

The three explanations can be stated as shares of variance. Let many readers rate many messages. Some of the variation between single ratings is common to all readers of a message (the message part). Some is common to all ratings by one reader (the reader part). What is left belongs to the particular pairing of reader and message, or to the moment at which the rating was made.

The shares matter for practice. If the reader part is large, a correction for each reader, or advice to a reader about a general habit, removes much of the disagreement. If it is small, such a correction removes little, however real the habit is. If the message part is small, a statement such as "this message expresses annoyance" describes one reading and is not a property on which readers agree.

This paper estimates the shares for 28 labels in one public corpus and for ten items in a second. It asks four questions.

1. What shares of the variance of single ratings belong to the message, to the general tendency of the reader, and to the rest?
2. How consistent is the general tendency of a reader across messages?
3. Is any of the rest systematic, that is, can the way a given reader departs from other readers be predicted for a new message from its words and from the labels that other readers gave it?
4. How many readers are needed before an average is reliable, and how much does an adjustment for reader tendency reduce that number?

### 1.2 Previous work

**Variance components.** Dividing the variance of judgements among targets, judges, and their combination is the approach of generalizability theory (Brennan, 2001) and of the intraclass correlation (Shrout & Fleiss, 1979). In the study of person perception it is the basis of the social relations model (Kenny & La Voie, 1984). For judgements of faces, work of this kind has estimated how much is shared among perceivers and how much is particular to the perceiver (Hönekopp, 2006; Hehman et al., 2017), and Martinez et al. (2020) compared methods of estimating the shared and idiosyncratic parts. Kahneman et al. (2021) name the corresponding quantities in professional judgement level noise (differences in the general level of judges), stable pattern noise (a judge's particular response to particular cases), and occasion noise (variation of the same judge from one moment to another).

**Annotation.** Bayerl and Paul (2007) proposed generalizability theory for studies of manual annotation. Later work has argued that disagreement between annotators carries information and should be kept (Aroyo & Welty, 2015; Pavlick & Kwiatkowski, 2019; Uma et al., 2021; Plank, 2022), that individual labels should be released (Prabhakaran et al., 2021), and that models can be trained on the labels of each annotator (Davani et al., 2022). Chew et al. (2026) formulate human labelling as measurement, with four sources of variation, and apply the formulation to a corpus of natural language inference.

**The corpus used here.** GoEmotions (Demszky et al., 2020) is a corpus of Reddit comments with 27 emotion labels and "neutral". Öhman et al. (2026) used its individual ratings, together with two other corpora, to describe the structure of disagreement: raters differ in how many labels they use and in whether they merge or separate particular pairs of neighbouring labels. That study does not report shares of variance or the consistency of the rater effects across messages. This paper supplies both.

**A contrasting result.** Reader shares are not small in every task. Sadab and Sakhawat (2026) had three annotators rate, from 1 to 5, how well emoji summaries captured the emotion of Bangla sentences. The identity of the annotator accounted for 29.1% of the variance attributable to the random factors. Section 4.2 returns to this difference.

**Text-based communication.** Senders of electronic mail overestimate how well its tone will be understood (Kruger et al., 2005). Byron (2008) proposed that receivers tend to read emotion in electronic mail as more neutral or more negative than was intended. Gunraj et al. (2016) found that a one-word text message ending in a full stop was judged less sincere than the same message without one. These studies concern what is lost between sender and receiver. The present data contain no information on what the writer meant and concern only the differences among receivers.

### 1.3 Contributions

The paper adds the following to this work.

1. Shares of variance with standard errors for valence, three groups of labels, and all 28 labels, on the observed scale and on a latent scale.
2. A treatment of the adaptive collection of ratings in GoEmotions, in which two raters were added when the first three shared no label. A simulation shows that restricted maximum likelihood recovers the shares under this rule.
3. The finding that the tendency of a reader can be highly consistent across messages and still explain about 1% of the variance.
4. A cross-validated estimate of a lower bound, with a shuffled-identity control, for the systematic part of the combination of reader and message.
5. The number of readers needed for each label, before and after adjustment for reader tendency.
6. A repetition of the variance analysis in a second corpus with 7,912 readers, which shows where the reader share stays small and where it does not.
7. A design, with simulated precision, for separating the stable response of a reader to a message from momentary variation.

## 2. Data and methods

### 2.1 GoEmotions

The three files of raw ratings published with GoEmotions were used. They contain 211,225 ratings of 58,011 comments by 82 raters. Each row gives the comment, an anonymous number for the rater, and a value of 0 or 1 for each of 27 emotions and "neutral". Raters could choose several labels. According to Demszky et al. (2020), the raters were native speakers of English living in India, and the comments were short (3 to 30 tokens) and were shown without the surrounding conversation. Ratings marked "very unclear" by the rater (3,411, or 1.6%) were removed, which left 207,814 ratings of 58,009 comments.

The number of ratings per rater ranged from 1 to 10,508 (median 2,068). Among the retained ratings, 82.7% carried one label, 15.0% two, and 2.3% three or more. In this paper the raters are called readers and the comments messages. Results that require many ratings per reader use the 69 readers with at least 200 ratings.

### 2.2 Outcomes

Each label is an outcome with the value 1 if the reader chose it and 0 otherwise. Three groups follow the grouping of the corpus: positive (12 labels), negative (11), and ambiguous (confusion, curiosity, realization, and surprise). The outcome of a group is 1 if any label of the group was chosen. Valence is the positive outcome minus the negative outcome and takes the values −1, 0, and +1; the value 0 covers neutral and ambiguous readings and the rare ratings with both a positive and a negative label.

One of the 27 labels is reported here as "affection". It is the label with index 18 in the label list of the corpus (counting from 0, between "joy" and "nervousness"). The name was changed by the author; the outcome is unchanged.

### 2.3 Model

For one outcome, let y<sub>ij</sub> be the rating of message i by reader j:

y<sub>ij</sub> = μ + m<sub>i</sub> + r<sub>j</sub> + e<sub>ij</sub>

where m<sub>i</sub>, r<sub>j</sub>, and e<sub>ij</sub> are independent with mean 0 and variances V<sub>m</sub>, V<sub>r</sub>, and V<sub>e</sub>. The shares are V<sub>m</sub>/V, V<sub>r</sub>/V, and V<sub>e</sub>/V, with V = V<sub>m</sub> + V<sub>r</sub> + V<sub>e</sub>. The message share is the correlation between two different readers of the same message. The reader share is the correlation between ratings of two different messages by the same reader.

No reader rated the same message number twice. The term e<sub>ij</sub> therefore contains two things that cannot be separated by this model: the stable response of reader j to message i beyond the two main effects, and variation from one moment to another. It is called "the rest" throughout. For outcomes coded 0 or 1 it also contains the variation that arises from recording a graded impression as a choice.

The variances were estimated by restricted maximum likelihood (Patterson & Thompson, 1971). The message effects were integrated out analytically, so that only a matrix of the size of the number of readers had to be factorized. Appendix A gives the derivation. On simulated data with true variances of .30, .10, and .60 the program returned .296, .115, and .603.

A linear model for outcomes coded 0 or 1 gives shares on the observed scale. These depend on how often a label is used: for a rare label, the same agreement on an underlying scale gives a smaller share. For each outcome coded 0 or 1, the shares were therefore also converted to a latent scale. The latent message share is the correlation of two normal variables that, when cut at the threshold given by the frequency of the label, produce the covariance estimated on the observed scale; the latent reader share is defined in the same way.

### 2.4 Readers added because of disagreement

Each message was first given to three raters. If no emotion label was shared by at least two of them, two more raters were added (Demszky et al., 2020). The files agree with this rule for most messages. Of the messages with five ratings, 89.2% contain at least one set of three ratings with no shared label. Of those with three ratings, 1.07% have no shared label. The 10.8% of five-rated messages without such a set do not fit the rule, for a reason that is not known to the author.

Messages on which readers disagree are thus over-represented among ratings, and a simple average over pairs of ratings is biased. The addition of raters depended only on ratings that are in the data. Missing ratings are then missing at random in the sense of Rubin (1976), and inference by likelihood does not require a model of the rule. This argument holds exactly only when the likelihood is correctly specified, which a normal model for outcomes of 0 and 1 is not, and when all labels are modelled together. A simulation was therefore run with 0/1 outcomes, the reader frequencies of the corpus, and the rule of adding two raters (20 data sets; 38.5% of messages received five ratings). The target was the estimate from data in which every message received five ratings. Restricted maximum likelihood under the rule gave .275, .024, and .701 against a target of .273, .025, and .702. An estimator based on averages over pairs gave .255, .028, and .717, with a standard deviation of the reader share three times as large. The likelihood estimates are used for all shares.

For the agreement between two readers reported in Section 3.1, the pairs of a five-rated message were averaged over those sets of three that contain no shared label, because only such a set can have been the first three. The five-rated messages without such a set were left out of this calculation, as were messages with one, two, or four ratings.

### 2.5 Standard errors

Standard errors combine a jackknife that leaves out one reader at a time (82 replications) and a jackknife that leaves out one of 40 random groups of messages (Efron & Stein, 1981); the two variances were added. Readers contribute most of the uncertainty. A bootstrap that draws readers with replacement was tried first and rejected: a reader drawn twice supplies two identical ratings of the same message, which inflates the message share. Its interval for valence (.57 to .67) did not contain the estimate (.499).

### 2.6 Consistency of reader tendencies

The messages were divided at random into two halves. The model was fitted to each half, and the predicted reader effects of the 69 readers with at least 200 ratings were correlated between halves. A high correlation means that the tendencies are reproduced on different messages. The rank correlation is also given, because a few extreme readers can raise the ordinary correlation. The halves are random and not successive in time. The correlation therefore measures consistency across messages; it does not show that a tendency persists over weeks or months.

### 2.7 Prediction of reader-specific responses

Three nested predictions were compared by fivefold cross-validation with messages as units, so that all ratings of a message were either used for fitting or held out.

- **Message only.** A ridge regression common to all readers. The predictors are the proportion of the other readers of the message who chose each of the 28 labels, 60 components of the words of the message (word and word-pair weights reduced by singular value decomposition), and the logarithm of its length.
- **Plus reader tendency.** The mean residual of each reader in the fitting data, shrunk towards 0, is added.
- **Plus reader-specific weights.** For each reader with at least 200 ratings in the fitting data, a second ridge regression of the residuals on the same predictors is added. It allows the reader to respond differently from others to messages with certain words, or to messages that others label in a certain way.

The measure is the gain in explained variance of held-out ratings. The gain from the third step is an estimate of a lower bound for the systematic part of the rest, because it captures only what this regression can express. Intervals were obtained by resampling the readers' summed squared errors 2,000 times with the fitted models held fixed. As a control, the identities of the readers were shuffled across ratings and the whole procedure was repeated for valence, neutral, and curiosity. To see how much depends on the words, the third step was also run with reader-specific weights on the words and the length only.

The words of a held-out message were used without its ratings by the reader concerned. The ratings of other readers of that message were used, as they are in the message-only step.

### 2.8 Number of readers

With n readers, the reliability of the average is V<sub>m</sub>/(V<sub>m</sub> + (V<sub>r</sub> + V<sub>e</sub>)/n). The smallest n for which it reaches .80 was calculated for each outcome, and again with V<sub>r</sub> set to 0, which corresponds to a perfect adjustment for reader tendencies. The formula assumes that each message is rated by different readers drawn at random and that the average is used as an absolute value. If the same readers rate every message and only comparisons between messages matter, V<sub>r</sub> has no effect.

### 2.9 Final punctuation

As an exploratory analysis, messages of at most 30 words that end in one full stop (26,593) were compared with messages that end in a letter, a digit, or a closing square bracket, that is, without a mark (18,215). The mean outcome of each message was regressed on the ending, with a separate intercept for every length in words, and again within the forum in which the comment was posted. Standard errors allow for unequal variances. The comparison is observational, since the writers chose the ending.

### 2.10 Second corpus

The Measuring Hate Speech corpus (Kennedy et al., 2020; Sachdeva et al., 2022) contains 135,556 ratings of 39,565 social-media comments by 7,912 annotators. Each comment was rated on ten ordinal items, among them sentiment, respect, and insult. The median number of ratings per comment is 2, 10,077 comments have a single rating, and a reference set was rated by several hundred annotators each. The same model was fitted to each item. Standard errors were taken from the curvature of the restricted likelihood. Only the ratings were used. No comment from this corpus is quoted, and none was read for this paper. As a check, the model was fitted again without the 70 comments that were rated by more than 100 annotators each; they supply 43,227 ratings (32%).

### 2.11 Status of the analyses

The analyses were not preregistered. The first question was set before the data were opened. The punctuation analysis, the analysis of repeated texts, the latent scale, the choice of the three outcomes for the shuffled control, and the replacement of the bootstrap were decided during the work. No significance threshold is used to select results, and all 28 labels are reported.

## 3. Results

### 3.1 Two readers of one message

Two readers of the same message gave the same valence in 60.1% of pairs and opposite valence in 6.0%. In the remaining 33.9%, one reader gave a positive or negative reading and the other a reading of zero. Without the correction for added raters the figures are 63.9%, 5.0%, and 31.1%. If the five-rated messages that do not fit the rule are included with all their pairs, the figures are 61.6%, 5.5%, and 32.9%.

Disagreement about the direction of an emotion is thus uncommon. Disagreement about whether there is a positive or negative emotion at all is more than five times as frequent.

### 3.2 Shares of variance

Figure 1 and Table 1 give the shares. For valence, the message accounts for 49.9%, the reader for 1.1%, and the rest for 49.0%.

![Figure 1](../figures/rv-fig1-variance-shares.png)

Figure 1. Shares of the variance of single ratings. The number in the blue bar is the message share, and the number at the right is the reader share. "Affection" is the label with index 18 in the corpus.

Table 1. Shares of the variance of single ratings in GoEmotions, with jackknife standard errors in parentheses. "Used" is the percentage of ratings with the outcome; for valence it is the mean. Latent shares are not defined for valence.
| Outcome | Used | Message | Reader | Rest | Message, latent | Reader, latent |
|---|---|---|---|---|---|---|
| **Valence** | 0.135 | 49.9 (1.8) | 1.1 (0.2) | 49.0 (1.8) | – | – |
| **Any positive label** | 39.9 | 48.0 (1.7) | 2.2 (0.4) | 49.7 (1.5) | 68.9 | 3.6 |
| **Any negative label** | 26.4 | 40.2 (2.0) | 3.1 (0.7) | 56.7 (1.8) | 61.8 | 5.6 |
| **Any ambiguous label** | 14.1 | 29.7 (2.8) | 4.8 (0.7) | 65.5 (2.7) | 53.5 | 11.0 |
| gratitude | 5.6 | 73.3 (2.4) | 0.7 (0.4) | 26.0 (2.2) | 95.0 | 2.6 |
| affection | 3.9 | 53.3 (3.6) | 1.1 (0.4) | 45.7 (3.4) | 85.7 | 5.2 |
| amusement | 4.4 | 46.6 (4.5) | 0.6 (0.1) | 52.8 (4.4) | 80.4 | 2.8 |
| admiration | 8.2 | 43.2 (2.7) | 1.5 (0.6) | 55.3 (2.5) | 73.7 | 4.8 |
| fear | 1.5 | 33.2 (3.1) | 1.2 (0.5) | 65.6 (3.0) | 74.8 | 9.5 |
| remorse | 1.2 | 32.0 (5.3) | 0.7 (0.3) | 67.3 (5.2) | 74.9 | 6.8 |
| curiosity | 4.7 | 31.3 (5.1) | 4.0 (1.0) | 64.8 (4.7) | 65.3 | 15.2 |
| sadness | 3.3 | 27.0 (3.3) | 1.7 (0.5) | 71.3 (3.2) | 63.1 | 8.6 |
| surprise | 2.7 | 26.8 (2.6) | 1.6 (0.6) | 71.6 (2.5) | 64.5 | 9.1 |
| optimism | 4.2 | 26.2 (3.9) | 2.3 (0.4) | 71.6 (3.9) | 59.9 | 9.9 |
| anger | 3.9 | 25.8 (2.4) | 1.0 (0.2) | 73.2 (2.3) | 60.1 | 4.7 |
| joy | 3.8 | 25.4 (2.2) | 1.3 (0.4) | 73.3 (2.2) | 59.6 | 6.4 |
| neutral | 26.6 | 24.4 (1.6) | 9.9 (2.0) | 65.6 (1.9) | 40.4 | 17.4 |
| confusion | 3.5 | 21.3 (2.2) | 1.7 (0.3) | 77.0 (2.2) | 54.7 | 8.3 |
| caring | 2.9 | 21.1 (3.6) | 1.8 (0.5) | 77.1 (3.5) | 56.2 | 9.9 |
| desire | 1.8 | 20.9 (3.4) | 1.3 (0.3) | 77.8 (3.3) | 59.7 | 9.3 |
| disgust | 2.6 | 18.2 (3.3) | 2.7 (1.6) | 79.1 (3.3) | 52.8 | 14.5 |
| excitement | 2.7 | 17.9 (2.5) | 1.1 (0.3) | 81.1 (2.5) | 51.7 | 6.3 |
| disapproval | 5.5 | 17.1 (2.8) | 4.2 (0.8) | 78.7 (2.7) | 43.6 | 14.7 |
| approval | 8.5 | 14.0 (2.8) | 5.6 (1.2) | 80.4 (2.5) | 33.6 | 15.7 |
| annoyance | 6.6 | 13.7 (3.0) | 3.4 (0.6) | 82.9 (2.9) | 35.6 | 11.2 |
| embarrassment | 1.2 | 13.5 (2.8) | 6.2 (5.1) | 80.3 (4.6) | 51.3 | 33.8 |
| disappointment | 4.1 | 11.9 (1.7) | 3.0 (0.9) | 85.2 (1.6) | 36.6 | 12.6 |
| grief | 0.3 | 11.5 (3.0) | 1.2 (0.7) | 87.3 (2.9) | 57.1 | 20.0 |
| relief | 0.6 | 11.3 (2.7) | 0.5 (0.3) | 88.2 (2.7) | 52.3 | 7.9 |
| realization | 4.2 | 10.7 (4.8) | 4.6 (0.7) | 84.7 (4.6) | 33.8 | 17.7 |
| nervousness | 0.9 | 10.2 (2.2) | 2.6 (1.8) | 87.2 (2.6) | 47.3 | 21.9 |
| pride | 0.6 | 9.5 (2.3) | 3.4 (2.8) | 87.1 (3.2) | 48.3 | 28.9 |

Three patterns are visible.

*The message share differs greatly between labels.* It is 73.3% for gratitude and 13.7% for annoyance, although the two labels are used about equally often (5.6% and 6.6% of ratings). Frequency alone therefore does not account for the difference. Across the 28 labels the rank correlation between frequency and message share is .36.

*Labels with a high message share tend to have conventional words.* Of the messages that at least half of the readers marked as gratitude, 89.6% contain "thank", "thx", "appreciate", "grateful", or a form of these. For remorse, 93.1% contain "sorry", "apologize", "regret", or a form of these, and for amusement 78.3% contain a word or sign of laughter. For annoyance, a list of six common words of irritation is found in 29.7%, and for approval a list of words of agreement in 29.8%. The lists are short and were written for this check, so the percentages indicate a difference in kind and are not measurements of vocabulary.

*The reader share is small for every label.* It exceeds 5% only for approval (5.6%), embarrassment (6.2%), and neutral (9.9%). On the latent scale it is larger, with a median of 9.7% and a maximum of 33.8% for embarrassment, a label used in 1.2% of ratings, whose reader share has a large standard error. For neutral the latent share is 17.4%. The statement that the reader share is small therefore refers to the variation of the ratings as they are recorded. It holds least well for "neutral" and for some rare labels, such as embarrassment, pride, and nervousness.

### 3.3 Consistent but small

The tendencies of individual readers are reproduced across messages. For the 69 readers with at least 200 ratings, the correlation between the tendencies estimated from two separate halves of the messages is .94 for valence and .99 for neutral. Across the 28 labels the median is .94 and the lowest value .76 (relief, used in 0.6% of ratings). The rank correlations are .93 for valence and .99 for neutral, with a median of .90 and a lowest value of .74 (grief). For embarrassment the ordinary correlation of .99 depends on a few extreme readers; the rank correlation is .77.

![Figure 2](../figures/rv-fig2-consistency-and-size.png)

Figure 2. Consistency of reader tendencies across messages and the variance they account for. Each point is one label; the orange point is valence.

Consistency and size are different properties (Figure 2). A reader who gives slightly more negative readings than others in one half of the messages does so in the other half as well, and an average over a thousand messages detects a slight difference reliably. On a single message the difference is slight. For valence the standard deviation of the reader effect is 0.074 on a scale from −1 to +1. The estimated average valence of the 69 readers runs from −.04 to .40, and the middle 80% lie between .05 and .22.

The largest individual differences concern the threshold for reporting any emotion. The estimated rate of "neutral" is 10% for the reader at the tenth percentile and 42% for the reader at the ninetieth; the extremes are 4% and 73%.

### 3.4 Part of the rest is systematic

Figure 3 and Table 2 show the gain from reader-specific weights. For valence, the message-only prediction, which uses the labels of the other readers and the words of the message, explains 38.6% of the variance of held-out ratings. Adding reader tendencies raises this by 0.9 percentage points, and adding reader-specific weights by a further 1.1 (95% interval 0.5 to 2.0). For curiosity the two gains are 3.0 and 8.7 points, for remorse 0.4 and 7.6, and for amusement 0.7 and 6.8. The interval for reader-specific weights lies above zero for 24 of the 28 labels. The exceptions are embarrassment, nervousness, pride, and relief, each used in fewer than 1.3% of ratings.

![Figure 3](../figures/rv-fig3-reader-specific-gain.png)

Figure 3. Gain in explained variance of held-out ratings when each reader is given weights of his or her own for the predictors. Grey points are controls in which reader identities were shuffled.

With shuffled identities the gain is negative (−1.1, −1.5, and −1.6 points for valence, neutral, and curiosity). Fitting separate weights to readers who do not differ costs accuracy, so the positive gains are, if anything, underestimates.

Most of the gain comes from the labels of the other readers. With reader-specific weights on the words and the length only, the gain is 0.1 points for valence (95% interval −0.1 to 0.4), 0.0 for annoyance (−0.4 to 0.4), 1.5 for curiosity (0.9 to 2.3), 3.5 for remorse (2.3 to 4.7), and 3.9 for amusement (2.3 to 6.0). The interval lies above zero for 15 of the 28 labels.

Readers therefore differ in how their choice of a label depends on what others see in the message, and, for some labels, on its words. For 20 of the 28 labels, the point estimate of the gain from reader-specific weights is larger than that from the general tendency. The systematic part found here is still a small fraction of the rest: 1.1 of 49.0 points for valence and 8.7 of 64.8 for curiosity.

### 3.5 Number of readers

Figure 4 shows the reliability of an average for four outcomes. For a reliability of .80, gratitude needs 2 readers, valence 5, anger 12, and annoyance 26. With three readers, the usual number in this corpus, the reliability is .89 for gratitude, .75 for valence, .51 for anger, and .32 for annoyance.

![Figure 4](../figures/rv-fig4-readers-needed.png)

Figure 4. Reliability of the average rating as a function of the number of readers. Dots mark the smallest number at which .80 is reached.

A perfect adjustment for reader tendencies would reduce the number from 5 to 4 for valence, from 26 to 25 for annoyance, and from 13 to 11 for neutral, and would leave it unchanged for gratitude and anger. For valence the change reflects rounding (4.02 against 3.93). Table 2 gives both numbers for every label.

Table 2. Split-half correlation of reader tendencies, gains in explained variance of held-out ratings in percentage points (95% interval in parentheses), and the number of readers for a reliability of .80, before and after a perfect adjustment for reader tendencies.
| Outcome | Consistency, r | Gain, reader tendency | Gain, reader-specific weights | Readers needed | Readers after adjustment |
|---|---|---|---|---|---|
| **Valence** | .94 | 0.9 (0.6 to 1.3) | 1.1 (0.5 to 2.0) | 5 | 4 |
| **Any positive label** | – | 2.0 (1.2 to 3.0) | 1.7 (1.0 to 2.4) | 5 | 5 |
| **Any negative label** | – | 2.5 (1.5 to 3.8) | 1.2 (0.5 to 2.1) | 6 | 6 |
| **Any ambiguous label** | – | 4.9 (3.1 to 6.8) | 4.4 (3.0 to 5.8) | 10 | 9 |
| gratitude | .85 | 0.4 (0.2 to 0.7) | 2.0 (0.9 to 3.2) | 2 | 2 |
| affection | .94 | 1.0 (0.5 to 1.6) | 5.4 (3.2 to 8.7) | 4 | 4 |
| amusement | .87 | 0.7 (0.5 to 1.0) | 6.8 (4.4 to 10.0) | 5 | 5 |
| admiration | .94 | 0.9 (0.6 to 1.4) | 2.6 (1.7 to 3.8) | 6 | 6 |
| fear | .93 | 0.7 (0.3 to 1.2) | 0.9 (0.1 to 1.7) | 9 | 8 |
| remorse | .88 | 0.4 (0.3 to 0.7) | 7.6 (5.4 to 10.2) | 9 | 9 |
| curiosity | .98 | 3.0 (2.2 to 4.0) | 8.7 (6.2 to 11.5) | 9 | 9 |
| sadness | .90 | 1.0 (0.6 to 1.4) | 3.1 (1.7 to 4.6) | 11 | 11 |
| surprise | .89 | 0.8 (0.5 to 1.2) | 0.9 (0.4 to 1.5) | 11 | 11 |
| optimism | .96 | 2.6 (1.6 to 3.5) | 5.5 (2.7 to 8.0) | 12 | 11 |
| anger | .89 | 0.9 (0.6 to 1.4) | 1.3 (0.5 to 2.2) | 12 | 12 |
| joy | .92 | 0.9 (0.6 to 1.3) | 2.9 (1.7 to 4.4) | 12 | 12 |
| neutral | .99 | 9.3 (5.1 to 14.4) | 3.9 (2.7 to 5.4) | 13 | 11 |
| confusion | .96 | 1.5 (1.0 to 2.1) | 3.7 (2.0 to 5.5) | 15 | 15 |
| caring | .95 | 1.9 (0.8 to 3.5) | 3.9 (2.0 to 5.7) | 15 | 15 |
| desire | .93 | 1.0 (0.6 to 1.4) | 3.8 (2.4 to 5.4) | 16 | 15 |
| disgust | .96 | 1.5 (0.8 to 2.3) | 3.2 (1.7 to 4.7) | 18 | 18 |
| excitement | .91 | 0.7 (0.5 to 1.0) | 2.2 (1.1 to 3.2) | 19 | 19 |
| disapproval | .97 | 2.9 (2.1 to 3.9) | 3.3 (2.4 to 4.3) | 20 | 19 |
| approval | .98 | 4.7 (3.1 to 6.9) | 2.4 (1.6 to 3.4) | 25 | 23 |
| annoyance | .97 | 2.9 (2.0 to 3.9) | 2.8 (1.4 to 4.1) | 26 | 25 |
| embarrassment | .99 | 1.8 (0.4 to 4.2) | 0.5 (−0.6 to 1.7) | 26 | 24 |
| disappointment | .97 | 1.7 (1.0 to 2.5) | 0.9 (0.4 to 1.6) | 30 | 29 |
| grief | .90 | 0.4 (0.2 to 0.8) | 1.5 (0.1 to 3.0) | 31 | 31 |
| relief | .76 | 0.2 (0.1 to 0.4) | −0.6 (−1.4 to 0.4) | 32 | 32 |
| realization | .97 | 5.7 (3.6 to 7.2) | 4.7 (1.1 to 7.3) | 34 | 32 |
| nervousness | .96 | 1.1 (0.2 to 2.2) | 1.7 (−0.3 to 3.8) | 36 | 35 |
| pride | .94 | 1.1 (0.4 to 2.5) | 0.6 (−0.6 to 1.8) | 39 | 37 |

### 3.6 Final full stop

Messages that end in a full stop were read as negative more often than messages of the same length that end without a mark, by 2.2 percentage points (standard error 0.3), and their mean valence was lower by .033 (.006). Within the same forum the differences are 2.2 points (0.3) and .031 (.006). Among messages of at most six words the difference in negative readings is 1.6 points (0.8), and no difference in valence was detected (−.001, standard error .015).

The direction agrees with the experimental result of Gunraj et al. (2016). The size can be compared with differences between readers: the standard deviation of the reader effect on negative readings is 7.5 points. The full stop is not shown to be a cause: writers who end with one may also choose different words.

### 3.7 Second corpus

Table 3 gives the shares for the ten items of the Measuring Hate Speech corpus. For sentiment, respect, insult, and whether a comment attacks or defends a group, the reader accounts for 0.9%, 1.0%, 1.8%, and 1.9% of the variance, close to the 1.1% for valence in GoEmotions. The share is larger for the other six items: 6.0% for the overall judgement of hate speech, 6.6% for humiliation, 8.4% for status, 9.7% for violence, 12.4% for genocide, and 17.3% for dehumanization. For every item the rest exceeds the reader share.

Table 3. Shares of the variance of single ratings in the Measuring Hate Speech corpus, with model-based standard errors in parentheses.
| Item | Message | Reader | Rest |
|---|---|---|---|
| sentiment | 71.5 (0.2) | 0.9 (0.0) | 27.6 |
| respect | 69.3 (0.2) | 1.0 (0.1) | 29.7 |
| insult | 64.4 (0.2) | 1.8 (0.1) | 33.8 |
| humiliate | 55.1 (0.3) | 6.6 (0.1) | 38.3 |
| attack or defend | 54.5 (0.3) | 1.9 (0.1) | 43.5 |
| violence | 49.0 (0.3) | 9.7 (0.2) | 41.3 |
| hate speech | 48.8 (0.3) | 6.0 (0.1) | 45.2 |
| genocide | 37.7 (0.3) | 12.4 (0.2) | 49.9 |
| dehumanize | 37.3 (0.3) | 17.3 (0.3) | 45.4 |
| status | 36.9 (0.3) | 8.4 (0.2) | 54.7 |

The two corpora differ in the raters, the platforms, the scales, and the selection of comments. The message share in the second corpus is raised by its construction, since comments were chosen to cover the whole range from supportive to hateful. The standard errors in Table 3 assume that the normal model is correct and do not cover the choice of comments. Without the 70 comments that were rated by more than 100 annotators, the reader share is 1.5% for sentiment, 1.6% for respect, 2.6% for insult, 11.9% for violence, 15.0% for genocide, and 19.3% for dehumanization, and the message share for genocide rises from 37.7% to 45.1%. The sizes of the message shares should therefore not be compared between the corpora. The order of the items within the second corpus is the informative result.

### 3.8 Robustness

The shares for valence were recomputed on three subsets: readers with at least 1,000 ratings (message .502, reader .012, rest .486), all readers except the three who chose 1.6 or more labels per rating on average (.499, .011, .490), and ratings with a single label (.466, .011, .523). For negative, neutral, and anger the reader share changed by at most .007 in these subsets.

Two estimates were made from the first three ratings only, using one possible first set for each five-rated message. Restricted maximum likelihood gave .515, .012, and .473 for valence. Averages over pairs of ratings, which do not assume a normal distribution, gave .521 for the message and .009 for the reader, or .022 if every reader has the same weight. The message share is thus about two points higher than in Table 1, and the reader share remains between one and about two hundredths.

### 3.9 The same reader and the same text

Some very short texts occur under several message numbers, and a few readers rated the same text more than once. This gives a first indication of momentary variation. There are 160 such pairs of ratings, by 34 readers on 66 texts with a median length of 2 words. For comparison, pairs of ratings by two different readers of the same texts were taken, also across message numbers. The same reader gave the same valence in 90.6% of pairs, and two different readers in 84.8%. The mean squared difference in valence within a reader was 50% of that between readers (95% interval over texts 12% to 79%). When the 59 pairs that contain "thank" are left out, it was 52%.

If this ratio held for ordinary messages, about half of the disagreement between two readers would also occur within one reader. The texts are too few, too short, and too conventional to support that conclusion. They show that the momentary part is probably not negligible, and that readers are also not interchangeable.

## 4. Discussion

### 4.1 Answers to the four questions

About half of the variance of valence is common to the readers of a message, about one hundredth is the general tendency of the reader, and about half is neither. The general tendency is highly consistent across messages. Part of the rest can be predicted from who is reading and how other readers labelled the message. An average of five readers is reliable for valence, and for annoyance 26 readers are needed; adjusting for tendencies changes these numbers by at most one.

In the terms of Kahneman et al. (2021), the reader part corresponds to level noise, and the rest to stable pattern noise and occasion noise, together with the effect of recording a graded impression as a choice. The gains in Section 3.4 show that pattern noise is present, and the repeated texts in Section 3.9 suggest that occasion noise is present as well.

### 4.2 Why a consistent tendency can explain little

A tendency is estimated over thousands of messages, so that even a slight one becomes visible. A single reading is governed by the message and by the response of this reader to this content. The statement "she reads everything negatively" can be correct as an average, and can still be a poor explanation of why she read one particular message as negative.

The size of the reader share depends on what is judged. It was 29.1% of the random variance in the emoji study of Sadab and Sakhawat (2026), in which three annotators judged how well a summary captured an emotion. In the second corpus it was 0.9% for sentiment and 17.3% for dehumanization, although the same people rated both items for the same comments. The format of the answer does not explain the difference between these two items, since both use an ordinal scale.

One account fits most of these results. Whether a comment is positive or negative, respectful or insulting, is judged by conventions that readers of a language share. Whether it dehumanizes or lowers a group's standing requires a criterion that each reader has to supply. In GoEmotions, "neutral" has the largest reader share, and it depends on where a reader sets the threshold for reporting any emotion. On this account the reader share is an index of how far a question leaves the criterion to the reader. It does not explain without further assumptions why the share is also high for violence and genocide, and the distribution of answers differs between the items. The account was formed after the results were seen. It predicts that giving readers an explicit criterion with examples lowers the reader share of an item such as dehumanization and leaves that of sentiment nearly unchanged. This has not been tested.

### 4.3 Consequences

**For the construction of corpora.** Three raters give a reliability of .75 for valence but of less than .40 for eleven of the 28 labels in this scheme. A single target number of raters for all labels wastes ratings on gratitude and gives an unreliable average for annoyance. The numbers in Table 2 can be used to plan the number of raters by label.

**For models that predict emotion.** The message share is the largest proportion of the variance of single ratings that a prediction from the message alone can explain, for readers of this kind. A model trained to give one answer for annoyance is asked to predict an outcome of which 13.7% is common to readers. Reporting the message share beside the explained variance of a model would show how much of the unexplained part could still be reduced.

**For software that labels the tone of a message.** A statement such as "this message expresses annoyance" reports, at best, how some readers would take it. For labels with a low message share, a distribution ("some readers would see annoyance here") describes the data better than a single label.

**For the adjustment of raters.** Removing the mean of each rater is inexpensive, but it does little for the reliability of emotion labels here. For judgements such as dehumanization it removes more. Additional raters, or models with separate outputs for each rater (Davani et al., 2022), address the larger part.

**For readers and writers.** The data come from strangers who read isolated comments, and no advice about a conversation between people who know each other follows from them. What they show is limited to this: when two readers differ about a short message without its context, a general tendency of one of them to read negatively explains little of the difference.

### 4.4 Relation to Wave-Core Theory

The question of this paper arose from Wave-Core Theory, a set of three terms for describing situations that the author has proposed (Mekaru, 2026). The terms are defined as follows. The core is the present central axis of a person or a thing. Resonance is the mutual action of cores on one another, through which a change arises in each. Projection is what comes out. It includes words, actions, and how a thing appears.

In these terms a message is a projection, and the question is how far a reading is fixed by the projection alone. The analysis answers a part of that question: for valence about half, for gratitude about three quarters, for annoyance about one seventh. The other two terms are not measured. A consistent tendency in choosing labels is an observable regularity and is not itself the core. Resonance requires a change in each side, and ratings of comments by strangers record no change in the writer or in the reader.

The results do not depend on the three terms and can be stated without them, as Sections 1 to 3 do. The paper is not evidence that the terms are more useful than those of generalizability theory or of Kahneman et al. (2021). At present it cannot be said that the three terms have utility superior to that of existing terms. This means that such utility has not been shown; it does not mean that it has been refuted.

### 4.5 Limitations

1. **Momentary variation is not separated from stable response.** Apart from the few repeated texts of Section 3.9, no reader rated a text twice. The rest is an upper bound for the stable combination of reader and message, and the gain in Section 3.4 is an estimate of a lower bound. Whether reader tendencies persist over time is also unknown.
2. **Readers.** The readers of GoEmotions were English speakers in India who rated comments from an American platform. Cultural distance may raise the rest or lower the message share. The 82 readers are not a sample of a defined population.
3. **No context.** Comments were shown without the conversation. The shares do not apply to messages between people who know each other.
4. **No access to what the writer felt.** Agreement among readers is not accuracy. On the difficulty of inferring emotion from what is outwardly visible, see Barrett et al. (2019).
5. **Labels.** The outcomes are choices from a list. Part of the disagreement may concern the meaning of neighbouring labels, such as annoyance and anger, and not the emotion perceived. The message shares of the broader groups (30% to 48%) are higher than those of most single labels, as this would lead one to expect.
6. **Linear model.** Shares on the observed scale depend on the frequency of a label. The latent scale rests on an assumption of normality that was not tested.
7. **Precision by reader.** Thirteen readers have fewer than 200 ratings and do not enter the analysis of consistency.
8. **Second corpus.** It has no emotion labels, its comments were selected for a different purpose, and only the shares of variance were examined.

### 4.6 A design that would separate the rest

The open question is how much of the rest is a stable response of a reader to a message. It can be answered by asking the same readers to rate the same messages twice, some time apart, in a fully crossed design. Table 4 gives the precision for three sizes of study, from 400 simulated data sets each, with normally distributed ratings. The true shares were set to those of valence (message .50, reader .01), with the rest divided in three ways between stable response and momentary variation.

Table 4. Simulated precision of a crossed design with two ratings of every message by every reader. Entries are the standard deviation of the estimated share of the stable response.
| Readers | Messages | Ratings in total | Ratings per reader | True share .10 | True share .25 | True share .40 |
|---|---|---|---|---|---|---|
| 40 | 60 | 4,800 | 120 | .014 | .025 | .039 |
| 60 | 100 | 12,000 | 200 | .010 | .019 | .029 |
| 100 | 100 | 20,000 | 200 | .009 | .020 | .029 |

With 40 readers and 60 messages, each reader gives 120 ratings, and the share of the stable response is estimated with a standard deviation of .014 to .039. This is enough to distinguish the three cases. The following results would count against the interpretation offered in this paper.

- If the share of the stable response is below .05, the rest is almost entirely momentary, and the stable response of a particular reader to a particular message is only a small part of it.
- If the reader share exceeds .10 for valence in readers of the platform's own language community, the conclusion "consistent but small" is limited to the raters of GoEmotions.
- If the reader share rises above .10 when the messages come from people the reader knows, the conclusion does not extend to personal communication.

The study has not been carried out.

## 5. Conclusion

In two public corpora, the general tendency of a reader accounts for about 1% of the variation in how positive or negative a short comment is read to be. In GoEmotions the tendency is also highly consistent across messages, so its small share does not reflect unreliable measurement. The share is larger for some other judgements, up to 17% for dehumanization in the second corpus. The message share is about three quarters for gratitude, one half for valence, and one seventh for annoyance. Most of the remaining variation is neither common to readers nor a general tendency. It contains the response of a particular reader to a particular message, variation from one moment to another, and the effect of recording a graded impression as a choice. Repeated ratings are needed to divide it further.

## Declarations

**Type of document.** Secondary analysis of public data.

**Data.** GoEmotions raw ratings: https://github.com/google-research/google-research/tree/master/goemotions (Apache License 2.0). Measuring Hate Speech: https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech (CC BY 4.0). SHA-256 values of the files used are listed with the code. No new data were collected from people, and no attempt was made to identify a rater or a writer.

**Code.** All programs and result files are in the folder `analysis/reader-variance` of https://github.com/dv9m59gnz8-cyber/wave-core-theory .

**Review.** The paper has not been peer reviewed.

**Use of conversational AI.** The analysis, the programs, and the text were produced with a conversational AI system (Claude), and they were checked only by conversational AI. The author set the direction of the work. The author does not read English and had not read this text when it was posted.

**Literature.** The parts of Demszky et al. (2020), Öhman et al. (2026), Chew et al. (2026), and Sadab and Sakhawat (2026) that are used here were read. For the other sources the bibliographic record was checked, and the description rests on the abstract or on general knowledge of the source.

**Interests.** The author is the originator of the three terms in Section 4.4 and is preparing a book about them.

**Funding.** No funding was received.

**Licence.** CC BY 4.0.

## References

Aroyo, L., & Welty, C. (2015). Truth is a lie: Crowd truth and the seven myths of human annotation. *AI Magazine*, 36(1), 15–24. https://doi.org/10.1609/aimag.v36i1.2564

Barrett, L. F., Adolphs, R., Marsella, S., Martinez, A. M., & Pollak, S. D. (2019). Emotional expressions reconsidered: Challenges to inferring emotion from human facial movements. *Psychological Science in the Public Interest*, 20(1), 1–68. https://doi.org/10.1177/1529100619832930

Bayerl, P. S., & Paul, K. I. (2007). Identifying sources of disagreement: Generalizability theory in manual annotation studies. *Computational Linguistics*, 33(1), 3–8. https://doi.org/10.1162/coli.2007.33.1.3

Brennan, R. L. (2001). *Generalizability theory*. Springer. https://doi.org/10.1007/978-1-4757-3456-0

Byron, K. (2008). Carrying too heavy a load? The communication and miscommunication of emotion by email. *Academy of Management Review*, 33(2), 309–327. https://doi.org/10.5465/amr.2008.31193163

Chew, R., Eckman, S., Kern, C., & Kreuter, F. (2026). *From ground truth to measurement: A statistical framework for human labeling*. arXiv:2604.07591. https://arxiv.org/abs/2604.07591

Davani, A. M., Díaz, M., & Prabhakaran, V. (2022). Dealing with disagreements: Looking beyond the majority vote in subjective annotations. *Transactions of the Association for Computational Linguistics*, 10, 92–110. https://doi.org/10.1162/tacl_a_00449

Demszky, D., Movshovitz-Attias, D., Ko, J., Cowen, A., Nemade, G., & Ravi, S. (2020). GoEmotions: A dataset of fine-grained emotions. In *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics* (pp. 4040–4054). https://doi.org/10.18653/v1/2020.acl-main.372

Efron, B., & Stein, C. (1981). The jackknife estimate of variance. *The Annals of Statistics*, 9(3), 586–596. https://doi.org/10.1214/aos/1176345462

Gunraj, D. N., Drumm-Hewitt, A. M., Dashow, E. M., Upadhyay, S. S. N., & Klin, C. M. (2016). Texting insincerely: The role of the period in text messaging. *Computers in Human Behavior*, 55, 1067–1075. https://doi.org/10.1016/j.chb.2015.11.003

Hehman, E., Sutherland, C. A. M., Flake, J. K., & Slepian, M. L. (2017). The unique contributions of perceiver and target characteristics in person perception. *Journal of Personality and Social Psychology*, 113(4), 513–529. https://doi.org/10.1037/pspa0000090

Hönekopp, J. (2006). Once more: Is beauty in the eye of the beholder? Relative contributions of private and shared taste to judgments of facial attractiveness. *Journal of Experimental Psychology: Human Perception and Performance*, 32(2), 199–209. https://doi.org/10.1037/0096-1523.32.2.199

Kahneman, D., Sibony, O., & Sunstein, C. R. (2021). *Noise: A flaw in human judgment*. Little, Brown Spark.

Kennedy, C. J., Bacon, G., Sahn, A., & von Vacano, C. (2020). *Measuring a hate speech spectrum with faceted Rasch item response theory and perspective-aware, explainable-by-design deep learning* (version 2, 2026; first posted under another title). arXiv:2009.10277. https://arxiv.org/abs/2009.10277

Kenny, D. A., & La Voie, L. (1984). The social relations model. *Advances in Experimental Social Psychology*, 18, 141–182. https://doi.org/10.1016/S0065-2601(08)60144-6

Kruger, J., Epley, N., Parker, J., & Ng, Z.-W. (2005). Egocentrism over e-mail: Can we communicate as well as we think? *Journal of Personality and Social Psychology*, 89(6), 925–936. https://doi.org/10.1037/0022-3514.89.6.925

Martinez, J. E., Funk, F., & Todorov, A. (2020). Quantifying idiosyncratic and shared contributions to judgment. *Behavior Research Methods*, 52(4), 1428–1444. https://doi.org/10.3758/s13428-019-01323-0

Mekaru, M. (2026). *Wave-Core Theory (波核理論): Research materials* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25514334

Öhman, E., Koufakou, A., & Diegoli, E. (2026). *The structure of disagreement in emotion annotation*. arXiv:2611.01539. https://arxiv.org/abs/2611.01539

Patterson, H. D., & Thompson, R. (1971). Recovery of inter-block information when block sizes are unequal. *Biometrika*, 58(3), 545–554. https://doi.org/10.1093/biomet/58.3.545

Pavlick, E., & Kwiatkowski, T. (2019). Inherent disagreements in human textual inferences. *Transactions of the Association for Computational Linguistics*, 7, 677–694. https://doi.org/10.1162/tacl_a_00293

Plank, B. (2022). The "problem" of human label variation: On ground truth in data, modeling and evaluation. In *Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing* (pp. 10671–10682). https://doi.org/10.18653/v1/2022.emnlp-main.731

Prabhakaran, V., Mostafazadeh Davani, A. M., & Díaz, M. (2021). On releasing annotator-level labels and information in datasets. In *Proceedings of the Joint 15th Linguistic Annotation Workshop and 3rd Designing Meaning Representations Workshop* (pp. 133–138). https://doi.org/10.18653/v1/2021.law-1.14

Rubin, D. B. (1976). Inference and missing data. *Biometrika*, 63(3), 581–592. https://doi.org/10.1093/biomet/63.3.581

Sachdeva, P. S., Barreto, R., von Vacano, C., & Kennedy, C. J. (2022). Assessing annotator identity sensitivity via item response theory: A case study in a hate speech corpus. In *2022 ACM Conference on Fairness, Accountability, and Transparency* (pp. 1585–1603). https://doi.org/10.1145/3531146.3533216

Sadab, F., & Sakhawat, A. (2026). *Two emojis of difference: What multilingual affective generation benchmarks actually measure*. arXiv:2609.29445. https://arxiv.org/abs/2609.29445

Shrout, P. E., & Fleiss, J. L. (1979). Intraclass correlations: Uses in assessing rater reliability. *Psychological Bulletin*, 86(2), 420–428. https://doi.org/10.1037/0033-2909.86.2.420

Uma, A. N., Fornaciari, T., Hovy, D., Paun, S., Plank, B., & Poesio, M. (2021). Learning from disagreement: A survey. *Journal of Artificial Intelligence Research*, 72, 1385–1470. https://doi.org/10.1613/jair.1.12752

## Appendix A. Estimation

Let N ratings be given by R readers to M messages, with n<sub>i</sub> ratings of message i. Write the model as y = Xβ + e, where the columns of X are a constant and one indicator for each reader, and the reader coefficients have variance V<sub>r</sub>. For the n<sub>i</sub> ratings of message i, the covariance matrix of the message effect and the rest together is V<sub>e</sub> I + V<sub>m</sub> J, where J is a matrix of ones. Its inverse is

(1/V<sub>e</sub>) [ I − c<sub>i</sub> J ], with c<sub>i</sub> = V<sub>m</sub> / (V<sub>e</sub> + n<sub>i</sub> V<sub>m</sub>),

and its log determinant is n<sub>i</sub> log V<sub>e</sub> + log(1 + n<sub>i</sub> V<sub>m</sub>/V<sub>e</sub>). The matrix products needed for the likelihood therefore depend on the messages only through sums within a message. Messages with the same n<sub>i</sub> share the same c<sub>i</sub>, so that the sums can be formed once for each value of n<sub>i</sub> (1 to 5) and reused at every step. With G = X′W X + D, where W is the inverse covariance above and D has 1/V<sub>r</sub> on the diagonal for the readers and 0 for the constant, minus twice the restricted log likelihood is, up to a constant,

Σ<sub>i</sub> log |V<sub>e</sub> I + V<sub>m</sub> J| + R log V<sub>r</sub> + log |G| + y′W y − b′G<sup>−1</sup> b, with b = X′W y.

It was minimized over the logarithms of the three variances. One fit for 207,814 ratings takes less than a second on an ordinary computer. For the second corpus, with 7,912 readers, V<sub>e</sub> was profiled out and the two ratios were found by a simplex search.

## Appendix B. Use with other corpora

The program `reml.py` needs three columns: message, reader, and value. The call is

`c = Crossed(message_codes, reader_codes); Vm, Vr, Ve = c.fit(values)`

where the codes are integers from 0. The conditions for the interpretation given here are as follows.

1. Readers are identified by a constant number across messages. Many published corpora omit this.
2. Readers overlap: most messages have two or more readers, and readers are not confined to separate sets of messages.
3. Messages were assigned to readers without regard to content. If readers chose their messages, the reader share contains differences between the messages.
4. If ratings were added in response to disagreement, the added ratings are kept and the rule is reported.
5. The shares are reported with the frequency of the label and the numbers of readers and messages.
