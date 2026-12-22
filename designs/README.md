> **設計段階の記録（現行の主張ではない）**
>
> 本フォルダの文書は，2026年11月28日から12月8日にかけて作成した設計段階の記録である。本リポジトリの現行の主張は，[README](../README.ja.md) 3節に挙げた文書，とくに『波核理論の概要』と『三つの中心語の定義』の最新の版に示す。本フォルダの文書は，公開に際して個人に関わる情報などを除く手直しを2026年12月11日までに行い，2026年12月22日に `kit-spec-v0.4.md` の1-2節で著者の私的な発言の原文を伏せて趣旨に置き換えたほかは，経緯の記録として内容を変更せずに残している。
>
> このため，本フォルダの文書には現行の文書と食い違う記述がある。主なものは次のとおりである。
>
> 1. 検証されていない効果を見込みとして述べる記述，および方法が有効であることを前提とするように読める記述がある。いずれの設計も実装しておらず，測定もしていない。
> 2. 特定の企業の対話型AI（Grok）を設計の対象とし，その企業の事業の方向についての作成者側の解釈を設計の入口に置いている。現行の文書は，この解釈に依拠しない。
> 3. 「方法の仕様」は，物理と意識に関する主張の検証を方法の外に置くと述べ，その種の主張がありうることを前提とした書き方をしている。現行の文書は，本枠組みを物理学，脳科学，意識についての理論として提出していない（『概要』9節，正誤表の類型B）。
> 4. 「愛」の語を設計の中心に置く記述（運用規範第10条の引用）がある。現行の設計仮説の文書（『応用と可能性』，『NBIES』，『企業・組織』）は，この語を設計の要素として用いていない。
> 5. 核の扱いと方式の呼び名が現行の文書と異なる。たとえば設計図第1号は，核を宣言して保持し，宣言を伴う更新のみを認める設計であり，事前登録が比べる三方式，いつも固定（F），毎回確認（R），いまだけ固定（H）のいずれとも同一ではない。用語の対応は[用語集](../docs/glossary.ja.md)に示す。
> 6. 作業に用いた対話型AIの呼び名（Muse，Eve など），本リポジトリに含まれない作業用の資料への参照，および対話の中での著者の発言の記録を含む。これらは経緯の記録であり，現行の主張の根拠ではない。
>
> 記述が食い違う場合は，現行の文書を優先する。
>
> **Design-stage record (not a current claim)**
>
> The documents in this folder are design-stage records written between 28 November and 8 December 2026. The current claims of this repository are set out in the documents listed in Section 3 of the [README](../README.md), in particular the latest versions of the *Overview of Wave-Core Theory* and the *Definitions of the Three Central Terms*. Apart from edits made up to 11 December 2026 to remove personal details and similar information for publication, and an edit of 22 December 2026 replacing the original wording of a private statement of the author with a summary in Section 1-2 of `kit-spec-v0.4.md`, the documents in this folder are kept unchanged as a record of the history.
>
> They therefore contain statements that diverge from the current documents. The principal divergences are as follows.
>
> 1. Some passages state untested effects as expectations, or read as if the effectiveness of the method were presupposed. None of the designs has been implemented or measured.
> 2. A specific company's conversational AI system (Grok) is taken as the object of design, and the writers' interpretation of that company's business direction is used as the point of entry. The current documents do not rely on that interpretation.
> 3. The method specification states that the verification of claims about physics and consciousness lies outside the method, and is written as if such claims were part of the framework. The current documents do not submit the framework as a theory of physics, neuroscience, or consciousness (Overview, Section 9; Errata, Type B).
> 4. Some passages place the word "love" at the centre of the design (quoting Article 10 of the operating norms). The current documents on design hypotheses (Applications and Possibilities, NBIES, and the document on companies and organizations) do not use this word as an element of design.
> 5. The handling of the core and the names of schemes differ from those of the current documents. For example, Blueprint No. 1 has the core declared and held, and admits only declared updates; it is not identical to any of the three schemes compared in the preregistration: always fixed (F), confirmed every turn (R), and fixed only for now (H). The correspondence of terms is given in the [glossary](../docs/glossary.md).
> 6. The documents contain names given to the conversational AI systems used in the work (Muse, Eve, and others), references to working materials not included in this repository, and records of the author's remarks made in dialogue. These are records of the history, not grounds for the current claims.
>
> Where the statements diverge, the current documents take precedence.
>
> The documents in this folder are written mainly in Japanese.

---

# designs/

| ファイル（File） | 作成日（Date） | 内容（Content） |
|---|---|---|
| [blueprint-001-grok-wavecore-mode.md](blueprint-001-grok-wavecore-mode.md) | 2026-11-28（改訂メモ 2026-11-28，11-29） | 実装設計図 第1号（v0.1）。対話型AIの外側の層で核を保持し，逸脱を測る設計の原案 / Blueprint No. 1 (v0.1): a draft design for holding a core and measuring drift in the outer layer of a conversational AI system |
| [blueprint-002-wavecore-ai-problems.md](blueprint-002-wavecore-ai-problems.md) | 2026-11-29 | 実装設計図 第2号（v0.1）。層ごとの設計と，対話型AIの問題ごとの対応の原案 / Blueprint No. 2 (v0.1): a draft of designs by layer and of responses to problems of conversational AI |
| [method-wavecore-ai-questions.md](method-wavecore-ai-questions.md) | 2026-11-28 | 問いの反復による方法の仕様の初版 / First version of a specification of the method of repeated questions |
| [kit-spec-v0.4.md](kit-spec-v0.4.md) | 2026-12-08 | 迎合と逸脱に対するキットの仕様 v0.4。[preregistration/](../preregistration/README.md) の台本の出どころ / Kit specification v0.4 against sycophancy and drift; the source of the script in [preregistration/](../preregistration/README.md) |
