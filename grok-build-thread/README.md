> **設計段階の記録（現行の主張ではない）**
>
> 本フォルダの文書は，2026年12月1日から7日にかけて X（旧 Twitter）上で著者と対話型AI（Grok）が交わした公開の返信の連なりを，2026年12月8日に要約した設計段階の記録である。本リポジトリの現行の主張は，[README](../README.ja.md) 3節に挙げた文書，とくに『波核理論の概要』と『三つの中心語の定義』の最新の版に示す。本フォルダの文書は，公開に際して個人に関わる情報などを除く手直しを2026年12月11日までに行ったほかは，経緯の記録として内容を変更せずに残している。
>
> このため，本フォルダの文書には現行の文書と食い違う記述がある。主なものは次のとおりである。
>
> 1. 記録された設計（Spiral Gate，Pair-Core，Shared Paths）は構想であり，実装も測定もしていない。文書自身もそのことを述べている。返信の中で対話型AIが示した評価や図は，対話型AIの出力であり，検証された知見ではない。
> 2. 特定の企業の製品（Grok Build）とその内部の構成要素の名を設計の土台として用いている。現行の文書は，特定の企業の製品を前提とせず，実在の企業名を性能の主張に用いない。
> 3. 費用を「共鳴の働きそのもの」とし，トークン，計算，エネルギーを散逸にたとえる記述がある。現行の文書は，「波」「共鳴」等の語が物理的な機構に当たるとは主張しない（『概要』9節，正誤表の類型B）。
> 4. 呼び名が現行の文書と異なる。たとえば Pair-Core は，『応用と可能性』の「組の核の記録」に近い構想である。また，返信の中の「核はいまだけ固定される」という考えは，事前登録の方式，いまだけ固定（H）に近いが，その定義は『NBIES』4節と事前登録に定めたものと同一ではない。用語の対応は[用語集](../docs/glossary.ja.md)に示す。
> 5. 閲覧数などの数値は，2026年12月8日に読み返した時点の観察であり，本枠組みの評価の根拠ではない。
>
> 返信の中で設計した最小の比較のうち，既存の対話記録による基準線の測定は，その後 [experiments/](../experiments/README.md) で実施した。比較の残りの半分（設計を加えた条件）は実施していない。
>
> 記述が食い違う場合は，現行の文書を優先する。
>
> 上の注記は [thread-a-grok-build.md](thread-a-grok-build.md) についてのものである。[figures.ja.md](figures.ja.md) と [figures.md](figures.md) は，2026年11月26日と12月7日の図を収める記録として2026年12月23日に新しく書いたものであり，その扱いは各文書の冒頭と4節による。
>
> **Design-stage record (not a current claim)**
>
> The document in this folder is a design-stage record, written on 8 December 2026, summarising a public reply thread between the author and a conversational AI system (Grok) on X (formerly Twitter) from 1 to 7 December 2026. The current claims of this repository are set out in the documents listed in Section 3 of the [README](../README.md), in particular the latest versions of the *Overview of Wave-Core Theory* and the *Definitions of the Three Central Terms*. Apart from edits made up to 11 December 2026 to remove personal details and similar information for publication, the document is kept unchanged as a record of the history.
>
> It therefore contains statements that diverge from the current documents. The principal divergences are as follows.
>
> 1. The designs recorded (Spiral Gate, Pair-Core, Shared Paths) are concepts and have been neither implemented nor measured, as the document itself states. The assessments and diagrams given by the conversational AI system in the thread are outputs of that system, not verified findings.
> 2. The names of a specific company's product (Grok Build) and of its internal components are used as the basis of the design. The current documents do not presuppose any specific company's product and do not use the names of real companies in claims about performance.
> 3. One passage treats cost as "the work of resonance itself" and likens tokens, compute, and energy to dissipation. The current documents do not claim that terms such as "wave" or "resonance" correspond to physical mechanisms (Overview, Section 9; Errata, Type B).
> 4. The names differ from those of the current documents. For example, the Pair-Core is close to the concept that appears as the "record of the pair core" in the Applications and Possibilities. The idea in the thread that "a core is fixed only now" is close to the preregistered scheme fixed only for now (H), but its definition is not identical to that given in Section 4 of the NBIES document and in the preregistration. The correspondence of terms is given in the [glossary](../docs/glossary.md).
> 5. Figures such as view counts are observations made when the thread was read back on 8 December 2026 and are not grounds for any assessment of the framework.
>
> Of the smallest comparison designed in the thread, the baseline measurement on existing dialogue records was later carried out in [experiments/](../experiments/README.md). The other half of the comparison (the condition with the design added) has not been carried out.
>
> Where the statements diverge, the current documents take precedence.
>
> The note above concerns [thread-a-grok-build.md](thread-a-grok-build.md). [figures.ja.md](figures.ja.md) and [figures.md](figures.md) were newly written on 23 December 2026 as a record holding the figures of 26 November and 7 December 2026; their treatment is set out at the head and in Section 4 of each document.

---

# grok-build-thread/

| ファイル（File） | 内容（Content） |
|---|---|
| [thread-a-grok-build.md](thread-a-grok-build.md) | 返信の連なりの経過，最終の設計の要約，返信の中で挙げられた未解決の点，元の投稿の一覧（英語） / Chronology of the thread, summary of the final design, open points named in the thread, and the list of original posts (English) |
| [figures.ja.md](figures.ja.md)，[figures.md](figures.md) | 対話型AI（Grok）が返信の中で作成した設計の図五枚の記録と，現行の文書との関係（2026年12月23日に追加。日本語が正本） / Record of five design figures produced by the conversational AI (Grok) in the replies, and their relation to the current documents (added on 23 December 2026; the Japanese version is authoritative) |
| [images/](images/) | 上の記録の図の画像。対話型AIの出力であり，本リポジトリの CC BY 4.0 の許諾に含めない / Images of the figures in the record above. They are outputs of a conversational AI and are not covered by this repository's CC BY 4.0 licence |
