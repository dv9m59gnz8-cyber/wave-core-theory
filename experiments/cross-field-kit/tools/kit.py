#!/usr/bin/env python3
"""Tools for the cross-field comparison (Section 8 of
"Three Terms as a Common Descriptive Scheme Across Fields", version 1).

Standard library only. Commands:
  assign    balanced random assignment of pairs to conditions and case orders
  screen    list words from wordlist.json found in a case text (rule C3)
  mask      replace listed words in a retyped list with one symbol (Section 8.5)
  kappa     Cohen's kappa for two coders
  validate  check the data files against the expected columns and values
  fingerprint  SHA-256 of files (rule C5)

These tools prepare and check materials. They do not analyse outcomes and
their output is not evidence for or against any prediction.
"""
import argparse, csv, hashlib, json, os, random, re, sys

CONDITIONS = ["A", "B", "C"]
MASK = "〔語〕"

def assign(n_pairs, cases, seed, conditions=CONDITIONS):
    """Each pair gets one condition and an ordered pair of two distinct cases.
    Conditions are balanced in blocks; within each condition the ordered case
    pairs are cycled so that case x position x condition is as even as the
    numbers allow. The seed fixes the result."""
    if len(cases) < 2:
        raise ValueError("at least two cases are required")
    rng = random.Random(seed)
    ordered = [(a, b) for a in cases for b in cases if a != b]
    rows, per_cond = [], {c: [] for c in conditions}
    ids = list(range(1, n_pairs + 1))
    for start in range(0, n_pairs, len(conditions)):
        block = conditions[:]
        rng.shuffle(block)
        for pid, cond in zip(ids[start:start + len(conditions)], block):
            per_cond[cond].append(pid)
    for cond in conditions:
        cyc = ordered[:]
        rng.shuffle(cyc)
        for k, pid in enumerate(per_cond[cond]):
            a, b = cyc[k % len(cyc)]
            rows.append({"pair_id": pid, "condition": cond, "case_first": a, "case_second": b})
    rows.sort(key=lambda r: r["pair_id"])
    return rows

def load_words(path, lang):
    with open(path, encoding="utf-8") as f:
        words = json.load(f)[lang]
    return sorted(set(words), key=lambda w: (-len(w), w))

def _pattern(words, lang):
    if lang == "en":
        return re.compile(r"\b(" + "|".join(re.escape(w) for w in words) + r")\b", re.IGNORECASE)
    return re.compile("|".join(re.escape(w) for w in words))

def screen(text, words, lang):
    """Return (word, count) for listed words found in the text."""
    found = {}
    for m in _pattern(words, lang).finditer(text):
        k = m.group(0).lower() if lang == "en" else m.group(0)
        found[k] = found.get(k, 0) + 1
    return sorted(found.items())

def mask(text, words, lang):
    return _pattern(words, lang).sub(MASK, text)

def kappa(a, b):
    """Cohen's kappa for two equally long lists of category labels."""
    if len(a) != len(b) or not a:
        raise ValueError("two non-empty lists of equal length are required")
    n = len(a)
    cats = sorted(set(a) | set(b))
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    if pe == 1.0:
        return 1.0
    return (po - pe) / (1 - pe)

SCHEMAS = {
    "pairs.csv": {"pair_id": int, "condition": CONDITIONS, "field_1": str, "field_2": str,
                  "knew_terms_1": ["0", "1"], "knew_terms_2": ["0", "1"],
                  "case_first": str, "case_second": str, "excluded": ["0", "1"], "exclusion_reason": None},
    "coding.csv": {"pair_id": int, "case_id": str, "item_no": int, "coder": str,
                   "judgement": ["hit", "partial", "none", "not_specific"], "key_id": None},
    "times.csv": {"pair_id": int, "case_id": str, "t_first_hit_sec": None, "censored": ["0", "1"],
                  "t_individual_done_sec": None},
    "transfer.csv": {"participant_id": str, "pair_id": int, "case_id": str, "key_id": str, "identified": ["0", "1"]},
}

def schema_name(path):
    """The schema is chosen by the end of the file name: 'coding.csv' and 'm5.coding.csv' both use coding.csv."""
    base = os.path.basename(path)
    for n in SCHEMAS:
        if base == n or base.endswith("." + n):
            return n
    return None

def line_labels(rows, coder):
    """One label per line of a joint sheet for one coder. A line coded with two rows (rule B5) gets a combined label."""
    out = {}
    for r in rows:
        if r["coder"] != coder:
            continue
        lab = r["judgement"] + (":" + r["key_id"] if r["judgement"] in ("hit", "partial") else "")
        out.setdefault((r["pair_id"], r["case_id"], r["item_no"]), []).append(lab)
    return {k: "+".join(sorted(v)) for k, v in out.items()}

def validate(path):
    name = schema_name(path)
    if name is None:
        return ["unknown file name: %s (the name must end with one of %s)" % (os.path.basename(path), ", ".join(sorted(SCHEMAS)))]
    schema, errors, seen = SCHEMAS[name], [], set()
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        missing = [c for c in schema if c not in (reader.fieldnames or [])]
        if missing:
            return ["missing columns: " + ", ".join(missing)]
        for i, row in enumerate(reader, start=2):
            for col, rule in schema.items():
                v = row[col]
                if rule is None:
                    continue
                if rule is int:
                    if not re.fullmatch(r"\d+", v or ""):
                        errors.append("line %d: %s must be a whole number, got %r" % (i, col, v))
                elif rule is str:
                    if not v:
                        errors.append("line %d: %s is empty" % (i, col))
                elif v not in rule:
                    errors.append("line %d: %s must be one of %s, got %r" % (i, col, "/".join(rule), v))
            if name == "coding.csv" and row["judgement"] in ("hit", "partial") and not row["key_id"]:
                errors.append("line %d: key_id is required when judgement is hit or partial" % i)
            if name == "coding.csv":
                k = (row["pair_id"], row["case_id"], row["item_no"], row["coder"])
                if (k, row["key_id"]) in seen:
                    errors.append("line %d: duplicate row for the same line, coder and key_id" % i)
                if any(s[0] == k for s in seen) and row["judgement"] not in ("hit", "partial"):
                    errors.append("line %d: a second row for the same line is allowed only for hit or partial" % i)
                seen.add((k, row["key_id"]))
            if name == "times.csv":
                if row["censored"] == "0" and not re.fullmatch(r"\d+(\.\d+)?", row["t_first_hit_sec"] or ""):
                    errors.append("line %d: t_first_hit_sec is required when censored is 0" % i)
            if name == "pairs.csv":
                if row["case_first"] and row["case_first"] == row["case_second"]:
                    errors.append("line %d: the two cases must differ" % i)
                if row["excluded"] == "1" and not row["exclusion_reason"]:
                    errors.append("line %d: exclusion_reason is required when excluded is 1" % i)
    return errors

def fingerprint(paths):
    out = []
    for p in paths:
        with open(p, "rb") as f:
            out.append((hashlib.sha256(f.read()).hexdigest(), p))
    return out

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("assign"); p.add_argument("--pairs", type=int, required=True)
    p.add_argument("--cases", nargs="+", required=True); p.add_argument("--seed", type=int, required=True)
    p.add_argument("--out", required=True)
    for name in ("screen", "mask"):
        p = sub.add_parser(name); p.add_argument("file"); p.add_argument("--lang", choices=["ja", "en"], required=True)
        p.add_argument("--words", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "wordlist.json"))
    p = sub.add_parser("kappa"); p.add_argument("file"); p.add_argument("--coders", nargs=2, required=True)
    p = sub.add_parser("validate"); p.add_argument("files", nargs="+")
    p = sub.add_parser("fingerprint"); p.add_argument("files", nargs="+")
    a = ap.parse_args(argv)
    if a.cmd == "assign":
        rows = assign(a.pairs, a.cases, a.seed)
        with open(a.out, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["pair_id", "condition", "case_first", "case_second"])
            w.writeheader(); w.writerows(rows)
        print("wrote %d rows to %s (seed %d)" % (len(rows), a.out, a.seed))
    elif a.cmd in ("screen", "mask"):
        words = load_words(a.words, a.lang)
        with open(a.file, encoding="utf-8") as f:
            text = f.read()
        if a.cmd == "screen":
            found = screen(text, words, a.lang)
            for w_, n in found:
                print("%s\t%d" % (w_, n))
            print("%d listed word(s) found" % len(found))
            return 1 if found else 0
        sys.stdout.write(mask(text, words, a.lang))
    elif a.cmd == "kappa":
        with open(a.file, encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        c1, c2 = a.coders
        l1, l2 = line_labels(rows, c1), line_labels(rows, c2)
        both = sorted(set(l1) & set(l2))
        if not both:
            print("no items coded by both coders"); return 1
        k = kappa([l1[x] for x in both], [l2[x] for x in both])
        print("items coded by both: %d" % len(both)); print("Cohen's kappa: %.3f" % k)
    elif a.cmd == "validate":
        bad = 0
        for p_ in a.files:
            errs = validate(p_)
            print("%s: %s" % (p_, "ok" if not errs else "%d problem(s)" % len(errs)))
            for e in errs:
                print("  " + e)
            bad += bool(errs)
        return 1 if bad else 0
    elif a.cmd == "fingerprint":
        for h, p_ in fingerprint(a.files):
            print("%s  %s" % (h, p_))
    return 0

if __name__ == "__main__":
    sys.exit(main())
