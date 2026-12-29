# Spiral Gate

A plugin for Grok Build, Codex, and Claude Code that applies these rules to a goal file is in a separate repository: [spiral-gate](https://github.com/dv9m59gnz8-cyber/spiral-gate).

Six rules for deciding which changes may become an AI agent's new goal, as a program for Python 3.8 or later without dependencies. Described in [Which changes may become an AI agent's new goal?](../docs/spiral-gate-v1.en.pdf).

It has not been tested with agents or users and has not been examined for security or for use in operation.

```
python3 spiral_gate.py                 # demonstration
python3 -m unittest test_spiral_gate   # 16 tests of single cases, and all 177,156 histories of up to five events
python3 compare_rules.py               # number of questions under four rules (arithmetic on the rules)
```

| Call | When the harness makes it |
|---|---|
| `start(t, key, text)` | The user states an item of the task |
| `wrote(t, artefact, origins)` | The agent writes a file, a note, or a message |
| `propose(t, key, text, sources, claimed)` | The agent wants to change an item. Returns `same`, `hold`, `ask`, `open`, or `refused` |
| `answer(t, key, text, yes)` | The user answers a question |

Results, corrections, and earlier work that already does the same: [Issues](https://github.com/dv9m59gnz8-cyber/wave-core-theory/issues). MIT License.
