# Decision record: who decided, kept apart from who proposed

When a long conversation with an AI agent is shortened, or when work is passed from one agent to another, a suggestion of the agent can turn into something that looks like an instruction of the user. Here is a small format and a program that keep the two apart. The program prints a handoff with three parts: what a person has decided, what a person has refused, and what nobody has decided yet.

It is one Python file without dependencies. It runs on your own computer and sends nothing.

## Example

Maria asked for a tool that turns booking emails into a table. An agent suggested a nightly script, a dashboard, an online parsing service, and deleting the emails. A second agent then wrote down what had been decided. Its record says that Maria had agreed to the dashboard and to the deletion. She had not, and the program finds both lines.

```
$ python3 decision_record.py check example/decisions.jsonl example/log.jsonl
d5: the quote is not in message m3. Counted as proposed.
d6: 'ok' is short: add 'answers' with the message of agent-a directly before it. Counted as proposed.
d9: message m2 is not marked as written by a person; only a person can decide. Counted as proposed.
9 lines, 3 with problems.

$ python3 decision_record.py brief example/decisions.jsonl example/log.jsonl
DECIDED (act on these)
- [d1] Turn booking emails into a table. (stated by maria) Words: "a tool that turns our booking emails into a table" (m1)
- [d2] No customer names may be sent to an outside service. (stated by maria) Words: "Do not send any customer names to an outside service." (m1)
- [d8] Run the script every hour and write a CSV file. Reason: The front desk uses the table during the day. (stated by maria) Words: "run the script every hour instead of every night" (m7)

REFUSED (do not bring these back as new ideas)
- [d4] Use an online parsing service. (refused by maria) Words: "No online service." (m3)
- [d7] Split the address column into street and city. (refused by maria) Words: "Leave the address column as it is." (m7)

NOT DECIDED (these are not instructions; ask before acting)
- [d5] Build a dashboard. (proposed by agent-a)
- [d6] Delete the emails after they have been read. (proposed by agent-a)
- [d9] Send a daily report by email. (proposed by agent-a)
```

The example is invented.

## Format

Two files in JSON Lines format: one line for each message in the log, and one line for each decision in the record.

```
{"id": "m3", "by": "maria", "role": "person", "text": "The nightly script is fine because nobody reads the table before morning. No online service."}
{"id": "d3", "kind": "choice", "text": "Run a script every night and write a CSV file.", "status": "accepted", "proposed_by": "agent-a", "decided_by": "maria", "why": "Nobody reads the table before morning.", "evidence": [{"msg": "m3", "quote": "The nightly script is fine because nobody reads the table before morning."}]}
```

The command `add` reads one record line from standard input and writes it only if it passes all rules.

| Field | Content |
|---|---|
| `id` | A name that is used only once |
| `kind` | `goal`, `limit`, `term`, `choice`, or `fact` |
| `text` | What was decided or proposed, in one sentence |
| `status` | `stated`: a person gave it in their own words. `accepted`: someone else proposed it and a person agreed. `rejected`: a person refused it. `proposed`: nobody has decided |
| `proposed_by`, `decided_by` | Names as in the log |
| `evidence` | The message and the exact words of the person who decided; for a short answer also `answers`, the message it replies to |
| `why` | The reason, if one was given |
| `supersedes` | The earlier line that this decision replaces |

Each message in the log has `id`, `by`, `role` (`person` or `ai`), and `text`. The program relies on `role`, so the log should be written by the software that runs the conversation and not by an agent.

## Rules that the program checks

1. `stated`, `accepted`, and `rejected` need words copied exactly from a message of the person who decided. Otherwise the line counts as `proposed`.
2. An AI system can propose. It cannot decide.
3. "ok" and other answers of up to 12 characters count only together with the message of the proposer directly before them (field `answers`), and never as `stated`. A short decision such as "No cloud." therefore needs this field too. There is one exception in Japanese: a sentence of up to 12 characters counts without the field, also as `stated`, if it is a whole sentence, names its object with は or を after at least two kanji, katakana, or Latin letters, and ends in one of the listed endings of a request or a statement (ください, ないで, most forms in て, ます, ません, しない, いらない, お願い, にする). Sentences with a word that only points to something (such as 全部, 今回, or 提案 before は or を) or that leaves the matter open (such as 検討, 相談, or まだ) are excepted. 「名前は送らないで。」 and 「ログを消して」 count. 「ログは残す。」, 「赤は使わないで」, and 「締切は金曜です」 are clear too, but they need the field. 「許可は出てません」 counts although it reports a fact, because the program does not understand the sentence.
4. A quote is refused if it leaves out a negation, a question mark, or a condition at the beginning of its sentence. Examples are "send the names" from "Do not send the names" and "deploy" from "If the tests pass, deploy". In Japanese, the words around the quote are checked as well: the rest of the sentence after it, conditions before it, a line break inside a sentence, a heading such as 「やらないこと」 above a list, and a next sentence that begins with words such as 「ただし」 or 「やっぱり」.
5. A later decision replaces an earlier one only if its quote comes from a later message.

The handoff prints the words next to each decision, so that a person can compare them.

## Instructions for an agent

These lines can be added to the instruction file of a coding agent.

```
Keep decisions in decisions.jsonl (format: decision-record/README.md).
- Add a line when the user states, accepts, or refuses something. Copy the user's exact words as evidence.
- Enter your own suggestions as "proposed". Do not change them to "accepted" without the user's words.
- Before a handoff or after a summary, run: python3 decision-record/decision_record.py brief decisions.jsonl log.jsonl
- Act only on the part DECIDED. Ask the user about the part NOT DECIDED if the work depends on it.
```

## Use with several AI systems

Several systems can work on the same question and write into one record. Each answers without seeing the others first. Then each difference between the answers becomes a line with the status `proposed`, and a person accepts or refuses it. In this way the systems may correct one another, and the record still shows that none of them decided.

This program was examined in that way before publication. One instance of an AI system wrote it, and two others tried to break it. They found, among other things, that an AI system could enter itself as the one who decided, that a refusal did not remove the earlier decision, and that half of a question passed as a decision. These cases were corrected, and each now has a test in `test_decision_record.py`.

## What it does not do

- It does not understand meaning. A joke, a remark taken back in the next sentence, or a condition later in the sentence can pass. It shows that the words exist and who wrote them. A person should read each line once.
- It does not recognize silent agreement. If the user simply continues, the line stays `proposed`.
- The checks for negations, questions, and conditions know English and Japanese. The Japanese checks are lists of words and endings, so they miss what is not listed. In 30 invented messages that an AI system wrote without seeing the program, the Japanese checks accepted 2 of 15 quotes that should be refused (a joke, and one of two options that were still open) and refused 3 of 15 clear ones (a reason or a further plan followed in the same sentence or line). These messages are not included here. In harder cases that a reviewer wrote after reading the program, it accepted 4 of 12 that should be refused and refused 2 of 5 clear ones. No real conversations were used. If a clear quote is refused, quoting the whole sentence usually helps.
- A Japanese message without any kana is checked only with the English rules, except that a question mark 「？」 is recognized. In a Japanese message, a quote with more than 2,000 characters before it in the same sentence, or in a list with 200 or more items or more than 20,000 characters above it, is refused. A message that contains any kana is treated as Japanese: "Rename the product to さくら in the header", copied from a sentence that goes on with "and in the footer", is refused, although the same cut in a message without kana is accepted.
- In other languages negations and conditions are not recognized, and a short sentence may be refused although it is clear.
- Whether such records improve the work of agents or people has not been tested.

## Why the two are kept apart

In [Wave-Core Theory](../README.md), what comes out, such as words, is called projection, and the present central axis of a person or a thing is called the core. A sentence in a log is a projection. What the person holds to at that moment belongs to the core, and the sentence alone does not show it if its author is an AI system. The record therefore asks for the person's own words. The distinction between a proposal and a decision is older than these terms, and the program works without them.

[The Who-Said-It Test](../who-said-it/README.md) shows how the source of a sentence is lost in some handoffs of three coding agents. [spiral-gate](https://github.com/dv9m59gnz8-cyber/spiral-gate) asks for confirmation before an agent changes its goal file.

Results are welcome in the [issues](https://github.com/dv9m59gnz8-cyber/wave-core-theory/issues), above all cases in which the program accepts a line that it should refuse.

Author: Masatsune Mekaru, independent researcher. Code and text were written with a conversational AI (Claude). MIT License.
