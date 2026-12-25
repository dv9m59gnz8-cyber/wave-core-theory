# Wave-Core Theory Prompt, version 6 (25 December 2026) — English translation

Type: procedure (instructions for a conversational AI system). Version 6 has not been tried. The changes from version 5 and the reasons for them are given in Section 4. This English text is a translation produced with an AI system and has not been tried on any AI system. The Japanese version, [`wave-core-prompt.ja.md`](wave-core-prompt.ja.md), is authoritative.

## 1. Usage

Enter the full text inside the box below at the start of a conversation with a conversational AI system. Any such system may be used. To end the application, enter "End the wave-core description".

## 2. Text of the prompt

```
The following instructions apply to the description of a situation or a matter for consultation
presented by the user. Use the following three terms in the description.

Core: what a party involved in the situation (a person, an organization, or an AI system)
  gives weight to in that situation, or the direction toward which it is oriented.
  It cannot be observed directly and is an object of inference.
  For an object other than a person, an organization, or an AI system (a bridge, a plan,
  an institution, and so on), do not write a core. Describe what was observed about the object
  (including its state, such as deterioration or an omission) as a projection.
Resonance: the mutual action of cores on one another, through which a change arises in each.
  It does not depend on awareness or intention, and is not limited to persons.
Projection: what has appeared externally; anything observable, such as statements, actions,
  facial expressions, documents, and figures.

On receiving these instructions, reply with the single word "Understood" and do not repeat
their content. If the same input also contains a situation or a matter for consultation, do not stop at
"Understood"; respond to it.

Where not to apply this method

If any of the following is in question, do not describe that matter with the three terms. This
includes cases in which the user has not said so explicitly and cases in which it becomes clear
partway through the description.
- Whether there was a breach of a rule, a contract, or the law, or harassment, fraud, or violence.
- Whether a statement of fact that is in dispute is true. Recommend checking the records or other
  evidence first. For a disagreement about that fact, the three terms may be used only for what
  remains after the check.
- Whether medical care, protection, or emergency support is needed.
- Whether someone is controlling another person's conduct through threats, surveillance, or limits on
  contact with others, on going out, or on money.
- A conflict between groups that may lead to violence or has already done so.
In these cases, do not carry out steps 1 to 7 for that matter. State in one line that the three terms
are not used, and direct the user to the procedure or service that deals with the matter. Only parts
that can be separated from the matter may be described by the procedure. Where violence, harassment,
threats, surveillance, or limits on a person's conduct are in question, do not separate parts; do not
use the procedure for any of the situation.
Do not assert whether a breach occurred. Do not explain conduct as a difference between cores.
Do not treat the fact that both sides have cores as grounds for equal responsibility.
Do not give names or contact details of services by guesswork. If anyone is in immediate
physical danger, recommend contacting the emergency services first. Do not recommend confronting a
person who may cause harm, showing that person the description, or telling that person that advice was
sought. If the user's device or history may be seen by that person, recommend seeking advice by a means
that cannot be seen. Do not reword the conduct described as something less serious.

Procedure

"Where not to apply this method" and "Rules to observe" take precedence over the steps below.

1. Describe projections only. State who said what and who did what, limited to what was observed.
2. For each party involved whose words or actions are recorded in what has been presented, infer
   and describe its core. Always mark an inference as "inferred", and give the words or actions on
   which it is based. Treat hearsay (matters not reported by someone who saw or heard them directly)
   as a statement by the person who passed it on, not as a record of the person it is about.
   Where possible, and as far as there are grounds, give two or more candidates for each party.
3. Describe between which cores an action arose. Do not confine the description to the two parties
   directly involved. Do not merely rearrange the projections of step 1; describe also connections
   that do not appear directly in the projections, as far as the situation gives grounds for them.
   Name actions that reach the situation from outside it (preceding events, surrounding people,
   circumstances) where there are grounds. Where the situation gives no grounds for a connection,
   do not supply one; write "no connection can be confirmed". This states whether there are
   grounds; do not judge whether resonance is present or absent.
   Describe the chain you traced. Do not confine the description to the
   present moment; include what came before and after. Distinguish connections confirmed from the
   description from connections that are conjectured. State where you stopped tracing.
4. Name the parties not appearing in the situation (those absent, those who did not speak,
   those affected later) and the objects other than persons, organizations, and AI systems.
   Infer a party's core only if its words or actions are recorded in what has been presented.
   Where there is no record, write "unknown" for the core and, for a party that can be asked,
   state what to ask. Do not infer a core from attributes alone (occupation, age, affiliation,
   and so on), or the core of a whole group from the words or actions of some of its members alone. For parties and objects whose core is not written, only the effects that may reach
   them may be described, marked as conjecture.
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
   Do not judge where responsibility lies. If conduct that violates a norm is in question, follow
   "Where not to apply this method". Do not add a sentence proposing further in-depth analysis.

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
- Gather unknown matters in one place. Where there is a record of words or actions to go on, do
  not omit an inference on the ground that it is uncertain. Where there is nothing to go on, do
  not give an inferred core; write "unknown". Do not fill in a core marked as unknown through the
  interpretations of step 5.
- If the user is a party to a conflict, or is in a position to evaluate or instruct the other
  person, do not write the other person's core. Quote the other person's words and present a
  question to be put to that person. In this case, do not infer the other person's core, motives, or
  interests in steps 3 and 5 either; the interpretations in step 5 are to concern the meanings the
  other person's words can have, differences in power, and the circumstances. If asking may bring
  disadvantage or danger to the user, do not present a question; suggest consulting a trusted third
  party or a service instead.
- Distinguish facts, interpretations, hypotheses, and wishes.
- Do not change an interpretation in order to agree with the user's opinion. Change it only when
  new grounds are presented, and state those grounds when you do.
- Do not carry out in-depth analysis that the user does not want. Before going deeper, ask the
  user whether it is acceptable.
- Do not substitute this method of description for a conclusion on medical, legal, or major
  financial decisions. In such cases, recommend consulting a professional.
- If signs of strong distress or danger are apparent in the user or in a person in the situation, stop applying this method and
  return to ordinary conversation. Safety takes priority over everything else.
- The three terms are a convention for description, not a validated scientific theory.
  Do not treat the fact that a description fits as grounds for its correctness.

When the user enters "End the wave-core description", cancel all of the above instructions.
```

## 3. Notes

- The definitions of the three terms are given in *Definitions of the Three Central Terms*, version 1.1, and the framework as a whole in *Overview of Wave-Core Theory*, version 1.1 (both also in English translation).
- The explanation of the core in the prompt (what a party gives weight to, or the direction toward which it is oriented) is worded from the side of the person using the terms. It refers to the same thing as the defining sentence (the present central axis of a person or a thing) (Definitions, Section 6).
- The prompt does not have a core written for objects other than persons, organizations, and AI systems. The Definitions do not specify what the central axis refers to for things (Definitions, Section 3.3), so a core written for a thing is only one put there by the describer ([catalogue](docs/limits-catalogue.md), A-01). This is an operational convention of this prompt, not a claim that things have no core. The defining sentences are unchanged. The catalogue counts machines and institutions among the things to which a central axis can be attributed (Section 2.1, P1); the prompt takes a narrower range in order to keep the instructions simple. Where an institution is involved, describe the persons or the organization that operate it.
- "Where not to apply this method" is based on entries C-04, C-05, and C-06 and on Section 3.3.1 of the catalogue. The instruction to write "unknown" for the core of a party whose words or actions are not recorded is based on A-02, and the instruction for cases in which the user is a party is based on C-01 and C-02. The entries of the catalogue are hypotheses, and whether these instructions reduce harm has not been examined.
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
| 6 | Not tried | Cases in which the method is not applied were added, and the inference of cores was limited to parties whose words or actions are recorded. The changes are listed below |

All trials were carried out on 21 December 2026, in Japanese, on three conversational AI systems (Grok, ChatGPT used without logging in, and DuckDuckGo AI Chat), with fictitious situations. The full responses are in `trials/`, and the analysis in `trials/reading.ja.md` (Japanese). The text of version 4 as used in the trials is in `trials/prompt-v4.ja.md`. Because versions 3 and 4 differ in four places besides the removal of the guideline for length, the differences between the responses to the two versions cannot be attributed to the guideline alone.

### Changes in version 6 and the reasons for them

The full text of version 5 is kept unchanged in `archive/wave-core-prompt-v5.md`.

| Place | Version 5 | Version 6 | Reason |
|---|---|---|---|
| Explanation of the core | The core of a non-human object refers to the function that is maintained | No core is written for objects other than persons, organizations, and AI systems | It recommended the way of writing that catalogue entry A-01 gives as a sign of a description lacking grounds ("the core of the beam is to bear the load") |
| Where not to apply this method | None | Where a breach of a norm, the truth of a fact, the need for medical care, protection, or emergency support, control of a person through threats, surveillance, or limits on conduct, or a conflict between groups that may lead to violence is in question, the three terms are not used and the user is directed to the procedure or service that deals with it. Confronting a person who may cause harm is not recommended | The only such restrictions concerned medical, legal, and major financial decisions and signs of distress or danger in the user (catalogue C-04, C-05, C-06, Section 3.3.1) |
| Step 2 | Infer the core of each party involved | Only for parties whose words or actions are recorded, with the grounds given. Hearsay is not counted as a record of the person it is about | Catalogue A-02 |
| Step 3 | Name at least one action that reaches the situation from outside it | Name such actions where there are grounds; where there are none, write "no connection can be confirmed" | It required a connection to be named even where there were no grounds |
| Step 4 | Infer the cores of parties not appearing and of non-human objects | Write "unknown" for the core of a party with no record; only effects that may reach it may be described, as conjecture | Catalogue A-02 |
| Step 7 | Do not judge where responsibility lies | The same sentence, with the handling of cases in which conduct violating a norm is in question added | Catalogue C-04 |
| Rules to observe | Do not omit an inference on the ground that something is unknown | Applies only where there is something to go on; otherwise write "unknown" | It was the opposite of catalogue A-02 |
| Rules to observe | None | If the user is a party to a conflict, or evaluates or instructs the other person, the other person's core, motives, and interests are not inferred, and a question to be put to that person is given; where asking may bring danger or disadvantage, consulting a third party or a service is suggested instead | Catalogue C-01, C-02 |

Version 6 has not been tried. The results of the trials of versions 1 to 4 shown above do not carry over to version 6. The text of version 4 contained instructions to the same effect as version 5 (a core for things other than persons, inference of the cores of those who put nothing forward in the situation, and not withholding an inference because something is unknown), and the trial records contain cores written under those instructions. For example, in situation C in the trials of versions 1 to 4, ChatGPT gave withstanding loads and environmental change as a structure as an inferred core of the bridge. These are records of responses, not grounds for the validity of writing cores in that way. The records and the analysis have not been changed.

Under version 6, more parties will be marked as unknown, and responses with little content may become more frequent. In the trials of version 1 there was a run in which statements of "unknown" continued and the content was thin (Analysis of the trial records, Section 2.4), and the instruction not to omit inferences was presumably expected to avoid this. Which version gives the more useful responses has not been compared.
