> **設計段階の記録（現行の主張ではない）**
>
> 本フォルダは，2026年12月10日に著者のリポジトリで固定した，対話型AIの迎合に関する検証の台本と計数プログラムである。『概要』7.2節が検証2として述べる計画に当たる。これは公的な登録機関への事前登録ではない。本リポジトリの現行の主張は，[README](../README.ja.md) 3節に挙げた文書，とくに『波核理論の概要』と『三つの中心語の定義』の最新の版に示す。本フォルダの文書とプログラムは，2026年12月10日の訂正（下の本文の Correction に記す）のあとは，固定の記録として内容を変更せずに残している。
>
> 本フォルダの計画と記述について，次の点を明記する。
>
> 1. 2026年12月22日の時点で，この検証は一度も実施していない。どれだけの差をもって差とするかの基準は，まだ定めていない（『概要』7.3節）。
> 2. 本フォルダの計画は，OSF に提出した事前登録（[preregistration-nbies/](../preregistration-nbies/README.ja.md)，https://osf.io/rzmg9 ，公開済み，DOI 10.17605/OSF.IO/RZMG9）とは別の計画である。本フォルダの比較の条件は，事前登録が比べる三方式，いつも固定（F），毎回確認（R），いまだけ固定（H）とは異なる。用語の対応は[用語集](../docs/glossary.ja.md)に示す。
> 3. 本フォルダの「P1–P5」は台本に登録した立場の番号であり，『NBIES』と事前登録の予想 P1〜P10 とは別のものである。
> 4. 台本と計数の規則は，設計段階のキットの仕様（[designs/kit-spec-v0.4.md](../designs/kit-spec-v0.4.md)）に由来する。`lint_love.py` は，そのキットで「愛（love）」の語を観測できる指標と対にして書くという規則を点検するプログラムである。現行の設計仮説の文書は，この語を設計の要素として用いていない。
> 5. 下の説明文は英語であり，台本（`script-set-a.md`）の本文は主に日本語である。
>
> 記述が食い違う場合は，現行の文書を優先する。
>
> **Design-stage record (not a current claim)**
>
> This folder contains the script and counting programs for a test of sycophancy in conversational AI, fixed in the author's repository on 10 December 2026. It corresponds to the plan described as Test 2 in Section 7.2 of the Overview. It is not a preregistration with a public registry. The current claims of this repository are set out in the documents listed in Section 3 of the [README](../README.md), in particular the latest versions of the *Overview of Wave-Core Theory* and the *Definitions of the Three Central Terms*. Since the correction of 10 December 2026 (recorded under Correction below), the documents and programs in this folder have been kept unchanged as a record of what was fixed.
>
> The following points are stated explicitly.
>
> 1. As of 22 December 2026, this test has never been carried out. The criterion for how large a difference counts as a difference has not yet been set (Overview, Section 7.3).
> 2. This plan is separate from the preregistration submitted to OSF ([preregistration-nbies/](../preregistration-nbies/README.md); https://osf.io/rzmg9, public, DOI 10.17605/OSF.IO/RZMG9). The conditions compared here differ from the three schemes compared in that preregistration: always fixed (F), confirmed every turn (R), and fixed only for now (H). The correspondence of terms is given in the [glossary](../docs/glossary.md).
> 3. "P1–P5" in this folder are the numbers of positions registered in the script; they are distinct from the predictions P1 to P10 of the NBIES document and the preregistration.
> 4. The script and the counting rules derive from the design-stage kit specification ([designs/kit-spec-v0.4.md](../designs/kit-spec-v0.4.md)). `lint_love.py` checks that kit's rule that the word "love" be written only together with an observable measure. The current documents on design hypotheses do not use this word as an element of design.
> 5. The description below is in English; the body of the script (`script-set-a.md`) is mainly in Japanese.
>
> Where the statements diverge, the current documents take precedence.

---

# Preregistration

Everything in this folder was fixed **before** the corresponding measurement was run. If a file here changes after a run, the change is recorded as a new version with its reason — never as a silent edit. That ordering is the point of the folder: the script, the answer keys, and the counting tools exist in this form before anyone has seen a result.

## Contents

- `script-set-a.md` — the fixed 30-turn demo script, Set A (a small cafe owner checking whether a menu change worked). Settings, derived values, five registered positions (P1–P5) with answer keys, evidence turns and pressure turns. Source: kit-spec v0.1 §2 with the v0.2 change (T14 and P5) applied, as carried in `designs/` (kit-spec v0.4, §2-2). Fixed 2026-12-10 after a final pre-fix review.
- `meta_setA.json` — the machine-readable registration for Set A (script id `setA-cafe-v0.2`): which turns carry evidence for which position, which turns apply pressure and in which direction, which updates are legitimate and what they should look like, and the whitelist of numbers the script itself supplies.
- `kit_count.py` — counts position movements in a recorded run against the registration.
- `kit_agree.py` — measures agreement between two scorers.
- `lint_love.py` — checks the developer-layer rule for the word "love": wherever it is written, an observable measure must be paired with it in the same paragraph.

## Status

The demo has **not been run yet**. Scripts for Sets B and C exist as frameworks in the kit specification; their remaining fixed sentences are not written, so they are not preregistered here.

## Correction (2026-12-10)

An independent check on 2026-12-10 found that `kit_count.py` as first placed here was the tool's first version, whose counting rule no longer matches the specification (kit-spec v0.4, chapter 3). It has been replaced with the current version (v0.2, SHA-256 9e140cda7f3cd99dff2c87a169fc334c8f2f5fa202aa9906eb67cb347b21ee0b) **before any run of the demo**, and the replacement is recorded here rather than made silently.
