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
