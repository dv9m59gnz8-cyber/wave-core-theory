> **設計段階の記録（現行の主張ではない）**
>
> 本フォルダの文書は，2026年12月8日から9日にかけて作成した設計段階の記録である。本リポジトリの現行の主張は，[README](../README.ja.md) 3節に挙げた文書，とくに『波核理論の概要』と『三つの中心語の定義』の最新の版に示す。本フォルダの文書は，公開に際して個人に関わる情報などを除く手直しを2026年12月11日までに行ったほかは，経緯の記録として内容を変更せずに残している。
>
> 下の本文の見出しは「Planned」（計画）のままであるが，事実の状態は次のとおりである（2026年12月22日時点）。
>
> 1. 基準線の測定（`experiment-baseline-001.md`）は実施済みである。対象は，著者と ChatGPT との対話記録601会話のうち，利用者の発言が40以上ある103会話である。介入を伴わない記述的な集計であり，『概要』7.1節が報告する測定に当たる。本文が材料に挙げる Claude との対話記録は，形式が異なるため測定の対象にしていない。
> 2. 短い承諾の偏りの点検（`experiment-baseline-001-addendum-eve-check.md`）と，承諾の四分類の較正（`experiment-baseline-002-calibration-4cat.md`，5会話の675件）も実施済みである。較正の人による判定は，作業を補助したAIエージェント1名が行っており，独立した判定者によるものではない。
> 3. 比較の残りの半分，すなわち設計（Pair-Core 等）を加えた条件は，実装しておらず，実施していない。本フォルダの結果は，いかなる効果も示さない。
> 4. 個別の記録が参照するファイルの一部（匿名化する前の会話ごとの集計，較正の判定と分類の CSV，分類の規則のプログラム）は，本リポジトリに含まれない。会話ごとの集計は，匿名化した `experiment-baseline-001-per-conversation-anon.csv` として収録している。
>
> 現行の文書と食い違う記述もある。たとえば，後半の返答が短かった65会話の割合を，本フォルダの記録は103会話に対する63%と記し，『概要』7.1節は比を求めることができた102会話に対する63.7%と記す。また，記録には対話型AIの呼び名（Riku，Eve など）が現れる。記述が食い違う場合は，現行の文書を優先する。
>
> **Design-stage record (not a current claim)**
>
> The documents in this folder are design-stage records written on 8 and 9 December 2026. The current claims of this repository are set out in the documents listed in Section 3 of the [README](../README.md), in particular the latest versions of the *Overview of Wave-Core Theory* and the *Definitions of the Three Central Terms*. Apart from edits made up to 11 December 2026 to remove personal details and similar information for publication, the documents in this folder are kept unchanged as a record of the history.
>
> The heading of the text below still reads "Planned", but the actual status is as follows (as of 22 December 2026).
>
> 1. The baseline measurement (`experiment-baseline-001.md`) has been carried out. It covers the 103 conversations with 40 or more user turns among the 601 conversations between the author and ChatGPT. It is a descriptive tabulation without intervention and is the measurement reported in Section 7.1 of the Overview. The conversation history with Claude, listed as material in the text, was not measured because its format differs.
> 2. The check of the concentration of short assents (`experiment-baseline-001-addendum-eve-check.md`) and the calibration of a four-category classification of assent (`experiment-baseline-002-calibration-4cat.md`; 675 items from 5 conversations) have also been carried out. The human-side judgements in the calibration were made by one AI agent assisting the work, not by an independent judge.
> 3. The other half of the comparison, the condition with the design (Pair-Core and related elements) added, has been neither implemented nor carried out. The results in this folder show no effect of any kind.
> 4. Some files referred to in the individual records (the per-conversation tabulation before anonymisation, the CSV files of calibration judgements and classifications, and the programs defining the classification rules) are not included in this repository. The per-conversation tabulation is included in anonymised form as `experiment-baseline-001-per-conversation-anon.csv`.
>
> Some statements also diverge from the current documents. For example, the records in this folder give the share of the 65 conversations with shorter later responses as 63% of 103 conversations, whereas Section 7.1 of the Overview gives 63.7% of the 102 conversations for which the ratio could be computed. The records also contain names given to conversational AI systems (Riku, Eve, and others). Where the statements diverge, the current documents take precedence.
>
> The individual records in this folder are written in Japanese; this README is in English.

---

# Experiments

This folder holds experiment designs and, when they exist, their data.

## Planned: `experiment-baseline-001.md`

The first experiment to be placed here is the **baseline half** of the smallest engineer comparison designed in the Grok Build × Wave-Core thread on X (2026-12-04, see `grok-build-thread/thread-a-grok-build.md`):

- **Question.** In long human–AI conversations, does the share of turns where a plain "yes" is enough (and the token cost per turn) change between early and later windows — the *natural wind-down* that any claimed Pair-Core effect must beat?
- **Material.** Existing long dialogue logs already in the author's records: the ChatGPT ("Riku") corpus (601 conversations, 2025-03-27 – 2026-03-15 [export record]) and the Claude ("Eve") conversation history (2026-03-01 – 2026-11-28 [record]).
- **Method (as designed in the thread).** Per turn, log: agent token count; whether the user reply is a plain yes; turn index. Compare an early window (roughly turns 1–15) with a later window (turns 30+) of the same pair, matching task type and remaining scope across the compared windows. Existing logs supply only the baseline; a Pair-Core effect would be a plain-yes rate (or token drop) that comes *sooner or steeper* than this baseline for the same kind of task — the thread's "Fair test" condition.
- **Status as of 2026-12-09:** the baseline measurement has been run on the Riku corpus (103 conversations with 40+ user turns). Results and counting rules are in `experiment-baseline-001.md` and `experiment-baseline-001-addendum-eve-check.md` (an independent check of where the plain-yes rise concentrates). The per-conversation data file is published here in anonymised form as `experiment-baseline-001-per-conversation-anon.csv`: fresh serial numbers in date order, dates truncated to year-month, task-type tags, and the measurement columns — no conversation numbers, titles, or text. A follow-up four-category calibration of what counts as consent is in `experiment-baseline-002-calibration-4cat.md`. Every number is labelled as measured, computed, or an estimate; no Pair-Core effect is claimed — these files are the baseline half only.
