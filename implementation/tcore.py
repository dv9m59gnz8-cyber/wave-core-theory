"""tcore: a reference implementation of the time-stamped core (design proposal).

This module accompanies docs/implementation-guide.md (Japanese original:
docs/implementation-guide.ja.md). It implements, in plain Python with no
third-party dependencies, the procedures proposed in Sections 4 and 6 of the
NBIES document (version 1.1):

  * core items that are added only by explicit confirmation and never deleted;
  * confirmation strength that decays with time, w(t) = w0 * exp(-(t - t0) / tau);
  * moving weakened items from "active" to "hold" (re-confirmation candidates);
  * three-tier triage of the distance between a new input and the core;
  * the question ledger (deviations kept as questions, not discarded);
  * a rule that separates user change from system drift;
  * the soft projector P(t) = I - w(t) * c c^T / |c|^2 for a single item
    and its effect on a gradient step (Equation (6') for several items is not
    implemented);
  * an ordering of core items for a cached context prefix (lambda / length
    ascending) and a plain-text rendering of the active core for a prompt.

Status: a design proposal. Neither the procedures nor this code have been
implemented, compared, or measured with users or in any operational system.
The numbers in the demonstration are toy values that reproduce part of Table 8
of the NBIES document (confirmation strength, the single-item soft projector,
three-tier triage, drift versus change); they are not measurements. The code is offered so that engineers can inspect, run, and
modify the procedures, not as a recommendation for production use.

License: MIT (see LICENSE at the repository root).
"""

from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

Vector = Sequence[float]

ACTIVE, HOLD, REVOKED = "active", "hold", "revoked"


# ---------------------------------------------------------------------------
# small vector helpers (kept dependency-free on purpose)
# ---------------------------------------------------------------------------

def _dot(p: Vector, q: Vector) -> float:
    if len(p) != len(q):
        raise ValueError("vectors must have the same length")
    return sum(a * b for a, b in zip(p, q))


def _norm(p: Vector) -> float:
    return math.sqrt(_dot(p, p))


def cos_distance(p: Vector, q: Vector) -> float:
    """Equation (9) of NBIES: 1 - |<p, q>| / (|p| |q|). Ignores sign."""
    n = _norm(p) * _norm(q)
    if n == 0.0:
        raise ValueError("zero vector")
    return 1.0 - abs(_dot(p, q)) / n


def signed_cos_distance(p: Vector, q: Vector) -> float:
    """Signed variant of Equation (9): (1 - <p, q> / (|p| |q|)) / 2, in [0, 1]."""
    n = _norm(p) * _norm(q)
    if n == 0.0:
        raise ValueError("zero vector")
    return (1.0 - _dot(p, q) / n) / 2.0


# ---------------------------------------------------------------------------
# core items and the core record
# ---------------------------------------------------------------------------

@dataclass
class CoreItem:
    """One time-stamped core item (NBIES Definition 1 and Section 6.1)."""

    vector: List[float]          # representation c of the central axis
    user_words: str              # the user's words, kept verbatim
    t0: float                    # time of confirmation
    w0: float = 1.0              # strength at confirmation, in (0, 1]
    tau: float = 10.0            # decay time constant (math.inf: no decay)
    status: str = ACTIVE         # active / hold / revoked
    paraphrase: str = ""         # the system's paraphrase, kept separately
    origin: Dict[str, str] = field(default_factory=dict)  # user, path, dialogue id
    no_decay: bool = False       # Definition 5: safety and prohibition items

    def strength(self, t: float) -> float:
        """Equation (5): w(t) = w0 * exp(-(t - t0) / tau), for t >= t0."""
        if t < self.t0:
            raise ValueError("time precedes confirmation")
        if self.no_decay or math.isinf(self.tau):
            return self.w0
        return self.w0 * math.exp(-(t - self.t0) / self.tau)


@dataclass
class LedgerRow:
    """One row of the question ledger (NBIES Table 11)."""

    key: str
    t_first: float
    core_index: int
    distance: float
    repeats: int = 1
    used: bool = False
    used_at: Optional[float] = None
    user_words: str = ""

    def score(self, t: float, tau_q: float) -> float:
        """Equation (18): s = d * r * exp(-(t - t_q) / tau_q)."""
        return self.distance * self.repeats * math.exp(-(t - self.t_first) / tau_q)


class TimedCore:
    """The core record with triage, the question ledger, and soft protection.

    Parameters follow NBIES Sections 4.5 and 6.4. Their values must be fixed
    in advance for any comparison; the defaults reproduce Table 8 only.
    """

    def __init__(self, w_min: float = 0.3, d1: float = 0.05, d2: float = 0.4,
                 k: int = 3, tau_q: Optional[float] = None,
                 ledger_max: int = 200) -> None:
        if not 0.0 < d1 < d2:
            raise ValueError("require 0 < d1 < d2")
        self.items: List[CoreItem] = []
        self.ledger: List[LedgerRow] = []
        self.archive: List[LedgerRow] = []
        self.w_min, self.d1, self.d2, self.k = w_min, d1, d2, k
        self.tau_q = tau_q
        self.ledger_max = ledger_max
        self.events: List[Tuple[float, str, int]] = []  # append-only history

    # -- confirmation path (axiom A2: only explicit confirmation writes) -----

    def confirm(self, vector: Vector, user_words: str, t: float, *,
                w0: float = 1.0, tau: float = 10.0, paraphrase: str = "",
                origin: Optional[Dict[str, str]] = None,
                no_decay: bool = False) -> int:
        """Add an item after an explicit confirmation by the user."""
        if not 0.0 < w0 <= 1.0:
            raise ValueError("w0 must lie in (0, 1]")
        item = CoreItem(list(map(float, vector)), user_words, t, w0,
                        math.inf if no_decay else tau, ACTIVE, paraphrase,
                        dict(origin or {}), no_decay)
        self.items.append(item)
        idx = len(self.items) - 1
        self.events.append((t, "confirm", idx))
        return idx

    def reconfirm(self, index: int, t: float) -> None:
        """The user confirmed a held item again: restore it with a new time."""
        it = self.items[index]
        if it.status == REVOKED:
            raise ValueError("a revoked item cannot be reconfirmed; add a new one")
        it.t0, it.status = t, ACTIVE
        self.events.append((t, "reconfirm", index))

    def revoke(self, index: int, t: float) -> None:
        """The user withdrew an item. The item is kept, not deleted."""
        self.items[index].status = REVOKED
        self.events.append((t, "revoke", index))

    # -- reading the core at time t (axiom A1) -------------------------------

    def refresh(self, t: float) -> None:
        """Move active items whose strength fell below w_min to hold (A4)."""
        for i, it in enumerate(self.items):
            if it.status == ACTIVE and it.strength(t) < self.w_min:
                it.status = HOLD
                self.events.append((t, "hold", i))

    def active(self, t: float) -> List[Tuple[int, CoreItem]]:
        self.refresh(t)
        return [(i, it) for i, it in enumerate(self.items) if it.status == ACTIVE]

    def strongest(self, t: float, include_no_decay: bool = False
                  ) -> Tuple[Optional[int], Optional[CoreItem]]:
        """The most strongly confirmed active item, c*.

        Non-decaying items (Definition 5: prohibitions and safety) are kept
        apart from triage by default: they always have w = w0, so they would
        otherwise become c* and be put on hold by ordinary deviations.
        """
        act = [p for p in self.active(t) if include_no_decay or not p[1].no_decay]
        if not act:
            return None, None
        return max(act, key=lambda p: p[1].strength(t))

    # -- three-tier triage (Table 10) ----------------------------------------

    def triage(self, x: Vector, t: float, key: str, user_words: str = "") -> str:
        """Return 'early', 'tier1', 'tier2' or 'tier3' for a new input x."""
        i, it = self.strongest(t)
        if it is None:
            return "early"          # no confirmed core: ask, as at the start
        d = cos_distance(x, it.vector)
        if d < self.d1:
            return "tier1"          # use the core as fixed; skip confirmation
        row = self._ledger_add(key, t, i, d, user_words)
        if d >= self.d2 or row.repeats >= self.k:
            it.status = HOLD        # re-confirm once; do not presuppose it
            self.events.append((t, "hold", i))
            return "tier3"
        return "tier2"              # answer with the core; keep the question

    def _ledger_add(self, key: str, t: float, core_index: int, d: float,
                    user_words: str) -> LedgerRow:
        for r in self.ledger:
            if r.key == key and r.core_index == core_index:
                r.repeats += 1
                r.distance = max(r.distance, d)
                return r
        for r in self.archive:             # an archived row comes back
            if r.key == key and r.core_index == core_index:
                self.archive.remove(r)
                r.repeats += 1
                r.distance = max(r.distance, d)
                self.ledger.append(r)
                self._trim_ledger(t)
                return r
        r = LedgerRow(key, t, core_index, d, user_words=user_words)
        self.ledger.append(r)
        self._trim_ledger(t)
        return r

    def mark_used(self, key: str, t: float) -> None:
        for r in self.ledger + self.archive:
            if r.key == key:
                r.used, r.used_at = True, t

    def _trim_ledger(self, t: float) -> None:
        if len(self.ledger) <= self.ledger_max:
            return
        tau_q = self.tau_q or 30.0
        self.ledger.sort(key=lambda r: r.score(t, tau_q), reverse=True)
        self.archive.extend(self.ledger[self.ledger_max:])   # moved, not deleted
        del self.ledger[self.ledger_max:]

    def ledger_usefulness(self) -> float:
        """U = rows later used / all rows (Section 6.5)."""
        rows = self.ledger + self.archive
        return sum(r.used for r in rows) / len(rows) if rows else 0.0

    # -- soft protection (Equations (6) and (7)) -----------------------------

    def soft_projector(self, t: float) -> List[List[float]]:
        """P(t) = I - w(t) c c^T / |c|^2 (Equation (6)) for ONE item.

        Only the single strongest active item (non-decaying items included) is
        used. Equation (6') for several items, which needs orthonormalisation,
        is not implemented here.
        """
        i, it = self.strongest(t, include_no_decay=True)
        if it is None:
            raise ValueError("no active item")
        c = it.vector
        n = len(c)
        cc = _dot(c, c)
        w = it.strength(t)
        return [[(1.0 if r == s else 0.0) - w * c[r] * c[s] / cc
                 for s in range(n)] for r in range(n)]

    def protected_step(self, params: Vector, grad: Vector, lr: float,
                       t: float) -> List[float]:
        """Equation (7): params - lr * P(t) grad."""
        P = self.soft_projector(t)
        pg = [sum(P[r][s] * grad[s] for s in range(len(grad)))
              for r in range(len(grad))]
        return [p - lr * g for p, g in zip(params, pg)]

    # -- context prefix for prompt-level use (Section 6.3) -------------------

    @staticmethod
    def _line(it: CoreItem) -> str:
        tag = "no-decay" if it.no_decay else "confirmed"
        return f"- ({tag} at t={it.t0:g}) {it.user_words}"

    def prefix_order(self, t: float) -> List[int]:
        """Order active items by lambda / length ascending (Equation (17)).

        lambda is approximated by 1 / tau (0 for no-decay items); length is the
        number of characters of the rendered line. Items that change least per
        unit length come first, so that a change invalidates the least cache.
        """
        def key(p: Tuple[int, CoreItem]) -> float:
            _, it = p
            lam = 0.0 if (it.no_decay or math.isinf(it.tau)) else 1.0 / it.tau
            return lam / max(1, len(self._line(it)))
        return [i for i, _ in sorted(self.active(t), key=key)]

    def render_prefix(self, t: float) -> str:
        """Plain-text block of the active and held core, for a system prompt.

        Decaying strengths are not written into the text, so the text changes
        only when an item is added, reconfirmed, held, or revoked. This keeps a
        cached prefix reusable between those events (Equation (16)).
        """
        lines = ["[confirmed core: fixed only while the confirmation holds]"]
        for i in self.prefix_order(t):
            lines.append(self._line(self.items[i]))
        held = [it for it in self.items if it.status == HOLD]
        if held:
            lines.append("[held: ask once before relying on these]")
            lines += [f"- {it.user_words}" for it in held]
        return "\n".join(lines)

    # -- persistence -----------------------------------------------------------

    def to_json(self) -> str:
        def enc(o):
            d = asdict(o)
            if isinstance(o, CoreItem) and math.isinf(o.tau):
                d["tau"] = None
            return d
        return json.dumps({"items": [enc(i) for i in self.items],
                           "ledger": [asdict(r) for r in self.ledger],
                           "archive": [asdict(r) for r in self.archive],
                           "events": self.events}, ensure_ascii=False, indent=2)


# ---------------------------------------------------------------------------
# user change or system drift (Equation (10), Table 12)
# ---------------------------------------------------------------------------

def who_moved(user_hist: Sequence[Vector], system_hist: Sequence[Vector],
              core: Vector, eps: float) -> str:
    """Candidate judgement of NBIES Table 12 over a window chosen by the caller.

    user_hist and system_hist are the representations of the last m user
    utterances and the last m system outputs (the window m is the caller's
    choice and must be fixed in advance). Returns one of
    'user changed', 'system drift', 'no change', 'undetermined'.
    The result is a candidate only; revising the core needs confirmation.
    """
    a = [cos_distance(u, core) for u in user_hist]
    b = [cos_distance(o, core) for o in system_hist]
    if len(a) < 2 or len(b) < 2:
        return "undetermined"                 # series too short
    user_rise = a[-1] - a[0] > eps
    user_trend = user_rise and all(y > x for x, y in zip(a, a[1:]))
    if user_trend:
        return "user changed"
    if user_rise:
        return "undetermined"                 # rises, but not consistently
    if b[-1] - b[0] > eps:
        return "system drift"
    return "no change"


# ---------------------------------------------------------------------------
# demonstration with the toy values of NBIES Table 8
# ---------------------------------------------------------------------------

def _demo() -> None:
    tc = TimedCore(w_min=0.3, d1=0.05, d2=0.4, k=3)
    tc.confirm([1, 0, 0], "keep answers short", t=0, tau=10)
    it = tc.items[0]
    print("w(0), w(5), w(12):", [round(it.strength(t), 4) for t in (0, 5, 12)])
    print("tier for small deviation:", tc.triage([1, 0.1, 0], 1, "q-a"))
    for s in range(3):
        print("tier for repeated mid deviation:", tc.triage([1, 0.6, 0], 2 + s, "q-b"))
    print("status after repeats:", it.status)
    tc.confirm([0.8, 0.6, 0], "prefer worked examples", t=6, tau=10)
    P6, P11 = tc.soft_projector(6), tc.soft_projector(11)
    c = [0.8, 0.6, 0.0]
    mul = lambda P, v: [round(sum(P[r][s] * v[s] for s in range(3)), 4) for r in range(3)]
    print("P(6) c:", mul(P6, c), " P(11) c:", mul(P11, c))
    print(who_moved([[1, .1, 0], [1, .4, 0], [1, .9, 0]], [[1, .1, 0]] * 3, [1, 0, 0], 0.05))
    print(who_moved([[1, .1, 0]] * 3, [[1, .1, 0], [1, .5, 0], [1, 1, 0]], [1, 0, 0], 0.05))
    tc.confirm([0, 0, 1], "never share personal data", t=7, no_decay=True)
    print(tc.render_prefix(8))


if __name__ == "__main__":
    _demo()
