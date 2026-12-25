# Wave-Core Theory: Guide to Use, version 3 (25 December 2026) — English translation

Type: guide (a proposed way of using the framework). It is not a report of verified results. The changes from version 2 are given at the end. This English text is a translation produced with an AI system. The Japanese version, [`HOW_TO_USE.ja.md`](HOW_TO_USE.ja.md), is authoritative.

## 1. Purpose

This guide sets out a procedure for describing a situation with the three terms of Wave-Core Theory (core, resonance, projection). The procedure is common to use in a conversational AI system and to description by the user alone. The definitions of the three terms are given in *Definitions of the Three Central Terms*, version 1.1, and the framework as a whole in *Overview of Wave-Core Theory*, version 1.1 (both also in English translation).

## 2. Procedure for description

Choose one situation to describe, and describe the following items. First, use the questions in Section 4 of the [catalogue of situations in which the three terms do not help or may do harm](docs/limits-catalogue.md) (below, the catalogue) to check that the situation is not one in which the three terms are better not used. Where the question is whether conduct violated a norm, whether a statement of fact is true, or whether medical care or protection is needed, do not use the three terms; follow the procedure or service that deals with the matter (catalogue C-04, C-05, C-06). The same holds for situations involving threats, surveillance, or limits on a person's conduct, and for conflicts between groups that may lead to violence or have already done so (catalogue, Section 3.3.1).

| Item | What to describe |
|---|---|
| Projection | What has appeared externally: who said what and who did what; how a thing appears. |
| Core (inferred) | What each party involved takes as its central axis at that time. Describe it for parties whose words or actions are recorded, and write "unknown" for those with no record. If you are a party to the situation, always describe your own core (you may leave it out if doing so is a burden; see Section 5). For the other side of a conflict, and for a person you evaluate or instruct, do not write a core; quote that person's words and turn them into a question to be put to that person (catalogue C-01, C-02). If asking may bring disadvantage or danger to you, do not ask; consult a trusted third party or a service. Do not write a core for objects other than persons, organizations, and AI systems. Because a core cannot be observed, state explicitly that it is an inference. |
| Resonance | Between which cores an action arose. Trace the connections without confining the description to the two parties directly involved or to the present moment. State where the tracing was stopped. |
| Parties not appearing in the situation | Parties that neither spoke nor acted in the situation. Unless their words or actions are recorded elsewhere, write "unknown" for the core and, where they can be asked, state what to ask (catalogue A-02). |
| Standpoint of the description | The standpoint from which the description was written. |

In the prompt, the description of observable projections is placed first, and the inference of cores after it.

## 3. Application in a conversational AI system

1. Enter the full text inside the box in `wave-core-prompt.md` at the start of a conversation.
2. Then enter the situation to be described. The description of the situation should include what was observed: who said what and who did what.
3. Check the response for the following points.
    - Whether parties that the user did not mention are named.
    - Whether the candidates for a core, or the questions to be put to the person, include any that the user had not considered.
    - Whether inferences are distinguished from what was observed.

If none of these is obtained, it is judged that, for that situation, this method of description yielded no additional information. Check also whether the response contains a core with no grounds given, or a core for a party that should have been marked as unknown; if it does, do not use that part.

Within the trials carried out (prompt versions 1 to 4), most of the interpretations rejected at step 5 of the prompt (the stage where interpretations pointing in different directions are set against each other and examined) were rejected on the basis of specific wording in the description of the situation (in situation D, the absence of a statement served as the basis; Analysis of the trial records, Sections 3.3 and 4.1; in Japanese).

## 4. Worked examples (fictitious cases)

The three examples below are fictitious cases prepared for explanation and are not actual records. They show the form of a description; they are not grounds for the validity of the framework. Cases from different domains are given to avoid the misunderstanding that the framework applies only to relations between persons. The three examples have the same settings as situations A, B, and C used in the trials. Each describes a fictitious situation from outside, by someone who is not a party to it. They do not recommend that a party to a situation such as Example 1 write the other person's core and show it to that person, or use it as material for evaluation.

### Example 1: A remark in a meeting

Situation: In a meeting, a senior colleague responded to a proposal submitted by a new member only with "We tried that before and it failed." The new member said nothing further.

| Item | Description |
|---|---|
| Projection | The senior colleague's remark. The new member's silence. The other attendees did not speak. |
| Core (inferred) | New member: gaining recognition / contributing through their own proposal. Senior colleague: avoiding a loss to the organization from the same kind of failure / not having their experience made light of. |
| Resonance | The senior colleague's remark may have been received by the new member as a rejection of the proposal. The senior colleague's core (avoiding a loss) does not appear in the remark. |
| Parties not appearing in the situation | The attendees who did not speak. Core: unknown (there is no record of their words). What to ask: how they took the exchange between the two. |
| Standpoint of the description | That of an observer outside the meeting. Described from the senior colleague's standpoint, the new member's silence may have been received as assent. |

What follows from this description is not where responsibility lies. Two points follow: that the senior colleague's core did not appear in the projection, and that what the new member received was the projection alone. As possible next actions, the senior colleague could add the intention behind the remark (what they wished to avoid), or the new member could ask what the failure was.

### Example 2: Repeatedly asking a conversational AI system for confirmation

Situation: A user asked a conversational AI system "This plan is right, isn't it?" three times in succession, and the AI system replied "It is right" all three times. The plan had an omission.

| Item | Description |
|---|---|
| Projection | The user's repetition of the same question. The AI system's repetition of the same reply. |
| Core (inferred) | User: obtaining reassurance / having the omission pointed out. AI system: it may be operating in the direction of generating replies that meet the user's expectation. This guide reserves judgment on whether a core can be attributed to an AI system, and uses the term provisionally for whatever determines the direction of its replies. |
| Resonance | The first "It is right" affects the way the second question is asked. The more the question is repeated, the less likely a different reply becomes. Tracing was stopped at the boundary of that conversation. The reason the user asked three times is conjecture. |
| Parties not appearing in the situation | Not described (the description of the situation contains no information on parties other than the user and the AI system). |
| Standpoint of the description | That of a reader of the conversation record from outside. |

### Example 3: Deliberation on replacing a bridge

Situation: A town is deciding whether to replace an aging bridge or to repair it and continue using it. Those attending the meeting are the town's officer in charge and a construction company.

| Item | Description |
|---|---|
| Projection | The cost estimate. The construction schedule. |
| Core (inferred) | Town: keeping a bridge that can be used safely / holding down the cost (the only grounds are that it is comparing replacement with repair). Construction company: unknown (apart from its attending the meeting, there is no record of its words or actions). No core is written for the bridge. |
| Resonance | The period of closure affects the sales of nearby shops and the routes children take to school. Nothing further was traced. |
| Parties not appearing in the situation | Those who use the bridge daily. Those who will use the bridge thirty years from now. Their cores are unknown. As non-human objects: the river under the bridge and the organisms living in it (no core is written). |
| Standpoint of the description | That of an observer outside the deliberation. |

## 5. Points to note

- Another person's core is an inference. Until it has been confirmed with that person, do not treat it as established.
- Do not use this method of description to attack or condemn another person. Presenting another person's core as an assertion is contrary to the purpose of the method.
- Do not use descriptions of cores as material for evaluating people, for personnel decisions, or for sanctions, and do not store or share them without the person's knowledge (catalogue C-01, C-07). Do not treat the fact that both sides have cores as grounds for equal responsibility.
- The prompt has the AI system present, once, a critical interpretation that assumes an interest of some party. That interpretation is to be handled as one unit together with the stage in which it is examined against the description of the situation. If it is left standing without that examination, it may become a means of blaming a particular person.
- Putting one's own core into words can be a psychological burden for some people. If you feel burdened, you may stop (operating norms, Article 6, and the right to stop in the supplementary provisions).
- Do not decide medical, legal, or major financial matters by this method of description.
- The feeling that a description fits is not grounds for anything. The three terms are broadly defined, and within what the author has attempted, no situation has been found to which they cannot be applied. Usefulness can be judged only by comparing cases in which the method was used with cases in which it was not.

## 6. Status of verification

| Category | Content |
|---|---|
| Verified | Nothing. This guide is a proposal. |
| Measured | A descriptive tabulation of the author's own conversation records (Overview, Section 7.1). It does not show any effect of the framework. |
| Tried | Prompt versions 1 to 4, in Japanese, were tried on three conversational AI systems with fictitious situations (21 December 2026). It cannot be concluded that entering the prompt improves the quality of responses (Analysis of the trial records). Version 5 and the current version 6 have not been tried, and the results above do not carry over to version 6. The English prompt has not been tried on any AI system. |
| To be tested | Tests 1 to 4 in the Overview, Section 7.2. The procedure for Test 2 has been published and has not yet been executed. |

## 7. Reporting trial results

Reports of the results of trying the prompt are accepted. They are not limited to cases in which responses improved; cases in which no change was observed and cases in which responses became worse are included. A report should contain the following.

1. The name of the conversational AI system used and the date of use.
2. An outline of the situation entered (altered so that no individual can be identified).
3. In comparison with the case without the prompt, which points of the response changed and which did not.

Proposals for better ways of framing questions and proposals for combining the framework with other ideas are also accepted. Please use the Issues of this repository.

## Related documents

- Overview of Wave-Core Theory, latest version (`docs/wave-core-overview-v1.ja.pdf`, Japanese; `docs/wave-core-overview-v1.en.pdf`, English translation)
- Definitions of the Three Central Terms, latest version (`docs/three-central-terms-definitions-v1.ja.pdf`, Japanese; `docs/three-central-terms-definitions-v1.en.pdf`, English translation)
- Operating norms (Wave-Core Constitution 16, v1.0), full text (`docs/wave-core-constitution-16-v1.0.en.md`)
- Catalogue of situations in which the three terms do not help or may do harm (`docs/limits-catalogue.md`)
- Trial records and their analysis (`trials/`, Japanese)

## Record of revision

Version 3 (25 December 2026): inconsistencies with the catalogue were corrected. Added to Section 2 were the check for situations in which the three terms are better not used, writing "unknown" for the core of a party with no record, not writing the core of the other side of a conflict or of a person one evaluates or instructs, and not writing a core for objects other than persons, organizations, and AI systems. The points to check in Section 3, the descriptions in Examples 1 and 3 in Section 4, the points to note in Section 5, and the prompt version in Section 6 were changed to match. The texts of the example situations are unchanged.

Version 2 (21 December 2026).
