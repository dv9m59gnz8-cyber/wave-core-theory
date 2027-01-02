#!/usr/bin/env python3
"""Does something arise between a person and an AI system that neither side reaches without the exchange?

Three commands. Standard library only. Nothing is sent anywhere.

  python3 between.py check --runs 30 --hits 0
      One idea. You asked fresh copies of the AI the same question RUNS times without your input,
      and the idea appeared HITS times. Prints the range of the share of runs that would produce it.

  python3 between.py analyse data.csv [--reference reference.csv]
      A study with four arms: apart, person_reads, ai_reads, both.
      Either data.csv has the columns unit,arm,value (one row per unit; a larger value is better),
      or it has the columns unit,arm,item (one row per idea, coded so that the same idea has the same code)
      and reference.csv has the columns run,item (runs in which the AI worked alone).

  python3 between.py simulate image --gap 1.0
  python3 between.py simulate ideas --overlap 0.0
      The two calculations of the paper. All values are assumed. No person and no AI model takes part.

MIT License. Copyright (c) 2027 Masatsune Mekaru.
"""
import argparse, csv, json, math, random, sys

ARMS = ("apart", "person_reads", "ai_reads", "both")


# ---------- one idea: how often would the AI produce it alone? ----------

def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


def share_range(hits, runs, conf=0.95):
    """Exact (Clopper-Pearson) interval. With no hit, the one-sided upper limit is given."""
    if runs < 1 or not 0 <= hits <= runs:
        raise ValueError("need runs >= 1 and 0 <= hits <= runs")
    a = 1 - conf

    def solve(f):
        lo, hi = 0.0, 1.0
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) else (lo, m)
        return (lo + hi) / 2
    if hits == 0:
        return 0.0, 1 - a ** (1 / runs)
    if hits == runs:
        return a ** (1 / runs), 1.0
    low = solve(lambda p: 1 - binom_cdf(hits - 1, runs, p) < a / 2)
    high = solve(lambda p: binom_cdf(hits, runs, p) > a / 2)
    return low, high


# ---------- a study with four arms ----------

def new_items(items, reference):
    return len(set(items) - reference)


def contrast(y):
    """y: arm -> list of values (one per unit). Returns levels 2 to 4 of the paper with standard errors.

    Level 4 alone is not enough: it can be positive although the exchange is worse than another arm."""
    for a in ARMS:
        if len(y.get(a, [])) < 2:
            raise ValueError("arm '%s' needs at least two units" % a)
    m = {a: sum(y[a]) / len(y[a]) for a in ARMS}
    v = {a: sum((x - m[a]) ** 2 for x in y[a]) / (len(y[a]) - 1) / len(y[a]) for a in ARMS}
    mutual = m["both"] - m["person_reads"] - m["ai_reads"] + m["apart"]
    diff = {a: {"difference": m["both"] - m[a], "se": math.sqrt(v["both"] + v[a])} for a in ARMS[:3]}
    best = max(ARMS[:3], key=lambda a: m[a])
    return {"means": m, "both_minus": diff,
            "level2_both_minus_apart": diff["apart"]["difference"],
            "best_other_arm": best, "level3_both_minus_best_other": diff[best]["difference"],
            "level4_more_than_the_sum": mutual, "se4": math.sqrt(sum(v.values()))}


def read_rows(path, need):
    with open(path, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        miss = [c for c in need if c not in (r.fieldnames or [])]
        if miss:
            raise ValueError("%s: missing column(s) %s" % (path, ", ".join(miss)))
        return [{c: (row[c] or "").strip() for c in need} for row in r]


def check_row(r):
    if not r["unit"]:
        raise ValueError("a row has no unit")
    if r["arm"] not in ARMS:
        raise ValueError("unknown arm '%s'; use %s" % (r["arm"], ", ".join(ARMS)))


def analyse_values(data_path):
    y, seen = {a: [] for a in ARMS}, set()
    for r in read_rows(data_path, ("unit", "arm", "value")):
        check_row(r)
        if r["unit"] in seen:
            raise ValueError("unit '%s' appears twice" % r["unit"])
        seen.add(r["unit"])
        x = float(r["value"])
        if not math.isfinite(x):
            raise ValueError("unit '%s': value is not a finite number" % r["unit"])
        y[r["arm"]].append(x)
    out = contrast(y)
    out["units"] = {a: len(y[a]) for a in ARMS}
    return out


def analyse(data_path, ref_path):
    ref_rows = read_rows(ref_path, ("run", "item"))
    reference = {r["item"] for r in ref_rows if r["item"]}
    runs = {r["run"] for r in ref_rows if r["run"]}
    if not runs or not reference:
        raise ValueError("%s: no run of the AI alone, or no idea in it" % ref_path)
    units = {}
    for r in read_rows(data_path, ("unit", "arm", "item")):
        check_row(r)
        if units.setdefault(r["unit"], (r["arm"], set()))[0] != r["arm"]:
            raise ValueError("unit '%s' appears in two arms" % r["unit"])
        if r["item"]:
            units[r["unit"]][1].add(r["item"])
    y = {a: [] for a in ARMS}
    for arm, items in units.values():
        y[arm].append(new_items(items, reference))
    out = contrast(y)
    out["units"] = {a: len(y[a]) for a in ARMS}
    out["reference_runs"] = len(runs)
    return out


# ---------- calculation A (assumed values): how many new ideas? ----------

def _bisect(c, x):
    lo, hi = 0, len(c) - 1
    while lo < hi:
        m = (lo + hi) // 2
        if c[m] < x:
            lo = m + 1
        else:
            hi = m
    return lo


def simulate_ideas(units=1000, overlap=0.0, seed=1, ref_runs=100, ideas=6000, ai_pool=300, links=3,
                   person_pool=60, turns=10, per_turn=2, build=0.5, count="neither"):
    """Ideas are numbers. Each side has ideas of its own and its own associations from one idea to others.
    Half of the statements develop a recent idea: one of the other side if it is visible, otherwise one's own.
    overlap: share of the person's associations that are the same as those of the AI.
    Outcome: number of different ideas of one unit that do not occur in ref_runs sessions of the AI alone.
    With count="neither", ideas that occur in ref_runs sessions of the same person alone are excluded as well."""
    rng = random.Random(seed)
    pool = rng.sample(range(ideas), ai_pool)
    cum, t = [], 0.0
    for i in range(ai_pool):
        t += 1 / (i + 1)
        cum.append(t)
    link = [[rng.randrange(ideas) for _ in range(links)] for _ in range(ideas)]

    def ai_own():
        return pool[_bisect(cum, rng.random() * cum[-1])]

    def make_person():
        own, mine = rng.sample(range(ideas), person_pool), {}

        def assoc(i):
            if i not in mine:
                mine[i] = [x if rng.random() < overlap else rng.randrange(ideas) for x in link[i]]
            return mine[i]
        return own, assoc

    def session(arm, person, sides="ap"):
        own, assoc = person or (None, None)
        last, said = {"p": [], "a": []}, {"p": [], "a": []}
        sees = {"p": arm in ("person_reads", "both"), "a": arm in ("ai_reads", "both")}
        for _ in range(turns):
            for side in sides:
                other = "p" if side == "a" else "a"
                now = []
                for _ in range(per_turn):
                    src = last[other] if sees[side] and last[other] else last[side]
                    if src and rng.random() < build:
                        i = rng.choice(src)
                        now.append(rng.choice(assoc(i) if side == "p" else link[i]))
                    else:
                        now.append(rng.choice(own) if side == "p" else ai_own())
                last[side] = now
                said[side] += now
        return said
    ai_alone = set()
    for _ in range(ref_runs):
        ai_alone |= set(session("apart", None, "a")["a"])
    y = {}
    for arm in ARMS:
        y[arm] = []
        for _ in range(units):
            person = make_person()
            said = session(arm, person)
            found = set(said["p"] + said["a"]) - ai_alone
            if count == "neither":
                for _ in range(ref_runs):
                    found -= set(session("apart", person, "p")["p"])
            y[arm].append(len(found))
    return contrast(y)


# ---------- calculation B (assumed values): how close to an image that cannot be stated? ----------

def _gauss(r, d, s):
    return [r.gauss(0, s) for _ in range(d)]


def _dist(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def image_unit(r, arm, dims=6, turns=10, proposals=4, gap=1.0, slip=0.3, recognition=0.2, step=0.5,
               broad=0.5, spread=0.7, pull=0.0, known=0.0, drift=0.0, attempts=1):
    """One person and one AI run.

    The person has an image: a point that the person can compare with a proposal but cannot state exactly.
    In every arm the AI receives the person's first statement as the task. Reading refers to what is said after that.
    gap: error of the person's statements in each dimension (the part that cannot be said).
    slip: additional small error of the first statement. recognition: error when the person compares a proposal with the image.
    proposals: proposals of the AI per turn. broad: share of them that do not start from anything the person said.
    The other proposals start from the first statement, or, if the AI reads the person, from what the person holds now.
    step: size of the change when a proposal is developed.
    spread: spread of the AI's own proposals. pull: pull of developed proposals toward what is typical for the AI.
    known: how much of the image the AI already knows before the exchange (0 to 1).
    drift: how far the image itself moves toward the chosen proposal at each choice.
    attempts: attempts per turn of a person who does not read the AI (a person who reads makes one and compares the proposals).
    Returns distance of the final choice to the starting image, to the final image, and the final choice."""
    start = _gauss(r, dims, 1.0)
    image = start[:]
    cur = [a + b + c for a, b, c in zip(image, _gauss(r, dims, gap), _gauss(r, dims, slip))]
    first = cur
    everything = [cur]
    person_sees = arm in ("person_reads", "both")
    ai_sees = arm in ("ai_reads", "both")

    def seems(x):
        return _dist(x, image) + r.gauss(0, recognition)
    for _ in range(turns):
        props = []
        for j in range(proposals):
            own = [known * z + e for z, e in zip(start, _gauss(r, dims, spread))]
            if j >= broad * proposals:
                base = cur if ai_sees else first
                base = [(1 - known) * c + known * z for c, z in zip(base, start)]
                own = [(1 - pull) * c + pull * o + e for c, o, e in zip(base, own, _gauss(r, dims, step))]
            props.append(own)
        tries = [[c + e for c, e in zip(cur, _gauss(r, dims, step))] for _ in range(1 if person_sees else attempts)]
        everything += props + tries
        choice = min([cur] + tries + (props if person_sees else []), key=seems)
        if drift and choice is not cur:
            image = [z + drift * (c - z) for z, c in zip(image, choice)]
        cur = choice
    final = min(everything, key=seems)
    return _dist(final, start), _dist(final, image), final


def without_reaction(units=2000, seed=1, dims=6, gap=1.0, slip=0.3):
    """Average distance to the image of the first statement, and of the best estimate that can be made from it alone."""
    r = random.Random(seed)
    a = b = 0.0
    k = 1 / (1 + gap * gap + slip * slip)
    for _ in range(units):
        z = _gauss(r, dims, 1.0)
        f = [x + y + w for x, y, w in zip(z, _gauss(r, dims, gap), _gauss(r, dims, slip))]
        a += _dist(f, z)
        b += _dist([k * x for x in f], z)
    return a / units, b / units


def simulate_image(units=2000, seed=1, **kw):
    """Closeness is minus the distance, so that a larger value is better."""
    r = random.Random(seed)
    to_start, to_end, spread = {}, {}, {}
    for a in ARMS:
        res = [image_unit(r, a, **kw) for _ in range(units)]
        to_start[a] = [-x[0] for x in res]
        to_end[a] = sum(x[1] for x in res) / units
        d = len(res[0][2])
        mean = [sum(x[2][j] for x in res) / units for j in range(d)]
        spread[a] = math.sqrt(sum((x[2][j] - mean[j]) ** 2 for x in res for j in range(d)) / units / d)
    out = contrast(to_start)
    out["sd"] = {a: math.sqrt(sum((x - out["means"][a]) ** 2 for x in to_start[a]) / (units - 1)) for a in ARMS}
    out["distance_to_starting_image"] = {a: -out["means"].pop(a) for a in ARMS}
    del out["means"]
    out["distance_to_final_image"] = to_end
    out["spread_of_final_choices"] = spread
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    s = p.add_subparsers(dest="cmd", required=True)
    c = s.add_parser("check")
    c.add_argument("--runs", type=int, required=True)
    c.add_argument("--hits", type=int, required=True)
    a = s.add_parser("analyse")
    a.add_argument("data")
    a.add_argument("--reference")
    m = s.add_parser("simulate")
    m.add_argument("model", choices=("image", "ideas"))
    m.add_argument("--units", type=int, default=1000)
    m.add_argument("--seed", type=int, default=1)
    m.add_argument("--overlap", type=float, default=0.0)
    for name, d in (("gap", 1.0), ("recognition", 0.2), ("broad", 0.5), ("pull", 0.0), ("known", 0.0), ("drift", 0.0)):
        m.add_argument("--" + name, type=float, default=d)
    for name, d in (("proposals", 4), ("turns", 10), ("attempts", 1)):
        m.add_argument("--" + name, type=int, default=d)
    m.add_argument("--count", choices=("neither", "not_ai"), default="neither")
    o = p.parse_args(argv)
    try:
        if o.cmd == "check":
            lo, hi = share_range(o.hits, o.runs)
            print("The idea appeared in %d of %d runs of the AI alone." % (o.hits, o.runs))
            print("Share of such runs that would contain it: between %.1f and %.1f percent (95 percent confidence)." % (100 * lo, 100 * hi))
            if o.hits:
                print("The AI can reach this idea without your input.")
            else:
                print("This does not show that the AI cannot reach it. It limits how often it would.")
        elif o.cmd == "analyse":
            print(json.dumps(analyse(o.data, o.reference) if o.reference else analyse_values(o.data), indent=1))
        elif (min(o.units - 1, o.proposals, o.turns, o.attempts) < 1 or not all(0 <= x <= 1 for x in (o.overlap, o.broad, o.pull, o.known, o.drift))
              or not all(0 <= x < 100 for x in (o.gap, o.recognition))):
            raise ValueError("a value of the calculation is outside its range")
        elif o.model == "ideas":
            print(json.dumps(simulate_ideas(o.units, o.overlap, o.seed, count=o.count), indent=1))
        else:
            print(json.dumps(simulate_image(o.units, o.seed, gap=o.gap, recognition=o.recognition, broad=o.broad, pull=o.pull,
                                            known=o.known, drift=o.drift, proposals=o.proposals, turns=o.turns,
                                            attempts=o.attempts), indent=1))
    except (ValueError, OSError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
