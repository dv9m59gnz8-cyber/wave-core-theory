# Does a longer explanation divide its readers? Hypotheses, predictions, and tests for others to run (version 1, 29 December 2026)

Author: Masatsune Mekaru (銘苅 将永, ORCID iD 0009-0005-9732-0813), independent researcher (not affiliated with a university or research institution).

## Abstract

**Question.** When a message may be misread, a common response is to explain more. This paper asks when that response has the opposite effect, so that a longer message is taken in more different ways than a short one.

**Proposal.** Each statement added to a message can be taken by a reader as its main point. The first hypothesis is that added statements divide readers when they offer a different main point, and not because of the number of words. The second is that readers do not fully notice the division. The third is that one question about the main point brings writer and reader closer than a further explanation of the same length. Three rival explanations are stated: the amount of text, the weakening of a judgement by irrelevant information, and mixed content.

**Tests.** Seven predictions are derived. An experiment with six versions of each message is designed to distinguish the first hypothesis from its rivals, and a second experiment compares a question with a further explanation. For each prediction the result that would count against it is stated in advance. A version that a group of about ten people can carry out with paper is included.

**Status.** The hypotheses have not been tested, and the author is not in a position to run the experiments. Researchers, teachers, and organizations are invited to test them. Section 7 sets out what might become possible in work messages, public notices, conversational AI, translation, and teaching if the predictions hold. Section 8 states what would be learned if they fail.

**Keywords:** misunderstanding; message length; explanation; perceived emotion; common ground; text-based communication; conversational AI; hypothesis; preregistration

## 1. The question

A person who expects to be misread usually writes more. Reasons, background, and reservations are added so that the reader can understand. The practice assumes that more information leaves less room for different readings.

The assumption is not always safe. A message with one statement gives its readers one thing to respond to. A message with six statements gives them six, and nothing in the message need say which one matters most to the writer. Two readers can understand every sentence correctly and still take different sentences as the point.

This paper treats the assumption as a question with an answer that can be found by experiment. It states hypotheses, derives predictions, and says in advance which results would count against them. It reports no experiment. Section 2.2 describes one exploratory look at public data that took place before the paper was written.

## 2. What is known

### 2.1 Previous work

Writers of electronic mail overestimate how well its tone will be understood (Kruger et al., 2005). Readers are also confident: in three experiments, confidence in reading the emotion of electronic mail was high and was not justified by accuracy (Riordan & Trichtinger, 2017). Pollmann and Roos (2025) reached a more favourable result for everyday messages between people who know each other. They found no sign of systematic misunderstanding: the average ratings of senders and receivers were close, although the correlation between paired ratings was moderate (r = .33 and .38). Message length did not predict misreading in the first of their two studies and could not be examined in the second.

Results on length and agreement between readers point in different directions. Nakamura et al. (2026) examined human coding of political texts and found that longer texts went with more disagreement among coders; of the six features they examined, length was the only one with a statistically significant association. The authors regard the evidence on such general features as inconclusive. Chun et al. (2026) found almost no relation between length and agreement in 300 short scenarios (rank correlations of −.04 for the context and −.06 for the utterance). Schmidt et al. (2018) found no significant influence of length on agreement in 200 speeches from historical German plays.

These studies compared different texts that happened to differ in length. None of them lengthened the same message in different ways. The mixed results are compatible with an effect of length that depends on what is added. They may also come from differences in material and measures. The first reading is a conjecture, and it is the starting point of this paper.

Two further lines of work bear on the question. Information that is irrelevant to a judgement weakens the effect of relevant information, which is known as the dilution effect (Nisbett et al., 1981). In conversation, people use questions and signs of acceptance to establish that they have understood each other well enough for the purpose at hand (Clark & Brennan, 1991). Writing provides few such signs. Eyal et al. (2018) found that asking another person improved the accuracy of judgements about that person, whereas trying to imagine the person's point of view did not.

### 2.2 An exploratory look at public data

Before this paper was written, the author's AI assistant tabulated two public corpora in which several people had judged the same comments: GoEmotions (Demszky et al., 2020) and Measuring Hate Speech (Kennedy et al., 2020). In the first, two readers differed on whether a comment was positive, negative, or neither in 29% of pairs for comments of 3 or 4 words and in 45% for comments of 21 to 30 words. The second pointed in the same direction, but after a correction for chance agreement the decline in agreement ended at about 15 words, and agreement was slightly higher for longer comments. Readers in the first corpus also marked long comments as "very unclear" less often than short ones; three of the 82 readers supplied three quarters of these marks. The three categories were derived from the emotion labels that readers chose. Other features of the comments were tabulated as well; only length is reported in detail here.

One result does not favour the first hypothesis. Among comments of similar length, those with two or more sentences produced slightly less disagreement than those with one sentence (about 3 percentage points), except at 21 to 30 words, where there was no difference. The number of sentences is only a rough indication of the number of possible main points.

The hypotheses and predictions below were written after this look. Hypotheses 1 and 2, and Predictions 1, 2, and 5 in particular, are not independent of it. The look is not a test: the long and short comments were different comments by different writers, and their difference may come from what people choose to write at length. The programs are public (see Declarations).

## 3. The terms used

The paper uses three terms from Wave-Core Theory, a set of terms for describing situations proposed by the author (Mekaru, 2026).

- **Core.** The core is the present central axis of a person or a thing.
- **Resonance.** Resonance is the mutual action of cores on one another, through which a change arises in each.
- **Projection.** Projection is what comes out. It includes words, actions, and how a thing appears.

A message is a projection. The core of its writer is not visible in it and has to be inferred. In this paper the *centre* of a message means the one part that a given person takes as mattering most. It is something a person can mark on paper, and it can differ between the writer and each reader. The centre is the observable quantity in the tests. It is not claimed to be the core itself.

The terms suggested the hypotheses, but the hypotheses can be stated and tested without them. At present it cannot be said that the three terms have utility superior to that of existing terms. This means that such utility has not been shown; it does not mean that it has been refuted.

## 4. Hypotheses

**Hypothesis 1 (choice of centre).** Adding statements to a message increases disagreement among its readers about what the writer feels, to the extent that the added statements can be taken as a different centre. Words that offer no different centre do not increase it.

**Hypothesis 2 (unnoticed division).** Readers do not fully notice the increase. Their confidence, and their estimate of how many others read the message as they do, fall less than actual agreement, or do not fall.

**Hypothesis 3 (one question).** When writer and reader differ on the centre, one question about it brings them closer than a further explanation of the same length. The reason proposed is that a further explanation adds statements, whereas a question lets each side see where the other's centre lies.

Three other explanations would also produce more disagreement about longer messages.

**Rival A (amount).** Every additional word is a further chance of a lapse or a difference in reading. What is added does not matter.

**Rival B (dilution).** Irrelevant material weakens the impression of the relevant part. Some readers then report no feeling where they would have reported one.

**Rival C (mixed content).** A long message contains several feelings, and readers report different ones even when they agree on the centre.

The explanations do not exclude each other. The tests are meant to show how much each contributes.

## 5. First experiment: six versions of one message

### 5.1 Versions

Each basic message is short and has one centre, which its writer has marked. Six versions are made from it. Table 1 gives an example, written for this paper.

Table 1. Six versions of one message. The example is made up.

| Version | What is added to "Thank you for the report." |
|---|---|
| 1. Short | Nothing |
| 2. Same centre | "It was a real help. It saved me a lot of time this week. I am grateful for the care you took." |
| 3. Neutral | "It arrived on Tuesday. I opened it on the office computer. It is now in the shared folder with all the others." |
| 4. Other centre | "Some of the figures on page three look different from last month. I also wonder about the deadline. It was very short." |
| 5. Other centre, centre stated | Version 4, followed by "Of all this, the first sentence is what matters most to me." |
| 6. Other centre, control | Version 4, followed by "Of all this, the first sentence is what I wrote before lunch." |

Versions 2, 3, and 4 are matched in number of words and of sentences. The added sentences in versions 5 and 6 are matched with each other, and both direct attention to the first sentence. Neither names a feeling. A sentence such as "What matters most is my thanks" would tell readers the answer to the question about feeling, and an effect of it would not support the hypothesis. Several control sentences should be used, and the sentence they point to should not always be the first. Many basic messages are needed, with different feelings and centres, because a result for one message may be due to its wording. Before the experiment, people who do not take part in it judge whether the added statements offer the same centre, no centre, or a different one, and what feeling each statement carries when it is read alone. Messages on which few readers agree in version 1 leave little room for a fall and are replaced. This selection uses readers who do not take part in the experiment.

### 5.2 Procedure

Each participant reads every basic message once, in one of the six versions, and answers four questions.

1. What does the writer feel: something positive, something negative, or neither?
2. Which one part of the message matters most to the writer? (Mark it.)
3. How sure are you of your answer to question 1?
4. Of ten other readers, how many would give the same answer to question 1 as you?

Half of the participants answer question 2 before question 1 and half after it, because marking a part may change the feeling that is reported. The order of the messages is random, and the versions are distributed so that each reader sees every version equally often.

### 5.3 Predictions and results that would count against them

The measure of agreement is the proportion of pairs of readers of the same version who give the same answer to question 1. A correction for chance agreement is reported as well, since versions may differ in how often each answer is given.

**Prediction 1.** Agreement is lower for version 4 than for version 1. *Against it:* no difference, or higher agreement for version 4.

**Prediction 2.** Agreement is lower for version 4 than for versions 2 and 3, although the number of words is the same. *Against it:* version 4 is not lower than both. If it is lower than version 2 but not lower than version 3, the result fits Rival B. If versions 2, 3, and 4 are equal, the comparison with version 1 decides: if all three are also lower than version 1, Rival A is supported; if they equal version 1, lengthening has no effect.

**Prediction 3.** Agreement is higher for version 5 than for version 6 and higher than for version 4. *Against it:* version 5 is not higher than both. If version 5 exceeds only version 6, the control sentence may itself have lowered agreement.

**Prediction 4.** Among readers of version 4, two who marked the same part agree more often on the feeling than two who marked different parts. *Against it:* no difference. This result would support Rival C.

**Prediction 5.** From version 1 to version 4, the difference between the estimate in question 4 and the actual agreement increases, and confidence in question 3 does not fall in proportion. The prediction can be tested only if agreement falls. *Against it:* readers lower their estimates as much as agreement falls.

Two checks on the marks in question 2 come before any interpretation. The marks should be spread over more parts in version 4 than in versions 2 and 3, and should fall on the stated sentence more often in version 5 than in version 6. If the first check fails, the versions did not vary the centre. If the second fails, readers did not take up the statement. In either case the corresponding prediction has not been tested.

Table 2 shows the pattern expected under each explanation.

Table 2. Expected change in agreement under each explanation.

| Comparison | Choice of centre | Amount (A) | Dilution (B) | Mixed content (C) |
|---|---|---|---|---|
| Version 2 against 1 | None | Lower | None | None |
| Version 3 against 1 | None | Lower | Lower, through more answers of "neither" | None |
| Version 4 against 2 and 3 | Lower | None | Lower than 2 | Lower |
| Version 5 against 6 | Higher | None | None or slightly higher | None or slightly higher |
| Same part marked against different parts | Higher | None or slightly higher | None | None |

Prediction 1 follows from all four explanations and does not distinguish them. The comparison of version 4 with versions 2 and 3 does not distinguish the choice of centre from mixed content. That distinction rests on versions 5 and 6 and, more weakly, on Prediction 4. A small difference between versions 5 and 6 would also be compatible with Rivals B and C.

Prediction 4 is weaker evidence than the others. Readers mark the part themselves, and a reader may choose a part that fits a feeling already formed. The comparison of versions 5 and 6 does not have this weakness, because chance decides who sees the stated centre.

### 5.4 Analysis

The predictions, the number of participants and messages, the measure, and the rules for leaving out data are registered before collection. The numbers should be set by simulation from a pilot study, with both readers and messages treated as random. No number is proposed here, because the variation between messages of this kind is not known to the author. A result counts for a prediction only if it holds across messages and not only on average over a few.

## 6. Second experiment: a question or a further explanation

### 6.1 Procedure

Pairs of people take part, one as the writer and one as the reader. The writer describes, in a message of about six sentences, a real but not sensitive request or opinion. The writer marks the centre of the message, and the reader, without seeing the mark, marks the part that seems central. Each also writes one sentence beginning "What matters most here is ...". Pairs whose marks differ are divided at random among the conditions and are not told that their marks differ. Pairs whose marks agree are counted and take no further part.

- **Explanation.** The writer adds a further paragraph without knowing what the reader marked.
- **Question.** The reader asks, "What matters most to you here?" The writer answers and may ask the same in return.
- **Stated centre.** Without being asked, the writer adds one sentence that says what matters most.
- **Waiting.** Neither sends anything for the same length of time.

The three active conditions are given the same time and the same maximum number of words. Afterwards each person writes the sentence again and states what the other person's sentence is likely to be. People who do not know the condition judge how close the sentences of a pair are, before and after. The waiting condition shows how much the sentences change without any exchange. The accuracy of each person's guess about the other is a secondary measure.

### 6.2 Predictions

**Prediction 6.** The sentences of a pair come closer in the question condition than in the explanation condition. *Against it:* no difference, or a larger gain from the explanation. The advice to ask would then have no support from this experiment. If the question does no better than the stated centre, the gain comes from naming the centre and not from asking.

**Prediction 7.** In the question condition, the writer's own sentence also changes more often than in the explanation condition. *Against it:* only the reader's sentence changes, or the writer changes equally often or less often than in the explanation condition.

Prediction 7 is the one that comes from the definition of resonance, which requires a change on each side. If understanding is a transfer from writer to reader, only the reader should change. If it is an action in both directions, the writer should at times discover, on being asked, that something else mattered more. A change may also come from being prompted to rephrase. The judges therefore count only changes in what is said to matter, and not changes in wording. A change is not automatically an improvement. Participants are therefore asked whether the new sentence fits better than the old one.

### 6.3 Conditions for both experiments

Participants are told that the study concerns how messages are read, agree to take part, and can stop at any time. In the first experiment the messages are written for the study. In the second, writers are asked not to choose a matter that concerns health, conflict with the other person, or a third person who can be recognized, and both people see their own answers before deciding whether the record may be used. Rules on review by an ethics committee differ between countries and institutions and have to be followed where the study is carried out.

### 6.4 A version for a small group

A class, a team, or a family can carry out a short form of the first experiment with paper and about ten people.

1. One person writes a message of six sentences and secretly marks the sentence that matters most.
2. Everyone else reads it and marks one sentence without speaking.
3. Each reader writes down what the writer feels and guesses how many of the others marked the same sentence. The marks are then counted.
4. The writer adds one sentence that says which sentence matters most, and a second group of readers, who have not seen the first version, does the same. The answers of the two groups are compared.

The result shows whether the readers of this message were divided and whether they expected to be. Ten people and one message cannot show whether the hypotheses are true in general. The exercise is useful as an experience of the question and as a source of messages for a larger study.

## 7. What might become possible

The following possibilities depend on the predictions named in each case. None of them has been shown.

**Work messages (Predictions 2 and 3).** Advice on writing may recommend being complete or being brief. If the predictions hold, length alone does not decide how far readers agree. Additions that serve one centre would not reduce agreement, and a short statement of the centre would raise it in messages with several possible centres. Whether the statement should come first or last is a separate question that the design above leaves open. An organization could test this at low cost by adding one line, "What matters most here", to handover notes and requests, and by comparing how often it has to ask again.

**Public and medical notices (Predictions 3 and 5).** A notice becomes longer when cautions are added. If added cautions divide readers without their noticing, a notice can become less reliable while each sentence in it is correct. Tests of notices could then include a step in which readers mark the most important sentence. Agreement on that mark would be a measure of a notice that is simple to obtain. Cautions needed for safety should not be removed on the strength of this hypothesis.

**Conversational AI (Predictions 3, 5, and 6).** Conversational AI systems can produce long answers at no effort to the user. If the predictions hold, part of the difficulty in using such answers may lie in the number of possible centres, apart from any errors. A system could state which part of its answer matters most. It could also ask one question about what matters to the user before it writes at length. Both changes can be compared with present behaviour by the measures in Sections 5 and 6.

**Translation and summaries (Prediction 4).** A translation can be correct in each sentence and move the centre. If readers who agree on the centre also agree on the feeling, a comparison of the parts marked by readers of the original and of the translation would reveal a shift that a check of each sentence misses.

**Teaching and discussion (Predictions 6 and 7).** If one question achieves more than a further explanation, and if it changes both sides, exercises in asking what matters to the other person would deserve a larger place. A dispute in which both sides keep adding reasons would be one setting for a test, limited to matters that carry no risk for the participants.

**Measurement (Prediction 4).** Studies that ask people to label texts usually record the label only. Recording the part that led to the label would show whether two readers disagree about the feeling or about the centre. The two kinds of disagreement call for different remedies.

## 8. If the predictions fail

A failure would be informative in each case. If versions 2, 3, and 4 divide readers equally and more than version 1, the amount of text matters, and the advice to be brief gains support. If long messages do not divide readers at all when the same message is lengthened, the association found in existing collections of texts more probably comes from the kind of content that people write at length. If a stated centre does not help, the problem more probably lies in the feelings expressed than in the choice of a main point. If an explanation works as well as a question, writers can continue to do what they do now, with better grounds.

The following rules apply to a study that has enough participants and messages to detect a difference that would matter in practice, and in which the checks in Section 5.3 succeeded.

- Hypothesis 1 should be abandoned if Prediction 2 fails. If Prediction 2 holds and Prediction 3 fails, the choice of centre is not supported as the cause, and Rival C is the better explanation.
- Hypothesis 2 should be abandoned if agreement falls from version 1 to version 4 and Prediction 5 fails. If agreement does not fall, Hypothesis 2 has not been tested.
- Hypothesis 3 should be abandoned if Prediction 6 fails. If only Prediction 7 fails, Hypothesis 3 can stand, but the claim that the change occurs on both sides is not supported.

## 9. Limitations

1. No experiment has been carried out. The practical suggestions in Section 7 are matters to be tested and not recommendations.
2. The search of the literature was limited. Studies that lengthened the same message and measured agreement among readers may exist without being known to the author.
3. The centre is measured by a mark or a sentence. A message can have two parts of equal weight, or none that matters to its writer, and the procedure then forces a choice.
4. The versions in Table 1 are artificial. Messages between people who know each other rest on a shared history, and Pollmann and Roos (2025) found no systematic misunderstanding there.
5. Agreement among readers is not the same as accuracy. Readers can agree and all be wrong about the writer. The first experiment measures agreement, and only the second brings in the writer.
6. A stated centre can be wrong or insincere. The experiments assume a writer who marks the centre honestly.
7. The examples are in English, and the hypotheses may hold differently in languages that place the main point elsewhere in a message.

## 10. Request

The author invites anyone with the means to test these predictions to do so, in whole or in part, and to change the materials where that improves them. No permission is needed. Results against the predictions are as welcome as results for them. Results, corrections, and earlier studies that answer the question can be sent as an Issue at https://github.com/dv9m59gnz8-cyber/wave-core-theory .

## Declarations

**Type of document.** Hypotheses and design for testing. No experiment was carried out.

**Data.** Section 2.2 used GoEmotions (https://github.com/google-research/google-research/tree/master/goemotions) and Measuring Hate Speech (https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech). The programs and result tables are in the folder `analysis/message-length-exploration` of the repository. The tabulation has not been checked by a person.

**Review.** The paper has not been peer reviewed.

**How the work was made.** The author set the direction, supplied the three terms, and asked that whatever depends on measurement be written as predictions and procedures for others to test. A conversational AI system (Claude) combined the subject with the theory, worked out the hypotheses, and wrote the text and the programs. The hypotheses are predictions that arose in this way and are not findings. Text and programs were checked only by conversational AI. The author does not read English and had not read this text when it was posted.

**Literature.** For the cited studies, the abstract, the relevant passage, or the bibliographic record was consulted, and not the full text in every case.

**Interests.** The author is the originator of the three terms in Section 3 and is preparing a book about them.

**Funding.** No funding was received.

**Licence.** CC BY 4.0.

## References

Chun, J., Sussman, H., Mangine, A., Kocaman, M., Sidorko, K., Koirala, A., McCloud, A., Eisenbeis, G., Akanwe, W., Gassama, M., Gonzalez Chirinos, E., Enright, A.-D., Dunson, P., Ng, T., von Rosenstiel, A., & Idowu, G. (2026). *CEI: A benchmark for evaluating pragmatic reasoning in language models*. arXiv:2603.09993. https://arxiv.org/abs/2603.09993

Clark, H. H., & Brennan, S. E. (1991). Grounding in communication. In L. B. Resnick, J. M. Levine, & S. D. Teasley (Eds.), *Perspectives on socially shared cognition* (pp. 127–149). American Psychological Association. https://doi.org/10.1037/10096-006

Demszky, D., Movshovitz-Attias, D., Ko, J., Cowen, A., Nemade, G., & Ravi, S. (2020). GoEmotions: A dataset of fine-grained emotions. In *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics* (pp. 4040–4054). https://doi.org/10.18653/v1/2020.acl-main.372

Eyal, T., Steffel, M., & Epley, N. (2018). Perspective mistaking: Accurately understanding the mind of another requires getting perspective, not taking perspective. *Journal of Personality and Social Psychology*, 114(4), 547–571. https://doi.org/10.1037/pspa0000115

Kennedy, C. J., Bacon, G., Sahn, A., & von Vacano, C. (2020). *Measuring a hate speech spectrum with faceted Rasch item response theory and perspective-aware, explainable-by-design deep learning* (version 2, 2026; first posted under another title). arXiv:2009.10277. https://arxiv.org/abs/2009.10277

Kruger, J., Epley, N., Parker, J., & Ng, Z.-W. (2005). Egocentrism over e-mail: Can we communicate as well as we think? *Journal of Personality and Social Psychology*, 89(6), 925–936. https://doi.org/10.1037/0022-3514.89.6.925

Mekaru, M. (2026). *Wave-Core Theory (波核理論): Research materials* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25514334

Nakamura, K., Tan, J. L., & Yean, G. (2026). *Observational equivalence of LLM and human annotation*. arXiv:2609.22133. https://arxiv.org/abs/2609.22133

Nisbett, R. E., Zukier, H., & Lemley, R. E. (1981). The dilution effect: Nondiagnostic information weakens the implications of diagnostic information. *Cognitive Psychology*, 13(2), 248–277. https://doi.org/10.1016/0010-0285(81)90010-4

Pollmann, M. M. H., & Roos, C. A. (2025). "I get u". People correctly interpret the tone of text messages and emails. *Computers in Human Behavior Reports*, 18, 100689. https://doi.org/10.1016/j.chbr.2025.100689

Riordan, M. A., & Trichtinger, L. A. (2017). Overconfidence at the keyboard: Confidence and accuracy in interpreting affect in e-mail exchanges. *Human Communication Research*, 43(1), 1–24. https://doi.org/10.1111/hcre.12093

Schmidt, T., Burghardt, M., & Dennerlein, K. (2018). Sentiment annotation of historic German plays: An empirical study on annotation behavior. In *Proceedings of the Workshop on Annotation in Digital Humanities 2018* (pp. 47–52). https://ceur-ws.org/Vol-2155/schmidt.pdf
