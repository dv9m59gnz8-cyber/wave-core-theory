"""Long-run token model for four ways of continuing a matter with a conversational AI.

ALL VALUES ARE ASSUMED. Nothing here was measured. The model shows the form of the
argument: where a gain could come from, when there is a loss, and what would cancel it.

Per turn t = 1..T, with L tokens of new question and answer:
  ordinary   reads everything said so far:                 (t-1)L + L
  record     reads instructions I, the record R(t), the last W turns, and the new turn,
             and writes U tokens to keep the record up to date
  R(t) = min(R, g t): the record grows and is then kept at a fixed size
A share q of the turns is repeated because of a wrong or outdated premise.
Reading from a stored prefix may be charged at a fraction k of the normal amount (k = 1: no storing)."""
from dataclasses import dataclass, replace
@dataclass(frozen=True)
class P:
    L: int = 500; I: int = 300; R: int = 800; g: int = 80; W: int = 4; U: int = 150; S: int = 1500
    q0: float = .10; q1: float = .10; k: float = 1.0
def ordinary(T, p=P()):
    return sum(p.k * (t - 1) * p.L + p.L for t in range(1, T + 1)) * (1 + p.q0)
def record(T, p=P(), start=1):
    """start: the turn at which the record is begun; before it the conversation is ordinary."""
    if T < start: return ordinary(T, p)
    pre = sum(p.k * (t - 1) * p.L + p.L for t in range(1, start)) * (1 + p.q0)
    # instructions are identical every time and can be stored; record and recent turns change
    body = sum(p.k * p.I + min(p.R, p.g * t) + min(t - 1, p.W) * p.L + p.L + p.U for t in range(start, T + 1))
    return pre + p.S + body * (1 + p.q1)
def block(T, p=P(), M=10, start=1, V=800):
    """The record is rewritten only every M turns. Between rewrites nothing earlier changes, so
    instructions, record, kept turns, and the turns since the rewrite are read from the stored prefix.
    A rewrite reads the turns to be condensed (stored rate), writes V tokens, and the new record
    and the W kept turns are then read once at the full amount."""
    if T < start: return ordinary(T, p)
    pre = sum(p.k * (t - 1) * p.L + p.L for t in range(1, start)) * (1 + p.q0); body = 0
    kept = rec = 0
    for i, t in enumerate(range(start, T + 1)):
        j = i % M
        if j == 0:
            old = min(t - 1, M + p.W) if i else t - 1      # turns read in order to write the record
            kept, rec = min(t - 1, p.W), min(p.R, p.g * t)
            body += p.k * (p.I + old * p.L) + (V if t > 1 else 0) + rec + kept * p.L + p.k * p.I + p.L
        else:
            body += p.k * (p.I + rec + (kept + j) * p.L) + p.L
    return pre + p.S + body * (1 + p.q1)
def even(p=P(), start=1, top=2000, f=None):
    f = f or (lambda T: record(T, p, start))
    """First length from which the record is cheaper and stays cheaper."""
    bad = [T for T in range(1, top) if f(T) >= ordinary(T, p)]
    return None if bad and bad[-1] == top - 1 else (bad[-1] + 1 if bad else 1)
MIX = {"almost all short": {3: .95, 10: .05}, "mostly short": {3: .80, 10: .15, 50: .05}, "many long": {3: .50, 20: .30, 100: .20}}
def tot(f, mix): return sum(s * f(T) for T, s in mix.items())
def year(p=P(), matters=6, per=30, E=600):
    """One person, a year: `matters` subjects, each returned to `per` times for 10 turns.
    A: one thread per subject. B: a new thread each time with E tokens of explanation."""
    T = per * 10; f = lambda g: matters * g
    b = matters * per * (ordinary(10, p) + (E + p.k * 9 * E) * (1 + p.q0))
    return dict(one=f(ordinary(T, p)), new=b, every_turn=f(record(T, p)), m5=f(block(T, p, 5)), m10=f(block(T, p, 10)), m20=f(block(T, p, 20)))
if __name__ == "__main__":
    f = lambda x: f"{x:,.0f}"
    print("Table 3");
    for T in (3, 10, 12, 20, 50, 200): print(T, f(ordinary(T)), f(record(T)), f"{record(T)/ordinary(T):.2f}")
    print("even", {n: even(p) for n, p in {"base": P(), "k=.1": P(k=.1), "q1=.05": P(q1=.05), "q1=.20": P(q1=.2), "k.1 q.05": P(k=.1, q1=.05), "k.1 q.20": P(k=.1, q1=.2)}.items()})
    p = P(k=.1)
    print("Table 4"); print("every turn", even(p), [f"{record(T,p)/ordinary(T,p):.2f}" for T in (10, 50, 200)])
    for M in (5, 10, 20, 40):
        g = lambda T: block(T, p, M); print(M, even(p, f=g), [f"{g(T)/ordinary(T,p):.2f}" for T in (10, 50, 200)])
    g = lambda T: block(T, p, 20, 21); print("late", even(p, f=g), [f"{g(T)/ordinary(T,p):.2f}" for T in (10, 50, 200)], "worst", max((g(T)/ordinary(T, p), T) for T in range(1, 60)), "dearer at", [T for T in range(1, 200) if g(T) > ordinary(T, p)][-1])
    print("late, full amount: dearer at", [T for T in range(1, 200) if block(T, P(), 20, 21) > ordinary(T)])
    print("q", even(P(k=.1, q1=.05), f=lambda T: block(T, P(k=.1, q1=.05), 20)), even(P(k=.1, q1=.2), f=lambda T: block(T, P(k=.1, q1=.2), 20)))
    print("Table 5 (millions)")
    for q in (P(), p):
        y = year(q); print({k: round(v / 1e6, 2) for k, v in y.items()}, "to new:", {k: round(v / y["new"], 2) for k, v in y.items()})
    print("continuous, first turn of each visit at the full amount:", round((year(p)["one"] + 6 * sum(.9 * (10 * v) * 500 for v in range(30)) * 1.1) / 1e6, 1))
    print("Table 6: every turn | always, every 20 | from 21, every 20 | growth that cancels the last")
    for kn, q in (("full", P()), ("tenth", p)):
        for n, m in MIX.items():
            o = tot(lambda T: ordinary(T, q), m); v = [tot(h, m) / o for h in (lambda T: record(T, q), lambda T: block(T, q, 20), lambda T: block(T, q, 20, 21))]
            print(n, kn, [f"{x:.2f}" for x in v], f"{1/v[2]:.2f}")
