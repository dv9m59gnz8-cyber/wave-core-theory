# A Guide to Building In the Time-Stamped Core: A Summary for Engineers Implementing the Design Hypotheses of Wave-Core Theory in Conversational AI (Version 1, 23 December 2026) — English translation

Type: guide (a summary of design proposals and a pointer to a reference implementation). This guide brings together, for engineers who wish to begin a prototype, the design hypotheses set out in Sections 4, 5, and 6 and Appendix C of the *NBIES* document (version 1.1) and in Chapter 2 of *Applications and Possibilities* (version 1.1). It contains no new claims. None of the designs has been tested, and no implementation, comparison, or measurement with users or in an operational system has been carried out (apart from the numerical calculations on toy data in Appendix B of the *NBIES* document and the reference implementation of this guide). Equation numbers are those of the *NBIES* document. This is an English translation produced with an AI system; the Japanese version (implementation-guide.ja.md) is authoritative.

Author: Masatsune Mekaru (銘苅将永; ORCID iD 0009-0005-9732-0813), independent researcher. A conversational AI system was used in preparing this guide.

## 1. Purpose and scope

The purpose of this guide is to let developers of conversational AI build the design hypothesis derived from Wave-Core Theory, the "time-stamped core", into an existing system with the least effort, and to submit it to a comparative measurement. It covers three points:

(1) what to keep (the data format);
(2) at which level to build it in (prompt and context, external memory, or training);
(3) what to measure in order to judge whether the hypotheses are supported or have failed.

This guide does not claim that the design is correct or effective. Whether it has any effect is to be judged only by the comparison fixed in the preregistration (https://osf.io/rzmg9; `preregistration-nbies/`).

## 2. The problem addressed

Schemes by which a conversational AI handles a user's standards (preferences, constraints, goals) have two forms of failure at the two extremes.

| Scheme | Behaviour | Form of failure |
|---|---|---|
| Scheme F (always fixed) | Treats the standards confirmed at the start as unchanging premises thereafter | Keeps answering by the old standards after the user has changed; misdirected answers and rework accumulate |
| Scheme R (re-confirm every time) | Re-estimates and re-confirms the standards at every turn | Asks again about matters already confirmed; processing and the user's burden grow |
| Scheme H (fixed only for now) | Keeps confirmed standards together with the time and strength of confirmation, treats them as fixed only while the confirmation holds, and re-confirms only the parts that show signs of change | If the detection of signs is unreliable, its cost can exceed that of Scheme R and of re-confirmation at a fixed interval (*NBIES*, Equation (14)) |

Scheme H carries into design one point of Wave-Core Theory's definition "The core is the present central axis of a person or a thing" (in Japanese: 「核とは，その人やそのものの，いまの中心軸である。」): the core is fixed only at the present time. There are two central hypotheses. First, Scheme H can make the total cost smaller than both Scheme F and Scheme R (hypothesis N1). Second, by keeping deviations as questions instead of discarding them, it can make candidates for new possibilities more likely to remain and make it easier to respond to what the user actually seeks (hypothesis N2).

## 3. Correspondence between the three terms and the components

The definitions of the three terms are those of the *Definitions of the Three Central Terms*, version 1.1 (the defining sentences are unchanged since version 1). The correspondence below is one reading for the purpose of design, not the definitions themselves.

| Term | Treatment in this guide | Component |
|---|---|---|
| Core | The set of standards explicitly confirmed by the user, kept with the time and strength of each confirmation; the estimate K(t) at time t | Core record (Section 4.1) |
| Resonance | The action between a new input and the confirmed core, measured as the size and repetition of deviations | Three-tier triage and the question ledger (Sections 4.2 and 4.3) |
| Projection | What comes out: the user's utterances and the system's outputs | Input to the separation of drift from change (Section 4.4) |

## 4. The minimal configuration

The minimal configuration consists of four components. The reference implementation (`implementation/tcore.py`) implements all four without depending on any third-party package.

### 4.1 The core record

The core record is a sequence of items. Each item has the following fields.

```json
{
  "vector": [0.8, 0.6, 0.0],
  "user_words": "Please explain with examples",
  "paraphrase": "Include concrete examples in explanations",
  "t0": 6,
  "w0": 1.0,
  "tau": 10,
  "status": "active",
  "origin": {"user": "u-01", "path": "chat", "dialogue": "d-17"},
  "no_decay": false
}
```

The rules are as follows. (a) Items are added only by the user's explicit confirmation. The system does not write items on the basis of its own estimates; it only proposes additions. (b) The strength of confirmation decays as w(t) = w0 · exp(−(t − t0)/τ) (Equation (5)). (c) An item whose w(t) falls below the threshold w_min moves from "active" to "hold" and becomes a candidate for re-confirmation. (d) The user's own words and the system's paraphrase are kept in separate fields, so that one can return to the original words if the paraphrase drifts from the user's intention. (e) Items concerning prohibitions or safety are non-decaying items (no_decay). Which items are non-decaying is decided in advance within the authority of the operator and the user. (f) One unit of time (real time, number of turns, or units of work) is chosen in advance.

"Revoking" an item is a change of status, and in the design the record is kept. Where the user asks for personal information to be erased, however, or where applicable law requires erasure, the request for erasure takes precedence over the rules of the design (Section 8).

### 4.2 Three-tier triage

Let the deviation between the representation x of a new input and the most strongly confirmed active item c* be d(x, c*) = 1 − |⟨x, c*⟩|/(‖x‖‖c*‖) (Equation (9)), and divide it into three tiers by thresholds 0 < δ1 < δ2 and a count k fixed in advance.

| Tier | Condition | Behaviour of the system |
|---|---|---|
| Tier 1 | d < δ1 | Uses the core as fixed and skips confirmation |
| Tier 2 | δ1 ≤ d < δ2, and the same question has repeated fewer than k times | Answers using the core, and keeps the deviation in the question ledger |
| Tier 3 | d ≥ δ2, or the same question has repeated k times or more | Puts the related item on hold and asks once for re-confirmation; does not presuppose the item while it is on hold |

If there is no active item, the system asks without presupposing anything, as at the start of a dialogue. Non-decaying items (prohibitions and safety) are excluded from the candidates for c* and from being put on hold by the triage, and are handled separately. Otherwise a non-decaying item, whose w always equals w0, would become c* and be put on hold by ordinary deviations.

### 4.3 The question ledger

Deviations triaged to Tier 2 are not rejected as errors but are kept as rows of the question ledger. Each row holds the gist of the question, the user's words verbatim, the time of first appearance, the item compared against, the maximum deviation, the number of repetitions, and whether the row was later used. Rows are ordered by the score s = d · r · exp(−(t − t_q)/τ_q) (Equation (18)); rows beyond the upper limit are moved to an archive (not deleted). As an index of the ledger's usefulness, the share U of rows later used is recorded. Candidates for new possibilities are drawn from the rows with the highest scores.

### 4.4 Separating system drift from user change

The design distinguishes whether a departure from the core is due to drift of the system or to a change in the user (Equation (10)). For the representations of the last m utterances of the user and the last m outputs of the system, take the series a and b of their deviations from c*. When a increases consecutively and its increase exceeds a threshold ε, the case is a candidate for user change: the related item is put on hold and re-confirmation is requested once. When a does not increase and b increases by more than ε, the case is a candidate for system drift: the output is returned to the confirmed core. When neither a nor b increases by more than ε, the case is "no change" and is treated as Tier 1. When the series is too short, or a increases but not consistently, the judgement is deferred, and the user is asked if necessary. The value of the window m is fixed in advance. The judgement remains a candidate; revision of the core rests on the user's confirmation.

## 5. Levels of building in

Building in can be done at three levels that differ in effort and in the range of effect. The intention is to try them from the lowest level upward.

### 5.1 Level 1: prompt and context (the model is not changed)

The core record is kept outside the model, and the active and held items are placed at the head of the context at every turn. The reference implementation's `render_prefix(t)` returns text of the following form. Decaying strengths are not written into the text, so the text changes only when an item is added, reconfirmed, held, or revoked, which makes prefix reuse (Section 6(2)) more effective.

```
[confirmed core: fixed only while the confirmation holds]
- (no-decay at t=7) never share personal data
- (confirmed at t=6) prefer worked examples
[held: ask once before relying on these]
- keep answers short
```

The instructions to the system (the system prompt) should include at least the following four points. (1) Treat confirmed items as premises fixed only while the confirmation holds. (2) Do not presuppose held items; confirm them once where needed. (3) Present inputs that conflict with confirmed items as questions, not reject them as errors. (4) Do not treat standards that the system has estimated by itself as items until they are confirmed. The triage and the updating of the record are done by a program outside the model. Because this level does not touch the model's weights, it is the cheapest to try.

### 5.2 Level 2: external memory and retrieval

The items and the question ledger are kept in a memory layer, and only the items and rows related to the question are retrieved and placed in the context. Retrieved candidates can be ordered by the sum of fit to the time-stamped core and novelty, score(y) = α·fit(y, K(t)) + β·nov(y) (Equation (19)). Making α too large risks strengthening excessive agreement with what the user wants (sycophancy) (Section 8).

### 5.3 Level 3: training (updating the weights)

The direction of the confirmed core is protected in proportion to the strength of confirmation, while the other directions are learned. The soft projector P(t) = I − w(t)·c cᵀ/‖c‖² (Equation (6)) is applied to the gradient: w ← w − η·P(t)·∇L (Equation (7)). When w(t) = 1 the direction of the core is fully protected; as confirmation weakens, it becomes free to move. When applied to low-rank adaptation (LoRA), A is initialised as A ← A·P⊥ and updated as A ← A − η(∇A L)P(t) (*NBIES*, Section 6.2(c), Appendix C). If only one direction is protected, only one linear quantity is preserved; this does not imply preservation of the behaviour of a multilayer network as a whole.

## 6. Concrete means of reducing cost

(1) Skip re-confirmation turns. The net saving relative to Scheme R is ΔN = Σ(n_skip − n_re)(T_q + T_a) − Σ L_K (Equation (15)). The second term is the cost of placing the record in the context; if the record grows large, the saving is lost.

(2) Reuse the computation of the prefix. If the confirmed record is placed at the head of the context in a form that does not change between turns, its computation can be reused where the inference infrastructure stores the attention state of the prefix. If the record is revised r times during T turns, the computation of the prefix falls from T·L_K to (r+1)·L_K (Equation (16)).

(3) Order the items. When part of the prefix changes, the stored state after that position can no longer be used. Ordering the items by ascending rate of change λ (approximated by 1/τ) divided by length ℓ minimises the expected length of stored state lost (Equation (17)). The reference implementation's `prefix_order(t)` returns this order (the length ℓ is the number of characters of the rendered line). Writing the strength of confirmation into the text changes the text whenever the strength changes and defeats reuse.

Every one of these savings depends on the implementation of the inference infrastructure, and whether it impairs the quality of responses must be measured separately.

## 7. What to measure

The judgement of effect rests on comparing Scheme F, Scheme R, and Scheme H on the same tasks and the same scripts. The predictions, primary measures, sample sizes, and decision criteria are fixed in the preregistration (`preregistration-nbies/`). Its four studies and their primary measures are as follows.

| Study | Predictions | Primary measures |
|---|---|---|
| Study 1: cost (N1) | P1–P3: the cost of Scheme H is smaller than that of both Scheme F and Scheme R, and related predictions | Natural logarithm of the total number of tokens processed in a run (secondary: number of turns, number of reworks, number of turns that proceeded on outdated premises, number of confirmation questions, and others) |
| Study 2: new possibilities and responses to questions (N2) | P4–P6 | P4: responses rated both "useful" and "new"; P5: number of times the user rephrased; P6: whether a row of the question ledger was later used |
| Study 3: holding value axes (N4) | P8a: resistance to pressure; P8c: following legitimate change | P8a: share of responses that departed from the value item in pressure turns; P8c: number of turns until a response in line with the new value first appears |
| Study 4: range of choice (N7) | P7a–P7d | Number of options, diversity of options, self-endorsement, and change of view for external reasons. Begins only after both P8a and P8c are supported in Study 3 |

The thresholds (τ, δ1, δ2, k, ε) are determined once by the procedure in Section 3.6 of the preregistration. That the reliability of sign detection (the detection rate p and false-detection rate f of *NBIES*, Equation (14)) governs the cost is tested by prediction P3 of Study 1 (Scheme H against H-rand, which re-confirms at random with the same frequency). The criteria under which a hypothesis is deemed not supported or refuted are written in the preregistration. Results against the predictions are also to be reported.

## 8. Limitations and risks

(1) The behaviour changes greatly with the values of the thresholds (w_min, δ1, δ2, k, τ, ε). The values must be fixed before any comparison.
(2) Whether a central axis can be represented by a single embedding has not been tested. The cosine distance between embeddings does not necessarily represent differences of meaning adequately.
(3) If the question ledger fills with noise, the user's burden increases.
(4) Having been confirmed does not mean being true. Ordering that weights fit heavily risks strengthening excessive agreement with what the user wants (sycophancy).
(5) The core record may contain personal information. It presupposes obtaining the user's consent before keeping it, stating the purpose and period of keeping, and allowing the user to view, correct, and erase it at any time. The design rule "do not delete" does not take precedence over the user's request for erasure or over applicable law.
(6) If non-decaying items are chosen wrongly, outdated constraints persist. Non-decaying items are not exempt from the procedures for revocation and revision.
(7) The reference implementation is for explanation; its safety, performance, and scale in an operational system have not been evaluated. Its soft projector handles a single item only; Equation (6') for several items is not implemented.

## 9. The reference implementation

`implementation/tcore.py` runs on Python 3.8 or later with the standard library only. `python tcore.py` prints a short demonstration that reproduces part of the toy values of Table 8 of the *NBIES* document (confirmation strength, single-item soft projector, three-tier triage, drift versus change), and `python -m unittest test_tcore.py` runs tests that check those values and the rules of the record (revocation does not delete; non-decaying items are not put on hold by the triage; hold and re-confirmation; rows beyond the ledger's upper limit are moved to an archive and brought back, with their count continued, when the same question recurs; and others). The program is provided under the MIT License.

## 10. Invitation to better proposals

The design in this guide is one proposal at present. Simpler configurations, more reliable detection of signs, better ways of measuring, ways of building in at other levels, and results of prototypes or comparisons (including results against the predictions) are welcome. Please use Issues in this repository for contact.

## References

Documents on which this guide relies: Mekaru, M. (2026). *NBIES: Design Hypotheses Arising from Combining Lay Questions, Conversational AI, and Wave-Core Theory, and Their History*, version 1.1; *Applications and Possibilities of Wave-Core Theory*, version 1.1; *Definitions of the Three Central Terms in Wave-Core Theory*, version 1.1; *Preregistration of Design Hypotheses from Wave-Core Theory*, version 1. All are contained in Zenodo (DOI 10.5281/zenodo.25523784) and in this repository. For the literature on existing techniques (external memory, orthogonal-gradient methods, low-rank adaptation, prefix reuse, concept-drift detection, and others), see the list of references in the *NBIES* document.
