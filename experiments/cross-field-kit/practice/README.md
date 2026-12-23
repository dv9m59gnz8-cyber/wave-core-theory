# practice/ — 練習用の事例 / practice case

練習にのみ用いる。本番にも予備の試行にも用いてはならない。For training only. Not for the main study or the preliminary trial.

| File | 内容 / Contents |
|---|---|
| `P1.case.ja.txt`, `P1.case.en.txt` | 事例の文（架空）。Case text (fictitious) |
| `P1.key.ja.txt`, `P1.key.en.txt` | 正解の一覧（三項目）。Answer key (three items) |
| `P1.joint-example.ja.txt`, `P1.joint-example.en.txt` | 共同の用紙の記入例（五行）。Example joint sheet (five lines) |
| `P1.example.coding.csv` | 二人の符号化者（c1，c2）の判定の例。Example judgements by two coders |

判定の例の根拠（符号化者 c1）。Reasons for the example judgements (coder c1).

1. 第1行は `hit`（P1-1）：所在（主任と開発の担当者，記録を入れる時機）と，双方の言い分が書かれている。Line 1: location and both sides' claims are stated.
2. 第2行は `hit`（P1-3）：「完了」が二つの意味で使われていることが復元できる。Line 2: the two meanings of "complete" can be recovered.
3. 第3行は `not_specific`：どの事例にも当てはまる。Line 3: would fit any case.
4. 第4行は `partial`（P1-2）：所在は一致するが，一方の事情しか書かれていない。Line 4: the location coincides, but only one side is stated.
5. 第5行は `none`：特定の行為者と事柄に言及しているが，正解の一覧にない（M6 の判定に回る）。Line 5: specific, but not in the answer key (goes to M6).

符号化者 c2 は第4行を `none` と判定しており，二人の κ は 0.750 である（`python3 tools/kit.py kappa practice/P1.example.coding.csv --coders c1 c2`）。この値は道具の動作の例であり，手引きの信頼性を示すものではない。Coder c2 judged line 4 as `none`; κ for the two is 0.750. This value illustrates how the tool works and says nothing about the reliability of the manual.
