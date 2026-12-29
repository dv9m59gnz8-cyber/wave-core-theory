# How the documents of this project are made: from a simple question to a hypothesis that others can test (version 1, 29 December 2026)

Type: description of a working method (no evaluation of its effect).  
Author: Masatsune Mekaru (銘苅 将永, ORCID iD 0009-0005-9732-0813), independent researcher (not affiliated with a university or research institution).

## Abstract

**What the documents are.** The papers of the Wave-Core Theory project are of two kinds. Some define and examine the theory itself. The others ask what might result if the theory is combined with something else, such as AI agents, habits, or the reading of long texts, and state the answer as hypotheses. In the second kind, the author contributes simple questions and corrections. A conversational AI system combines them with the theory and works them out.

**What this document does.** It describes that process in seven steps, shows with three published cases what the question was, what the combination changed, and what was discarded, and gives a request that anyone can use to try it with a question of their own.

**What it does not show.** It is not known whether the three terms contribute anything that the same process would not yield without them. A small comparison by which this could be examined is described.

**Keywords:** conversational AI; hypothesis generation; non-experts; provenance; Wave-Core Theory; working method

## 1. What a reader is looking at

A reader who opens one of these papers sees hypotheses, references, and sometimes a program, under the name of an author who is not a specialist in the field. The reader should know how that came about.

The author does not design studies, write programs, or read English. The author asks questions such as "Could something come of this if it is combined with the theory?" or "Could it be that this makes it easier to choose?", and says when an answer misses the point. The conversational AI, mostly Claude and in some cases Grok, searches for earlier research, turns the question into statements that can fail, writes the text, and has it checked by a separate run of a conversational AI system. No person with knowledge of the field has checked the papers.

The hypotheses are therefore predictions made largely by a conversational AI from an author's question and an author's theory. They are not findings. An earlier paper of this project treats the conditions under which such a hypothesis is of use to an expert (Mekaru, 2026b). This document is shorter and describes what is actually done.

## 2. The seven steps

Table 1. Steps, contributors, and what is kept

| Step | What is done | By whom | What is kept |
|---|---|---|---|
| 1. Question | A question is asked in everyday words | Author | The question, before any answer |
| 2. Combination | The three questions of the theory are put to the subject: What is the present central axis? What acts on what, and what changes on each side? What comes out? | Conversational AI | What the combination changed in the question |
| 3. Correction | The author says where the answer misses the meaning | Author | The correction |
| 4. Earlier work | Research that already answers the question, or speaks against it, is searched for | Conversational AI | References whose existence has been checked |
| 5. Statement | The idea is written as a prediction with a reason, together with the result that would count against it | Conversational AI | Predictions and conditions of failure |
| 6. Check | A separate run compares the text with the sources and looks for overstatement | Conversational AI | Corrections made |
| 7. Release | The document is published with its status: tested or not, reviewed or not | Conversational AI, on the author's instruction | Version and date |

The three terms in step 2 are defined as follows (Mekaru, 2026a).

- **Core.** The core is the present central axis of a person or a thing.
- **Resonance.** Resonance is the mutual action of cores on one another, through which a change arises in each.
- **Projection.** Projection is what comes out. It includes words, actions, and how a thing appears.

Step 3 matters more than its length suggests. A conversational AI tends to give a smooth answer, and the smooth answer may be to a neighbouring question. The author does not need to know the field to notice that the answer is not to the question that was asked.

## 3. Three cases

The questions are given in substance and not word for word. All three cases are documented in published papers.

### 3.1 Does an AI system need a fixed centre?

**Question.** In a dialogue in November 2026 a conversational AI had produced a design, named NBIES, in which the core never moves. The author later objected that a core is fixed only at present (2 December): a helper who once learned a person's preferences would be wrong to rely on them indefinitely.

**What the combination changed.** The definition of the core contains the word "present". Taken literally, it requires a time to be stored with every confirmed item and a rule for asking again. The design was rewritten with a time-stamped core, a reference program, and four preregistered studies (Mekaru, 2026c; https://osf.io/rzmg9).

**What was discarded.** Invented references, formulas with errors, and statements that the first design had demonstrated its superiority.

### 3.2 When is a changed goal a fault?

**Question.** The author asked what might result from combining the theory with a coding agent. When the answer treated each change of the goal as drift, the author objected that a change the user has seen and confirmed is not drift.

**What the combination changed.** Resonance requires more than one core. A change that comes from the agent alone therefore forms a class of its own. From this followed a rule that such a change is held and asked about once if it returns, and later a program of about 170 lines that carries out six rules (Mekaru, 2026d).

**What was discarded.** Measures of the "size" and "distance" of a change, because their suitability has not been examined.

### 3.3 Can what is unconscious become something one can choose?

**Question.** The author asked whether the three terms might make unconscious responses easier to notice and to choose, whether seeing what is connected to what adds something to seeing oneself from outside, and why this should be so.

**What the combination changed.** The question about change on each side adds the effect on the other person to a record that would otherwise contain a cue and a response. Seven possibilities, each with a reason, and three studies followed (Mekaru, 2026e).

**What was discarded or limited.** The word "unconscious" was avoided in the hypotheses, because people have limited access to the processes behind their behaviour. Research on harmful effects of attention to oneself, of giving reasons, and of putting thoughts into words, together with other considerations, led to six limits.

In each case the first question was short, and what was removed is as much a part of the result as what was added.

## 4. Trying it with a question of one's own

The following request can be given to a conversational AI system. It is written so that the answer can fail.

```
My question, in my own words: [ ... ]

1. Repeat my question in one sentence. Do not improve it.
2. Describe the subject with three questions:
   What is its present central axis?
   What acts on what, and what changes on each side?
   What comes out that others can observe?
3. Say what this description shows that my question did not contain.
   If it shows nothing new, say so and stop.
4. Search for earlier work that already answers the question or speaks
   against it. Give only references you have opened, with links.
5. Write one to three predictions. For each, give the reason and the
   observation that would show it to be wrong.
6. Say what a person could check in one afternoon.
7. Mark every sentence that you cannot support.
```

A second conversation, in which the first is not visible, should then be asked to find errors in the result. The process is not for decisions about health, money, or law, and it is not for judging another person.

## 5. What is not known, and a way to find out

**Whether the terms contribute.** Three neutral questions (What is the aim? What influences what? What is the result?) might do as well. A comparison would take a set of simple questions from people without specialist knowledge and give each to the same system in three forms: with the request of Section 4, with the neutral questions in place of step 2, and without step 2. Experts who do not know the form judge whether the result is worth examining, whether it can be tested, and whether it is already known. *Prediction:* both versions with step 2 are judged testable more often than the version without. *Against it:* no difference beyond a margin fixed beforehand. The author's theory gives no reason to expect the three terms to do better than well-chosen neutral questions on every subject. If they do no better, the step remains useful and the terms are not needed for it.

At present it cannot be said that the three terms have utility superior to that of existing terms. This means that such utility has not been shown; it does not mean that it has been refuted.

**Whose ideas they are.** In a review by experts, ideas generated by a language model were judged more novel than those of experts and slightly less feasible (Si et al., 2025). Much of what looks new in the present papers may come from the system. The division in Table 1 is a description by those involved and has not been examined by others.

**Known weaknesses.** Conversational AI tends to agree with the person who asks (Sharma et al., 2023), and it can invent references (Walters & Wilder, 2023). A check by another run of a similar system can miss the same errors. The three cases were chosen because they led to papers. Questions that led nowhere have not been counted, so the cases do not show how often the process succeeds.

## 6. How to read the papers

Read the predictions and the conditions of failure first, and the references next. Treat a sentence without a reference as a proposal. A reader who knows the field can help most by saying that something is already known, that a prediction is wrong for a known reason, or that a test would not measure what it claims. Such notes can be sent as an Issue at https://github.com/dv9m59gnz8-cyber/wave-core-theory .

## Declarations

**Type of document.** Description of a working method. No experiment was carried out.

**How the work was made.** The author described the process in outline: simple questions from the author, combined with the theory and worked out by a conversational AI. The text was written with a conversational AI system (Claude) and checked only by conversational AI. The author does not read English and had not read this text when it was posted.

**Review.** The document has not been peer reviewed.

**Interests.** The author is the originator of the three terms and is preparing a book about them.

**Funding.** No funding was received.

**Licence.** CC BY 4.0.

## References

Mekaru, M. (2026a). *Wave-Core Theory (波核理論): Research materials* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25514334

Mekaru, M. (2026b). A path by which non-experts can help experts: Procedure and conditions for handing over hypotheses through questions, conversational AI, and three shared terms. https://dv9m59gnz8-cyber.github.io/wave-core-theory/docs/wave-core-lay-to-expert-v1.en.pdf

Mekaru, M. (2026c). NBIES: Design hypotheses arising from combining lay questions, conversational AI, and Wave-Core Theory, and their history. https://dv9m59gnz8-cyber.github.io/wave-core-theory/docs/wave-core-nbies-v1.en.pdf

Mekaru, M. (2026d). Which changes may become an AI agent's new goal? The Spiral Gate: Rules, a reproducible program, and tests for others to run. https://dv9m59gnz8-cyber.github.io/wave-core-theory/docs/spiral-gate-v1.en.pdf

Mekaru, M. (2026e). Can naming what is connected to what turn an automatic response into a choice? Seven possibilities, the reasons proposed for them, and tests for others to run. https://dv9m59gnz8-cyber.github.io/wave-core-theory/docs/noticing-connections-and-choice-v1.en.pdf

Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., et al. (2023). Towards understanding sycophancy in language models. arXiv:2310.13548. https://arxiv.org/abs/2310.13548

Si, C., Yang, D., & Hashimoto, T. (2025). Can LLMs generate novel research ideas? A large-scale human study with 100+ NLP researchers. *International Conference on Learning Representations*. arXiv:2409.04109. https://arxiv.org/abs/2409.04109

Walters, W. H., & Wilder, E. I. (2023). Fabrication and errors in the bibliographic citations generated by ChatGPT. *Scientific Reports*, 13, 14045. https://doi.org/10.1038/s41598-023-41032-5
