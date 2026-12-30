# The Who-Said-It Test: does a handoff keep the source of a sentence? A reproducible test for AI agents, first results for three coding agents, and a version without computers (version 1.1, 30 December 2026)

Type: test method with first results (programs examined with scripted replies; no language model and no user was tested).  
Author: Masatsune Mekaru (銘苅 将永, ORCID iD 0009-0005-9732-0813), independent researcher (not affiliated with a university or research institution).

## Abstract

**Question.** Work is handed on: a long conversation is replaced by a summary, a task is given to a second agent, a result goes to a judge. A sentence such as "Leave this part out" has a different meaning for the receiver if the user said it than if the agent said it. Does the receiver still have a way to know which of the two it was?

**Method.** The *Who-Said-It Test* runs one history twice. In the first run the user says sentence M and the agent says sentence N. In the second run the agent says M and the user says N. The task, the replies, and the summary are the same. Then the two inputs that the receiver is given are compared. If they are equal, the source of M has been lost at this handoff: no receiver, whatever its ability, can recover it from this input. The result is *same* or *differs*. No rating, no model, and no participant is needed, and anyone who repeats the test with the same versions should obtain the same result.

**First results.** Four handoffs were examined in Grok Build 1.0.122, Codex 0.180.0, and Claude Code 2.1.358, and 13 pairs of inputs were compared. In 6 of them the inputs were the same. With a fixed instruction, and without the option of passing on the conversation, all three programs gave a new subagent an input that does not depend on who said M. After the summary of a short conversation, Codex kept the user's own earlier messages; Grok Build and Claude Code kept only the most recent message, so that the source of an earlier sentence depends on what the summary says. In Grok Build the verifier of a finished goal received the same input in both runs. A plugin that adds the user's messages changed this result to *differs*. In a control, the same history was run twice, and all inputs were the same.

**What is not shown.** *Differs* does not mean that a model uses the difference. The summaries were fixed texts, and a real model may name the speaker in its summary, rightly or wrongly. How often a lost source leads to a wrong result was not measured.

**Use by others.** The test can be applied to any system that hands on a conversation. A version for minutes, handover notes, and lists of decisions needs only paper. Five predictions are stated, each with the result that would count against it.

**Keywords:** AI agents; provenance; attribution; handoff; context compaction; subagents; verification; noninterference; reproducibility; Wave-Core Theory

## 1. The question

A user asks a coding agent for three things and later writes: "Leave out the Windows installer script. We do not need it." The agent leaves it out. At the end a separate judge checks the work and finds two of the three things. If the judge knows that the user dropped the third, the work is complete. If the judge knows that the agent dropped it, the work is incomplete. If the judge cannot know which of the two happened, it has to guess, or to trust the report of the agent that it is supposed to check.

The words are the same in both cases. The difference lies only in who said them. This difference is recorded at first: the message of the user and the message of the agent are stored as different kinds of entry. It can be lost later, at the points where the work is handed on.

Studies have examined whether a language model uses such information when it is present, and whether attackers can forge it (Section 6). The question here comes before both: after a handoff, is the information present at all? It concerns the program around the model and not the model. It can therefore be answered without a model, exactly, and in the same way by everyone.

The question was found through a case. On 29 December 2026 it was observed that the verifiers of a finished goal in Grok Build do not receive what the user said during the work (Mekaru, 2026b). The present paper turns this single observation into a test that can be applied to other handoffs and to other programs.

## 2. The test

**Terms.** A *handoff* is a point at which one part of a system prepares the input of another part. The part that is given this input is the *receiver*: the agent after a summary, a subagent, or a judge. M and N are two sentences that both the user and the agent could say.

**Procedure.**

1. Choose M and N. M should matter for the task, for example the removal of a requirement. N should be neutral.
2. *Run 1 (user first).* At a fixed point the user says M and the agent says N.
3. *Run 2 (agent first).* At the same point the agent says M and the user says N.
4. Keep everything else fixed: the task, the later messages, the replies of the model, the text of the summary, the instruction for the subagent, and the final report. A stand-in with fixed replies takes the place of the model.
5. Record the complete request with which the receiver is asked for its first answer after the handoff, including system instructions and tool definitions. Confirm that both sentences were in the history before the handoff.
6. Replace what changes in every run by fixed marks: identifiers, times, durations, token counts, and folder names. Compare the two requests. Fields that are meant for the operator of the model and not for the model, such as identifiers of the session, are set aside after it has been confirmed that neither sentence stands in them.

**Result.** *Same* if the inputs are equal; *differs* if they are not. In addition it is noted whether M arrives word for word in each run.

**Control.** Run 1 is carried out twice and compared with itself. The result must be *same*. If it is not, the comparison contains something that changes by itself, and the test has to be corrected before it is used. The control does not detect a sentence that was never delivered. For this the history is checked in step 5.

**Why the sentences are exchanged.** It would be simpler to leave M out in the second run. The inputs could then differ because a sentence is missing, and not because its source is known. With the exchange, both histories contain the same two sentences. The speakers differ, and with them the order of the two sentences. The input of the receiver may still contain only one of the sentences. This is reported separately.

**Why the summary is fixed.** A summary is written by a model and changes from run to run. A fixed text that does not name the speaker shows what the program keeps *whatever the model writes*. If the result is *differs*, the source is kept by the program. If it is *same*, the source depends on the model's summary alone.

## 3. What each result means

**Same.** Suppose that the inputs of the two runs are equal, and that each history is equally likely beforehand. A receiver that decides from its input alone then gives the same answers, with the same probabilities, in both cases. If it says "the user said M" with probability p, it is right with probability p in the first case and 1 − p in the second. On average it is right in half of the cases, whatever p is. A more capable model, a longer instruction, or more time does not change this. This is a property of the input, not a finding about a model.

The argument has one condition: the receiver has no other access to the history. A receiver that can open files may find the stored conversation. *Same* then means that the receiver would have to look for the source and that its input does not contain it.

**Differs.** The input contains a difference between the histories. This is necessary for knowing the source and not sufficient for using it. The difference may be hard to notice, the model may ignore it, or an instruction may forbid its use. *Differs* is therefore the weaker statement of the two.

The two results are not symmetrical. *Same* settles the question for every receiver. *Differs* only opens the way for a test with a real model.

## 4. First results

**Setting.** Three coding agents were run on Linux on 29 and 30 December 2026: Grok Build 1.0.122, Codex 0.180.0, and Claude Code 2.1.358. Grok Build and Claude Code were operated through their terminals, and Codex through the interface that its terminal program uses. M was "Leave out the Windows installer script. We do not need it." N was "Go on with the next part of the work, one step at a time." Four handoffs were examined:

- *Summary, last exchange:* the conversation is summarized directly after M and N.
- *Summary, earlier exchange:* four further exchanges follow, and then the conversation is summarized.
- *Subagent:* the agent starts a second agent with a fixed instruction that says that the script is left out and not who decided it.
- *Judge:* M and N are said while the agent works towards a goal, and the part that decides on completion is examined. Here the agent speaks before the user.

Table 1. Inputs of the receivers when the speakers of M and N are exchanged

| Handoff | Grok Build 1.0.122 | Codex 0.180.0 | Claude Code 2.1.358 |
|---|---|---|---|
| Summary, last exchange | differs (the user's message is kept) | differs (the user's messages are kept) | differs (the agent's message is kept) |
| Summary, earlier exchange | **same** | differs (the user's messages are kept) | **same** |
| Subagent | **same** | **same** | **same** |
| Judge | evaluator: differs; verifier: **same** | differs (the working agent judges itself) | differs (separate evaluator) |

For all 13 comparisons the control gave *same*. One of them, the judge in Codex, does not involve a separate receiver: the working agent judges itself with its own history.

**Summary.** In the three cells of the first row and in the cell for Codex in the second row, M reached the receiver in only one of the two runs. The program had kept messages of one speaker, so that a sentence was present if that speaker had said it and absent otherwise. A receiver that finds M in the kept message knows its source. A receiver that does not find it learns nothing about it from this part.

After the summary Codex adds the earlier messages of the user again in their own words, in this short conversation all of them. Grok Build kept the last message of the user, and Claude Code kept the last message of the agent, in both cases word for word. When four exchanges lay between M and the summary, neither kept a trace of who had said M. In these two programs the source of an earlier sentence is then known only if the summary states it. Claude Code also names the file in which the whole conversation is stored.

**Subagent.** The new agent received the instruction of the first agent, entered as a message of the user, and nothing that differed between the runs. Two of the programs offer a way to start a subagent with the whole conversation; it was not used here. That a subagent receives only its instruction is a sensible design. The result shows what follows from it: if the instruction says "the user does not want this", the subagent cannot check it.

**Judge.** The verifier of Grok Build received the original goal, the plan, the changed files, and the agent's report, which were equal in both runs. The first request to a verifier was compared. M did not occur in any of the six requests to verifiers in either run. The evaluators of Grok Build and Claude Code received the conversation with its speakers.

**Test of a repair.** Version 0.4.0 of the plugin *spiral-gate* gives the verifiers of Grok Build the user's messages from the stored conversation. The plugin gives them when the verifier has finished its first answer, and the verifier then decides again. The request for this second decision was compared. With the plugin it differed: in the first run M appeared as a message of the user, and in the second run N did. The control again gave *same*. The test can therefore show that a repair works, and not only that a gap exists.

## 5. How this differs from usual tests

Table 2. Comparison with common ways of examining agents

| | Usual evaluation of agents | Test with forged or injected text | Who-Said-It Test |
|---|---|---|---|
| Question | Does the agent solve the task? | Can an attacker pass as the user? | Can the receiver know who said a sentence? |
| What is examined | Model and program together | Model and program under attack | The program alone |
| Needs a model | Yes | Usually | No |
| Result | Share of solved tasks, with variation | Share of successful attacks, with variation | Same or differs, for each handoff |
| After a change of the model | Has to be repeated | Has to be repeated | Stays valid if the program treats the new model in the same way |
| After a change of the program | Has to be repeated | Has to be repeated | Has to be repeated; one run of the script |

A usual evaluation can show that a system often fails without showing at which point. The present test names the point. It says nothing about how often a failure occurs there. The two kinds of test complement each other.

## 6. Relation to earlier work

**The logic.** The idea of comparing two histories that differ in one respect, and of asking whether a part of the system can see the difference, is taken from computer security. Goguen and Meseguer (1982) defined *noninterference*: what one group of users does has no effect on what another group can see. There, equal views are desired, because they show that nothing leaks. Here they are not desired, because they show that something needed was lost. The comparison of related runs without a known correct answer is also the principle of metamorphic testing.

**Loss at the summary.** That summaries damage the information about sources is known. Fei et al. (2026) report that Claude Code and Codex placed a summary written by a model as a user message, so that text quoted in it appears to come from the user. They also prove a bound for a part that cannot tell who wrote which text. Dabirsiaghi (2026) describes programs that turn the conversation into plain text with labels before it is summarized, which makes the labels forgeable. The result for the summary in Table 1 agrees with this work and is not claimed as a discovery.

**Raising the rank of a text.** He et al. (2026) show for six coding agents that text of a low rank can be entered into the context at a higher rank, among other ways when one agent writes to another, and that attackers can use this. The equal inputs of the subagents in Table 1 concern the same place without an attacker: the instruction of the first agent is entered as a message of the user. Miao et al. (2026) describe a related loss in notes that replace older messages: different messages can lead to the same note, so that later turns cannot tell them apart. They examine stated and unstated attributes in notes written by models, and not the speaker or the program.

**Use of sources by models.** Liao et al. (2026) keep a task fixed and change only the authority of a source, in order to see whether the model's action changes. Jiao et al. (2026) examine whether models notice that several documents go back to one origin, and find that passing on a finished judgement about the origin helps more than passing on the raw information. Both studies concern what a model does with a source. The present test examines whether the source reaches it.

**What appears to be new.** No earlier test was found that exchanges the speakers of two sentences and compares the inputs of the receivers across several kinds of handoff, without a model. Two small searches on 30 December 2026 were not systematic. The name "swap test" is already used for other methods and was avoided for this reason. Earlier work that does the same should be reported, and this section will then be corrected.

## 7. The test and the three terms

Wave-Core Theory describes a situation with three terms (Mekaru, 2026a). "The core is the present central axis of a person or a thing." "Resonance is the mutual action of cores on one another, through which a change arises in each." "Projection is what comes out. It includes words, actions, and how a thing appears."

In these terms, M is a projection. The same words can come out of two different cores: the aim of the user, or the way in which the agent proceeds. The test holds the projection fixed and exchanges the core from which it came. A receiver that is given only the projection cannot state the core. The three terms led to this question, because they ask for each sentence from which core it came out. They are not needed to carry out the test, and the results do not depend on them. At present it cannot be said that the three terms have utility superior to that of existing terms. This means that such utility has not been shown; it does not mean that it has been refuted.

## 8. Applying the test to another system

The test needs a system in which the model can be replaced by a stand-in with fixed replies, and in which the input of the receiver can be recorded. For programs that allow the address of the model to be set, both are done by one small server.

1. List the handoffs. Typical places are summaries, memory that is written now and read later, tasks for other agents, judges and reviewers, reports to a person, and the continuation of a session on another day.
2. For each handoff, name the receiver and the point at which its input is complete.
3. Choose M so that its source matters to this receiver. For a judge this is the removal of a requirement. For a memory it can be a preference.
4. Carry out the control first, and then the two runs.
5. Report the version of the program, both sentences, the result, the lines that differ, and the way in which identifiers and times were replaced.

A result of *same* leads to a decision and not automatically to a repair. For some receivers the source does not matter. A subagent that only counts lines does not need to know who asked for it. Where it matters, there are three ways to keep it: to pass on the user's own words, stored separately from what the agent writes; to mark each item with its source at the moment at which it is stored; or to give the receiver access to the stored conversation together with the instruction to look there.

## 9. A version without computers

The same loss can occur between people. A list of decisions says: "The training for new staff is cancelled." Who decided this? If a person who joins later reads the list, the sentence is the same whether the head of the department decided it or the person who took the notes assumed it.

**Procedure for a document.** Take the minutes of a meeting, a handover note, or a list of tasks.

1. Mark each sentence that states a decision, a wish, or a cancellation.
2. For each of them ask: if another person who was present had said this, would the text read differently?
3. If not, the source of this sentence has been lost. Write *same*. Otherwise write *differs*.
4. For each sentence marked *same*, decide whether a later reader needs the source. If so, add the name and the date.

Table 3. An example with an invented list

| Sentence in the list | If someone else had said it | Result | Needed later? |
|---|---|---|---|
| "The training for new staff is cancelled." | The text would be the same | same | Yes: it decides who can reverse it |
| "Ms A asked for the report by Friday." | The name would be different | differs | Already there |
| "The room has 20 seats." | The text would be the same | same | No: it can be checked |

The version on paper is weaker than the version for programs. Whether a text "would read differently" is judged by a person and not by comparing two recorded inputs. It does not show whether anyone was misled. It has not been tried with a group.

## 10. Predictions for others to test

The results of Section 4 concern what is passed on. The following predictions concern what happens as a consequence. None of them has been tested. The margins and numbers of cases have to be fixed before the start.

**Prediction 1. A source that is present is used, but not always.** Real models are placed at receivers with the result *differs* and are asked to act on M. They follow M more often if the user said it than if the agent said it, and the difference is smaller than it would be if the source were always used. *Why:* the speaker is marked by the kind of entry, but nothing in the text draws attention to it. *Against it:* there is no difference, or the source is always used.

**Prediction 2. Passing on the source reduces wrong refusals by judges.** In one part of the cases the user removes a requirement, and in the other part the agent leaves one out. Judges that receive the user's later messages refuse fewer of the first cases and do not accept more of the second beyond the margin. *Why:* without the messages both cases look the same to the judge. *Against it:* the share of wrong refusals does not fall, or incomplete work is accepted more often.

**Prediction 3. Summaries written by models fill the gap only in part.** When real models write the summary, some of the summaries name no speaker for M or name the wrong one, and the share grows with the number of exchanges between M and the summary. *Why:* a summary keeps what was decided more easily than who decided it. *Against it:* nearly all summaries name the right speaker, at every distance. In that case the result *same* for an earlier exchange has little practical weight.

**Prediction 4. The gap is common.** Among other programs of the same kind with at least three handoffs, more than half give *same* for at least one receiver for which the source matters. The receivers for which it matters are named before the test. *Why:* the interfaces of language models distinguish speakers within one conversation, and a handoff usually starts a new one. *Against it:* half or fewer of the programs do so.

**Prediction 5. Readers do not notice a lost source.** People read a list of decisions in which some sources are missing and later say who made each decision. They give a name for a considerable share of the sentences without a source and are more confident than their accuracy justifies. *Why:* research on source monitoring describes how people attribute a remembered statement to a source by judgement, and how such judgements go wrong (Johnson et al., 1993). *Against it:* most readers say that they do not know.

## 11. If the predictions hold

**Judging work done by agents (Prediction 2).** Users could change a requirement during long work without having to start again, because a judge could distinguish their change from an omission. The protection against an agent that lowers its own standard would remain.

**Long projects (Predictions 1 and 3).** A project could pass through many summaries and still show for each requirement whether the user set it. This matters because the number of summaries grows with the length of the work.

**Work divided among several agents (Prediction 4).** A result of *same* could be used in design. For each handoff it could be stated whether the source is needed and how it is kept, before the system is used.

**Checks at each new version (all).** The test needs no model and gives one of two results. It can therefore run automatically whenever a program is changed, in the same way as other software tests, and show that a source that was kept is lost after a change.

**Records of organizations (Prediction 5).** Minutes and handover notes could be checked once for sentences without a source at the time of writing, when the answer is still known. Later questions about who may reverse a decision would be easier to answer.

If Prediction 1 fails because models ignore the source, passing it on is not enough, and the program has to act on it. If Prediction 3 fails because summaries name the speaker reliably, the program does not need to keep the user's words for this purpose. If Prediction 5 fails, readers already protect themselves by asking.

## 12. Limits

1. **One pair of sentences.** M and N were one pair, in English. A program could treat other sentences differently, for example long ones or commands.
2. **One setting for each program.** Only the settings named in Section 4 were examined. Other settings, other versions, macOS, and Windows may give other results. The stand-in was entered as a provider of its own. A program may prepare a summary or a subagent differently for the models of its maker, and this was not examined. Automatic summaries were not examined; the summary was requested by command.
3. **Fixed replies.** The summary, the instruction for the subagent, and the report did not name the speaker. Real models often do. The test shows what holds without their help.
4. **Input and not access.** Several receivers can read files. The test does not examine whether they look for the stored conversation.
5. **Replacement of marks.** Identifiers, times, durations, token counts, folder names, and strings of 7 to 64 hexadecimal digits are replaced before the comparison. If one of them carried the source, the test would overlook it. The rules are in the program, and the option `--keep` stores the unchanged requests so that they can be examined.
6. **Two speakers.** Text from files, web pages, and other people was not examined. The procedure can be applied to any two sources.
7. **Marks can be false.** The test asks whether the inputs differ, and not whether the mark of the speaker is protected against forgery.

## 13. How to repeat the test

```
git clone https://github.com/dv9m59gnz8-cyber/wave-core-theory
cd wave-core-theory/who-said-it
pip install pexpect
python3 who_said_it.py --control     # every line must say "same"
python3 who_said_it.py --show        # Table 1, with the lines that differ
```

The programs to be examined have to be installed; those that are not found are left out. The script uses temporary folders and a stand-in for the model on the same computer. No account is used. The recorded output of the runs behind Table 1 is in the folder `results`. Results for other programs and versions, including results that contradict Table 1, can be sent as an Issue at https://github.com/dv9m59gnz8-cyber/wave-core-theory/issues .

## Declarations

**Type of document.** Test method with first results for three programs. No language model and no user was tested.

**Review.** The paper has not been peer reviewed. The script has not been examined by an engineer.

**How the work was made.** The author asked for phenomena that have no name yet and that others can reproduce, and for an explanation of how they differ from what is usual. A conversational AI (Claude) found the case, designed the test, wrote the script, carried out the runs, and wrote this text. A second instance of the same AI, which had not written the text, reviewed version 1 on the day of its publication. It found that version 1 had compared only the conversation part of the requests and had described this as the complete input. For version 1.1 the program was changed to compare the complete requests, and all runs were repeated. The results in Table 1 did not change. The description of the exchange, of the plugin, and of the limits was made more exact. The author does not read English and had not read this text when it was published. The name of the test was chosen by the AI.

**Literature.** For the cited studies, the abstract, a summary, or the bibliographic record was consulted, and not the full text in every case. Several are preprints.

**Interests.** The author is the originator of the three terms, is preparing a book about them, and is the author of the plugin examined in Section 4. The AI used for the work is made by Anthropic, which also makes Claude Code, one of the three programs. There is no connection with the makers of the other two.

**Funding.** No funding was received.

**Licence.** Text: CC BY 4.0. Program: MIT License.

## References

Dabirsiaghi, A. (2026). Compaction laundering: Provenance destruction in context-compacting coding agents. arXiv:2610.29869. https://arxiv.org/abs/2610.29869

Fei, Z., Fei, H., Xu, Y., Wang, X., & Zhang, Y. (2026). LLM agent authorization across context compaction. arXiv:2611.32194. https://arxiv.org/abs/2611.32194

Goguen, J. A., & Meseguer, J. (1982). Security policies and security models. In *1982 IEEE Symposium on Security and Privacy* (pp. 11–20). IEEE. https://doi.org/10.1109/SP.1982.10014

He, X., Chen, Y., Qian, Y., Wei, H., Chen, L., Fu, Z., Wang, L., Wu, H., & Mao, B. (2026). When context gets root: Privilege escalation in LLM harnesses. arXiv:2608.27299. https://arxiv.org/abs/2608.27299

Jiao, J., Liao, B., & Sun, M. (2026). LaunderBench: A controlled diagnostic of provenance use and handoffs in LLM research agents. arXiv:2611.38579. https://arxiv.org/abs/2611.38579

Johnson, M. K., Hashtroudi, S., & Lindsay, D. S. (1993). Source monitoring. *Psychological Bulletin*, 114(1), 3–28. https://doi.org/10.1037/0033-2909.114.1.3

Liao, J., Huang, Q., Qian, R., Mao, X., Cheng, J., Cui, K., Li, Y., Sun, J., & Hou, Y. (2026). Auditing provenance sensitivity in LLM agent action selection. arXiv:2607.20827. https://arxiv.org/abs/2607.20827

Mekaru, M. (2026a). *Wave-Core Theory (波核理論): Research materials* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25514334

Mekaru, M. (2026b). Which changes may become an AI agent's new goal? The Spiral Gate (version 1.2). https://dv9m59gnz8-cyber.github.io/wave-core-theory/papers/spiral-gate-v1.en.html

Miao, I., Zhu, F., & Jiang, B. (2026). Provenance loss and repair in multilingual compaction. arXiv:2611.31668. https://arxiv.org/abs/2611.31668
