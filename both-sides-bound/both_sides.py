#!/usr/bin/env python3
"""The Both-Sides Bound: how much can an affirmation be worth?

  python3 both_sides.py                    tables of the paper and an exact check
  python3 both_sides.py 10 6 4             10 pairs affirmed on both sides, 6 on one
                                           side only, 4 on neither: the limits
Standard library only. MIT License.
"""
import sys
from fractions import Fraction as F
from math import exp, lgamma, log


def after(prior, factor):
    """Probability after the odds are multiplied by factor."""
    o = prior * factor
    return o / (o + 1 - prior)


def low(x, n, level=0.95):
    """Exact lower limit (Clopper-Pearson, two-sided) for x of n."""
    if x == 0:
        return 0.0
    a, lo, hi = (1 - level) / 2, 0.0, 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        tail = sum(exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * log(m) + (n - k) * log(1 - m)) for k in range(x, n + 1))
        lo, hi = (m, hi) if tail < a else (lo, m)
    return lo


def check(steps=20):
    """Every division of 1 into both/right/wrong/neither in steps of 1/steps."""
    n = tight = 0
    for b in range(1, steps + 1):
        for r in range(steps - b + 1):
            for w in range(steps - b - r + 1):
                B, R, W = F(b, steps), F(r, steps), F(w, steps)
                lr = (B + R) / (B + W)
                assert lr <= 1 + (R + W) / B <= 1 / B
                assert (lr == 1 / B) == (B + R == 1)
                n += 1
                tight += lr == 1 / B
    return n, tight


def tables():
    print("Table 2. One affirmation: largest factor, and largest probability afterwards")
    print("both sides   factor   from 20%   from 50%   from 80%")
    for b in (F(5, 100), F(10, 100), F(25, 100), F(48, 100), F(75, 100), F(1)):
        print("%9.0f%% %8.2f " % (b * 100, 1 / b) + "".join("%9.1f%% " % (100 * after(p, 1 / b)) for p in (F(1, 5), F(1, 2), F(4, 5))))
    print("\nTable 3. The same question asked k times, both-sides share 48%, start 50%")
    print("k   counted as separate each time   answers fixed by the question")
    for k in (1, 2, 3, 5, 10):
        print("%-3d %15.1f%% %30.1f%%" % (k, 100 * after(F(1, 2), (1 / F(48, 100))**k), 100 * after(F(1, 2), 1 / F(48, 100))))
    n, t = check()
    print("\nExact check: %d divisions, the bound holds in all, and is reached in %d." % (n, t))


if __name__ == "__main__":
    if len(sys.argv) == 4:
        x, s, z = map(int, sys.argv[1:])
        n = x + s + z
        if min(x, s, z) < 0 or n == 0:
            sys.exit("Give three counts of pairs: both sides, one side only, neither.")
        print("%d pairs: both %.0f%%, one side only %.0f%%, neither %.0f%%" % (n, 100 * x / n, 100 * s / n, 100 * z / n))
        if x == 0:
            print("No pair was affirmed on both sides: this sample gives no limit.")
        else:
            f, g = 1 + s / x, 1 / low(x, n)
            print("In this sample one affirmation multiplies the odds by at most %.2f: from 50%% to at most %.0f%%." % (f, 100 * after(.5, f)))
            print("Allowing for the size of the sample (95%% interval): at most %.2f, from 50%% to at most %.0f%%." % (g, 100 * after(.5, g)))
    else:
        tables()
