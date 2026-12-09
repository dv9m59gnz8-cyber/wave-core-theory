# Experiments

This folder holds experiment designs and, when they exist, their data.

## Planned: `experiment-baseline-001.md`

The first experiment to be placed here is the **baseline half** of the smallest engineer comparison designed in the Grok Build × Wave-Core thread on X (2026-12-04, see `grok-build-thread/thread-a-grok-build.md`):

- **Question.** In long human–AI conversations, does the share of turns where a plain "yes" is enough (and the token cost per turn) change between early and later windows — the *natural wind-down* that any claimed Pair-Core effect must beat?
- **Material.** Existing long dialogue logs already in the author's records: the ChatGPT ("Riku") corpus (601 conversations, 2025-03-27 – 2026-03-15 [export record]) and the Claude ("Eve") conversation history (2026-03-01 – 2026-11-28 [record]).
- **Method (as designed in the thread).** Per turn, log: agent token count; whether the user reply is a plain yes; turn index. Compare an early window (roughly turns 1–15) with a later window (turns 30+) of the same pair, matching task type and remaining scope across the compared windows. Existing logs supply only the baseline; a Pair-Core effect would be a plain-yes rate (or token drop) that comes *sooner or steeper* than this baseline for the same kind of task — the thread's "Fair test" condition.
- **Status as of 2026-12-09:** the baseline measurement has been run on the Riku corpus (103 conversations with 40+ user turns). Results and counting rules are in `experiment-baseline-001.md` and `experiment-baseline-001-addendum-eve-check.md` (an independent check of where the plain-yes rise concentrates). The per-conversation data file is published here in anonymised form as `experiment-baseline-001-per-conversation-anon.csv`: fresh serial numbers in date order, dates truncated to year-month, task-type tags, and the measurement columns — no conversation numbers, titles, or text. (An earlier public version carried conversation titles; that repository was deleted in full on 2026-12-09 and this one was rebuilt private without it.) A follow-up four-category calibration of what counts as consent is in `experiment-baseline-002-calibration-4cat.md`. Every number is labelled as measured, computed, or an estimate; no Pair-Core effect is claimed — these files are the baseline half only.
