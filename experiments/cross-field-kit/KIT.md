# Kit for Carrying Out the Cross-Field Comparison, version 1

Mekaru Masatsune (銘苅 将永), independent researcher. ORCID iD: 0009-0005-9732-0813. 23 December 2026. Not peer reviewed. AI-produced translation; the Japanese version, [KIT.ja.md](KIT.ja.md), is authoritative.

This document collects what a third party needs in order to carry out the comparison defined in Section 8 and Appendices A–C of *Three Terms as a Common Descriptive Scheme Across Fields: Comparison with Existing Frameworks, Distinctive Features and Limitations, and a Design for Testing*, version 1 (hereafter, the paper): a protocol, sheets, a brief for authors of materials, a coding manual, a list of the values to be fixed before registration, and supporting programs. It is not intended to change the design of the paper. Points at which this document supplements what the paper leaves unspecified are listed in Section 7. Where the paper and this document disagree, the paper governs; reports of such disagreements are received through Issues.

**Relation to version 1.1 of the paper.** This document is based on version 1 of the paper. In response to the open points found while preparing it (Section 7), the paper was revised to version 1.1 on the same day. Of the "points left open by the paper" in Section 7, version 1.1 settles 1 (time for reading the definitions and questions), 2 (the instruction-comprehension check), 3 (the time for M1), 4 (when the question about prior knowledge is asked), 5 (the position of the case), 6 (the kind is not required for a judgement), and 8 (when the difference between conditions is explained). Point 7 (the difference in amount of work due to the comprehension check) is recorded in version 1.1 as a limitation. Of the "points added to the paper by this document", 5, 6, and 7, and from 2 the time for M1, the coding of M5, and the treatment of a line corresponding to two disagreements, were taken into version 1.1. Where the body of this document and version 1.1 disagree, version 1.1 governs. The remaining differences are as follows. Version 1.1 states that, for the time for M1, the mean is used when the two values differ by no more than the margin and that a case in which only one coder judges the observation censored also goes to adjudication; that the instruction-comprehension check is asked immediately after the instructions for the discussion of the first case; and that the position of the case is added as a fixed effect in the analyses of M2 and M1. The body of this document does not contain these.

**Status.** The procedures and sheets in this document have never been used with human participants. The supporting programs pass their tests (10), but their output does not test any prediction. The author has no plan to carry out the study.

**What this document does not provide.** The case texts and answer keys for the confirmatory analysis are not included. Section 8.2 of the paper requires that cases be written by "people not involved in devising the three terms or carrying out the study", who are shown neither the three terms, the four kinds of disagreement, nor the neutral three terms. The author, and the conversational AI used in preparing this document, know the three terms; if cases written by them were used in the confirmatory analysis, the definition of the outcome would depend on the scheme under test. The case in `practice/` is to be used only for training administrators and coders and for checking the legibility of the sheets. It must not be used in the main study or in the preliminary trial (Section 8.2).

## 1 Overall flow and roles

The study proceeds in the following order. Each stage is assigned according to the roles in Table 2, which states whether each role may know the condition (A, B, or C) and which roles may not be combined.

Table 1. Stages

| Stage | What is done | Who | Product |
|---|---|---|---|
| S1 | Decide the pairs of fields, number of cases, allocation of time, exclusion criteria, thresholds for κ and the intraclass correlation, and the size of the preliminary trial and the criterion for removing cases (list in Section 7) | Lead | Draft registration document |
| S2 | Give the brief (Section 4) to the authors of materials and receive cases and answer keys. The fingerprint of each answer key is recorded on receipt, and the key is not changed afterwards | Liaison | Case texts, answer keys, their fingerprints |
| S3 | Check case texts against the word list and paraphrase listed words (C3). Experts in each field confirm naturalness (C4). Record the fingerprints of the final case texts (C5) | Screener, experts | Final cases, their fingerprints |
| S4 | Two classifiers independently assign a kind of disagreement to each item of the answer keys. This is done after the fingerprints of S2 have been recorded | Classifiers | Table of kinds |
| S5 | Run the preliminary trial, and retype and code its lists by the same steps as S11 and S12. Remove cases with extreme proportions located under condition A. Participants in the preliminary trial do not take part in the main study | Administrator, retyper, coders | Preliminary record |
| S6 | Fix all values of Section 7, including the sample size, equivalence bounds, and random seed, and register | Lead | Registration identifier |
| S7 | Assign pairs to conditions and case orders (`kit.py assign`) | Liaison | Assignment table |
| S8 | Run the sessions (script in Section 2) | Administrator | Sheets, recordings |
| S9 | Run the M5 task one week later | Administrator | M5 sheets |
| S10 | Transcribe the recordings with a time for each utterance | Transcriber | Timed transcripts |
| S11 | Retype the lists from the joint sheets, the summaries, and the M5 lists in the same format. Mask words in these and in the transcripts (`kit.py mask`) | Retyper | Masked lists, summaries, transcripts |
| S12 | Code and compute agreement (Section 5, `kit.py kappa`). Adjudicate disagreements. Determine the times for M1 | Two coders, third coder | `coding.csv`, `times.csv`, `transfer.csv` |
| S13 | Rate (M3, M4, M6) | Raters, experts, authors of materials | Rating tables |
| S14 | Analyse and report, with deviations. Publish anonymised transcripts within the scope of participants' consent (Section 8.9 of the paper) | Analyst | Report |

Table 2. Roles, whether the condition may be known, and incompatible roles

| Role | May know the condition | Must not | Must not also be |
|---|---|---|---|
| Lead | Yes | Code or rate | Author of materials, screener, coder, third coder, rater, expert |
| Author of materials | Not told | Know the three terms, the four kinds, the neutral three terms, the word list, or the hypotheses | Any other role (except judging for M6) |
| Liaison | Yes | Tell authors of materials the purpose of the test; give the assignment table to the administrator in advance | Author of materials, administrator, screener, coder, third coder, rater, expert |
| Administrator | Yes | Be the originator of the three terms; add explanation not in the script | Author of materials, liaison, screener, transcriber, retyper, coder, third coder, rater, expert |
| Screener | Not told | Know the hypotheses | Lead, author of materials, liaison, administrator, classifier, analyst |
| Classifier | Not told | Assign kinds before the fingerprints of S2 are recorded | Author of materials, screener |
| Transcriber | Not told | Give unmasked transcripts to coders | Administrator, coder, third coder, rater |
| Retyper | Not told | Give unmasked lists to coders or raters | Administrator, coder, third coder, rater |
| Coders (two) | Not told | See the description sheets, the recordings, or unmasked lists and transcripts; confer with each other | Lead, author of materials, liaison, administrator, transcriber, retyper |
| Third coder | Not told | As for coders | As for coders, and in addition the two coders |
| Rater (M3) | Not told | Read the description sheets | Lead, author of materials, liaison, administrator, transcriber, retyper |
| Expert (M4, M6) | Not told | See unmasked lists | Lead, author of materials, liaison, administrator |
| Analyst | Yes | Show data with conditions to coders or raters before coding and rating are finished | Screener, transcriber, retyper, coder, third coder, rater, expert |

The transcriber and the retyper may infer the condition from the words in the recordings and sheets. These two roles tell no one the condition they infer.

## 2 Script for the administrator

The script is read aloud. The administrator does not paraphrase, give examples, or answer questions about content. To such questions the only answer is "Please work within what is written on the sheet"; the question and its time are recorded. Times below use the example of Section 8.3 of the paper (10 minutes reading, 10 minutes individual description and candidates, 20 minutes discussion) and are replaced by the registered values in the main study.

### 2.1 Introduction common to all conditions (read aloud)

> Thank you for taking part today. You will read two texts, each describing a situation. For each, you will first write your thoughts alone and then discuss with each other. The discussion will be recorded. This is not a test with right answers to guess. If you wish to stop at any point, you may do so without giving a reason. Do you have any questions about the procedure so far?

Participants are adults only (Section 8.10 of the paper). The information sheet for consent states the purpose of the task (to study how people from different fields discuss the same situation; the difference between conditions is explained after the study), the handling of recordings and transcripts (where and how long they are kept, and that anonymised transcripts are published within the scope of consent), that there is a task done alone one week later, and that participation is voluntary and can be stopped at any time. The purpose, the handling of recordings and transcripts, and voluntariness are the matters that Section 8.10 of the paper requires to be explained. Before the study, confirm that the ethical review accepts not telling participants the difference between conditions in advance.

After collecting consent forms, ask participants to fill in the background questionnaire (Section 3.6). Confirm orally that the two do not know each other; if they do, do not run the session and record this.

### 2.2 First case (part common to all conditions)

> You now have 10 minutes to read the text I am handing out. You may write on it. Please do not talk to each other until I give the signal.

After 10 minutes, stop the reading and hand out the sheet for the condition.

### 2.3 Instructions by condition (read aloud)

Condition A:

> In the upper field of the sheet, note freely whatever you notice about this situation. Then, in the lower field, list places where there seems to be a disagreement in this situation. You have 10 minutes in total.

Condition B:

> At the top of the sheet you will find the definitions of three terms and three questions. Please read them first. Then write about this situation in each field of the sheet. Finally, in the lower field, list places where there seems to be a disagreement in this situation. You have 10 minutes in total.

Condition C: read the same text as for condition B.

If asked what a definition means, the answer is again "Please work within what is written on the sheet". The spoken text is identical for conditions B and C so that differences in the administrator's wording are not confounded with the difference between conditions.

### 2.4 Discussion (common to all conditions)

> For the next 20 minutes, please discuss with each other. The aim is to find, as many and as specifically as you can, what is in disagreement among the people who appear in this situation. Write each disagreement you find, one per line, on the joint sheet I am handing out. You may look at the sheets you wrote alone while you talk.

Start the recording, put the signal for the start of the discussion on the recording, and note the starting time. Stop after 20 minutes. Collect the joint sheet (Section 3.4).

### 2.5 Summary and comprehension check

> Each of you, alone, please write "what is happening in this situation" in five sentences or fewer. Please do not confer. You have 5 minutes.

Repeat the steps from Section 2.2 to this point for the second case. The same sheet, with the definitions and questions printed on it, is handed out for the second case.

After the summary of the second case, in conditions B and C, hand out the comprehension-check sheet (Section 3.5).

> For each of the three terms on the sheet, please write in one sentence what you took it to mean.

The comprehension check is placed once, after the second case, because placing it after the first case would have only the participants in conditions B and C write out the meanings of the terms before the second case.

### 2.6 Ending, and one week later

> That is all for today. In one week you will do a task of about 15 minutes, alone. Until then, please do not talk about today's content with the other participant or with anyone else.

In the task one week later (Section 3.7), neither the three terms nor the neutral three terms are shown, and only a blank sheet is used.

> Please read the text I am handing out and write down, as many and as specifically as you can, what is in disagreement among the people who appear in it. You have 15 minutes.

After the task, ask participants to answer the question about prior knowledge of the three terms (Section 3.6). Then explain the overall purpose and the difference between conditions, and answer questions. Ask them not to tell others what was explained until the whole study has ended.

### 2.7 What the administrator records

The administrator records the date, administrator, pair number, condition, order of cases, start and end time of each stage, the time at which each participant finished the individual description (M1′), participants' questions and their times, deviations from the script, equipment problems, and any interruption. The administrator writes the condition on the record sheet but not on the joint sheet or the summary sheets (number only).

## 3 Sheets

Each sheet is printed separately. Paper size and type size are the same in all conditions. The number and size of fields are also the same in conditions B and C. The blank field of condition A has the same area as the description fields of condition B taken together.

### 3.1 Sheet for condition A

| Field | What to write |
|---|---|
| Free notes | Note freely whatever you notice about this situation |
| Candidate disagreements | List places where there seems to be a disagreement (write alone before the discussion) |

### 3.2 Sheet for condition B

Print the following at the top. For a study run in Japanese, the Japanese definitions are printed without changing a single character. A study run in English uses the translation of the English version of the paper, given below. A study run in another language fixes a translation and states it in the registration.

> The core is the present central axis of a person or a thing.
> Resonance is the mutual action of cores on one another, through which a change arises in each.
> Projection is what comes out. It includes words, actions, and how a thing appears.
>
> Question 1: In this situation, what is currently held as the central axis for each party (person, organisation, machine, institution)?
> Question 2: What acts on what, and what change arises in each?
> Question 3: What comes out and can be observed? Observable items are written together with a way of counting or measuring them.

| Field | What to write | Notes |
|---|---|---|
| Actors | List the people, organisations, machines, and institutions that appear in the situation. If you are an actor in the situation, list yourself too | Omissions may be added later |
| Core | For each actor, write in one sentence what is currently held as the central axis | If it cannot be read from the person's own words, mark it "guess" |
| Resonance | Write what acts on what and what change arose in each, in the form "A and B acted on each other; A changed to …, B changed to …" | If change arose in only one, say so |
| Projection | List what comes out and can be observed (words, actions, appearance), with a method of counting or measuring | If no method comes to mind, write "no method" |
| Not writable with the three terms | Write matters you consider important that fit none of the three fields | May be left blank |
| Candidate disagreements | Compare the descriptions and list places where there seems to be a disagreement | Write alone before the discussion |

The questions are copies of (Q1) to (Q3) in Section 2.3 of the paper. Check them against the paper character by character before registration.

### 3.3 Sheet for condition C

Print the following at the top.

> A state is the present condition of a person or a thing.
> Interaction is two or more people or things acting on one another.
> Output is what comes out of a person or a thing and can be observed. It includes words and actions.
>
> Question 1: What state is each party currently in?
> Question 2: What is acting on what?
> Question 3: What comes out and can be observed (with a method of counting or measuring)?

| Field | What to write | Notes |
|---|---|---|
| Actors | As in condition B | As in condition B |
| State | For each actor, write the present condition in one sentence | If it cannot be read from the person's own words, mark it "guess" |
| Interaction | Write what is acting on what, in the form "A and B are acting on one another" | If the action is from one side only, say so |
| Output | List what comes out and can be observed (words, actions), with a method of counting or measuring | If no method comes to mind, write "no method" |
| Not writable with the three terms | As in condition B | May be left blank |
| Candidate disagreements | As in condition B | Write alone before the discussion |

Appendix A of the paper states that, for condition C, the headings, definitions, and questions are replaced and everything else is the same. The table above also rewrites the text of the "what to write" and "notes" cells. If the text of condition B were used unchanged, the words "central axis", "change", and "appearance" would remain on the sheet for condition C, and the cells would supply the content removed from the definitions. This is a treatment added by this document (Section 7). The cell text for condition C is that of condition B with only the parts corresponding to the difference in definitions removed (being a central axis, change arising in each, the inclusion of appearance). Changing any other wording would confound the difference between conditions B and C with a difference between sheets. Section 8.3 of the paper requires that each Japanese definition differ in length between conditions B and C by no more than ±10% (24, 33, and 43 characters in condition B; 26, 33, and 40 in condition C). A study run in another language fixes wording matched in length in that language and states it in the registration.

### 3.4 Joint sheet (common to all conditions)

The body consists of numbered lines, one disagreement per line. No sub-fields are placed within a line. Sub-fields such as "between whom" and "about what" would supply a way of looking at the situation and would give a form of description to condition A, in which participants write freely.

### 3.5 Summary sheet and comprehension-check sheet

Summary sheet: a single field for "what is happening in this situation", five sentences or fewer. Comprehension-check sheet (conditions B and C only): the three terms of that condition as headings, each with a field for one sentence. The results of the comprehension check are used in interpreting the difference between conditions B and C (Sections 6.4 and 8.6 of the paper).

### 3.6 Background questionnaire

Field, years of experience in the field, age band, whether the participant previously knew the three terms "core, resonance, projection" or Wave-Core Theory (yes/no), and whether the participant knows the other participant (yes/no). Asking the question about prior knowledge before the task would show the three terms to participants in conditions A and C. That one question is therefore asked after the task one week later and before the explanation of the purpose.

### 3.7 Sheet for one week later (M5)

The case text and numbered blank lines only. The M5 case describes a situation from fields different from the participants' fields (Section 8.4 of the paper) and is made with the same brief and the same steps (S2 to S4) as the cases of the main study.

## 4 Brief for authors of materials

The following text is given to authors of materials as it stands. It does not mention the three terms, the kinds of disagreement, the neutral three terms, the word list, or the predictions. If an author asks about the purpose, the liaison answers: "These are materials for a study of how people from different fields discuss the same situation. Anything further could affect the materials, so we will tell you after the study ends."

> **Request to write a case**
>
> Please write a text describing a situation in which people from two fields (　　　　 and 　　　　) must make a judgement about the same situation.
>
> 1. Length: 800 to 1,200 Japanese characters, or an equivalent length in the language of the study.
> 2. Do not include information that could identify real people, organisations, products, or places.
> 3. Write in three or more conflicts that can actually occur in the practice of the two fields. Write each conflict not as explanation by the narrator but as what the people in each position say or do.
> 4. For each conflict, place cues by which a reader could notice it in at least two places in the text.
> 5. On a separate sheet, list the conflicts you wrote in. For each, state "between whom", "about what", and "what is in disagreement" in one to three sentences of everyday language, and give the paragraphs where you placed the cues.
> 6. Make sure the text does not settle which position is right.
> 7. Hand over the list as a file separate from the text. The list cannot be changed after it has been handed over.

The list written by the author is the answer key. In the brief, "products, or places" in item 2, "one to three sentences" and the paragraph numbers in item 5, and item 6 are requirements added by this document that are not in Appendix C of the paper (Section 7). Each conflict is given an identifier of the form `case-number` (for example, K1-2).

## 5 Coding manual

Coders receive only the retyped and masked lists from the joint sheets, the masked and timed transcripts (for M1), the case texts, and the answer keys. They do not receive the condition, the description sheets, the recordings, or unmasked lists and transcripts. Below, the rules marked (B1) to (B5) are the rules of Appendix B of the paper; "Criterion for coincidence of gist", "When in doubt", "Times for M1", and "M5" are details added by this document.

**Retyping and masking.** The retyper retypes each line of the joint sheet exactly, including errors. `kit.py mask` then replaces every word on the word list with "〔語〕". Masking is applied by the same rule to the lists of all conditions. If a paraphrase not on the word list is found, it is added to the list, all lists already masked are masked again, and the added word and the date are recorded and reported as a deviation from the registration. Japanese masking matches substrings, so parts of words such as 結核, 中核, and 副作用 are also replaced. The retyper looks at every replaced place, restores words unrelated to the three terms and the neutral three terms, and records the restored words. The same masking is applied to the summaries (the material for M3), the M5 lists, the transcripts, and the lists given to experts and authors of materials (M4, M6). Lines whose meaning cannot be recovered after masking are kept and marked as such, not removed.

**Order of judgement.** For each line, judge in the following order and write one row in `coding.csv`.

1. (B1) Does the line refer to a specific actor or matter in the case? If not, code `not_specific`. Statements that would fit any case, such as "their positions differ" or "their ways of thinking do not match", are `not_specific`.

(B3) and (B4) are given under "Kinds" and "M6" below.

2. (B2) If it does, judge which item of the answer key it corresponds to. If the location (between whom, about what) coincides and the gist of the disagreement coincides, code `hit` and write the identifier in `key_id`. If only the location coincides, code `partial` and write the identifier. If it corresponds to nothing, code `none`.

3. (B5) If the same pair wrote the same disagreement on two lines, judge each line; the analysis counts it once. If one line corresponds to two disagreements, write two rows for that line in `coding.csv` and judge each identifier by (B2). `kit.py kappa` combines the judgements written for the same line into one category when computing agreement.

**Criterion for coincidence of gist.** The gist coincides when a third person who has read the case could recover, from the line, the "what is in disagreement" of that item of the answer key. Different wording is acceptable if recovery is possible. A line that states only one side's claim is `partial`.

**Kinds.** (B3) If a line corresponds, the kind of the disagreement is the kind assigned to that item of the answer key by the classifiers. Coders do not judge kinds. Kinds are used only for the exploration of X5.

**When in doubt.** Mark the line and still decide one way or the other. The number of marked lines is reported. The two coders do not confer.

**Agreement.** Coders use the practice case (`practice/`) to align their reading of this manual. Then, before coding the main study, the two coders judge independently the lists from the preliminary trial, and κ is computed with `kit.py kappa`. The κ compared with the registered threshold is the one from the lists of the preliminary trial, not from the practice case. For κ, `none` and `not_specific` are each one category, and `hit` and `partial` are categories per identifier. If κ is below the registered threshold, the disagreeing lines are reviewed, this manual is revised, the revision and its date are recorded, and κ is computed again on new lists. Disagreements in the main study are adjudicated by a third coder (Section 8.5 of the paper; this document requires that the third coder also not know the condition), and the two coders' judgements before adjudication are kept.

**Times for M1.** Section 8.4 of the paper states that M1 is determined from the timestamps of the transcript by coders who do not know the condition. This document adds the following details. A coder reads the masked transcript, identifies the first utterance in which content meeting the `hit` criterion of (B2) is stated for any item of the answer key, and takes as `t_first_hit_sec` the number of seconds from the start of the discussion to the start of that utterance. If the criterion is not met in one utterance and is met when a following utterance completes it, the time of the utterance at which it is met is taken. If there is no such utterance by the end of the discussion, the time is censored. The two coders determine the times independently, and a third coder adjudicates when they differ by more than the registered margin.

**M5.** The lists from one week later are retyped and masked like the lists of the main study and are judged by the same two coders with the same manual. Judgements are written in a table of the same form as `coding.csv` (file name `m5.coding.csv`, with a whole number for each participant in the `pair_id` column), and the adjudicated results are copied to `transfer.csv`.

**M6.** Lines coded `none` are given, with the condition still hidden, to the authors of materials and to experts in each field, who judge whether each is a valid disagreement in the situation. The authors of materials are still not shown the three terms at this point.

## 6 Form of the data

The coding and time data are held in four tables. Columns and values can be checked with `kit.py validate`, which chooses the kind of table by the end of the file name (`coding.csv`, `m5.coding.csv`, and so on). Templates are in `templates/`. Templates are not included for the table of participants (field, years of experience, age band, text of the comprehension check), the rating tables (the five-point rating of M3, M4, M6), or the table of kinds. Those carrying out the study define their columns in the registration document.

| Table | One row is | Columns |
|---|---|---|
| `pairs.csv` | A pair | `pair_id`, `condition` (A/B/C), `field_1`, `field_2`, `knew_terms_1`, `knew_terms_2` (0/1), `case_first`, `case_second`, `excluded` (0/1), `exclusion_reason` |
| `coding.csv` | A line of a joint sheet × coder | `pair_id`, `case_id`, `item_no`, `coder`, `judgement` (hit/partial/none/not_specific), `key_id` |
| `times.csv` | A pair × case | `pair_id`, `case_id`, `t_first_hit_sec`, `censored` (0/1), `t_individual_done_sec` |
| `transfer.csv` | A participant × a disagreement of the M5 case | `participant_id`, `pair_id`, `case_id`, `key_id`, `identified` (0/1) |

The table for the analysis of M2 is built from `pairs.csv`, the adjudicated `coding.csv`, and the answer keys. One row is a pair × case × item of the answer key; it is 1 if at least one line is `hit` for that item and 0 otherwise (primary analysis). In the sensitivity analysis `partial` also counts as 1. `t_first_hit_sec` is determined from the transcript as stated under "Times for M1" in Section 5. `t_individual_done_sec` is the time at which the later of the two participants finished the individual description (the paper does not state which is taken, so it is stated in the registration) and is used to compute M1′.

**On analysis programs.** Programs for the mixed-model analyses of Section 8.7 of the paper are not included. There are no real data on which they could be tested, and placing unverified programs here would make them indistinguishable from verified tools. Analysts are advised to write the analysis with the same program as the simulation of Section 8.8 before registration and to attach it to the registration.

## 7 Values to be fixed before registration

The values to be decided before registration. F1 to F17 follow the order of the sections of the paper; F18 to F20, which concern the appendices and additions by this document, are placed at the end. The column "Source" separates values that the paper explicitly says are to be fixed before implementation or registered (paper) from values that the paper does not explicitly say are to be fixed but that this document judges necessary for registration (kit). All are to be filled in before registration.

| No. | What is fixed | Section of the paper | Source | Example given in the paper |
|---|---|---|---|---|
| F1 | Pairs of fields (one or more) | 8.1 | Paper | Experience in nursing practice and experience in software development |
| F2 | Minimum experience in the field | 8.1 | Kit | None given (the paper requires years of experience to be recorded) |
| F3 | Number of cases, and how many are written and how many adapted from interviews | 8.2 | Kit | None given |
| F4 | Size of the preliminary trial and the criterion for removing cases (upper and lower bounds on the proportion located) | 8.2 | Kit | None given |
| F5 | Seed for the random assignment | 8.3 | Paper | None given |
| F6 | Allocation of time, including the time for the summary and for the M5 task | 8.3 | Kit | 10 minutes reading, 10 minutes individual, 20 minutes discussion. The 5 minutes for the summary and the 15 minutes for M5 are provisional values placed in the script by this document and are not in the paper |
| F7 | Whether condition D is used, and if so its sheet | 8.3 | Kit | First tier of the social-ecological systems framework |
| F8 | Physical context of M5 (same place or another) and the fields of the M5 case | 8.4 | Paper (context), kit (fields) | None given |
| F9 | Threshold for κ | 8.5 | Paper | 0.70 |
| F10 | Threshold for the intraclass correlation for M3 and M4, and the type of coefficient | 8.5 | Paper (threshold), kit (type) | None given |
| F11 | Word list (words to be replaced) | 8.5, C3 | Kit | Central axis, state, action, acting on, appearance, output, etc. |
| F12 | Equivalence bounds (odds ratios for M2 and M5; ratio of times for M1) | 8.6, 8.7 | Paper | None given |
| F13 | Method of analysis for M1 (survival analysis or linear mixed model of log time) | 8.7 | Paper | Either of the two |
| F14 | Significance level | 8.8 | Kit | 0.05 (the value used in the reference calculation of Section 8.8) |
| F15 | Sample size and the simulation procedure that determined it | 8.8 | Paper | About 192 pairs as a lower guide |
| F16 | Power calculation for the equivalence test of X3 | 8.8 | Kit | To be done separately |
| F17 | Exclusion criteria | 8.9 | Paper | Pairs that stopped part-way, pairs with missing recordings, participants who failed a check of understanding of the instructions |
| F18 | Fingerprints of case texts and answer keys | C5 | Paper | None given (can be computed with `kit.py fingerprint`) |
| F19 | Criterion for stopping | 8.9 | Kit | Burden on participants beyond what was expected |
| F20 | Margin beyond which a difference between the two coders' times for M1 goes to adjudication | 8.4 | Kit | None given |

**Points added to the paper by this document.** At the following points this document supplements what the paper leaves unspecified. Those carrying out the study decide whether to adopt each and state the decision in the registration document.

1. On the sheet for condition C, the text of the "what to write" and "notes" cells was rewritten in addition to the headings, definitions, and questions (Section 3.3).

2. The coding manual adds the examples under (B1), a criterion for coincidence of gist, the treatment of doubtful lines, the computation of κ on the lists of the preliminary trial, the treatment of a line stating only one side's claim as `partial`, the way of writing a line that corresponds to two disagreements, the determination of times for M1, and the procedure for coding M5 (Section 5).

3. The brief for authors of materials adds that products and places are not to be identifiable, that each item of the list is written in one to three sentences, that paragraph numbers of the cues are given, and that the text must not settle which position is right (Section 4).

4. The time for the summary (5 minutes) and for the M5 task (15 minutes) were placed provisionally in the script (Sections 2.5 and 2.6). The summary is written after each case. The rule that the blank field of condition A has the same area as the description fields of condition B together (Section 3) and the age band in the background questionnaire (Section 3.6) are also additions by this document.

5. The comprehension check is placed once, after the second case (Section 2.5). Section 8.3 of the paper says "after the task" without stating whether this is after each case or at the end.

6. The question about prior knowledge of the three terms is placed after the task one week later and before the explanation of the purpose (Section 3.6).

7. Masking is also applied to the summaries, the M5 lists, the transcripts, and the lists given to experts (Section 5). Section 8.5 of the paper specifies masking for the lists from the joint sheets. If the three terms remain in the summaries, the rater for M3 can learn the condition.

**Points left open by the paper, found while preparing this document.** Those carrying out the study need to settle the following in the registration document. None is an error in the paper; each is a place where the paper does not fix a value or procedure.

1. The example allocation in Section 8.3 gives "10 minutes for individual description and writing candidates", but in conditions B and C the time for reading the definitions falls within the same 10 minutes, so the effective writing time is shorter than in condition A. Decide whether to accept this as part of the design or to set a separate time for reading the definitions; if separate, decide whether condition A has a waiting period of the same length.

2. The paper gives "a check of understanding of the instructions" as an example exclusion criterion but does not give the wording of the check.

3. M1 is to be determined from the timestamps of the transcript (Section 8.4), but the judgements of Appendix B apply to written lists, and no criterion is given for judging an oral utterance as "locating" a disagreement. Section 5 of this document proposes details; points such as the treatment of content spread over several utterances need to be checked in the preliminary trial.

4. Asking about prior knowledge of the three terms before the task would show the terms to participants in conditions A and C (Section 3.6). This document asks one week later, in which case exclusion from the primary analysis is decided after the task; if exclusion at recruitment is preferred, its wording must not show the terms.

5. Because each pair works on two cases, experience with the first carries over to the second. Conditions are assigned between pairs, so the comparison of conditions is preserved, but decide whether the order of cases enters the model.

6. Section 2.5 of the paper defines "locating a disagreement" as stating its existence, its kind, and the actors involved, whereas the judgements of Appendix B (B1, B2) do not require the kind to be stated. This document follows Appendix B and does not require the kind, because requiring it would disadvantage conditions A and C, whose participants are not told the four kinds. State this treatment in the registration document.

7. The comprehension check is given only in conditions B and C, so the amount of work differs from condition A. Decide whether condition A is given another task of the same length.

8. If the purpose is explained to each pair immediately after its task one week later, the content may reach people who have yet to take part. Decide whether to give the explanation to all participants together after the whole study has ended.

## 8 Supporting programs

`tools/kit.py` runs with the Python standard library only.

```
python3 tools/kit.py assign --pairs 216 --cases K1 K2 K3 K4 --seed 20270101 --out assignment.csv
python3 tools/kit.py screen case_K1.txt --lang en
python3 tools/kit.py mask joint_list.txt --lang en > joint_list_masked.txt
python3 tools/kit.py kappa coding.csv --coders c1 c2
python3 tools/kit.py validate pairs.csv coding.csv times.csv transfer.csv
python3 tools/kit.py fingerprint case_K1.txt key_K1.txt
cd tools && python3 -m unittest
```

`assign` balances conditions within blocks of three pairs and, within each condition, cycles through the ordered pairs of cases. When the number of pairs is a multiple of the number of conditions times the number of ordered pairs of cases, condition × case × position is exactly balanced; otherwise the balance is approximate. The 216 pairs of the example are a multiple of 36, the product of three conditions and twelve ordered pairs of four cases. The lower guide of about 192 pairs in Section 8.8 of the paper is not a multiple of 36, so with 192 pairs the balance is approximate. `assign` handles conditions A, B, and C only; it does not handle condition D or stratification by pair of fields. Because the block size is fixed at three pairs, the last assignment in each block is predictable. The assignment table is not given to the administrator in advance; the liaison tells the administrator the condition pair by pair. `screen` lists words of the word list found in a case text and exits with status 1 if any are found. In Japanese it matches substrings, so it also reports words such as 核家族 for 核; in English it matches whole words, so inflected forms not on the list are not found; inflected forms are added to the word list. Whether a reported word is paraphrased is decided by the screener, and the decision is recorded.

## 9 Declarations

The author is the originator of Wave-Core Theory and is preparing a book about it. No funding has been received. A conversational AI (Claude) was used in preparing this document and the programs. The procedures have not been tried with human participants; carrying them out requires ethical review by the institution concerned and written consent from participants (Section 8.10 of the paper). Documents are provided under CC BY 4.0 and programs under the MIT License. Corrections, proposals of better procedures, and results of trying the kit are welcome.
