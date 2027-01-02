"""Planning figures for study 1. All input values are assumptions, not data. Standard library only.
Each message has one most common answer. Share of readers who give it: version 3 = base, version 4 = base - drop.
The rest is split between the two other answers. Base differs between messages (SD 0.08). Test: sign-flip test over messages (400 flips), 5 percent, one-sided; 400 simulated studies per row, so the
results can move by two or three points. Differences between readers are not modelled."""
import random, sys
random.seed(1)
def agree(p, n):
    c = [0, 0, 0]
    for _ in range(n):
        u = random.random(); c[0 if u < p else 1 if u < p + (1 - p) * .6 else 2] += 1
    return sum(x * (x - 1) for x in c) / (n * (n - 1))
def power(messages, per_cell, drop, runs=400, flips=400):
    hit = 0
    for _ in range(runs):
        d = []
        for _ in range(messages):
            b = min(.95, max(.6, random.gauss(.8, .08)))
            own = max(0, random.gauss(drop, .08)) if drop else 0
            d.append(agree(b, per_cell) - agree(max(.34, b - own), per_cell))
        s = sum(d)
        hit += sum(sum(x if random.random() < .5 else -x for x in d) >= s for _ in range(flips)) / flips < .05
    return hit / runs
for m, c in ((8, 15), (10, 20), (12, 20), (12, 30), (16, 30)):
    print(m, "messages,", c, "readers per version,", 2 * c, "readers:", *(f"drop {x}: {power(m, c, x):.2f}" for x in (0, .10, .15, .20)))
import math
z = lambda: 1.959964 + .841621
for d in (.5, .8, 1.0): print("two groups, d", d, math.ceil(2 * (z() / d) ** 2 + 1.959964**2/4), "per group")
