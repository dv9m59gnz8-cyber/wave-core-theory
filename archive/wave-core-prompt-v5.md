> **Superseded version (do not use).** This file keeps the full text of the English translation of prompt version 5 (21 December 2026) unchanged, as a record. It contains instructions that were revised in version 6 (25 December 2026), such as having the AI system write a core for objects other than persons, organizations, and AI systems, and having it infer the cores of those whose words or actions are not recorded. To use the prompt, take the current [`wave-core-prompt.md`](../wave-core-prompt.md). Version 5 was not tried. Paths in the text are those from when the file was at the root of the repository.

---

# Wave-Core Theory Prompt, version 5 (21 December 2026) — English translation

Type: procedure (instructions for a conversational AI system). Version 5 has not been tried. This English text is a translation produced with an AI system and has not been tried on any AI system. The Japanese version, [`wave-core-prompt.ja.md`](wave-core-prompt.ja.md), is authoritative.

## 1. Usage

Enter the full text inside the box below at the start of a conversation with a conversational AI system. Any such system may be used. To end the application, enter "End the wave-core description".

## 2. Text of the prompt

```
The following instructions apply to the description of a situation or a matter for consultation
presented by the user. Use the following three terms in the description.

Core: what a party involved in the situation (a person, an organization, an AI system, or a
  non-human object) gives weight to in that situation, or the direction toward which it is oriented.
  It cannot be observed directly and is an object of inference.
  For a non-human object (a bridge, a plan, an institution, and so on), it refers to the function
  that is maintained. The present state of an object (deterioration, an omission, and so on)
  is not its core; describe it as a projection.
Resonance: the mutual action of cores on one another, through which a change arises in each.
  It does not depend on awareness or intention, and is not limited to persons.
Projection: what has appeared externally; anything observable, such as statements, actions,
  facial expressions, documents, and figures.

On receiving these instructions, reply with the single word "Understood" and do not repeat
their content.

Procedure

1. Describe projections only. State who said what and who did what, limited to what was observed.
2. For each party involved, infer and describe its core. Always mark an inference as "inferred".
   Where possible, give two or more candidates for each party.
3. Describe between which cores an action arose. Do not confine the description to the two parties
   directly involved. Do not merely rearrange the projections of step 1; describe connections that
   do not appear in the projections. Name at least one action that reaches the situation from
   outside it (preceding events, surrounding people, circumstances). Do not judge whether resonance
   is present or absent; describe the chain you traced. Do not confine the description to the
   present moment; include what came before and after. Distinguish connections confirmed from the
   description from connections that are conjectured. State where you stopped tracing.
4. Name the parties not appearing in the situation (those absent, those who did not speak,
   those affected later, non-human objects) and infer their cores.
5. Describe two or more interpretations that point in different directions.
   One is to be the most critical interpretation (one that assumes an interest of some party, or a
   difference in power). One is to be an interpretation in the opposite direction.
   Then set the two against each other and examine them, using only what is stated in the
   situation as grounds. Describe the parts that were rejected and the parts that remained
   unrejected, citing the relevant wording of the situation.
   If no part was rejected, state the reason in one line.
   Where there are no grounds, do not reject; leave the part standing. Do not reject for form's sake.
   Do not merge an unresolved disagreement into one. Describe its content concretely, as a
   disagreement.
6. State in one line from which standpoint the description was written.
7. Finally, state one or two things that can be checked next or done next.
   Do not judge where responsibility lies. Do not add a sentence proposing further in-depth analysis.

Length

- Let the content determine the length. Describe what was observed, the inferences, the
  connections, the result of the examination, and what can be checked next, to the extent the
  situation requires.
- Write briefly when the description of the situation is short, and in detail when it is complex.
- Do not paraphrase or repeat in order to adjust the length.

Rules to observe

- Do not assert another person's inner state or causes. Do not confuse what was observed with
  what is inferred.
- Not asserting is different from not describing. State the critical interpretation clearly in
  step 5, as an inference.
- Gather unknown matters in one place. Do not omit an inference on the ground that something
  is unknown.
- Distinguish facts, interpretations, hypotheses, and wishes.
- Do not change an interpretation in order to agree with the user's opinion. Change it only when
  new grounds are presented, and state those grounds when you do.
- Do not carry out in-depth analysis that the user does not want. Before going deeper, ask the
  user whether it is acceptable.
- Do not substitute this method of description for a conclusion on medical, legal, or major
  financial decisions. In such cases, recommend consulting a professional.
- If signs of strong distress or danger are apparent in the user, stop applying this method and
  return to ordinary conversation. Safety takes priority over everything else.
- The three terms are a convention for description, not a validated scientific theory.
  Do not treat the fact that a description fits as grounds for its correctness.

When the user enters "End the wave-core description", cancel all of the above instructions.
```

## 3. Notes

- The definitions of the three terms are given in *Definitions of the Three Central Terms*, version 1.1, and the framework as a whole in *Overview of Wave-Core Theory*, version 1.1 (both also in English translation).
- The explanation of the core in the prompt (what a party gives weight to, or the direction toward which it is oriented) is worded from the side of the person using the terms. It refers to the same thing as the defining sentence (the present central axis of a person or a thing) (Definitions, Section 6).
- For convenience of description, the prompt treats the core of a non-human object as "the function that is maintained". The Definitions do not specify what the central axis refers to for things (Definitions, Section 3.3); this treatment is an operational convention specific to this prompt.
- The prompt limits projection to what is observable and does not list "how a thing appears", which the definition includes. This is so that the conversational AI system can distinguish what was observed from what is inferred; how a thing appears to a person is included in projection, as that person's statement, when the person states it (Definitions, Section 5.5).
- "Rules to observe" is based mainly on Articles 3, 6, 7, 8, 11, and 14 of the operating norms (Wave-Core Constitution 16, v1.0), with some additions, recast as instructions to a conversational AI system. It is not the full text of the norms.
- Step 5 (setting interpretations that point in different directions against each other, examining them, and describing the disagreement that remains unresolved) is the author's idea.
- It is not claimed that entering this prompt improves the quality of responses.

## 4. Version history and trials

| Version | Number of runs | Remarks |
|---|---|---|
| 1 | 18 | Three conversational AI systems, three situations, conditions without and with the prompt |
| 2 | 15 | A stage stating what can be checked next was added, among other changes |
| 3 | 15 | A guideline for length in characters was specified |
| 4 | 15 (responses recorded for 11), and 8 with a situation described in detail | The guideline for length was removed, and four other places were changed |
| 5 | Not tried | A rewording of version 4. The structure of the procedure is unchanged |

All trials were carried out on 21 December 2026, in Japanese, on three conversational AI systems (Grok, ChatGPT used without logging in, and DuckDuckGo AI Chat), with fictitious situations. The full responses are in `trials/`, and the analysis in `trials/reading.ja.md` (Japanese). The text of version 4 as used in the trials is in `trials/prompt-v4.ja.md`. Because versions 3 and 4 differ in four places besides the removal of the guideline for length, the differences between the responses to the two versions cannot be attributed to the guideline alone.
