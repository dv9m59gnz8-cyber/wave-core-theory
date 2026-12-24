# Record of revisions (CHANGELOG)

This document records, for each document in the repository, its versions, dates, and changes, and the correspondence with the GitHub releases (the versions archived on Zenodo). This English text is a translation produced with an AI system; the Japanese version, [CHANGELOG.ja.md](CHANGELOG.ja.md), is authoritative. Terms and symbols follow the [glossary](docs/glossary.md).

## 1. Two kinds of version number

The document set has two kinds of version number.

- Document version: the version of an individual document (version 1, version 1.1, and so on), shown on the cover and in the running head. It is raised whenever the text is revised, including corrections that do not change the meaning.
- Release version: the name of a GitHub release (v1.0, v1.1, and so on). A release archives the whole repository at that time on Zenodo, and each release has a DOI.

The two are separate numbers. For example, the *Overview* contained in release v1.1 is version 1. The PDF file names (…-v1.en.pdf and so on) are not changed when a document version is raised, so that links are preserved.

## 2. Releases

| Release | Date and time (JST) | Commit | DOI | Document versions contained |
|---|---|---|---|---|
| v1.0.0 (tag only) | 22 December 2026, 14:21 | ab3cb05 | None | Version 1 of the *Overview*, the *Definitions*, *Applications and Possibilities*, and *NBIES*. Not archived on Zenodo |
| v1.0 | 22 December 2026, 14:34 | 5d2f806 | [10.5281/zenodo.25514335](https://doi.org/10.5281/zenodo.25514335) | Version 1 of the *Overview*, the *Definitions*, *Applications and Possibilities*, and *NBIES*; the errata; the operating norms; and others |
| v1.1 | 22 December 2026, 17:39 | 097887e | [10.5281/zenodo.25519304](https://doi.org/10.5281/zenodo.25519304) | The content of v1.0 with version 1 of the *Introduction for General Readers* and *Companies and Organizations*, version 1 of the preregistration (preregistration-nbies/), and the guide to proposing applications added, and with revisions to the README and other texts |
| v1.2 | 22 December 2026, 20:10 | b423cfd | [10.5281/zenodo.25523784](https://doi.org/10.5281/zenodo.25523784) | Version 1.1 of the *Introduction for General Readers*, the *Overview*, the *Definitions*, *Applications and Possibilities*, *NBIES*, and *Companies and Organizations*; version 1 of the glossary; the one-page summary; the open questions; this document; the addendum to the errata; and revisions to the README and other texts (Section 3 below) |
| v1.3 | 23 December 2026 | 5698084 | [10.5281/zenodo.25542672](https://doi.org/10.5281/zenodo.25542672) | *A Path by Which Non-Experts Can Help Experts*, version 1 (ja, en; Figures 8 and 9); *A Guide to Building In the Time-Stamped Core*, version 1 (ja, en) with a reference implementation; the record of design figures produced by a conversational AI; .zenodo.json; the changes of Section 3.9. Through .zenodo.json the resource type was registered as Report (publication-report) from the start |
| v1.4 | 23 December 2026 | e181051 | [10.5281/zenodo.25550640](https://doi.org/10.5281/zenodo.25550640) | *Three Terms as a Common Descriptive Scheme Across Fields*, version 1 (ja, en; Figures 10 and 11); the harness for carrying out Study 1; the website and landing pages; summary files for language models; the changes of Section 3.10 |
| v1.5 | 23 December 2026 | e4b2239 | [10.5281/zenodo.25555517](https://doi.org/10.5281/zenodo.25555517) | *Three Terms as a Common Descriptive Scheme Across Fields*, version 1.1 (ja, en); the kit for carrying out the cross-field comparison, version 1; the catalogue of situations in which the three terms do not help or may do harm, version 1 (ja, en); short introductions in further languages; the changes of Section 3.11 |
| v1.6 | 24 December 2026 | a50b9fc | [10.5281/zenodo.25584565](https://doi.org/10.5281/zenodo.25584565) | *How far do three-term descriptions of the same situation agree across describers? A design for measuring agreement between independent descriptions by people and conversational AI systems*, version 1 (ja, en; a proposal of a measurement design; the measurement has not been carried out) |
| v1.7 | 24 December 2026 | a48c20c | [10.5281/zenodo.25589840](https://doi.org/10.5281/zenodo.25589840) | *Three questions for noticing misreadings between people who are close: a review of research on telling and asking, a map in three terms, and a design for testing*, version 1 (ja, en; the effect has not been confirmed and the measurement has not been carried out), and its one-page guide (ja, en) |
| v1.8 | 24 December 2026 | 0a370ad | [10.5281/zenodo.25590334](https://doi.org/10.5281/zenodo.25590334) | *Is noticing sycophancy in conversational AI the same as becoming less susceptible to its influence? Procedures on the user's side, set out as hypotheses whose effects are untested, and a design for testing them*, version 1 (ja, en; the effects of the procedures are untested hypotheses and the measurement has not been carried out), and its one-page guide (ja, en). Correction of the English version of *Three questions for noticing misreadings between people who are close*, version 1 |
| v1.9 | 24 December 2026 | d6ee74a | [10.5281/zenodo.25590970](https://doi.org/10.5281/zenodo.25590970) | *Using the three terms in six situations at work in organizations: procedures, forms, measures, conditions for stopping, and overlaps with existing methods*, version 1 (ja, en; a draft practical guide, never used in any organization), and its booklet of forms (ja, en) |

The DOI referring to all versions is [10.5281/zenodo.25514334](https://doi.org/10.5281/zenodo.25514334); it resolves to the latest release. The PDFs in releases v1.0 and v1.1 are identical, except that the *Introduction* and *Companies and Organizations* are absent from v1.0 (checked by SHA-256). v1.2 was released on 22 December 2026, and its resource type on Zenodo was set to Report (publication-report).

## 3. Versions and changes by document

### 3.1 Overview of Wave-Core Theory (docs/wave-core-overview-v1.ja.pdf; English translation .en.pdf)

| Version | Date | Changes |
|---|---|---|
| Version 1 | Cover date 21 December 2026 | First placed in the repository on 22 December 2026 at 02:01. Replaced the same day at 03:03, 03:13, and 09:57 with versions containing revised wording, cross-references added on publication of the English translation, and corrections following an independent review, without changing the version number or the date. Releases v1.0 and v1.1 contain version 1 as so replaced. 17 pages (English 22) |
| Version 1.1 | 22 December 2026 | (1) Section 8.1: a sentence referring to the spiritual domain was removed; the paper now states that it contains no claim about spiritual beings or supernatural domains, together with the relation to type D of the errata (errata, Section 7). (2) In the Japanese original, 筆者 and 著者 ("the author") were unified as 著者 (writers of another paper are written as "the authors of that paper"). (3) In the Japanese original, 今だけ in reports of the author's statements was written as いまだけ. (4) Section 10 now states how the published documents correspond to the groups. (5) The *Definitions* in the references is given as version 1.1. (6) The cover version and date were revised and a revision-history section was added at the end. (7) Body text is set in 11-point and tables in 10-point type. 20 pages (English 26) |

### 3.2 Definitions of the Three Central Terms (docs/three-central-terms-definitions-v1.ja.pdf; English translation .en.pdf)

| Version | Date | Changes |
|---|---|---|
| Version 1 | Cover date 21 December 2026 | First placed in the repository on 22 December 2026 at 02:01. Replaced the same day at 03:03, 03:13, 09:57, and 13:13 (including the revision of one sentence in the declarations) without changing the version number or the date. The English translation was first placed the same day at 13:13. 19 pages (English 26) |
| Version 1.1 | 22 December 2026 | (1) In the Japanese original, 筆者 and 著者 were unified as 著者. (2) The *Overview* in the references is given as version 1.1. (3) The cover version and date were revised and a revision-history section was added. (4) Body text is set in 11-point and tables in 10-point type. The three defining sentences, the exclusions, and the account of the grounds are unchanged. 21 pages (English 30) |

### 3.3 Applications and Possibilities of Wave-Core Theory (docs/wave-core-applications-v1.ja.pdf; English translation .en.pdf)

| Version | Date | Changes |
|---|---|---|
| Version 1 | 22 December 2026 | First placed the same day at 13:13. Contained in v1.0 and v1.1. 24 pages (English 32) |
| Version 1.1 | 22 December 2026 | (1) In the Japanese original, 筆者 and 著者 were unified as 著者, and the contact point was written as 課題票（Issue）. (2) Section 2.11 now states that the symbol H of the predictions is distinct from scheme H and that other documents cite the predictions as App-H1 to App-H7. (3) The author's own documents in the references, and the version in the source lines of Figures 4 and 5, are given as version 1.1. (4) Cover, revision history, and type size (body 11-point; tables and captions 10-point) were revised. The predictions and conditions are unchanged. 27 pages (English 37) |

### 3.4 NBIES (docs/wave-core-nbies-v1.ja.pdf; English translation .en.pdf; Figure 6)

| Version | Date | Changes |
|---|---|---|
| Version 1 | 22 December 2026 | First placed the same day at 14:14. Contained in v1.0 and v1.1. 62 pages (English 78) |
| Version 1.1 | 22 December 2026 | (1) The names of the three schemes follow the preregistration: scheme F (always fixed), scheme R (confirmed every turn), and scheme H (fixed only for now) (Abstract, Sections 5, 6, 7, and 9, Overview Tables 1 and 2, Tables 9 and 15, Figure 6; formerly the fully fixed, re-confirm-every-turn, and time-stamped schemes). Section 5.1 notes the correspondence with the preregistration and the spelling. (2) Predictions of *Applications and Possibilities* are cited as App-H1 to App-H7 (Sections 5.1, 5.2, and 9.1, Table 15). (3) Section 9.1 states how the symbols of schemes and conditions are used. (4) In the Japanese original, the contact point was written as 課題票（Issue）. (5) The author's own documents in the references, and the version in the source line of Figure 7, are given as version 1.1, and the version number was removed where Section 1.2 cites *Applications and Possibilities*. (6) Cover, revision history, and type size (body and contents 11-point; tables, captions, and program listings in the appendix at least 10-point) were revised. The hypotheses, equations, values, and predictions are unchanged. 71 pages (English 92) |

### 3.5 Introduction for General Readers (docs/wave-core-introduction-v1.ja.pdf; English translation .en.pdf)

| Version | Date | Changes |
|---|---|---|
| Version 1 | 22 December 2026 | First placed the same day at 15:32. Contained in v1.1, not in v1.0. 8 pages (English 10) |
| Version 1.1 | 22 December 2026 | (1) The names of the three schemes are the official names (Sections 3.1 and 3.2). (2) Predictions of *Applications and Possibilities* are cited as App-H1 to App-H7 (Sections 4, 5, and 7). (3) In the Japanese original, 筆者 and 著者 were unified as 著者. (4) Section 7 distinguishes document versions from release versions and adds the DOI of release v1.1; Table 1 gives version 1.1. (5) Cover and revision history were revised (the type size has been 11-point for body text and 10-point for tables since version 1). 9 pages (English 10) |

### 3.6 Companies and Organizations (docs/wave-core-organizations-v1.ja.pdf; English translation .en.pdf)

| Version | Date | Changes |
|---|---|---|
| Version 1 | 22 December 2026 | First placed the same day at 17:10. Contained in v1.1, not in v1.0. 20 pages (English 24) |
| Version 1.1 | 22 December 2026 | (1) The names of the three schemes are the official names, and Section 2.2 states the relation between fixing only for now and scheme H (Sections 2.2, 3, 4, and 6). (2) Predictions of *Applications and Possibilities* are cited as App-H1 to App-H7 (Sections 3, 4, and 6, Table 2). (3) Section 7 distinguishes document versions from release versions and adds the DOI of release v1.1; the versions in Table 7 and the references were revised. (4) Cover and revision history were revised (type size unchanged since version 1). 20 pages (English 24) |

### 3.7 Preregistration (preregistration-nbies/)

Version 1 (22 December 2026). Not revised, so that it remains identical to the text submitted to OSF (https://osf.io/rzmg9, awaiting approval). The spelling 今だけ固定 for scheme H refers to the same thing as いまだけ固定 in the other documents (glossary, Section 8.1).

### 3.8 md documents

| Document | Date | Changes |
|---|---|---|
| Glossary (docs/glossary.ja.md, docs/glossary.md) | 22 December 2026 | Version 1 added. The correspondence table of terms and symbols (docs/terminology.ja.md, docs/terminology.md) is included as Section 7 of the glossary; the original files now point to the glossary |
| Errata (docs/errata-2025.ja.md, .en.md) | 22 December 2026 | Section 7 (addendum on the revision of *Overview* Section 8.1) added. In Section 5, the "current claims" now refer to the latest versions of the *Overview* and the *Definitions* |
| Guide to proposing applications (PROPOSING_APPLICATIONS.ja.md, .md) | 22 December 2026 | The names of the schemes in item 5 of Section 3 and in the example are the official names; a pointer to the glossary was added |
| One-page summary (SUMMARY.ja.md, SUMMARY.md); open questions (OPEN_QUESTIONS.ja.md, OPEN_QUESTIONS.md) | 22 December 2026 | Added. Version 1 of the open questions contains open questions OQ-01 to OQ-38 and closed questions CQ-01 to CQ-07 |
| README (ja, en) | 22 December 2026 | Added a reading-order section, rows for the one-page summary and the open questions, the type "design-stage record", a table of archived versions in Section 8 (including the planned v1.2), forms for citing each document (Section 8.1), the author's ORCID iD, and pointers to the glossary and this document. The six documents in the table of Section 3 are given as version 1.1 |
| designs/README.md and grok-build-thread/README.md (both new), HISTORY.md, experiments/README.md, preregistration/README.md | 22 December 2026 | A note in Japanese and English was placed at the top, stating that these are design-stage records and not current claims, and listing the principal divergences from the current documents. The original texts are unchanged. Pointers to the glossary were added |
| designs/kit-spec-v0.4.md | 22 December 2026 | The original wording of a private statement of the author quoted in Section 1-2 was replaced with a summary (commit 25632e7; already on GitHub, after v1.1) |
| CITATION.cff | 22 December 2026 | The author's ORCID iD and bibliographic entries for each document (references) were added |
| Guide to use (HOW_TO_USE.ja.md, .md) | 22 December 2026 | In the list of related documents, the versions of the *Overview* and the *Definitions* are given as "latest version". The procedure and points to note are unchanged |

Earlier revisions of md documents (such as the first-round corrections of 22 December 2026) are recorded in the GitHub commit history.

### 3.9 Changes after v1.2 (included in v1.3)

| Document | Date | Changes |
|---|---|---|
| .zenodo.json (new) | 22 December 2026 | Added the bibliographic metadata passed to Zenodo: resource type Report (publication, report), description, the author's ORCID iD, and related identifiers for OSF. Later releases are expected not to need the resource type corrected by hand |
| CITATION.cff | 22 December 2026 | Revised the abstract to match the current list of documents. Changed the per-document notes to state that version 1.1 is archived in v1.2, and set the preferred citation to version 1.1 of the *Overview* with the DOI of v1.2. The type of the repository as a whole remains dataset (the type field of CITATION.cff allows only software and dataset) |
| README (ja, en) and this document | 22 December 2026 | Recorded the date and time, commit, and DOI (10.5281/zenodo.25523784) of v1.2, and stated that version 1.1 should be cited with the DOI of v1.2 |
| One-page summary (SUMMARY.ja.md, SUMMARY.md) | 22 December 2026 | Added the DOI of v1.2 under "How to cite" |
| FAQ, guide to use (HOW_TO_USE), prompt version 5 (wave-core-prompt), README (ja, en), guide to proposing applications | 22 December 2026 | Changed the version cited in in-text references to the *Definitions* and the *Overview* to version 1.1 (matching the table in Section 3 of the README). The list of related documents in HOW_TO_USE keeps "latest version" (Section 3.8). The body of the prompt (the instructions to a conversational AI) is unchanged |
| A Guide to Building In the Time-Stamped Core (docs/implementation-guide.ja.md, .md; new, version 1) | 23 December 2026 | Brought together, for developers of conversational AI, the design hypotheses of Sections 4 and 6 and Appendix C of the NBIES document and Chapter 2 of Applications and Possibilities. Contains no new claims |
| Reference implementation (implementation/; new) | 23 December 2026 | Wrote the procedures of the implementation guide with the Python standard library only, with tests that reproduce the values of Table 8 of the NBIES document. MIT License |
| Record of design figures produced by a conversational AI (grok-build-thread/figures.ja.md, .md, images/; new) | 23 December 2026 | Placed five figures produced by the conversational AI (Grok) in replies on X as a record, with their sources, their relation to the current documents, and the treatment of rights. The images are not covered by CC BY 4.0. Added two rows to the table of grok-build-thread/README.md and a paragraph stating the scope of its opening note. Added a "developers of conversational AI" row to the reading order of the README, two rows to the table in Section 3, and the treatment of the images' licence to Section 8 |
| A Path by Which Non-Experts Can Help Experts (docs/wave-core-lay-to-expert-v1.ja.pdf, .en.pdf; new, version 1), Figures 8 and 9 (figures/fig8-lay-to-expert-path, fig9-contribution-condition; new) | 23 December 2026 | Proposed, on the basis of the NBIES case, a procedure and conditions for the path by which a non-expert's question reaches the entry point of expert testing. Added a row to the table in Section 3 of the README, and this document to the reading-order row for people who wish to replicate the studies or propose applications |

### 3.10 Changes after v1.3 (included in v1.4)

| Document | Date | Change |
|---|---|---|
| Website (index.html, index.ja.html; new) | 23 December 2026 | Added Japanese and English entry pages served by GitHub Pages (https://dv9m59gnz8-cyber.github.io/wave-core-theory/), giving the definitions of the three terms, the list of documents, the principal figures, what others are asked to test, archive and citation, and the treatment of the 2025 documents. The content of the documents is unchanged |
| Landing page for each document (papers/; new, fourteen pages) | 23 December 2026 | Added a Japanese and an English landing page for each of the seven PDF documents, giving title, author, version, date, abstract, keywords, and links to the PDFs, with bibliographic metadata for academic search engines (citation_title, citation_author, citation_pdf_url, and others). The abstracts were copied from each PDF by machine |
| Sitemap (sitemap.xml; new) | 23 December 2026 | Lists the pages and PDFs for search engines |
| README (ja, en) | 23 December 2026 | Gave the location of the website at the top and updated the date of last update |
| GitHub Issues (#1–#8; new) | 23 December 2026 | Listed Studies 1 to 4 of the preregistration, prototypes in existing conversational AI, the comparison of the lay-to-expert path (L1–L4), review of the English translations, and proposals of applications to other fields, as tasks open to third parties. The author has no plan to carry out any of them |
| Harness for carrying out Study 1 (experiments/study1-harness/; new, version 1) | 23 December 2026 | Implemented the schemes, simulated user, randomisation, fixing of thresholds, and measures of Study 1 of the preregistration using the Python standard library only, with 12 tests. Run only with a mock, whose numbers are stated not to test the predictions. Running it showed that under the rule of one tag per utterance (Section 3.2) scheme R cannot complete the task, and that δ1 may be fixed near its maximum by step (1) of Section 3.6 |
| Three Terms as a Common Descriptive Scheme Across Fields, version 1 (docs/wave-core-cross-field-v1; new, Japanese and English, Figures 10 and 11) | 23 December 2026 | Compared the three terms as a descriptive scheme across fields with nine existing lines of work, and presented the combination that can be claimed as distinctive, a form of description, four kinds of disagreement, mechanisms, failure modes and countermeasures, a comparative design with neutral three terms as a control, and derived studies. Added to the landing pages (papers/), the list on the website, and the tables of documents and of reading order in the README |
| Summary files for language models (llms.txt, llms-full.txt; new) | 23 December 2026 | Placed at the root of the website a short map of the framework and the documents (llms.txt), and the one-page summaries with the abstract of each document (llms-full.txt), in the proposed llms.txt format. Whether language models read these files is not known |
| GitHub Discussions (new) | 23 December 2026 | Opened a discussion space in the repository for questions, counter-examples, criticism, results, and better proposals; concrete tasks remain in Issues |
| .zenodo.json, CITATION.cff | 23 December 2026 | Added the new documents to the description and abstract, added keywords on interdisciplinary communication, and set the version to 1.4 |

### 3.11 Changes after v1.4 (included in v1.5)

| Document | Date | Change |
|---|---|---|
| Short introductions in other languages (translations/; new) | 23 December 2026 | Placed a short introduction in Chinese, Spanish, Hindi, Arabic, French, Portuguese, Korean, and German, giving what the framework is, the three definitions with the fixed Japanese sentences, what is not claimed, the status of verification, a note that the terms are tools for asking questions and need not be used, and links. All are AI translations not checked by a reader of each language; the Japanese texts are authoritative |
| llms.txt | 23 December 2026 | Added a link to the short introductions in other languages |
| Kit for carrying out the cross-field comparison (experiments/cross-field-kit/; new) | 23 December 2026 | Placed a protocol (Japanese and English) for a third party carrying out the comparison of Section 8 and Appendices A–C of the cross-field paper, supporting programs (assignment, screening and masking of words, κ, validation of tables, fingerprints; 10 tests), templates of tables, and one practice case. Lists the points at which the kit supplements the paper (7 items) and the points left open by the paper (8 items). Never used with human participants; cases for the confirmatory analysis are not included |
| Three Terms as a Common Descriptive Scheme Across Fields, version 1.1 | 23 December 2026 | Settled points of the design of Section 8 left open in version 1 and found while preparing the kit: the definition of "locating a disagreement" aligned with Appendix B (Section 2.5); when the question about prior knowledge is asked (8.1); fixing the criterion for removing cases (8.2); the treatment of time for reading the definitions and questions, and when the summary and comprehension check take place (8.3); how the time for M1 is determined and how the cases for M5 are made (8.4, (B6) of Appendix B); wider replacement of words and a blind third coder (8.5); a fixed effect for the position of the case (8.7); the instruction-comprehension check (8.9); when the difference between conditions is explained (8.10); limitation (8) added (Section 10); (B5) revised. Predictions, conditions, and the set of measures are unchanged. The list of changes is under "Record of revision" at the end of the document. Japanese 18 pages, English 23 pages |
| Kit for carrying out the cross-field comparison | 23 December 2026 | Added a note at the head on its relation to version 1.1 of the paper (the body of the protocol remains based on version 1; the list of open points marks those settled in version 1.1) |
| Website home page | 23 December 2026 | Updated the version label of the paper and added links to the kit and the catalogue |
| A catalogue of situations in which the three terms do not help or may do harm, version 1 (docs/limits-catalogue.md, docs/limits-catalogue.ja.md; new) | 23 December 2026 | From ten presuppositions of the definitions and the procedure of description, derives situations in which a three-term description lacks grounds (5 entries), adds nothing (6), may do harm (12), or has an effect that the present designs cannot confirm (5). A conceptual answer to OQ-07 of the ledger of questions; not based on observation |
| Ledger of questions | 23 December 2026 | Added a reference to the catalogue under OQ-07 (the question remains open) |
| README.md, README.ja.md | 23 December 2026 | Added rows for the kit and the catalogue to the list of documents |

### 3.12 Changes after v1.5 (included in v1.6)

The DOI referring to all versions is 10.5281/zenodo.25514334.

| Document | Date | Change |
|---|---|---|
| How far do three-term descriptions of the same situation agree across describers? A design for measuring agreement between independent descriptions by people and conversational AI systems, version 1 (docs/wave-core-describer-agreement-v1.ja.pdf, .en.pdf; new, Japanese and English) | 24 December 2026 (cover date 23 December 2026) | A proposal of a measurement design; the measurement has not been carried out. Sets out a design for measuring how far descriptions agree when several describers describe the same situation independently with the three terms. It includes five levels of agreement (actors, cores, resonance, projection, and where disagreements are located), rules for unitizing and a draft coding manual, a chance-corrected coefficient for each level, comparison with a neutral three-term condition and a free-description condition, four kinds of agreement (person–person, AI–AI, person–AI, and repeated runs of the same AI system), the stating of the describer's standpoint as a factor, predictions and conditions of failure, and the values to be fixed before registration. Reports no data and has not been preregistered. Claims neither that three-term descriptions agree nor that they do not. No figures. 22 pages in Japanese, 30 in English |
| Landing pages for the document (papers/wave-core-describer-agreement-v1.ja.html, .en.html; new), sitemap (sitemap.xml) | 24 December 2026 | Added a Japanese and an English landing page for the document above, giving title, author, version, date, abstract, keywords, and links to the PDFs. The status line states that the document is a proposal of a measurement design and that the measurement has not been carried out. The keywords were assigned for the landing pages and do not appear in the document itself. Added the landing pages and the PDFs to the sitemap |
| Website home page (index.html, index.ja.html) | 24 December 2026 | Added a row for the document above to the list of documents, and an item on measuring agreement between descriptions to the list of what others are asked to test and propose |
| Ledger of questions | 24 December 2026 | Added references to the document above under OQ-01 and OQ-02 (the measurement has not been carried out, and the questions remain open) |
| README.md, README.ja.md | 24 December 2026 | Added one row each to the table of reading order and the list of documents, and a paragraph on how to cite the document above to Section 8.1 |
| Summary files for language models (llms.txt, llms-full.txt) | 24 December 2026 | Added a link to the document above, and its abstract to llms-full.txt |
| .zenodo.json, CITATION.cff | 24 December 2026 | Added the document above to the description and abstract, and set the version to 1.6 |

### 3.13 Changes after v1.6 (included in v1.7)

The DOI referring to all versions is 10.5281/zenodo.25514334.

| Document | Date | Change |
|---|---|---|
| Three questions for noticing misreadings between people who are close: a review of research on telling and asking, a map in three terms, and a design for testing, version 1 (docs/wave-core-three-questions-v1.ja.pdf, .en.pdf; new, Japanese and English) | 24 December 2026 | A review of research, a map in three terms, and a proposal of a design for testing. The effect has not been confirmed; the measurement has not been carried out and has not been preregistered. It includes a review of earlier research on telling and asking between people who are close (what was reported, who was studied, the state of replication, what can and cannot be said), a map in the three terms, three questions and three actions, situations in which it is better not to use them, a table of what has been confirmed and what has not, a design for testing that compares three conditions (predictions Y1 to Y5 with the observations that count as failure, and a safety rule), a one-page guide (Appendix A), outlines for classes and training sessions (Appendix B; not tried), the sources of numbers, and the values to be fixed before registration. Does not claim that the three questions improve a relationship. No figures. 30 pages in Japanese, 40 in English |
| Three questions between people who are close: a one-page guide (docs/three-questions-one-page.ja.pdf, .en.pdf; new, Japanese and English) | 24 December 2026 | Appendix A of the document above set on one page, with the source, the licence, and the statement that whether it works has not been studied at the foot. One page each |
| Landing pages for the document (papers/wave-core-three-questions-v1.ja.html, .en.html; new), sitemap (sitemap.xml) | 24 December 2026 | Added a Japanese and an English landing page for the document above, giving title, author, version, date, abstract, keywords, and links to the PDFs and the one-page guide. The status line states that the effect has not been confirmed and that the measurement has not been carried out. The keywords were assigned for the landing pages and do not appear in the document itself. Added the landing pages and the PDFs to the sitemap |
| Website home page (index.html, index.ja.html) | 24 December 2026 | Added rows for the document above and the one-page guide to the list of documents, and an item on measuring the three questions to the list of what others are asked to test and propose |
| Ledger of questions | 24 December 2026 | Added Section 2.6 with OQ-43, the question corresponding to the document above (the measurement has not been carried out, and the question is open). Stated in Section 1 how the numbers OQ-39 to OQ-42 are treated |
| README.md, README.ja.md | 24 December 2026 | Added one row to the table of reading order, two rows to the list of documents, and a paragraph on how to cite the document above to Section 8.1 |
| Summary files for language models (llms.txt, llms-full.txt) | 24 December 2026 | Added links to the document above and the one-page guide, and the abstract to llms-full.txt |
| .zenodo.json, CITATION.cff | 24 December 2026 | Added the document above to the description and abstract, and set the version in CITATION.cff to 1.7 |

### 3.14 Changes after v1.7 (included in v1.8)

The DOI referring to all versions is 10.5281/zenodo.25514334.

| Document | Date | Change |
|---|---|---|
| Is noticing sycophancy in conversational AI the same as becoming less susceptible to its influence? Procedures on the user's side, set out as hypotheses whose effects are untested, and a design for testing them, version 1 (docs/wave-core-sycophancy-user-procedure-v1.ja.pdf, .en.pdf; new, Japanese and English) | 24 December 2026 | A review of the literature, a proposal of procedures, and a design for testing. The effects of the procedures are untested hypotheses; no data are reported, and the measurement has not been carried out and has not been preregistered. It treats noticing sycophancy and becoming less susceptible to its influence as separate quantities, and includes a review of the literature on sycophancy, noticing, influence, and overreliance, four types and quantities that can be calculated with the three terms as a guide, five procedures on the user's side (supporting literature, expected gains and losses, grades of strength of the grounds) and situations in which they are not used, predictions Y1 to Y7 and conditions of failure, a design for a comparison with human participants, ethics and limitations, a one-page guide (Appendix A), the values to be fixed before registration, fictitious examples with checks of the calculations, and the sources of numbers. Claims neither that the procedures let users notice sycophancy nor that they reduce its influence. No figures. 41 pages in Japanese, 56 in English |
| Sycophancy in conversational AI: a one-page guide (docs/ai-sycophancy-one-page.ja.pdf, .en.pdf; new, Japanese and English) | 24 December 2026 | Appendix A of the document above set on one page, with the source, the licence, and the statement that whether it works has not been studied at the foot. One page each |
| English version of *Three questions for noticing misreadings between people who are close*, version 1 (docs/wave-core-three-questions-v1.en.pdf) | 24 December 2026 | A correction of the English version only; the Japanese version is unchanged and the version remains 1. Six places in the translation were corrected: Section 3.1 (the participants were graduate business school students), Section 3.2 ("subject matters" for the topics studied, where "subjects" could be read as participants), Section 7.3 (a wish not to be alive stated explicitly alongside a wish to disappear), Appendix B.2, fictitious situation 3 (the predecessor thought they had said it by word of mouth) and fictitious situation 4 (the one who made the remark believed they were only telling what had been tried before), and the heading of Appendix B.3 (rules that the person leading the session keeps). The date of the correction is stated below the title. The English one-page guide is unchanged |
| Landing pages for the document (papers/wave-core-sycophancy-user-procedure-v1.ja.html, .en.html; new), sitemap (sitemap.xml) | 24 December 2026 | Added a Japanese and an English landing page for the paper on sycophancy, giving title, author, version, date, abstract, keywords, and links to the PDFs and the one-page guide. The status line states that the effects of the procedures are untested hypotheses and that the measurement has not been carried out. The keywords were assigned for the landing pages and do not appear in the document itself. Added the landing pages and the PDFs to the sitemap |
| Website home page (index.html, index.ja.html) | 24 December 2026 | Added rows for the paper on sycophancy and its one-page guide to the list of documents, and an item on measuring the procedures on the user's side to the list of what others are asked to test and propose |
| Ledger of questions | 24 December 2026 | Added Section 2.7 with OQ-44, the question corresponding to the paper on sycophancy (the measurement has not been carried out, and the question is open). Added a reference to OQ-44 under OQ-14, the question on sycophancy on the side of the AI |
| README.md, README.ja.md, FAQ.md, FAQ.ja.md | 24 December 2026 | Added one row to the table of reading order, two rows to the list of documents, and a paragraph on how to cite the paper to Section 8.1 of the README. Added one sentence referring to the paper at the end of the paragraphs on sycophancy in Section 2 of the README and Section 7 of the FAQ |
| Summary files for language models (llms.txt, llms-full.txt) | 24 December 2026 | Added links to the paper on sycophancy and its one-page guide, and the abstract to llms-full.txt |
| .zenodo.json, CITATION.cff | 24 December 2026 | Added the paper on sycophancy to the description and abstract, and set the version in CITATION.cff to 1.8 |

### 3.15 Changes after v1.8 (included in v1.9)

The DOI referring to all versions is 10.5281/zenodo.25514334.

| Document | Date | Change |
|---|---|---|
| Using the three terms in six situations at work in organizations: procedures, forms, measures, conditions for stopping, and overlaps with existing methods, version 1 (docs/wave-core-organization-guide-v1.ja.pdf, .en.pdf; new, Japanese and English) | 24 December 2026 | A draft practical guide (a proposal of procedures not yet tried). The procedures and forms have never been used in any organization. For six situations (recording decisions made in meetings, complaints and enquiries, in-house use of conversational AI, handover, giving evaluations and feedback, eliciting requirements), it includes overlapping existing methods, procedures, forms, measures to record, conditions for stopping, when not to use, and what is not known, together with rules common to the situations, a way of trying against control forms that take the same effort without the three terms, what to check before introduction, the set of forms (Appendix A), the values to be fixed before registration (Appendix B), fictitious examples of completed forms (Appendix C), and the sources of numbers (Appendix D). Does not state that the three terms are better than existing methods. Lays down that the forms and the records of a trial are not used to evaluate or monitor people, even with their consent. Reports no data and has not been preregistered. No figures. 58 pages in Japanese, 78 in English |
| Booklet of forms for six situations at work in organizations (docs/organization-forms.ja.pdf, .en.pdf; new, Japanese and English) | 24 December 2026 | The six forms of Appendix A of the document above set for printing. Never used. 10 pages in Japanese, 10 in English |
| Landing pages for the document (papers/wave-core-organization-guide-v1.ja.html, .en.html; new), sitemap (sitemap.xml) | 24 December 2026 | Added a Japanese and an English landing page for the document above, giving title, author, version, date, abstract, keywords, and links to the PDFs and the booklet of forms. The status line states that the procedures have never been used in any organization, that they are not said to be better than existing methods, and that they are not for evaluating or monitoring people. The keywords were assigned for the landing pages and do not appear in the document itself. Added the landing pages and the PDFs to the sitemap |
| Website home page (index.html, index.ja.html) | 24 December 2026 | Added rows for the document above and the booklet of forms to the list of documents, and an item on trying the forms in a second situation to the list of what others are asked to test and propose |
| Ledger of questions | 24 December 2026 | Added references to the document above under OQ-07, OQ-16, OQ-33, and OQ-35 (it answers none of them, and the questions remain open) |
| README.md, README.ja.md | 24 December 2026 | Added one row to the table of reading order, two rows to the list of documents, and a paragraph on how to cite the document above to Section 8.1 |
| Summary files for language models (llms.txt, llms-full.txt) | 24 December 2026 | Added links to the document above and the booklet of forms, and the abstract to llms-full.txt |
| .zenodo.json, CITATION.cff | 24 December 2026 | Added the document above to the description and abstract, and set the version in CITATION.cff to 1.9 |

## 4. Revision of this document

This document is updated whenever a document version is raised and whenever a release is made.
