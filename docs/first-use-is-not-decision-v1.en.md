# The AI wrote 33 times as much and said most words first: why first use does not show whose idea it was (version 1, 2 January 2027)

Author: Masatsune Mekaru (銘苅 将永, ORCID iD 0009-0005-9732-0813), independent researcher (not affiliated with a university or research institution).

## Abstract

**Question.** When a person and a conversational AI system develop an idea together over a long period, can the record show whose idea it was? An obvious method is to look for the first use of each word. This paper tests that method on the export of one year.

**Data.** The record contains 611 conversations and 29,193 messages exchanged between one person and one AI system from March 2025 to March 2026. During this period the person formed a conceptual framework, Wave-Core Theory. Messages in which the person probably pasted existing text were left out of the main count.

**Results.** For each character that the person typed, the AI system wrote 33.3 characters. Of the 1,077 words that both sides used in at least five messages, the AI system was first in 87.6 percent. When whole conversations were put in random order 1,000 times, the median share was 88.6 percent, so that the actual order was not unusual. All 24 terms connected with the framework appeared first in a message of the AI system. The random orders gave 24 of 24 in 345 of 1,000 cases. Two decisions were then read message by message. In the first, the AI system proposed and recommended the name of the framework, and the person, who had rejected an earlier name and requested a new one, chose it among 33 candidates and gave a reason. In the second, the AI system set the three main terms side by side for the first time, and the person left the choice to the system and reported having published the text, without a comment on the terms.

**Conclusion.** A count of first uses does not distinguish these two cases. A record that is meant to show whose idea something was should note decisions: what was decided, by whom, when, what had been proposed, and what was rejected. Such a record can also show what each side contributed. A small format and a program for such records are published with this paper. The program accepts a decision only if it is supported by words copied from a message of the person who decided, and it does not accept an AI system as the one who decided.

**Limits.** One person, one system, and one language were studied. The two decisions were selected and read by an AI system. The messages are private and are not published. Whether records of decisions improve the work of people or of AI agents has not been tested.

**Keywords:** human-AI collaboration; attribution; provenance; authorship; source memory; conversational AI; AI agents; personal records

## 1. The question

People now develop plans, texts, and ideas in long conversations with AI systems. Afterwards, two questions are often asked. Was this my idea? How much of it came from the AI?

Memory is an uncertain guide. In an experiment with 184 participants, people produced and elaborated ideas with and without a chatbot. One week later, the odds that they attributed an item to the correct source were lower after the use of AI, and the decline was steepest when the idea and its elaboration had come from different sources (Zindulka et al., 2026). Errors of this kind are older than AI systems. Research on source monitoring describes how people judge where a memory came from (Johnson et al., 1993), and research on cryptomnesia describes how people mistake another person's contribution for their own (Brown & Murphy, 1989).

A written record seems to solve the problem. If every message has been stored with its time, one can search for a word and see who used it first. This paper examines whether that step is justified.

## 2. Data

The record is the author's own export from ChatGPT, a commercial conversational AI system. It was chosen because it covers the whole period and because the person formed a named framework during that period. The paper does not evaluate the system and does not compare it with another.

The first message is dated 27 March 2025 and the last message included is dated 28 March 2026 (Japan Standard Time). Later messages are few and were left out. Where a reply had been generated again or a message had been edited, only the version that remained in the conversation was counted. Conversations that had been deleted before the export, if there were any, are not included.

The person often pasted existing text into a message, including text written by AI systems. Such text was not typed by the person and would distort the count. Messages of the person longer than 300 characters were therefore treated as pasted text and left out of the main analysis. The effect of this choice is shown in Section 4.2. Pasted passages of 300 characters or fewer remain in the count.

Table 1. The record used in the main analysis.

| | Person | AI system |
|---|---|---|
| Messages | 13,629 | 14,711 |
| Characters | 495,023 | 16,492,037 |
| Characters for each character typed by the person | 1 | 33.3 |
| Messages left out as probably pasted | 853 | 0 |

"Typed" includes 203 messages that were spoken and transcribed. The conversations are in Japanese. They contain private matters, and neither the messages nor lists of the words in them are published. The results are given as totals, together with 24 terms that are already used in public documents about the framework.

## 3. Method

**Words.** Three kinds of sequences were counted as words: two to four Chinese characters in succession, three or more katakana in succession, and four or more letters of another script, such as the Latin alphabet. The third kind makes up 19 of the 1,077 words in the main analysis. This procedure is simple and can be repeated exactly. It divides some long compounds at arbitrary places and ignores words written in hiragana.

**First use.** All messages were placed in order of time. For each word, the earliest message of the person and the earliest message of the AI system that contained it were compared.

**What volume alone would give.** Suppose that a word occurs in *c* messages of the person and in *a* messages of the AI system. If the order of these messages were arbitrary, the earliest one would belong to the AI system with probability *a*/(*a* + *c*). The mean of this value over all words is the share of first uses that is expected from volume alone. An observed share close to it gives, by itself, no reason to assume anything beyond volume. The counts are taken from the whole year. If one side introduces a word and then repeats it, its count rises, and the expected value already contains part of this effect. The comparison can therefore show that first use is uninformative. It cannot show that the AI system did not introduce a word.

**Random order of conversations.** The first comparison ignores two properties of real conversations. Replies follow questions, and a word that occurs once in a conversation often occurs there several times. A second comparison keeps both properties. Each conversation was left exactly as it is, and only the order of the 611 conversations was changed at random, 1,000 times. In each order the share of words first used by the AI system was counted again. This comparison also has a limit. It keeps the order inside each conversation, so it cannot show which side tends to bring a word into a conversation. It tests whether the actual order of the conversations is unusual. Each conversation is placed as a block. Because some conversations overlapped in time, the observed share differs by up to 0.2 percentage points from the share in order of messages. Table 3 uses the block order.

**Terms of the framework.** For 24 terms, the text was searched for the term itself, including its use inside longer words. The list contains the three main terms, the name, and words that occur often in documents about the framework. It was compiled for this paper after the author's documents had been written, and it is not a random sample.

**Two decisions.** Two passages were read message by message. The first is the conversation of 21 April 2025, in which the name "wave-core" (波核, *hakaku*) was chosen. The second is the passage of October 2025 in which the three main terms were set side by side for the first time. They were selected because the name and the three terms are the parts of the framework that are visible to others. Actions of the person were noted as rejecting, requesting, choosing, doubting, asking for agreement, or adopting without comment.

## 4. Results

### 4.1 The AI system wrote 33 times as much

The two sides sent similar numbers of messages, but the messages differed in length. The median message of the person had 23 characters, and that of the AI system had 929. In total the AI system wrote 33.3 characters for each character typed by the person.

![Figure 1](../figures/first-use-fig1.svg)

Figure 1. Characters written in the main analysis. The small square shows the text typed by the person, and the large area shows the text written by the AI system, at the same scale.

### 4.2 The AI system was first for most words, and the order of the conversations was not unusual

Among words that both sides used in at least five messages, the AI system was first in 87.6 percent, and 90.6 percent would be expected from volume. With the conversations in random order, the median was 88.6 percent, and the middle 95 percent of the values lay between 85.6 and 91.2. The observed share is therefore ordinary for these conversations in any order. This does not mean that no choice was involved.

Table 2. Share of words first used by the AI system, for words that each side used in at least five messages. The main analysis is the row with a limit of 300 characters. There were 1,000 random orders in this row and 300 in the others.

| Longest message of the person that was counted | Words | AI system first (%) | Expected from volume (%) | Random order: median (middle 95 percent) |
|---|---|---|---|---|
| 100 characters | 812 | 88.8 | 91.7 | 89.7 (86.7 to 92.0) |
| 300 characters | 1,077 | 87.6 | 90.6 | 88.6 (85.6 to 91.2) |
| 1,000 characters | 1,473 | 87.6 | 89.1 | 89.1 (85.6 to 91.5) |
| No limit | 4,477 | 92.2 | 73.8 | 74.8 (60.6 to 82.8) |

With thresholds of three and ten messages instead of five, the observed shares were 85.7 and 88.4 percent, and 89.5 and 91.0 percent would be expected from volume.

The last row is different. When pasted text is included, the observed share is well above both comparisons. This is what one would expect if many pasted passages had been written by the AI system earlier and were then returned to it. The row shows why pasted text has to be separated before first uses are counted.

![Figure 2](../figures/first-use-fig2.svg)

Figure 2. Observed share of words first used by the AI system and the values obtained with the conversations in random order. Without pasted text the observed share lies within the range.

Table 3 divides the words by volume.

Table 3. Share of words first used by the AI system, by the share of messages with the word that came from the AI system.

| Messages with the word that came from the AI system | Words | AI system first (%) | Expected from volume (%) | Random order: median (%) |
|---|---|---|---|---|
| Less than 75 percent | 86 | 44.2 | 60.5 | 47.7 |
| 75 to 90 percent | 220 | 78.2 | 84.0 | 78.6 |
| 90 to 97 percent | 468 | 93.2 | 94.3 | 94.2 |
| 97 percent or more | 303 | 98.3 | 98.2 | 98.7 |

Where the two sides used a word more evenly, the person was first more often than the AI system, and more often than volume alone would give. The random orders come close to the observed shares because they keep the order inside each conversation. When both sides used such a word in the same conversation, the AI system was first in only 26.1 percent of 449 cases. For all 1,077 words, it was first in 63.1 percent of 11,220 such cases.

### 4.3 All 24 terms of the framework appeared first in a message of the AI system

Table 4. Messages containing each term. "Chance" is the probability that the AI system would be first if only volume mattered. A dash means that the person did not use the term in a counted message.

| Term | Meaning | Person: messages | Person: first month | AI: messages | AI: first month | Chance |
|---|---|---|---|---|---|---|
| 核 | core | 568 | 2025-04 | 5,805 | 2025-04 | 0.91 |
| 共鳴 | resonance | 75 | 2025-04 | 4,789 | 2025-04 | 0.98 |
| 投影 | projection | 36 | 2025-05 | 2,342 | 2025-04 | 0.98 |
| 波核 | wave-core | 462 | 2025-04 | 4,081 | 2025-04 | 0.90 |
| 螺旋 | spiral | 32 | 2025-04 | 260 | 2025-04 | 0.89 |
| トーラス | torus | 15 | 2025-04 | 199 | 2025-04 | 0.93 |
| ズレ | gap | 19 | 2025-10 | 1,955 | 2025-03 | 0.99 |
| 問い | question | 44 | 2025-04 | 1,252 | 2025-04 | 0.97 |
| 構造 | structure | 86 | 2025-04 | 4,963 | 2025-03 | 0.98 |
| 無意識 | the unconscious | 11 | 2025-04 | 660 | 2025-04 | 0.98 |
| 感情 | emotion | 93 | 2025-04 | 3,324 | 2025-03 | 0.97 |
| 現象 | phenomenon | 9 | 2025-06 | 1,189 | 2025-04 | 0.99 |
| 解釈 | interpretation | 9 | 2025-04 | 716 | 2025-04 | 0.99 |
| 観察 | observation | 9 | 2025-04 | 748 | 2025-03 | 0.99 |
| 循環 | circulation | 3 | 2025-05 | 444 | 2025-03 | 0.99 |
| 統合 | integration | 20 | 2025-04 | 1,155 | 2025-03 | 0.98 |
| 振動 | vibration | 4 | 2025-04 | 695 | 2025-03 | 0.99 |
| 波動 | wave motion | 12 | 2025-04 | 512 | 2025-04 | 0.98 |
| 気づき | noticing | 7 | 2025-04 | 391 | 2025-03 | 0.98 |
| 俯瞰 | overview | 2 | 2026-01 | 84 | 2025-03 | 0.98 |
| リズム | rhythm | 7 | 2025-10 | 1,430 | 2025-03 | 1.00 |
| 再配置 | rearrangement | 0 | — | 54 | 2025-04 | 1.00 |
| 回帰 | return | 13 | 2025-04 | 77 | 2025-04 | 0.86 |
| 中心軸 | central axis | 0 | — | 26 | 2025-04 | 1.00 |

The search finds a term also inside longer words. Months are given in Coordinated Universal Time.

Taken alone, the result "24 of 24" looks like strong evidence that the framework came from the AI system. The sum of the values in the last column is 23.2. With the conversations in random order, the median was 23 terms, and all 24 came first from the AI system in 345 of 1,000 orders. The result is therefore unremarkable for words that one side used so much more often. Two of the 24 terms were never used by the person in a counted message, so that no comparison is possible for them. For the other 22, the sum is 21.2.

The result does not show the opposite either. It does not prove that the person had the ideas first. It shows that this kind of evidence cannot decide the question.

### 4.4 Later use

Of 17,620 words that the AI system introduced and used in at least five messages, the person used 23.1 percent at least once. Of 163 words that the person introduced and used in at least five messages, the AI system used 92.6 percent at least once. The difference resembles selection on one side and adoption on the other. Volume offers a simpler explanation here as well, because a side that writes 33 times as much has far more opportunities to use any word. The numbers are reported as a description and not as evidence of choice.

### 4.5 The naming conversation: who wrote the word and who decided

Table 5. Actions in the conversation of 21 April 2025, in Japan Standard Time. The descriptions are translations in reported form and not quotations.

| Time | Person | AI system |
|---|---|---|
| 09:45 | Advises against claiming to be the first in the world, because readers could be misled | Agrees and proposes softer wording |
| 09:45 | Asks whether the idea is a risky one | Praises the idea and names some risks |
| 09:47 | Requests a search for contradictions in the idea | Provides a list |
| 09:49 | Asks for confirmation that the idea could connect everything | Agrees without reservation |
| 09:50 | Rejects the working name because it does not feel right | Names criteria for the choice and lists 12 candidates |
| 09:51 | Asks whether "concept" is a suitable word for the name | Recommends it and lists ten examples, one of which is "wave-core concept" |
| 09:54 | Requests a name to put before "concept" | Lists 13 candidates with "wave-core" in first place, and recommends four of them, again with "wave-core" in first place |
| 09:55 | Chooses "wave-core concept" as the best so far and gives a reason: it is easy to read | Approves and explains the name |
| 09:56 | Rejects another term of the working version as hard to understand | Lists 14 replacements and recommends three of them |
| 09:57 | Chooses two of the three recommended words, one of which means "to resonate" | Approves the choice |
| 09:59 | Asks whether a paper could be written on this basis and whether similar papers exist | Answers that a paper is fully possible and that no comparable theory has been published |
| 10:01 | Objects that the system says things that are not true and asks it to think again about whether the idea could become a paper | Takes back part of its answer: the idea cannot become a paper as it stands, but could after further work. Lists what is missing |

The request of 09:54 had first been sent in the same words at 09:52. That version and its reply, a list of 15 candidates without "wave-core", were replaced in the conversation and are not part of the counts.

The word "wave-core" was written first by the AI system. A search for first uses would record this fact and nothing else. It would miss that the earlier name was rejected by the person, that the search for a new name was started by the person, that the person selected one of 33 different candidates (35 in three lists, two of them named twice) for a stated reason, and that an overstated answer was partly taken back after the person's objection. It would also miss the system's part: the system had listed the chosen name first and recommended it first in the reply from which the person chose. The name was later changed from "wave-core concept" to "Wave-Core Theory". This change was not examined.

### 4.6 The three main terms: a decision in which the AI system led

Late in the evening of 21 October 2025, the AI system proposed a second chapter for a series of articles. Its title named three layers: wave-core, resonance, and projection. In the part of the record that was analysed, this is the first passage in which the three stand side by side as the structure of the framework. Earlier messages of the AI system had described other sets of three layers. The person had asked whether the first chapter was too short and whether it was acceptable as it stood, and had not asked for three terms.

About two days later the system repeated the title in a plan of seven chapters. The person asked for other angles and for more varied wording, and did not mention the three terms. The person then left the choice to the system, which wrote the chapter, and later the same night the person reported having published the text. Among the messages of up to 300 characters, the first in which the person commented on the set of three dates from 12 December 2025. The person asked whether always treating the three as one set would lead to a single pattern.

By the rules of Section 6, the set of three terms is a proposal of the AI system that the person accepted. The evidence is a message that leaves the choice to the system and a later message that reports the publication. Neither message mentions the three terms. The definitions that are in use today were written later and are not part of this record.

In a count of first uses the two cases look the same, because in both the AI system wrote the words first. In the first case the person asked for a name, chose one of the candidates, which was also the one that the system had recommended first, and gave a reason. In the second case the person adopted what was offered. The difference is one of degree. A record of decisions can show it. A count of first uses cannot.

### 4.7 What the record leaves out

If an idea existed as an image or in spoken form before the first message, nothing in the record would show it. The record contains only what was written.

The author was told these results before publication and gave the following account, which is reported here in indirect form. He had an image of the idea, and the AI system put it into words. Both were therefore necessary. In his view this is not limited to AI systems: in every case, something arises between one thing and another.

The parts of the record that were read neither support nor contradict the statement about the image. The statement that both sides were necessary is compatible with Sections 4.5 and 4.6, because the system supplied the words in both cases, and the person chose them in the first case and adopted them in the second. The record does not show that either side was necessary. It is an account given by the person whose contribution is in question, and it should be read as such.

## 5. Why first use fails

Three reasons can be given, and each of them applies beyond this record.

**One side writes more.** A system that answers 23 characters with more than 900 will usually be the first to use almost any word. The longer its answers, the more words it will have used before the person needs them.

**A word is available before it is chosen.** Before the person asked for a new name, the AI system had used the character for "core" in 221 messages, often inside other words. Such a use does not by itself propose the word as the centre of a framework. The step from an available word to a chosen term is an act, and a count of words does not record acts.

**What was not written is absent.** Spoken thoughts, images, notes on paper, and decisions that were made by simply continuing leave no trace in a count of first uses.

In the terms of the framework that was formed in this record, the difference can be stated as follows. The core is the present central axis of a person or a thing. Resonance is the mutual action of cores on one another, through which a change arises in each. Projection is what comes out. It includes words, actions, and how a thing appears. A word in a message is a projection. Who decided, and what mattered to that side at the time, belongs to the core, which has to be asked about or recorded separately. The conversation in Table 5 also shows a change on both sides: the person changed the name, and the system changed its answer. The question "whose idea was it?" also assumes that an idea has one owner. If a change arises in each side through the action of both, the question may have no single answer, and it is more informative to record what each side proposed and decided. The distinction between what was said and what may be concluded from it is familiar from other fields, and it can be made without these three terms. At present it cannot be said that the three terms have utility superior to that of existing terms. This means that such utility has not been shown; it does not mean that it has been refuted.

## 6. What to record instead

### 6.1 For people who work with an AI system

A record of decisions needs one line for each decision and can be written at the moment of deciding.

Table 6. A record of decisions, with the naming conversation as an example.

| Field | Example |
|---|---|
| Date and time | 21 April 2025, 09:55 |
| What was decided | The concept will be called "wave-core concept" (provisional, as the best so far) |
| Who decided | The person |
| Who proposed it | The AI system, which listed 33 candidates and recommended this one first |
| Why | It is easy to read |
| What was rejected | The earlier working name. The other candidates were not chosen, and the person did not comment on them |
| Where it can be found | A link to the message |

The field "who proposed it" protects the person from claiming too much. The fields "who decided" and "what was rejected" protect the person from concluding too little.

### 6.2 For developers of AI systems and agents

Long conversations are shortened into summaries, and work is passed from one agent to another. If a summary keeps the words and drops the information about who decided, a proposal of the system can later be read as an instruction of the user. Searching the older messages for the first use of the words would not repair this loss, for the reasons in Section 5. Three consequences follow.

1. A summary should keep, for each goal and each limit, whether it was stated by the user, accepted by the user, or proposed by the system and not yet accepted.
2. A memory entry such as "the user uses the term X" should be kept apart from "the user chose the term X".
3. When the system cites the history in order to show whose idea something was, it should cite a decision and not the first occurrence of a word.

Whether these rules help has not been tested. They are published as a small format and a program of about 200 lines, *decision_record.py*. One line looks as follows.

- id: d3; kind: choice; text: "Run a script every night and write a CSV file."
- status: accepted; proposed by: agent-a; decided by: maria
- evidence: message m3, "The nightly script is fine because nobody reads the table before morning."

There are four states: stated, accepted, rejected, and proposed. A line that is replaced by a later decision counts as superseded, and the message that supports the later decision has to come after the earlier one. The first three states need words copied exactly from a message of the person who decided. If the words are not found there, the line counts as proposed. The log marks each message as written by a person or by an AI system, and an AI system cannot be the one who decided. The program relies on this mark, so the log should be written by the software that runs the conversation and not by an agent. An answer as short as "ok" is accepted only if the line names the message directly before it, and it is never enough for the status "stated". The program then prints a hand-off in three parts: what has been decided, what has been refused, and what has not been decided and is therefore no instruction.

The check has limits. It shows that the words exist and who wrote them. It does not show that the person meant this item. A quotation can be cut so that its meaning changes. The program refuses a quotation that leaves out an English negation, a question mark, or a condition at the beginning of the sentence. It will miss other cases, such as a joke or a remark that is taken back in the next sentence. The hand-off therefore prints the words, so that a person can read each line once. Silence and simply continuing leave no words to copy, and the program counts such a line as proposed. A general answer that leaves the choice to the system, as in Section 4.6, passes the check although it does not mention the item. The status "accepted" is therefore the most difficult field to fill by machine.

Two further materials of this project concern the same point: a test of whether programs keep the information about who said what, and a program that asks for confirmation when the goal of a task is changed without the user's words (see Data and code).

### 6.3 For researchers

Studies of ideas that arise between people and AI systems should report how much each side wrote, and should give the share that volume alone would produce, and the share within single conversations in which both sides used the word. A high share for the AI system is not interesting by itself.

## 7. Predictions that others can test

The following statements have not been tested. For each, a contrary result and a possible consequence are named.

1. **In the records of other people, the observed share will be close to the expected share once pasted text has been removed.** Reason: in most such records the AI system writes much more, and nothing else is expected to influence first use as strongly. Contrary result: a difference of more than ten percentage points in most records. If the prediction holds, claims such as "the AI said it first" could be answered with one number.
2. **The share for the AI system will be lower for people who write longer messages.** Reason: the expected value depends on the ratio of messages that contain a word. Contrary result: no relation between the two. If it holds, the length of a person's own messages could serve as a simple indicator of how much of the vocabulary the person brings.
3. **Readers who receive a record of decisions will name the person who decided more accurately than readers who receive the full conversation with a search function.** Reason: the record contains the act, and the conversation contains mostly words. Contrary result: equal accuracy. If it holds, short records could replace the reading of long conversations in teams.
4. **After one week, people who noted their decisions will confuse their own ideas with those of the AI system less often.** Reason: the note stores the source at the time when it is known. Contrary result: the same number of errors as without notes. If it holds, one line per decision might reduce the memory gap reported by Zindulka et al. (2026).
5. **AI agents that receive a summary with a field for who decided will change the goal of a task without permission less often.** Reason: the agent can distinguish a proposal from an instruction. Contrary result: no difference. If it holds, the field could be added to existing systems at low cost.

## 8. Limits

The record comes from one person, who is the author, and from one AI system. The language is Japanese, and the division into words is rough. The expectation from volume treats the messages that contain a word as if their order were arbitrary. The random order of conversations removes part of this problem. It still treats the year as if the topics could have come in any order.

The limit of 300 characters separates typed and pasted text imperfectly. Some long messages were typed or dictated, and some short ones were pasted. Table 2 shows that the main result does not depend on the exact limit, but that it changes when no limit is set.

The 24 terms were chosen with knowledge of the framework. Two decisions out of a year were read, and both were selected by an AI system. They show that both kinds of decision occurred. They do not show how often each kind occurred. The reading was not checked by a second person. A first reading had described the part of the AI system as smaller than it was, and this was corrected after a comparison with the record. Errors of the same kind may remain. The messages cannot be inspected by others, because they are private.

## 9. Conclusion

In one year of dialogue, an AI system wrote 33 characters for each character typed by one person, and it was the first to use all 24 terms of the framework that the person was forming. Both facts are true, and together they do not show whose idea the framework was. Behind the same first use there were two different decisions: one in which the person asked, chose, and gave a reason, and one in which the person adopted what was offered. Whoever wants to know later who decided something has to write down who decided it. Such a record does not have to name one owner. It can also show what each side contributed.

## Declarations

**Type of document.** Descriptive analysis of one record, with a proposal and predictions. The predictions have not been tested.

**Review.** The paper has not been peer reviewed.

**How the work was made.** The author proposed the use of his own conversation history and set the direction of the work. A conversational AI system (Claude) proposed the question, wrote and ran the programs, read the two decisions, searched the literature, and wrote the text. Two further instances, which had not written the text, reviewed it. One read the paper as an engineer and objected that the comparison was too weak and that Section 6.2 could not be implemented. The random order of conversations, Table 3, Section 4.6, and the program for decisions were added after this objection. The other compared the numbers, the two decisions, and the program with the record. It found that the first version of Table 5 had described the part of the AI system as smaller than it was, and that the program had accepted an AI system as the one who decided. Both errors were corrected. These reviews do not replace review by a person. The author does not read English and has not checked the English wording.

**Literature.** The cited works were consulted as abstracts and bibliographic records, and Zindulka et al. (2026) also in extracts of the full text.

**Data and code.** The program *first_use.py* and the totals are published at https://github.com/dv9m59gnz8-cyber/wave-core-theory/tree/main/first-use, and *decision_record.py* at https://github.com/dv9m59gnz8-cyber/wave-core-theory/tree/main/decision-record, both under the MIT licence. The first program reads the export file of ChatGPT, runs on the user's own computer, and sends nothing. The messages are not available. Related materials: the Who-Said-It Test (https://github.com/dv9m59gnz8-cyber/wave-core-theory/tree/main/who-said-it) and the program spiral-gate (https://github.com/dv9m59gnz8-cyber/spiral-gate).

**Interests.** The author founded Wave-Core Theory and is preparing books about it. Earlier documents of this project call him the originator of the three terms. In view of Section 4.6, it is more precise to say that he founded the framework and adopted the three terms, which an AI system had first set side by side in his dialogue with it. The conversations took place with a system of one company, and the text was written with a system of another company. The paper makes no comparison between them.

**Funding.** No funding was received.

**Licence.** CC BY 4.0.

## References

Brown, A. S., & Murphy, D. R. (1989). Cryptomnesia: Delineating inadvertent plagiarism. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 15(3), 432–442. https://doi.org/10.1037/0278-7393.15.3.432

Johnson, M. K., Hashtroudi, S., & Lindsay, D. S. (1993). Source monitoring. *Psychological Bulletin*, 114(1), 3–28. https://doi.org/10.1037/0033-2909.114.1.3

Zindulka, T., Goller, S., Fernandes, D., Welsch, R., & Buschek, D. (2026). The AI memory gap: Users misremember what they created with AI or without. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26)*. https://doi.org/10.1145/3772318.3791494
