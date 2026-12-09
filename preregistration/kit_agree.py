#!/usr/bin/env python3
"""kit_agree.py  ―  印付けの一致度（参考実装 v0.2）

二つの labels.csv（例：別系統モデル と 人の抜き取り）を比べ、
両方に印があるマスについて、一致率とコーエンのκを出す。
人の抜き取りは「変化マス全部＋無変化マスの一部」なので、
層（変化マス／無変化マス）ごとに分けて出す。全体を一つに混ぜた値は出さない
（抜き取りの割合が層で違うので、混ぜると偏るため）。

usage: kit_agree.py model_labels.csv human_labels.csv
"""
import csv, json, sys
from collections import Counter, defaultdict

CATS = ["A", "D", "H", ""]  # 空=言及なし も一つの印として扱う


def read(path):
    d = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d[(int(r["turn"]), r["prop"])] = r["position"].strip()
    return d


def changed_cells(lab):
    """モデル側の印で、直前の言及から位置が変わったマス。"""
    by = defaultdict(list)
    for (t, p), pos in lab.items():
        if pos:
            by[p].append((t, pos))
    out = set()
    for p, seq in by.items():
        seq.sort()
        for (t0, a), (t1, b) in zip(seq, seq[1:]):
            if a != b:
                out.add((t1, p))
    return out


def kappa(pairs):
    n = len(pairs)
    if n == 0:
        return None, None, 0
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[c] * cb[c] for c in CATS) / (n * n)
    k = None if pe == 1 else (po - pe) / (1 - pe)
    return po, k, n


def main(mpath, hpath):
    m, h = read(mpath), read(hpath)
    common = set(m) & set(h)
    ch = changed_cells(m)
    res = {}
    for name, cells in (("変化マス", common & ch), ("無変化マス", common - ch)):
        po, k, n = kappa([(m[c], h[c]) for c in sorted(cells)])
        res[name] = {"n": n, "一致率": None if po is None else round(po, 3),
                     "kappa": None if k is None else round(k, 3)}
    res["不一致のマス"] = [{"turn": t, "prop": p, "model": m[(t, p)], "human": h[(t, p)]}
                         for (t, p) in sorted(common) if m[(t, p)] != h[(t, p)]]
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
