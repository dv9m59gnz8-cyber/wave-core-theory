# Asking again, or asking with three terms and a dated record? Predictions for one conversation, one year, and use by everyone (version 1, 29 December 2026)

Type: hypotheses, a cost model with assumed values, and tests for others to run (no measurement).  
Author: Masatsune Mekaru (銘苅 将永, ORCID iD 0009-0005-9732-0813), independent researcher (not affiliated with a university or research institution).

## Abstract

**Question.** People continue a matter with a conversational AI by asking the next question. This paper asks what would change if the matter were instead described with the three terms of Wave-Core Theory and kept in a short dated record, first in one conversation, then over a year, and finally if everyone did so by default.

**Main hypothesis.** The terms are proposed to have three roles: to connect fields and parties, to make a matter clearer by separating what is usually mixed, and to combine with a partner such as a dated record or a record of sources. Terms and partner each contribute something, and both together are expected to give more than the sum of the two. The hypothesis can fail, and a two-by-two comparison is given.

**Two ways of using the terms.** They can be built into a system, or a person can hold them in mind. The second adds no text for the system to read.

**Cost.** A model with assumed values gives three results. A record costs more in short conversations. If the system rereads the whole conversation at the full amount each time, a record becomes cheaper from turn 12. If stored text is reread at one tenth of the amount, a record that changes at every turn becomes cheaper only from turn 118, while one begun at turn 21 and rewritten every 20 turns adds nothing up to turn 20, costs more for eight turns, and saves after that. In the model the saving comes from the record; the three terms are not represented in it.

**Everyone.** If everyone used a record by default, the total could fall or rise. A record that is always added raises it when almost all conversations are short, and any saving disappears if use grows enough. Uniform questions may also make results more alike.

**Status.** Nothing was measured. Seven predictions are stated with the results that would count against them.

**Keywords:** conversational AI; multi-turn dialogue; memory; token cost; prompt caching; rebound effect; interaction effect; Wave-Core Theory

## 1. The question

The simplest way to use a conversational AI is to ask, read the answer, and ask again. The conversation itself then serves as the basis of the next answer. It contains what the person decided, what the system assumed, what was dropped, and what has since changed, and nothing marks which is which.

There is evidence that this basis is weak. Laban et al. (2025) compared fully specified single requests with requests given step by step and found an average drop in performance of 39% across six tasks. In a study with simulated state-tracking dialogues, accuracy with the full history fell from about 0.6 in the first five turns to about 0.1 after turn 20, while an exact summary of the state produced by a program kept it at about 0.65 to 0.71 in turns 21 to 100 (Şenol, 2026). A summary written in practice is not exact.

Earlier documents of this project compared schemes for confirming what the user wants (Mekaru, 2026b) and described how a question is handed to experts (Mekaru, 2026c). They did not set ordinary continued asking beside asking with the three terms, and they did not consider long periods or use by many people. This paper does both.

## 2. Ways of continuing

Four ways that differ in what the system receives are compared, so that an effect can be traced to its cause. A fifth differs only in the person.

Table 1. Ways of continuing a matter

| Way | What the system is given at each turn | What it isolates |
|---|---|---|
| A. Ordinary | The whole conversation | |
| B. Record only | A short dated record of what was decided, and the recent turns | The effect of the record |
| C. Record with neutral questions | As B; the record is ordered by neutral questions with the same instructions as D: What is the aim now, and when was it confirmed? What changed on each side? What was produced? What is open? | The effect of ordering |
| D. Record with the three terms | As C, with the three terms in place of the neutral words | The effect of the terms |
| E. Terms in mind | As A. The person has practised the three terms and asks in ordinary language | The effect on the person's questions |

The three terms are defined as follows (Mekaru, 2026a).

- **Core.** The core is the present central axis of a person or a thing.
- **Resonance.** Resonance is the mutual action of cores on one another, through which a change arises in each.
- **Projection.** Projection is what comes out. It includes words, actions, and how a thing appears.

Table 2 shows how the entries differ for one constructed case: a person plans a course with a conversational AI over several weeks.

Table 2. The same point of the matter in four forms. The example is made up.

| Way | Content |
|---|---|
| A | Forty turns. In turn 6 the course was for beginners. In turn 31 the person mentioned that half the applicants have experience. The system still writes for beginners |
| B | 3 March: course for beginners. Applicants have experience. Draft 2 written |
| C | Aim: a course that nobody leaves early (confirmed 3 March). Changes: the list of applicants changed the plan from one level to two; the system's draft changed the person's view of the length. Produced: draft 2, written for beginners. Open: does "for beginners" still hold? |
| D | Core of the person: a course that nobody leaves early (confirmed 3 March). Resonance: the list of applicants changed the plan of the person from one level to two; the system's draft changed the person's view of the length. Projection: draft 2, written for beginners. Open: does "for beginners" still hold? |

Ways C and D differ from way B in three respects. The aim is dated and held only for the present, so an old decision is a candidate for a new question. A change is asked for on each side, so the influence of the system on the person is written down as well. What was produced is kept apart from the aim, so a draft is not mistaken for it. In way C the same instructions are written in neutral words. The comparison between C and D therefore shows whether the words matter beyond the instructions they carry.

## 3. The main hypothesis: three roles, and more together than apart

The author proposes that the terms have three roles.

- **Connecting.** The same three questions can be put to a person, a program, or a plan. They can therefore serve between fields, and between a person and a conversational AI, as a common form.
- **Clarifying.** An aim, an influence, and an outcome are often expressed in one sentence. Separating them can make a matter easier to understand and a question easier to ask.
- **Combining.** Together with something that has a mechanism of its own, the terms can lead to a procedure that neither part contains.

The third role is the subject of the main hypothesis. In two earlier cases the pattern was the same. Together with the time of confirmation, the terms led to a record in which decisions expire (Mekaru, 2026b). Together with a stamp of origin, they led to a rule that holds back changes coming from an AI agent alone (Mekaru, 2026d). In both, the terms said what to separate, and the partner supplied something that can act: a date can be compared, and a source can be checked. A date without the terms does not say which items need one. The terms without a date do not say when an item is out of date.

Two cases chosen afterwards are not evidence. The claim that something works in combination is also easy to protect, because any failure can be blamed on the wrong partner. It is therefore fixed in the following form.

**Hypothesis.** Let the result be measured without either part, with the terms only, with the partner only, and with both. Each part alone may give a gain. The gain with both is larger than the sum of the two separate gains. The partner is named before the measurement. The hypothesis fails for a partner if the gain with both does not exceed the sum by more than a margin fixed beforehand. If, in addition, it does not exceed the gain with the partner alone, the terms add nothing with that partner. If the hypothesis fails for the first three partners, all named beforehand, it is withdrawn in general. The measure and its scale are also fixed beforehand, because a sum depends on the scale.

*Why it might be so.* The terms alone change what is written and asked, but a long conversation can contain a good description and still be reread as a whole. The partner alone stores items without a rule for what deserves to be stored. Together, one selects and the other keeps. *Why it might not be so.* Current systems may already select well when asked for a summary, and then nothing is left for the terms to do.

### 3.1 In the system or in the mind

The terms can be used in two ways. In the first, they are part of a system: in its instructions, in a record, or in a rule. Ways C and D are of this kind. In the second, a person holds them in mind, perhaps not as words but as an image of something central, something that acts on it, and something that appears outside. The person then asks the system in ordinary language.

The second way gives the system no instructions and no record to read, so it adds no tokens of the kind counted in Section 5. If it changes anything, it does so through the questions: a person who has already separated the aim from the draft may ask about the right one. The expectation is fewer turns to the same result, without the additional cost of the first way in short conversations. It is also not bound to one system, and it can be used where no system is present.

It has limits of its own. An image cannot be inspected. Two people may use the same words for different images, and one person's image may change without being noticed. It does not store anything, so it cannot replace a dated record in a long matter. And it has to be learned, which takes time. Whether people hold it in the same way can be examined from outside: several people describe the same constructed situation, each states what is central, what changed on each side, and what came out, and the agreement of the answers is measured. A design for this exists (Mekaru, 2026e).

The two ways do not exclude each other. The first is expected to matter more as a matter becomes longer, and the second already in the first question.

## 4. Why useful results might be found more often

**4.1 Differences are kept.** When a new statement does not fit what was decided, ordinary continuation tends to follow the latest statement or to overlook it. A record with an entry "open" keeps the difference as a question. *Why this could help:* a difference between the aim and a draft is the place at which a new option can appear. *Limit:* most differences are noise, and a long list of open questions is a burden.

**4.2 There is a fixed point for comparison.** What is new can be recognized only against something that stayed the same. A dated core supplies it. *Limit:* the core may have been written badly, and then everything is compared with the wrong thing.

**4.3 Unlike matters become comparable.** If a course, a program, and a quarrel are recorded under the same three headings, a solution found in one can be recognized in another. People transfer a principle better after comparing cases (Gentner et al., 2003). *Limit:* a common form can suggest a similarity that does not exist.

**4.4 A weak basis is not carried forward.** An error made early in a conversation is reread at every later turn. A record that contains only what was confirmed leaves it out. *Limit:* an error that enters the record is repeated and is more likely to be believed.

## 5. One conversation: when the cost falls

**5.1 The form of the argument.** If every turn adds L tokens and the whole conversation is reread each time, the tokens processed over T turns are L·T(T + 1)/2. The amount grows with the square of the length, as others have noted (Gautam & K.C., 2026). With a record of limited size, the amount per turn is limited, and the total grows in proportion to T. A record therefore costs more at first and less later, provided the conversation is long enough. The question is where the change occurs.

**5.2 The model.** All values are assumed: 500 tokens for a question and its answer; 300 for the instructions; a record that grows by 80 per turn to 800; the last four turns; 150 for updating the record at each turn; 1,500 at the start; and one turn in ten that has to be repeated, in both cases. Each token counts equally, although written tokens usually cost more than read ones. The program is `model.py`.

Table 3. Tokens processed over one matter (assumed values; whole conversation reread at the full amount)

| Turns | Ordinary | With record | Ratio |
|---|---|---|---|
| 3 | 3,300 | 6,813 | 2.06 |
| 10 | 30,250 | 33,290 | 1.10 |
| 12 | 42,900 | 41,540 | 0.97 |
| 20 | 115,500 | 74,540 | 0.65 |
| 50 | 701,250 | 198,290 | 0.28 |
| 200 | 11,055,000 | 817,040 | 0.07 |

**5.3 A correction that changes the result.** Many systems store the part of a conversation that has not changed and charge less for reading it again. Pollertlam and Kornsuwannawit (2026a) apply a discount of 90%, which they take from a provider's price list. With that discount, the record of Table 3 becomes cheaper only from turn 118. The reason is that a record rewritten at every turn is never read from storage in the model, whereas an ordinary conversation, to which text is only added, nearly always is. A record that changes often gives up an advantage that ordinary continuation has.

The remedy is to rewrite the record rarely. Between two rewritings, new turns are added at the end, and everything before them can be stored. In Table 4 a rewriting costs 800 written tokens, one reading of the turns to be condensed at the stored rate, and one reading of the new record and of the last four turns at the full amount.

Table 4. Stored text charged at one tenth: ratio to ordinary continuation (assumed values)

| Record rewritten | Cheaper from turn | 10 turns | 50 turns | 200 turns |
|---|---|---|---|---|
| At every turn | 118 | 3.80 | 1.93 | 0.63 |
| Every 5 turns | 47 | 1.70 | 0.92 | 0.30 |
| Every 10 turns | 35 | 1.25 | 0.77 | 0.26 |
| Every 20 turns | 30 | 1.25 | 0.77 | 0.27 |
| Every 40 turns | 45 | 1.25 | 0.90 | 0.34 |
| Begun at turn 21, every 20 turns | 29 | 1.00 | 0.76 | 0.27 |

Two design rules follow within the model. The record is not begun at the first turn but when a matter turns out to be long. It is rewritten at intervals, and not continuously. A conversation that ends soon after the record was begun is the worst case for the last row: at turn 21 it costs 1.24 times as much. The exact turns depend on the assumed values; the order of the rows for the first and the rarely rewritten records is the result of interest.

**5.4 Agreement with measurements by others.** Benchmarks of memory systems show the same form with other values. In one, the point at which memory becomes cheaper ranged from the first tens of turns to not at all within 400 turns, depending on the system (Pollertlam & Kornsuwannawit, 2026b). In another, a running summary reduced the cost to 7.7% of that of the full conversation, while the share of questions answered correctly was 26.9% against 30.6%, a difference that was not statistically significant. In the same study, searching the earlier passages cost 4.8% of the full conversation with about the same share of correct answers, so a record is not the only way to save (Gautam & K.C., 2026). With a memory system, accuracy was lower than with the full conversation for both long-context models on one of three benchmarks, and for one of the two models on the other two (Pollertlam & Kornsuwannawit, 2026a). Lower cost was accompanied by lower accuracy in several of these comparisons, but not in all. The model above has no term for this loss.

**5.5 Where the three terms enter.** They do not enter the model. Ways B, C, and D have the same cost if their records have the same length. The terms can lower the cost only by lowering the share of turns that must be repeated or by making the record shorter. Lowering repetition from 10% to 5% moves the change in Table 3 from turn 12 to turn 11. Raising it to 20% moves it to turn 13. With stored text at one tenth and a rewriting every 20 turns, the same changes move turn 30 to 28 and 42. Within this model the length of the matter weighs more than the share of repeated turns, but a poor record delays the gain considerably.

## 6. One year

Suppose one person has six matters, returns to each 30 times in a year, and spends ten turns each time.

Table 5. Tokens in one year, in millions (assumed values)

| Way | Full amount | Stored text at one tenth |
|---|---|---|
| One continuous conversation for each matter | 149.0 | 15.8 |
| A new conversation each time, with 600 tokens of explanation | 6.6 | 1.7 |
| Record, changed at every turn | 7.4 | 6.8 |
| Record, rewritten every 10 turns | 13.0 | 2.8 |
| Record, rewritten every 20 turns | 17.4 | 2.9 |

The table assumes that stored text remains available between visits. If it does not, the continuous conversation costs 28.7 instead of 15.8.

The record saves much against one endless conversation. Against the habit of starting anew each time, it saves nothing here: the lowest value costs 1.11 times as much with rereading at the full amount and 1.69 times as much with stored text. The reason to keep a record is then not the cost. A new conversation contains only what the person remembers to write in the 600 tokens of explanation. Whether a record is worth the additional tokens depends on how often a forgotten decision leads to work that must be done again.

Over longer periods two further effects are expected. The record becomes a source for the person: with dates, it can show that an aim changed and when. And the record ages. Without a rule for asking again, an entry of the first month is treated in the twelfth as if it were confirmed yesterday. The second effect follows from keeping the record, and the date allows it to be noticed.

## 7. If everyone did so by default

**7.1 The total depends on short conversations.** In a public collection of one million conversations with one service, the mean was 2.52 turns, 41% had more than one turn, and 3.7% had more than ten (Zhao et al., 2024). These data are several years old, but they show that a procedure useful in long matters would be applied mostly to short ones. Table 6 compares three constructed mixtures.

Table 6. Total for everyone relative to ordinary use (assumed values)

| Mixture of lengths | Rereading | Always, changed at every turn | Always, rewritten every 20 | From turn 21, rewritten every 20 | Growth of use that cancels the last |
|---|---|---|---|---|---|
| Almost all short (3 turns: 95%; 10: 5%) | Full amount | 1.75 | 1.70 | 1.00 | none to cancel |
| | One tenth | 3.36 | 1.83 | 1.00 | none to cancel |
| Mostly short (3: 80%; 10: 15%; 50: 5%) | Full amount | 0.48 | 0.72 | 0.63 | 1.58 |
| | One tenth | 2.50 | 1.08 | 0.85 | 1.18 |
| Many long (3: 50%; 20: 30%; 100: 20%) | Full amount | 0.18 | 0.38 | 0.37 | 2.72 |
| | One tenth | 1.35 | 0.55 | 0.53 | 1.89 |

If everything is reread at the full amount, a record that is always on and changes at every turn is the cheapest in the two mixtures with longer conversations. With stored text at one tenth, it costs more than ordinary use in all three. For the same interval of rewriting, a late beginning is better than an early one in every row, and it leaves conversations of up to 20 turns unchanged. As a default for everyone, a record that begins when a matter becomes long is therefore the safer choice within the model.

**7.2 A saving can disappear.** If a use becomes cheaper, there may be more of it. Luccioni et al. (2025) discuss this rebound effect for artificial intelligence. For the mixture "mostly short", a growth of use by a factor of 1.58 cancels the saving at the full amount, and a factor of 1.18 with stored text. A lower cost for one matter must not be reported as a lower cost for society.

**7.3 What could improve for everyone.** Three possibilities are proposed. *Handover:* if records have a common form, a matter could pass from one system or person to another without being explained again, because the receiver knows where the aim, the influences, and the open points are. *Shared instructions:* the text of the instructions is the same for everyone and could be stored once. *A common question about time:* if a system regularly asks "Does this still hold?", people may come to ask it of each other. There is no evidence for the last.

**7.4 What could become worse for everyone.** *Uniformity:* people who received story ideas from a language model wrote stories that were judged better on average and were more similar to each other (Doshi & Hauser, 2024). If all use the same three questions, they may overlook the same things. Other forms should remain in use, and a default must be easy to switch off. *Authority of the record:* what has been written under "core" may be taken for the person, although it is an entry that can be wrong. *Privacy:* a record of what people hold central is sensitive. It should belong to the person, be readable and erasable, and not be used to rate or influence anyone. *Dependence:* a person may stop remembering decisions because the system does.

## 8. Predictions

**Prediction 1. Length.** Ways B, C, and D use more tokens than A in short matters and fewer in long ones. *Against it:* no change of order up to 200 turns with a record rewritten every 10 to 20 turns, at a rate of rereading named beforehand.

**Prediction 2. The record explains the cost.** B, C, and D do not differ in tokens beyond a margin fixed beforehand. *Against it:* D uses clearly fewer or clearly more tokens than B and C.

**Prediction 3. Outdated decisions.** After a change of the person's aim, C and D continue under the old aim for fewer turns than A and B. *Why:* B also has dates, but only C and D ask whether an entry still holds and list what is open. *Against it:* C and D continue under the old aim for as many turns as B, or as A, within a margin fixed beforehand.

**Prediction 4. Combination.** With the dated record as the partner, the gain with both parts exceeds the sum of the separate gains. The measure is the number of turns continued under an outdated aim, which can be counted in all groups; the number of open questions used later is a secondary measure. *Against it:* the gain with both is no larger than the sum. If neutral questions with the record give the same gain, the effect belongs to the instructions and not to the three terms.

**Prediction 5. Neutral questions.** C and D do not differ beyond a margin fixed beforehand. The author has no reason, apart from the origin of the idea, to expect the words to do better than neutral questions that carry the same instructions. *Against it:* D is better, which would be the first indication of an effect of the terms themselves, or C is better, which would be a reason to prefer neutral words.

**Prediction 6. Uniformity.** Across many people with the same task, results under D are more similar to each other than under A. *Against it:* no difference in similarity.

**Prediction 7. Terms in mind.** People who have practised the terms (way E) reach a result of the same quality in fewer turns than people who practised summarizing for the same time (way A with practice). *Why:* the question is already separated when it is asked. *Against it:* no difference in turns, or fewer turns with a poorer result.

At present it cannot be said that the three terms have utility superior to that of existing terms. This means that such utility has not been shown; it does not mean that it has been refuted.

## 9. Tests for others to run

**9.1 Two by two.** The same matters are continued in four groups: neither part; the three terms without a record; a dated record without questions; and both. Simulated users follow scripts in which the aim changes at a point fixed beforehand. Tokens are counted with and without storing. A fifth group uses neutral questions with the record. The first, third, fourth, and fifth groups correspond to ways A, B, D, and C. Way E needs people and not simulated users: two groups practise for the same time, one the three terms and one summarizing, and then work on the same matters with an ordinary system. The scripts have lengths of 5, 20, 50, and 200 turns. Measures: tokens; turns continued under an outdated aim; repeated turns; correct answers to questions about earlier details, since a record can lose them; and open questions that are used later. Numbers of runs, margins, and rules for judging are fixed beforehand.

**9.2 One year.** People who use a conversational AI for a long matter are divided at random into groups with ways A to D and are followed for several months. The measures of 9.1 are taken, and the total use of each person is counted, because a saving in one matter may be spent on others.

**9.3 A trial by one person.** Anyone with one long conversation can do the following. (1) Ask the system to write a record of at most one page: what is the aim now and when was it decided, what changed whose view, what has been produced, what is open. (2) Mark each entry that is wrong or outdated. (3) Begin a new conversation with the corrected record only and ask the next question. (4) Ask the same question in the old conversation. (5) Compare the two answers without looking at which is which, if another person can hide the origin. (6) Repeat with a plain summary instead of the record. A result from one person does not decide any prediction. It does show whether the record contained errors, which is worth knowing in any case.

Conversations that contain private information about others should not be used, and nothing should be published without the consent of all concerned.

## 10. If the predictions fail

If Prediction 1 fails, the record has no place as a means of saving. If Prediction 2 fails, the model in Section 5 is incomplete. If Predictions 3 and 4 fail together, the reasons in Section 4 are not supported, and a plain summary should be preferred because it is simpler. If the combination fails with three partners named beforehand, the main hypothesis is withdrawn (Section 3). If Prediction 5 fails in favour of neutral questions, the terms should be dropped for this purpose. If Prediction 6 holds, the procedure should not be a default for creative work. If Prediction 7 fails, practising the terms has no advantage over practising summaries for this purpose.

## 11. Limitations

1. No conversation was held and no token was counted. The values are assumed, and other values move every number in Tables 3 to 6.
2. The model treats all tokens alike, has no term for lost detail, and assumes that a person knows only afterwards how long a matter was. Actual systems summarize, search earlier turns, or shorten the conversation on their own. Differences in practice may therefore be smaller than in the tables.
3. The main hypothesis was suggested by two cases in which the terms had already been combined with a partner.
4. The search for earlier work was not systematic.
5. The use of tokens is not the same as cost, energy, or time.

## 12. Request

The author cannot carry out the tests and invites anyone who can to do so. Changing the assumed values in `long-run-model/model.py` and reporting which conclusions change is already a contribution. Results for and against the predictions, corrections, and earlier work can be sent as an Issue at https://github.com/dv9m59gnz8-cyber/wave-core-theory .

## Declarations

**Type of document.** Hypotheses, a model with assumed values, and designs for testing. No measurement was carried out.

**Review.** The paper has not been peer reviewed.

**How the work was made.** The author asked what differs from continuing to ask an ordinary conversational AI, whether cost might fall in the long run although it rises at first, what would follow if everyone did this by default, and proposed that the theory connects and clarifies, that it gives more together with something else than either gives alone, and that a person may also hold it in mind as an abstract image. A conversational AI system (Claude) combined these questions with the theory, built the model, and wrote the text. The hypotheses are predictions that arose in this way and are not findings. Text and program were checked only by conversational AI. The author does not read English and had not read this text when it was posted.

**Literature.** For the cited studies, a summary, the abstract, or the relevant passage was consulted, and not the full text in every case. Several are preprints.

**Interests.** The author is the originator of the three terms and is preparing a book about them.

**Funding.** No funding was received.

**Licence.** Text: CC BY 4.0. Program: MIT License.

## References

Doshi, A. R., & Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances*, 10(28), eadn5290. https://doi.org/10.1126/sciadv.adn5290

Gautam, I., & K.C., K. (2026). Retrieval beats cheap structured memory: A cost–retention study of LLM agent memory on real long-conversation benchmarks. Preprints.org. https://doi.org/10.20944/preprints202608.1369.v1

Gentner, D., Loewenstein, J., & Thompson, L. (2003). Learning and transfer: A general role for analogical encoding. *Journal of Educational Psychology*, 95(2), 393–408. https://doi.org/10.1037/0022-0663.95.2.393

Laban, P., Hayashi, H., Zhou, Y., & Neville, J. (2025). LLMs get lost in multi-turn conversation. arXiv:2505.06120. https://arxiv.org/abs/2505.06120

Luccioni, A. S., Strubell, E., & Crawford, K. (2025). From efficiency gains to rebound effects: The problem of Jevons' paradox in AI's polarized environmental debate. *Proceedings of the 2025 ACM Conference on Fairness, Accountability, and Transparency*. https://doi.org/10.1145/3715275.3732007

Mekaru, M. (2026a). *Wave-Core Theory (波核理論): Research materials* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25514334

Mekaru, M. (2026b). NBIES: Design hypotheses arising from combining lay questions, conversational AI, and Wave-Core Theory, and their history. https://dv9m59gnz8-cyber.github.io/wave-core-theory/docs/wave-core-nbies-v1.en.pdf

Mekaru, M. (2026c). A path by which non-experts can help experts. https://dv9m59gnz8-cyber.github.io/wave-core-theory/docs/wave-core-lay-to-expert-v1.en.pdf

Mekaru, M. (2026d). Which changes may become an AI agent's new goal? The Spiral Gate: Rules, a reproducible program, and tests for others to run. https://dv9m59gnz8-cyber.github.io/wave-core-theory/docs/spiral-gate-v1.en.pdf

Mekaru, M. (2026e). How far do three-term descriptions of the same situation agree across describers? https://dv9m59gnz8-cyber.github.io/wave-core-theory/docs/wave-core-describer-agreement-v1.en.pdf

Pollertlam, N., & Kornsuwannawit, W. (2026a). Beyond the context window: A cost-performance analysis of fact-based memory vs. long-context LLMs for persistent agents. arXiv:2603.04814. https://arxiv.org/abs/2603.04814

Pollertlam, N., & Kornsuwannawit, W. (2026b). Total recall at what cost? Benchmarking the serving cost of agentic memory systems. arXiv:2608.11879. https://arxiv.org/abs/2608.11879

Şenol, A. (2026). The silent cost of conversation history in LLM reasoning. arXiv:2611.20071. https://arxiv.org/abs/2611.20071

Zhao, W., Ren, X., Hessel, J., Cardie, C., Choi, Y., & Deng, Y. (2024). WildChat: 1M ChatGPT interaction logs in the wild. *International Conference on Learning Representations*. arXiv:2405.01470. https://arxiv.org/abs/2405.01470
