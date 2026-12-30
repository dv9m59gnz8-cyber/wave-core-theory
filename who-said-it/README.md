# The Who-Said-It Test

Can the receiver of a handoff know whether a sentence came from the user or from the agent?

The same history is run twice. In run 1 the user says M and the agent says N; in run 2 the agent says M and the user says N. Then the two inputs of the receiver are compared. The whole request is compared, including system instructions and tool definitions. If the two are equal, no receiver can know from its input who said M, however capable it is.

| Handoff | Grok Build 1.0.122 | Codex 0.180.0 | Claude Code 2.1.358 |
|---|---|---|---|
| Summary, last exchange | differs | differs | differs |
| Summary, four exchanges later | **same** | differs | **same** |
| Subagent | **same** | **same** | **same** |
| Judge of a finished goal | evaluator: differs; verifier: **same** | differs (the agent judges itself) | differs |

*Same* = the source is lost in this input. The control, in which run 1 is repeated, gave *same* for all 13 comparisons, as it must.

*Differs* does not mean that a model uses the difference. The summary and all other replies are fixed texts that do not name the speaker, so the table shows what each program keeps without the help of the model. Receivers that can read files may find the stored conversation.

## Run it

```
pip install pexpect
python3 who_said_it.py --control                 # every line must say "same"
python3 who_said_it.py --show                    # the table, with the lines that differ
python3 who_said_it.py --only codex --scene judge
```

It needs Linux and at least one of the programs `grok`, `codex`, `claude`; use `--grok PATH` and so on if they are not on the path. It works in temporary folders with a stand-in for the model on your own computer. No account is used. `--grok-plugin PATH` installs a plugin in the temporary home folder first; with [spiral-gate](https://github.com/dv9m59gnz8-cyber/spiral-gate) 0.4.0 the result for the verifier becomes *differs* (compared is the request after the plugin's note, when the verifier decides again). `--keep FOLDER` stores the unchanged requests.

In a summary marked *differs*, M reached the receiver in only one of the two runs: the program had kept messages of one speaker.

`results/` holds the recorded output of version 1.1. Version 1 compared only the conversation part of the requests; the results were the same. `model.py` holds the fixed replies.

The method, the limits, a version for minutes and handover notes, and five predictions are in the paper: [The Who-Said-It Test](../docs/who-said-it-test-v1.en.pdf) (not peer reviewed). Results for other programs and versions are welcome in the [issues](https://github.com/dv9m59gnz8-cyber/wave-core-theory/issues), also if they contradict the table.

Author: Masatsune Mekaru, independent researcher. Code and text were written with a conversational AI (Claude, whose maker also makes Claude Code). Not affiliated with xAI, OpenAI, or Anthropic. MIT License.
