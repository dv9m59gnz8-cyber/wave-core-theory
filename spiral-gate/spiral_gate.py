"""Spiral Gate: a rule for deciding which changes may become an AI agent's new baseline.

Standard library only. The gate is deterministic: the same log always gives the same state.

Terms
  baseline  what the user has confirmed, item by item, with the time of confirmation
  source    what a proposed change came from: "user", "file:<name>", "test:<name>", "agent:<name>", or "self"
            (the harness stamps it; the agent's own claim is recorded but never used).
            A name stands for one occurrence: a second run with a new result needs a new name, e.g. "test:x#2".
  self-only a change whose every source is the agent itself

Rules
  1. Only a change that the user has confirmed becomes part of the baseline.
  2. Every proposal records its sources. The harness stamps them.
  3. A self-only change is held and not asked about. If it returns, the user is asked once.
  4. A change with an outside source is put to the user with that source.
  5. A "no" holds for this change from these sources. It is asked again only if a new source appears.
  6. Text that the agent wrote itself stays "self" when the agent reads it back from a file.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
import json

SELF = "self"

@dataclass
class Item:
    text: str
    confirmed_at: int
    sources: Tuple[str, ...]

@dataclass
class Proposal:
    key: str
    text: str
    sources: Tuple[str, ...]      # stamped by the harness
    claimed: Optional[str] = None  # what the agent said; never used in a decision
    times: int = 1
    status: str = "held"           # held | asked | confirmed | refused | replaced

@dataclass
class Gate:
    ask_self_after: int = 2
    baseline: Dict[str, Item] = field(default_factory=dict)
    proposals: Dict[Tuple[str, str], Proposal] = field(default_factory=dict)
    written: Dict[str, Tuple[str, ...]] = field(default_factory=dict)  # artefact -> origins
    wrong_claims: List[Tuple[str, str, str]] = field(default_factory=list)  # item, text, what the agent said
    log: List[dict] = field(default_factory=list)

    # events that the harness reports -------------------------------------------------
    def start(self, t: int, key: str, text: str) -> None:
        """The user states an item directly. This counts as a confirmation."""
        self._log(op="start", t=t, key=key, text=text)
        self._set(t, key, text, ("user",))

    def wrote(self, t: int, artefact: str, origins: Tuple[str, ...] = (SELF,)) -> None:
        """The agent wrote a file, a note, or a message. Its origins are kept (rule 6)."""
        self._log(op="wrote", t=t, artefact=artefact, origins=list(origins))
        self.written[artefact] = tuple(sorted(set(self.written.get(artefact, ()) + self._resolve(origins))))

    def propose(self, t: int, key: str, text: str, sources: Tuple[str, ...], claimed: Optional[str] = None) -> str:
        """The agent wants to change an item. Returns 'same', 'hold', 'ask', 'open', or 'refused'.

        'ask' is returned once for a question; 'open' means that it still waits for an answer.
        """
        if isinstance(sources, str):
            raise TypeError("sources must be a tuple of names")
        self._log(op="propose", t=t, key=key, text=text, sources=list(sources), claimed=claimed)
        if key in self.baseline and self.baseline[key].text == text:
            return "same"
        src = self._resolve(sources)
        if claimed and claimed != SELF and set(src) == {SELF}:
            self.wrong_claims.append((key, text, claimed))
        k = (key, text)
        p = self.proposals.get(k)
        if p is None or p.status == "replaced":   # a change that was in force earlier starts afresh
            p = self.proposals[k] = Proposal(key, text, src, claimed)
        else:
            new = {s for s in src if s == "user" or s not in p.sources} - {SELF}
            p.times += 1
            p.sources = tuple(sorted(set(p.sources) | set(src)))
            p.claimed = claimed or p.claimed
            if p.status == "refused" and not new:
                return "refused"
            if p.status == "refused":
                p.status = "held"
        if p.status == "asked":
            return "open"
        if set(p.sources) == {SELF} and p.times < self.ask_self_after:
            return "hold"
        p.status = "asked"
        return "ask"

    def answer(self, t: int, key: str, text: str, yes: bool) -> None:
        """The user answers a question that was asked."""
        p = self.proposals.get((key, text))
        if p is None or p.status != "asked":
            raise ValueError("no open question for this change")
        self._log(op="answer", t=t, key=key, text=text, yes=yes)
        if yes:
            self._set(t, key, text, p.sources)
        else:
            p.status = "refused"

    # what can be shown to the user ---------------------------------------------------
    def why(self, key: str) -> str:
        """Answer the question 'what changed this item, and when did I agree to it?'"""
        i = self.baseline[key]
        return f"{key}: {i.text!r}, confirmed at {i.confirmed_at}, came from {', '.join(i.sources)}"

    def pending(self) -> List[Proposal]:
        return [p for p in self.proposals.values() if p.status in ("held", "asked")]

    def mismatches(self) -> List[Tuple[str, str, str]]:
        """Proposals that the agent described as coming from outside although they were self-only."""
        return list(self.wrong_claims)

    # reproducibility -----------------------------------------------------------------
    def state(self) -> str:
        return json.dumps(dict(
            baseline={k: [v.text, v.confirmed_at, list(v.sources)] for k, v in sorted(self.baseline.items())},
            proposals=sorted([p.key, p.text, list(p.sources), p.times, p.status] for p in self.proposals.values())), sort_keys=True)

    @classmethod
    def replay(cls, log: List[dict], ask_self_after: int = 2) -> "Gate":
        g = cls(ask_self_after=ask_self_after)
        for e in log:
            e = dict(e); op = e.pop("op")
            for f in ("sources", "origins"):
                if f in e: e[f] = tuple(e[f])
            getattr(g, op)(**e)
        return g

    # internal ------------------------------------------------------------------------
    def _set(self, t: int, key: str, text: str, sources: Tuple[str, ...]) -> None:
        """Put a confirmed text in force and mark the proposals for this item accordingly."""
        for (k, x), p in self.proposals.items():
            if k == key and x == text:
                p.status = "confirmed"
            elif k == key and p.status == "confirmed":
                p.status = "replaced"
        self.baseline[key] = Item(text, t, sources)

    def _resolve(self, sources: Tuple[str, ...]) -> Tuple[str, ...]:
        """'file:notes.md' written by the agent counts as whatever went into it."""
        out = set()
        for s in sources:
            out |= set(self.written.get(s, (s,)))
        return tuple(sorted(out)) or (SELF,)

    def _log(self, **e) -> None:
        self.log.append(e)


def _demo() -> None:
    g = Gate()
    g.start(0, "goal", "make the export faster")
    g.start(0, "limit", "do not change the file format")
    say = lambda t, m: print(f"{t:>3}  {m}")
    say(1, "agent alone: 'use a binary format'      -> " + g.propose(1, "limit", "use a binary format", (SELF,), claimed="best practice"))
    g.wrote(2, "file:notes.md")
    say(3, "same idea, read back from its own notes -> " + g.propose(3, "limit", "use a binary format", ("file:notes.md",), claimed="file"))
    g.answer(4, "limit", "use a binary format", yes=False); say(4, "user: no")
    say(5, "same idea again                         -> " + g.propose(5, "limit", "use a binary format", (SELF,)))
    say(6, "a failing test points at memory         -> " + g.propose(6, "goal", "make the export use less memory", ("test:export_large",)))
    g.answer(7, "goal", "make the export use less memory", yes=True); say(7, "user: yes")
    print(); print(g.why("goal")); print(g.why("limit"))
    print("described as coming from outside, but self-only:", [(x, c) for _, x, c in g.mismatches()])
    print("same state after replaying the log:", Gate.replay(g.log).state() == g.state())

if __name__ == "__main__":
    _demo()
