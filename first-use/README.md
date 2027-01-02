# Who used each word first: you, or the AI?

`first_use.py` reads the export file of your ChatGPT history and counts who used each word first. It then compares the result with what you would get if only the amount of text mattered. It runs on your own computer, sends nothing, and prints numbers only, unless you ask for words.

```
python3 first_use.py export.zip
python3 first_use.py export.zip --shuffle 1000
python3 first_use.py export.zip --terms resonance,core
```

In one year of dialogue between one person and ChatGPT, the AI system wrote 33 characters for each character that the person typed, and it was first for 87.6 percent of the words that both sides used. With whole conversations in random order, the median was 88.6 percent. First use therefore says little about whose idea something was. The paper compares two decisions in the same record: one in which the person asked for a name, chose, and gave a reason, and one in which the person adopted what the AI system offered.

- Paper: [The AI wrote 33 times as much and said most words first](../docs/first-use-is-not-decision-v1.en.pdf) (10 pages, not peer reviewed)
- `numbers.json` and `shuffle.json`: the totals behind the tables. The messages are private and are not published.
- To record who decided, see [decision-record](../decision-record/README.md).

Words are found as two to four Chinese characters, three or more katakana, two or more Hangul syllables, or four or more letters of another script. Your messages of more than 300 characters are treated as pasted text; `--max-chars` changes this limit.

Results from other histories are welcome in the [issues](https://github.com/dv9m59gnz8-cyber/wave-core-theory/issues), also if they contradict the paper. Please send totals only, never messages.

Author: Masatsune Mekaru, independent researcher. Code and text were written with a conversational AI (Claude). MIT License.
