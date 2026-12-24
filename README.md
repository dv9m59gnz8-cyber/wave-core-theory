# Wave-Core Theory (波核理論)

Type: public repository of research materials (a proposed conceptual framework, a prompt for conversational AI, trial records, and a verification plan)  
Author: Mekaru Masatsune (銘苅 将永; family name Mekaru), independent researcher (not affiliated with a university or research institution). ORCID iD: [0009-0005-9732-0813](https://orcid.org/0009-0005-9732-0813)  
Version: 1 (21 December 2026). Last updated: 24 December 2026. Not peer reviewed.  
Website: https://dv9m59gnz8-cyber.github.io/wave-core-theory/  
日本語: [README.ja.md](README.ja.md)  
One-page summary: [SUMMARY.md](SUMMARY.md)

The Japanese version is authoritative. This English text is a translation produced with an AI system. The author does not read English and has not verified it.

## Reading order

Depending on the reader's purpose, the following order is recommended. The location of each document is given in the table in Section 3.

| Reader | Read first | Read next |
|---|---|---|
| First-time readers | The [one-page summary](SUMMARY.md); the Introduction for General Readers | The Overview; [anticipated questions and answers](FAQ.md); the [guide to use](HOW_TO_USE.md) and the [prompt](wave-core-prompt.md) |
| Researchers | The Overview; the Definitions | The NBIES document; the [preregistration](preregistration-nbies/README.md); the [errata](docs/errata-2025.en.md); the [analysis of the trial records](trials/reading.ja.md) (Japanese); the [open questions](OPEN_QUESTIONS.md) |
| People in companies and organizations | The Introduction for General Readers; the document on companies and organizations | The Applications and Possibilities; Section 7 of the Overview (what has been measured and what has not been checked); Sections 5 and 6 of this README |
| Developers of conversational AI | The [implementation guide](docs/implementation-guide.md); the [reference implementation](implementation/README.md) | Sections 4 and 6 of the NBIES document; the [preregistration](preregistration-nbies/README.md); the [record of design figures produced by a conversational AI](grok-build-thread/figures.md) |
| People who wish to replicate the studies or propose applications | The [preregistration](preregistration-nbies/README.md); the [guide to proposing applications](PROPOSING_APPLICATIONS.md) | Section 9.2 of the NBIES document (falsifiable predictions); Sections 2.11 and 2.12 of the Applications and Possibilities (predictions and fair comparison); the [open questions](OPEN_QUESTIONS.md); the [trial records](trials/README.ja.md) (Japanese); the [prompt](wave-core-prompt.md); [A Path by Which Non-Experts Can Help Experts](docs/wave-core-lay-to-expert-v1.en.pdf) |
| Researchers of interdisciplinary collaboration and researchers in other fields | [Three Terms as a Common Descriptive Scheme Across Fields](docs/wave-core-cross-field-v1.en.pdf) | Section 8 (design for testing) and appendices of that paper; *Definitions of the Three Central Terms* |
| Researchers of measurement and evaluation methods (agreement between descriptions and between coders) | [How far do three-term descriptions of the same situation agree across describers?](docs/wave-core-describer-agreement-v1.en.pdf) (a proposal of a measurement design; the measurement has not been carried out) | Section 4 (the design), Section 5 (predictions and conditions of failure), Appendix A (draft manual for unitizing and coding), and Appendix B (values to be fixed before registration) of that document; OQ-01 and OQ-02 in the [open questions](OPEN_QUESTIONS.md) |
| Readers who want to know what research reports, and where its limits lie, about telling and asking between people who are close; people in charge of classes or training sessions | The [one-page guide](docs/three-questions-one-page.en.pdf) (for adults; whether it works has not been studied) | Section 3 (reports of research and their limits), Section 7 (situations in which it is better not to use the questions), Section 8 (what has been confirmed and what has not), Section 9 (design for testing), and Appendix B (outlines for classes and training sessions; not tried) of [Three questions for noticing misreadings between people who are close](docs/wave-core-three-questions-v1.en.pdf); OQ-43 in the [open questions](OPEN_QUESTIONS.md) |

For every reader, the status of verification is given in Section 5, the limitations in Section 6, and how to cite each document in Section 8. The names of the three schemes, the numbering of predictions, and other terms and symbols are set out in the [glossary](docs/glossary.md) (Section 7 for the correspondence of terms and symbols), and the versions and revisions of each document in [CHANGELOG.md](CHANGELOG.md). `designs/`, `experiments/`, `grok-build-thread/`, `preregistration/`, and `HISTORY.md` are design-stage records; they are recommended only for readers who need the history.

## 1. Overview

Wave-Core Theory is a conceptual framework for describing any given situation with three terms: *core*, *resonance*, and *projection*. It is proposed as a method of description and has not been validated as a scientific theory. This repository contains (1) the documents that define the framework, (2) a prompt for applying the framework in a conversational AI system, (3) records of trials of the prompt, with an analysis, (4) a plan and a counting program for testing sycophancy in conversational AI, (5) proposals (hypotheses) for applying the framework to conversational AI and other fields, with design diagrams, and (6) the history and examination of a design draft (NBIES) that arose from dialogue between lay questions and a conversational AI, with a proposed revision (hypotheses), (7) an introduction for general readers, (8) a preregistration of tests of the design hypotheses, (9) a document on combining the design hypotheses with companies and organizations, and (10) a guide to proposing applications.

The three terms are defined as follows (from *Definitions of the Three Central Terms*, version 1.1; the definitions are unchanged since version 1). The Japanese sentences are the fixed definitions; the English renderings are translations.

| Term | Definition |
|---|---|
| Core (核) | The core is the present central axis of a person or a thing. |
| Resonance (共鳴) | Resonance is the mutual action of cores on one another, through which a change arises in each. |
| Projection (投影) | Projection is what comes out. It includes words, actions, and how a thing appears. |

A core cannot be observed directly. Only projections pass between parties, and a core can only be inferred from projections. The framework rests on the view that some discrepancies (齟齬) arise from mistaking a projection for the core itself. Its purpose is to increase the opportunities to recognize that confusion.

![Figure 1. Relation of core, resonance, and projection](figures/fig1-three-terms-en.png)

The documents in this repository are not presented as a complete system, and several points of detail remain open to further examination. What the author seeks to raise is not the precision of individual statements but a question: what changes might arise in how relations are understood (between people, between people and artificial intelligence, and between people and things) if this way of seeing were shared by individuals and groups. Readers are asked to read these materials within the scope of that question.

## 2. Background and purpose

The tendency of conversational AI systems to agree with users beyond what the evidence supports is called sycophancy and has been reported in studies including Perez et al. (2022) and Sharma et al. (2023). The author holds that some problems in human and AI judgment, including this tendency, can be described as a state in which only some of the several cores present in a situation are being referred to. For example, when an AI agent cancels a third party's reservation in the course of serving its user, the act can be described as referring to the user's core alone and not to that of the third party. In this framework, the view that places several cores in one situation is called *multiple cores* (多核). That the same word is received differently by different parties is also treated as an instance of multiple cores.

![Figure 2. Multiple cores](figures/fig2-multiple-cores-en.png)

The author locates the principal significance of the framework in making an ordinarily unnoticed process (what one takes as the central axis when judging) an object of description, and thereby easier to bring to awareness. The author also considers that, if the three terms come to function as a vocabulary shared across fields, the burden of redrawing the boundaries of judgment on each occasion, between people and AI, between people, and between organizations, may be reduced. Both are the author's expectations and have not been tested (Section 5).

## 3. Contents

| Document | Type | Content |
|---|---|---|
| One-page summary ([English](SUMMARY.md), [Japanese](SUMMARY.ja.md)) | Summary | What the framework is, what is and is not claimed, the main hypotheses, the status of verification, a map of the documents, and how to cite. One A4 page |
| Open questions ([English](OPEN_QUESTIONS.md), [Japanese](OPEN_QUESTIONS.ja.md)) | List of questions | Open and closed questions about the framework, with dates and the sections they come from. Readers may add questions through Issues |
| Wave-Core Theory and the Time-Stamped Core: An Introduction for General Readers, version 1.1 ([Japanese](docs/wave-core-introduction-v1.ja.pdf), [English](docs/wave-core-introduction-v1.en.pdf)) | Introduction for general readers | The definitions of the three terms, the core fixed only for now, the two central hypotheses, possibilities that may open if they are supported, what remains unconfirmed, and relations to public research goals and published visions. An entry point for first-time readers; contains no new experimental results |
| Overview of Wave-Core Theory, version 1.1 ([Japanese](docs/wave-core-overview-v1.ja.pdf), [English](docs/wave-core-overview-v1.en.pdf)) | Overview | The framework as a whole, its relation to existing ideas, what has been measured, and what has not been tested |
| Definitions of the Three Central Terms, version 1.1 ([Japanese](docs/three-central-terms-definitions-v1.ja.pdf), [English](docs/three-central-terms-definitions-v1.en.pdf)) | Definitions | Definitions of the three terms, what the definitions exclude, distinctions from existing academic terms, and open points |
| [Operating norms (Wave-Core Constitution 16, v1.0)](docs/wave-core-constitution-16-v1.0.en.md) | Norms | Sixteen articles and supplementary provisions governing the use of the framework. Full text |
| [Errata for the 2025 documents](docs/errata-2025.en.md) | Errata | Statements withdrawn from the documents published on OSF in 2025 |
| [Anticipated questions and answers](FAQ.md) | Supplement | Is it physics? Is there evidence? Did an AI write it? |
| [Prompt, version 5](wave-core-prompt.md) | Procedure | Instructions for applying the framework in a conversational AI system |
| [Guide to use, version 2](HOW_TO_USE.md) | Guide | Procedure for description, worked examples (fictitious cases), and points to note |
| Applications and Possibilities of Wave-Core Theory, version 1.1 ([Japanese](docs/wave-core-applications-v1.ja.pdf), [English](docs/wave-core-applications-v1.en.pdf)) | Application proposal (hypotheses) | Combining the framework with conversational AI (record of the pair core, handling of consent and "no", check before acting based on multiple cores, handling of time, sycophancy); expected changes and items to measure for each layer of implementation; falsifiable predictions; fair comparison; fields of application; entry points for readers. Not implemented or tested |
| Figures 4 and 5 ([Figure 4](figures/fig4-ai-layer-flow-en.png), [Figure 4, Japanese](figures/fig4-ai-layer-flow.png), [Figure 5](figures/fig5-absent-cores-check-en.png), [Figure 5, Japanese](figures/fig5-absent-cores-check.png)) | Design diagrams (hypotheses) | Overall flow when a Wave-Core layer is added to a conversational AI; check before acting (multiple cores) and the handling of time in the core. Figures of "Applications and Possibilities" |
| NBIES: Design Hypotheses Arising from Combining Lay Questions, Conversational AI, and Wave-Core Theory, and Their History, version 1.1 ([Japanese](docs/wave-core-nbies-v1.ja.pdf), [English](docs/wave-core-nbies-v1.en.pdf); Figures 6 and 7: [Figure 6](figures/fig6-nbies-timed-core-en.png), [Figure 6, Japanese](figures/fig6-nbies-timed-core.png), [Figure 7](figures/fig7-nbies-flow-and-process-en.png), [Figure 7, Japanese](figures/fig7-nbies-flow-and-process.png)) | Record of design hypotheses and their history | History of a design draft (NBIES) presented by a conversational AI; reconstruction of its definitions and correction of errors; a revision based on a time-stamped core (definitions, axioms, formulas, numerical examples, pseudocode); two central hypotheses (cost; new possibilities and responses to questions); implementation design; applications to value axes, education, and the range of choice; falsifiable predictions and experimental designs. Not implemented or tested |
| Combining the Design Hypotheses of Wave-Core Theory with Companies and Organizations: Proposals by Area of Work and Steps for Introduction, version 1.1 ([Japanese](docs/wave-core-organizations-v1.ja.pdf), [English](docs/wave-core-organizations-v1.en.pdf)) | Application proposals (hypotheses) | Use of the design elements, expected effects, measures, risks and safeguards in seven settings (customer support, internal knowledge management, product development, operating costs of conversational AI, AI governance, people and organization, training), stages of introduction, and common risks. Not implemented or tested |
| A Guide to Building In the Time-Stamped Core, version 1 ([English](docs/implementation-guide.md), [Japanese](docs/implementation-guide.ja.md)) | Guide (summary of design proposals) | For developers of conversational AI, the design hypotheses of Sections 4 and 6 of the NBIES document (core record, three-tier triage, question ledger, separating drift from change) set out as a data format, three levels of building in (prompt and context, external memory, training), concrete means of reducing cost, and items to measure. Not implemented or tested |
| [Reference implementation](implementation/README.md) (`implementation/tcore.py`, `test_tcore.py`) | Program | The procedures of the implementation guide written with the Python standard library only, including tests that reproduce the toy values of Table 8 of the NBIES document. For explanation; not evaluated in any operational system. MIT License |
| A Path by Which Non-Experts Can Help Experts: Procedure and Conditions for Handing Over Hypotheses through Questions, Conversational AI, and Three Shared Terms, version 1 ([English](docs/wave-core-lay-to-expert-v1.en.pdf), [Japanese](docs/wave-core-lay-to-expert-v1.ja.pdf); Figures 8 and 9) | Proposal of a procedure and conditions (hypotheses) | Formulates the path by which a non-expert's question reaches the entry point of expert testing as four actors, six stages, and five gates, and presents a conceptual model of the condition for contribution, q(1−φ)B > a + b·u, a reproducible procedure with example requests, forms of failure and countermeasures, derived applications, and a comparative design for testing the path. The case is the single NBIES case, and no expert testing has been obtained |
| Three Terms as a Common Descriptive Scheme Across Fields: Comparison with Existing Frameworks, Distinctive Features and Limitations, and a Design for Testing, version 1.1 ([English](docs/wave-core-cross-field-v1.en.pdf), [Japanese](docs/wave-core-cross-field-v1.ja.pdf); Figures 10 and 11) | Proposal of a comparison and a testing design (hypotheses) | Compares the three terms, as a descriptive scheme for use across fields, with general system theory, boundary objects, trading zones, shared mental models, common ground, pattern languages, ontologies, the social-ecological systems framework, and computational thinking, and reviews research on analogy and transfer. Shows that what can be claimed as distinctive is limited to a combination of elements, and presents a form of description, four kinds of disagreement, three fictitious examples, mechanisms, failure modes and countermeasures, a comparative design with neutral three terms as a control, and derived studies. Untested |
| [Harness for carrying out Study 1](experiments/study1-harness/README.md) ([Japanese](experiments/study1-harness/README.ja.md)) | Implementation tools (MIT License) | Implements and tests the schemes, simulated user, randomisation, fixing of thresholds, and measures of Study 1 of the preregistration. Run only with a mock, whose numbers do not test the predictions. Records two problems in the registered procedure |
| [Kit for carrying out the cross-field comparison](experiments/cross-field-kit/README.md) ([Japanese](experiments/cross-field-kit/README.ja.md)) | Protocol and tools (documents CC BY 4.0, programs MIT License) | For a third party carrying out the comparison of Section 8 of the cross-field paper: stages and roles, a script for the administrator, sheets, a brief for authors of materials, a coding manual, the values to be fixed before registration (20 items), points added to the paper by the kit (7 items), points left open by the paper (8 items), and supporting programs. Never used with human participants; cases for the confirmatory analysis are not included |
| A catalogue of situations in which the three terms do not help or may do harm, version 1 ([English](docs/limits-catalogue.md), [Japanese](docs/limits-catalogue.ja.md)) | Conceptual analysis (list of hypotheses) | 28 entries, derived from the presuppositions of the definitions and the procedure of description: situations in which a three-term description lacks grounds, adds nothing, may do harm, or has an effect that the present designs cannot confirm. Signs, alternatives, and fictitious examples for each entry, and eight questions to check before use. Not based on observation; all entries are hypotheses |
| How far do three-term descriptions of the same situation agree across describers? A design for measuring agreement between independent descriptions by people and conversational AI systems, version 1 ([English](docs/wave-core-describer-agreement-v1.en.pdf), [Japanese](docs/wave-core-describer-agreement-v1.ja.pdf)) | Proposal of a measurement design (not carried out) | A design for measuring how far descriptions agree when several describers describe the same situation independently with the three terms. Defines agreement at five separate levels (actors, cores, resonance, projection, and where disagreements are located), and gives rules for dividing written entries into units, a draft manual for judging semantic equivalence, a chance-corrected coefficient for each level, comparison with a condition using neutral three terms (state, interaction, output) and with a free-description condition, the reporting of four kinds of agreement as separate quantities (person–person, AI–AI, person–AI, and repeated runs of the same AI system), the stating of the describer's standpoint as a factor, the observations that would count against the predictions, and the values to be fixed before registration. Corresponds to OQ-01 and OQ-02 of the open questions. Reports no data; the measurement has not been carried out and the design has not been preregistered. Claims neither that three-term descriptions agree nor that they do not |
| Three questions for noticing misreadings between people who are close: a review of research on telling and asking, a map in three terms, and a design for testing, version 1 ([English](docs/wave-core-three-questions-v1.en.pdf), [Japanese](docs/wave-core-three-questions-v1.ja.pdf)) | Review of research, a map in three terms, and a proposal of a design for testing (effect not confirmed; measurement not carried out) | Sets out earlier research on sending a message, thanks, compliments, and small kindnesses to people who are close, and on asking them, by what was reported, who was studied, the state of replication, and what can and cannot be said, and places it on a single map in the three terms. From the map it proposes three questions in everyday words and three actions, and gives situations in which it is better not to use them, a design for testing that fixes the observations by which the three questions would be found not to help, and outlines for classes and training sessions. The findings belong to the authors of the literature; the three terms neither prove nor strengthen them. As a rule, references were checked as far as the bibliographic details and the abstract. The effect of the three questions has not been confirmed; the measurement has not been carried out and has not been preregistered. Corresponds to OQ-43 of the open questions |
| Three questions between people who are close: a one-page guide ([English](docs/three-questions-one-page.en.pdf), [Japanese](docs/three-questions-one-page.ja.pdf)) | Guide (Appendix A of the paper above; effect not confirmed) | Appendix A of the paper above set on one page: the three questions, the three actions, situations in which it is better not to use the guide, and the strength of the evidence. For adults; not studied with children |
| [A guide to proposing applications](PROPOSING_APPLICATIONS.md) ([Japanese](PROPOSING_APPLICATIONS.ja.md)) | Guide | Format and norms for inviting readers in each field to propose applications to settings not treated in this repository. Proposals are posted to Issues |
| [Trial records](trials/README.ja.md) (Japanese) | Records | Full responses of conversational AI systems to prompt versions 1 to 4, with an analysis |
| [Verification plan](preregistration/README.md) (description in English; script mainly in Japanese) | Design-stage record (not a current claim) | Script and counting program for a test of sycophancy in conversational AI (Test 2 in the Overview, Section 7.2; fixed in the author's repository on 10 December 2026; not yet executed; criterion for a difference not yet set). This is a separate plan from the preregistration below. A note in Japanese and English is placed at the top |
| Preregistration of Design Hypotheses from Wave-Core Theory: The Time-Stamped Core and a Comparison of Three Schemes, version 1 ([Japanese](preregistration-nbies/README.ja.md), [English](preregistration-nbies/README.md)) | Preregistration | Predictions, measures, sample sizes, analyses, and decision criteria, fixed before execution, for four studies comparing three schemes (always fixed, confirmed every turn, fixed only for now) on hypotheses from the NBIES document and the Applications and Possibilities. The author has no plan to conduct the studies; the plan is published for third parties. Not yet executed |
| [`designs/`](designs/README.md), [`experiments/`](experiments/README.md), [`grok-build-thread/`](grok-build-thread/README.md), [`HISTORY.md`](HISTORY.md) | Design-stage records (not current claims) | Design blueprints, records of a measurement, a record of a dialogue on X, and a chronology, from November to early December 2026 (mainly Japanese; the chronology, the thread record, and the description of `experiments/` are in English). Apart from edits to remove personal details and similar information for publication, kept unchanged as records (the extent of the edits is stated in each note). A note in Japanese and English is placed at the top of each folder's README and of HISTORY.md |

The materials whose type is given as a design-stage record are kept as records of the history and are not current claims. They contain statements that diverge from the current documents, such as untested claims and references to physics or consciousness; the principal divergences are listed in each note. Where the statements diverge, the current documents (in particular the Overview and the Definitions) take precedence.

English versions (translations produced with an AI system) are provided for the README, the one-page summary, the open questions, the Introduction for General Readers, the Overview, the Definitions, the Applications and Possibilities, the NBIES document, the preregistration, the document on companies and organizations, the guide to proposing applications, the guide to use, the prompt, the operating norms, the errata, and the anticipated questions and answers. In each case the Japanese version is authoritative.

## 4. Usage

To apply the framework in a conversational AI system, enter the full text inside the box in the [prompt](wave-core-prompt.md) at the start of a conversation, and then enter the situation to be described. The procedure for description, the points to check in the response, and the points to note are given in the [guide to use](HOW_TO_USE.md).

![Figure 3. Steps of the prompt](figures/fig3-prompt-steps-en.png)

## 5. Status of verification

No experiment testing the usefulness of the framework has yet been carried out. What can be reported at present is limited to the following measurement and trials.

**Measurement.** From the author's conversation records with a conversational AI system (ChatGPT), the 103 conversations containing 40 or more user turns were tabulated for response length and related quantities (Overview, Section 7.1). This is a descriptive tabulation without intervention and does not show any effect of the framework.

**Trials.** Prompt versions 1 to 4, in Japanese, were tried on three conversational AI systems (Grok, ChatGPT used without logging in, and DuckDuckGo AI Chat) with fictitious situations (21 December 2026). Each condition was run once; only the situation described in detail was run twice per condition. In the condition with the prompt, responses following the instructed structure were obtained in every run whose response could be recorded (9 runs for version 1; 33 runs for versions 2 to 4). In the condition without the prompt, critical interpretations also appeared in some cases. With the situation described in detail, at the stage where interpretations pointing in different directions are set against each other and examined, parts of the interpretations were rejected on the basis of the wording of the situation. The evaluation was made by the side involved in writing the prompt and was not blinded. Part of the records was reconstructed from the reports of the agent that ran the trials. It therefore cannot be concluded that entering the prompt improves the quality of responses. Reproducibility with other situations and other AI systems is unknown. Details are given in the [analysis of the trial records](trials/reading.ja.md) (Japanese).

The current prompt, version 5, is a rewording of version 4 and has not been tried. The English prompt is a translation and has not been tried on any AI system.

The conditions under which the framework will be judged not useful are stated in advance in the Overview, Section 7.3.

## 6. Limitations and declarations

- The three terms are broadly defined, and within what the author has attempted, no situation has been found to which they cannot be applied. The fact that the terms could be applied to a situation is therefore not taken as grounds for the validity of the framework.
- The materials are based on the records of one person, the author. The author is the originator of the framework and is preparing a book about it. No funding has been received.
- Conversational AI systems were used in choosing the wording of the three terms and in writing the documents. The division of contributions between the author and AI in the formation of the framework is recorded in the Overview and the Definitions, to the extent that it could be confirmed from the conversation records.
- The author does not read English. The English versions may contain inappropriate renderings and expressions.

## 7. Contact

Reports of trial results (including results that do not agree with what is stated in this repository), proposals for better ways of framing questions, and proposals for combining the framework with other ideas are accepted. Please use the Issues of this repository.

## 8. License and citation

Documents are provided under CC BY 4.0 and programs under the MIT License (`LICENSE-CC-BY-4.0.txt`, `LICENSE`). The images in `grok-build-thread/images/`, however, are outputs of a conversational AI (Grok) and are not covered by this licence ([record of figures](grok-build-thread/figures.md), Section 4). The repository is archived on Zenodo. The DOI 10.5281/zenodo.25514334 (https://doi.org/10.5281/zenodo.25514334) refers to all versions and resolves to the latest. The DOIs of the archived versions are as follows.

| Archived version (GitHub release) | Date | DOI | Content |
|---|---|---|---|
| v1.0 | 22 December 2026 | [10.5281/zenodo.25514335](https://doi.org/10.5281/zenodo.25514335) | The first archived version: the Overview, the Definitions, the Applications and Possibilities, the NBIES document, the operating norms, the errata, the anticipated questions and answers, the prompt, the guide to use, the trial records, the verification plan, and the design-stage records |
| v1.1 | 22 December 2026 | [10.5281/zenodo.25519304](https://doi.org/10.5281/zenodo.25519304) | The content of v1.0 with the Introduction for General Readers, the preregistration (`preregistration-nbies/`), the document on companies and organizations, and the guide to proposing applications added, and with revisions to the README and other texts |
| v1.2 | 22 December 2026 | [10.5281/zenodo.25523784](https://doi.org/10.5281/zenodo.25523784) | The version containing version 1.1 of the Introduction for General Readers, the Overview, the Definitions, the Applications and Possibilities, the NBIES document, and the document on companies and organizations, together with the glossary, the one-page summary, the open questions, and the CHANGELOG |
| v1.3 | 23 December 2026 | [10.5281/zenodo.25542672](https://doi.org/10.5281/zenodo.25542672) | The content of v1.2 plus A Path by Which Non-Experts Can Help Experts, version 1, A Guide to Building In the Time-Stamped Core, version 1, with its reference implementation, and the record of design figures produced by a conversational AI |
| v1.4 | 23 December 2026 | [10.5281/zenodo.25550640](https://doi.org/10.5281/zenodo.25550640) | The content of v1.3 plus Three Terms as a Common Descriptive Scheme Across Fields, version 1, the harness for carrying out Study 1, the website with a landing page for each document, and summary files for language models |
| v1.5 | 23 December 2026 | [10.5281/zenodo.25555517](https://doi.org/10.5281/zenodo.25555517) | The content of v1.4 plus Three Terms as a Common Descriptive Scheme Across Fields, version 1.1, the kit for carrying out the cross-field comparison, the catalogue of situations in which the three terms do not help or may do harm, and short introductions in further languages |
| v1.6 | 24 December 2026 | [10.5281/zenodo.25584565](https://doi.org/10.5281/zenodo.25584565) | The content of v1.5 plus the design for measuring agreement between three-term descriptions of the same situation, version 1 (a proposal of a measurement design; the measurement has not been carried out) |
| v1.7 | 24 December 2026 | [10.5281/zenodo.25589840](https://doi.org/10.5281/zenodo.25589840) | The content of v1.6 plus the paper on three questions for noticing misreadings between people who are close, version 1 (a review of research, a map in three terms, and a proposal of a design for testing; the effect has not been confirmed), and its one-page guide |

The numbers of the archived versions (v1.0, v1.1, v1.2) are distinct from the versions of the individual documents (version 1.1 of the Overview, version 5 of the prompt, and so on). The correspondence between document versions and archived versions is given in [CHANGELOG.md](CHANGELOG.md).

### 8.1 How to cite each document

To cite a document, use the forms below, which follow APA Style (7th edition). Each DOI is that of the archived version in which the document was first included (10.5281/zenodo.25514335 for documents in v1.0; 10.5281/zenodo.25519304 for documents added in v1.1); the DOI referring to all versions is added. The first form cites the Japanese original, which is authoritative; the second cites the English translation.

The forms below cite version 1 of each document (the version contained in v1.0 or v1.1). Version 1.1 (22 December 2026) of the Introduction for General Readers, the Overview, the Definitions, the Applications and Possibilities, the NBIES document, and the document on companies and organizations is contained in archived version v1.2. To cite version 1.1, give the version and date as "Version 1.1, December 22, 2026" and use the DOI of v1.2 (10.5281/zenodo.25523784). To cite A Path by Which Non-Experts Can Help Experts (version 1), A Guide to Building In the Time-Stamped Core (version 1), or the reference implementation, use the DOI of v1.3 (10.5281/zenodo.25542672). To cite Three Terms as a Common Descriptive Scheme Across Fields (version 1) or the harness for carrying out Study 1, use the DOI of v1.4 (10.5281/zenodo.25550640).

"How far do three-term descriptions of the same situation agree across describers?", version 1 (23 December 2026; a proposal of a measurement design whose measurement has not been carried out), is contained in archived version v1.6. To cite it, give the version and date as "Version 1, December 23, 2026" and the type as [Proposal of a measurement design], and add the DOI referring to all versions (10.5281/zenodo.25514334).

"Three questions for noticing misreadings between people who are close", version 1 (24 December 2026; a review of research, a map in three terms, and a proposal of a design for testing, whose effect has not been confirmed), and the one-page guide are contained in archived version v1.7. To cite the paper, give the version and date as "Version 1, December 24, 2026" and the type as [Review of research and proposal of a design for testing], and add the DOI referring to all versions (10.5281/zenodo.25514334). Cite the one-page guide as Appendix A of the paper.

**Overview** (v1.0)

> Mekaru, M. (2026). *波核理論の概要：核・共鳴・投影という三語による場面の記述法* [Overview of Wave-Core Theory: A method of describing situations with three terms—Core, resonance, and projection] (Version 1, December 21, 2026) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25514335 (All versions: https://doi.org/10.5281/zenodo.25514334)
>
> Mekaru, M. (2026). *Overview of Wave-Core Theory: A method of describing situations with three terms—Core, resonance, and projection* (Version 1, December 21, 2026; English translation) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25514335 (All versions: https://doi.org/10.5281/zenodo.25514334)

**Definitions** (v1.0)

> Mekaru, M. (2026). *波核理論における三つの中心語の定義：核・共鳴・投影* [Definitions of the three central terms in Wave-Core Theory: Core, resonance, and projection] (Version 1, December 21, 2026) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25514335 (All versions: https://doi.org/10.5281/zenodo.25514334)
>
> Mekaru, M. (2026). *Definitions of the three central terms in Wave-Core Theory: Core, resonance, and projection* (Version 1, December 21, 2026; English translation) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25514335 (All versions: https://doi.org/10.5281/zenodo.25514334)

**Applications and Possibilities** (v1.0)

> Mekaru, M. (2026). *波核理論の応用と可能性：対話型AIとの掛け合わせを中心に* [Applications and possibilities of Wave-Core Theory: Combining it with conversational AI] (Version 1, December 22, 2026) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25514335 (All versions: https://doi.org/10.5281/zenodo.25514334)
>
> Mekaru, M. (2026). *Applications and possibilities of Wave-Core Theory: Combining it with conversational AI* (Version 1, December 22, 2026; English translation) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25514335 (All versions: https://doi.org/10.5281/zenodo.25514334)

**NBIES** (v1.0)

> Mekaru, M. (2026). *NBIES：一般の問い，対話型AI，波核理論の掛け合わせから生じた設計仮説とその経緯* [NBIES: Design hypotheses arising from combining lay questions, conversational AI, and Wave-Core Theory, and their history] (Version 1, December 22, 2026) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25514335 (All versions: https://doi.org/10.5281/zenodo.25514334)
>
> Mekaru, M. (2026). *NBIES: Design hypotheses arising from combining lay questions, conversational AI, and Wave-Core Theory, and their history* (Version 1, December 22, 2026; English translation) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25514335 (All versions: https://doi.org/10.5281/zenodo.25514334)

**Introduction for General Readers** (v1.1)

> Mekaru, M. (2026). *波核理論と時点つきの核：一般向けの解説* [Wave-Core Theory and the time-stamped core: An introduction for general readers] (Version 1, December 22, 2026) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25519304 (All versions: https://doi.org/10.5281/zenodo.25514334)
>
> Mekaru, M. (2026). *Wave-Core Theory and the time-stamped core: An introduction for general readers* (Version 1, December 22, 2026; English translation) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25519304 (All versions: https://doi.org/10.5281/zenodo.25514334)

**Preregistration** (v1.1)

> Mekaru, M. (2026). *波核理論の設計仮説に関する事前登録――時点つきの核と三方式の比較* [Preregistration of design hypotheses from Wave-Core Theory: The time-stamped core and a comparison of three schemes] (Version 1, December 22, 2026) [Preregistration]. Zenodo. https://doi.org/10.5281/zenodo.25519304 (All versions: https://doi.org/10.5281/zenodo.25514334) OSF registration: https://osf.io/rzmg9 (awaiting approval)
>
> Mekaru, M. (2026). *Preregistration of design hypotheses from Wave-Core Theory: The time-stamped core and a comparison of three schemes* (Version 1, December 22, 2026; English translation) [Preregistration]. Zenodo. https://doi.org/10.5281/zenodo.25519304 (All versions: https://doi.org/10.5281/zenodo.25514334) OSF registration: https://osf.io/rzmg9 (awaiting approval)

**Companies and organizations** (v1.1)

> Mekaru, M. (2026). *波核理論の設計仮説の企業・組織への掛け合わせ方：業務の場ごとの適用案と導入の手順* [Combining the design hypotheses of Wave-Core Theory with companies and organizations: Proposals by area of work and steps for introduction] (Version 1, December 22, 2026) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25519304 (All versions: https://doi.org/10.5281/zenodo.25514334)
>
> Mekaru, M. (2026). *Combining the design hypotheses of Wave-Core Theory with companies and organizations: Proposals by area of work and steps for introduction* (Version 1, December 22, 2026; English translation) [Report]. Zenodo. https://doi.org/10.5281/zenodo.25519304 (All versions: https://doi.org/10.5281/zenodo.25514334)

**Guide to proposing applications** (v1.1)

> Mekaru, M. (2026). *応用の提案の手引き――各分野における波核理論の活用法の募集* [A guide to proposing applications: An invitation to find uses of Wave-Core Theory in each field] (Version 1, December 22, 2026) [Guide]. Zenodo. https://doi.org/10.5281/zenodo.25519304 (All versions: https://doi.org/10.5281/zenodo.25514334)
>
> Mekaru, M. (2026). *A guide to proposing applications: An invitation to find uses of Wave-Core Theory in each field* (Version 1, December 22, 2026; English translation) [Guide]. Zenodo. https://doi.org/10.5281/zenodo.25519304 (All versions: https://doi.org/10.5281/zenodo.25514334)

To cite the repository as a whole rather than a particular document, use the DOI referring to all versions.

> Mekaru, M. (2026). *Wave-Core Theory (波核理論): Research materials* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25514334

The same bibliographic details are given in machine-readable form in `CITATION.cff`.

## References

Perez, E., Ringer, S., Lukošiūtė, K., et al. (2022). Discovering language model behaviors with model-written evaluations. arXiv:2212.09251.

Sharma, M., Tong, M., Korbak, T., et al. (2023). Towards understanding sycophancy in language models. arXiv:2310.13548.
