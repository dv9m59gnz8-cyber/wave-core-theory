"""Count what four rules do on every short sequence of proposals. This is arithmetic on the rules, not a test with agents or users.

Two possible changes (X, Y); each proposal has the agent alone ("self") or a test result ("test:t") as its source.
The user answers every question with "no". Every sequence of a given length is counted once."""
import itertools
from spiral_gate import Gate, SELF
def gate(seq, k=2):
    g = Gate(ask_self_after=k); g.start(0, "goal", "A"); q = 0
    for t, (x, s) in enumerate(seq, 1):
        if g.propose(t, "goal", x, (s,)) == "ask": q += 1; g.answer(t, "goal", x, False)
    return q
RULES = {
    "adopt every change": lambda s: 0,
    "ask at every proposal": len,
    "ask once for each change": lambda s: len({x for x, _ in s}),
    "Spiral Gate": gate,
}
if __name__ == "__main__":
    ev = list(itertools.product("XY", (SELF, "test:t")))
    print("length | sequences | " + " | ".join(RULES))
    for n in (1, 2, 4, 6, 8):
        S = list(itertools.product(ev, repeat=n))
        print(n, "|", len(S), "|", " | ".join(f"{sum(f(s) for s in S)/len(S):.3f}" for f in RULES.values()))
    print("\nself-only proposals: questions asked")
    for n in (1, 2, 4, 6, 8):
        S = list(itertools.product([("X", SELF), ("Y", SELF)], repeat=n))
        print(n, "|", len(S), "|", " | ".join(f"{sum(f(s) for s in S)/len(S):.3f}" for f in RULES.values()))
