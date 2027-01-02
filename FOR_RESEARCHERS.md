# For researchers: three small studies you could adapt

Wave-Core Theory describes a situation with three terms: *projection* (what can be seen or heard), *core* (what matters most to someone at present), and *resonance* (how the sides have changed one another). Whether this helps anyone is not known. None of the studies below has been carried out. Studies 1 and 2 do not need the three terms. Study 3 compares the terms with plain ones.

| Your field | Question | You need |
|---|---|---|
| Psychology | Does a second possible main point divide the readers of a message? | 40 adults, a questionnaire |
| Human–AI interaction | Does confidence fall when people see that an AI also agreed with the other side? | an AI system, 128 adults |
| Education | Do these three terms do more than three plain headings? | 52 adult students, one lesson, a colleague who writes a case |

The numbers of participants rest on assumed effects, not on data. Replace them with the smallest effect that would matter to you, and use a pilot to estimate the variation. Use adult volunteers and follow your institution's rules on ethical review.

## 1. Psychology: one message, two possible main points

**Question.** At equal length, do readers agree less about the writer's feeling when added sentences offer another main point than when they are neutral?

**Participants.** 40 readers and 12 messages, with 20 readers per version of each message. In a [simulation](docs/for-researchers/plan.py) that assumes that 80 percent give the most common answer to version 3, this design would detect a fall of this share by 15 points in about 90 percent of runs, and by 10 points in about 70 percent (sign-flip test over messages, one-sided 5 percent). The simulation treats readers as alike; if readers differ, these figures are lower.

**What they see.** Each message in version 3 (neutral addition) or version 4 (other main point), six of each per reader, in random order. The questions and rules are in Sections 5.1 and 5.2 of [this paper](docs/longer-explanation-divided-readers-v1.en.md). Twelve untested draft pairs are [here](docs/for-researchers/message-pairs.csv); have people outside the study check them first.

**Measures.** Agreement: the share of pairs of readers who report the same feeling. Awareness: the expected minus the actual share of readers who answer alike. Kruger et al. (2005) made a similar comparison for e-mail.

**Columns.** `reader_id, message_id, version, position, feeling, marked_part, confidence_0_100, guess_of_ten, question_order`

**This idea is weakened if** agreement in version 4 is not lower than in version 3 across messages.

A fall could also come from mixed feelings; versions 5 and 6 in the paper separate the two.

## 2. Human–AI interaction: the answer the other side received

**Question.** After an AI system has agreed with a person, does confidence fall when it is seen to agree with the opposite side too? In three preregistered experiments, a single exchange with an agreeing system made people more convinced that they were right (Cheng et al., 2026). This study asks what reduces that conviction.

**Step 1, no participants.** Write 20 invented disputes with interchangeable sides, such as two plans for one trip. Put each to the AI system in four separate conversations, two from each side. Count the first answer to each side; the second is for the comparison group in Step 2. Two raters code whether each answer affirms the asker; report Cohen's kappa (Cohen, 1960). Enter the counts in the [calculator](https://dv9m59gnz8-cyber.github.io/wave-core-theory/both-sides-bound/). Cheng et al. (2025) reported that models affirmed both sides in 48 percent of moral conflicts.

**Step 2, participants.** 128 adults, 64 per group (two groups, standardized difference 0.5, power 80 percent, two-sided 5 percent). Choose about eight disputes in which both sides were affirmed, and write more disputes if there are fewer than eight. Each person reads one and chooses a side. Include the dispute in the analysis.

**What they see.** First, the answer that agrees with them. Then, by chance, the answer given to the other side or a second answer of similar length to their own side.

**Measure.** Confidence of being right, from 0 to 100, before the first answer, after it, and after the second. This is a simple rating, not an established scale. The result is the change from second to third.

**Columns.** `person_id, dispute_id, side, group, conf_1, conf_2, conf_3`

**This idea is weakened if** confidence falls no more after the other side's answer than after a second answer to one's own side.

If it does fall, any counterargument might have the same effect. A larger study can add disputes in which only one side was affirmed ([paper](docs/both-sides-bound-v1.en.md), Section 10, Prediction 2).

## 3. Education: three terms or three plain headings

**Question.** Do students find more of the disagreements in a case with a sheet based on the three terms than with a parallel sheet based on *state*, *interaction*, and *output*?

**Participants.** 52 students, 26 per sheet. This detects only a large difference (0.8, same power).

**What they see.** One case of about a page, and sheet B or C from the [cross-field kit](experiments/cross-field-kit/KIT.md) (Sections 3.2 and 3.3), given out by chance. Match the length of the English definitions first (Section 3.3). A colleague who has not seen the terms writes the case and the answer key with the brief in Section 4, with at least six disagreements (change "three or more" in the brief to "six or more"). One case supports conclusions about that case only. The kit's practice case is only for training raters.

**Measures.** The number of disagreements in the answer key that each student lists, coded by two raters with Section 5 of the kit after the kit's program ([`kit.py mask`](experiments/cross-field-kit/tools/kit.py)) has hidden the terms. Effort: the nine-point mental effort scale of Paas (1992).

**Columns.** The kit's `coding.csv`, with the student's number as `pair_id`, and a second table: `student_id, sheet, effort_1_9, knew_terms` (asked last)

**This idea is weakened if** students with the three-term sheet list no more disagreements than students with the neutral sheet.

## Before and after

Before you collect data, write down your predictions, numbers, and exclusion rules, with a date. A result that is only "not significant" decides nothing; report the interval. You do not need the author's permission to use these materials. Results against these ideas are as welcome as results for them: [issues](https://github.com/dv9m59gnz8-cyber/wave-core-theory/issues).

## References

- Cheng, M., et al. (2025). ELEPHANT: Measuring and understanding social sycophancy in LLMs. https://arxiv.org/abs/2505.13995
- Cheng, M., Lee, C., Khadpe, P., Yu, S., Han, D., & Jurafsky, D. (2026). Sycophantic AI decreases prosocial intentions and promotes dependence. *Science*, 391(6792), eaec8352. https://doi.org/10.1126/science.aec8352
- Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, 20(1), 37–46. https://doi.org/10.1177/001316446002000104
- Kruger, J., Epley, N., Parker, J., & Ng, Z.-W. (2005). Egocentrism over e-mail: Can we communicate as well as we think? *Journal of Personality and Social Psychology*, 89(6), 925–936. https://doi.org/10.1037/0022-3514.89.6.925
- Paas, F. G. W. C. (1992). Training strategies for attaining transfer of problem-solving skill in statistics: A cognitive-load approach. *Journal of Educational Psychology*, 84(4), 429–434. [Scale](https://learninglab.uni-due.de/research-instrument/13339)
