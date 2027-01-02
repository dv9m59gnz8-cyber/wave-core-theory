#!/usr/bin/env python3
"""Who used each word first: you, or the AI?

Counts first uses in an exported chat history (the conversations*.json files of a
ChatGPT data export) and compares the result with what message volume alone would give.
Runs on your computer. Sends nothing. Prints numbers only, unless you ask for words.

  python3 first_use.py PATH                     PATH: a .json file, a folder, or the export .zip
  python3 first_use.py PATH --terms core,echo   also report these terms one by one
  python3 first_use.py PATH --until 2026-04     ignore messages from this month on
  python3 first_use.py PATH --max-chars 300     your longer messages are treated as pasted text
  python3 first_use.py PATH --all-branches      include replies you regenerated or edited away
  python3 first_use.py PATH --shuffle 1000      also put the conversations in random order 1000 times

The comparison: suppose a word appears in c messages of yours and a messages of the AI.
If only volume mattered, the earliest of those messages would be the AI's with
probability a / (a + c). The mean of this value over all words is the expected share.
--shuffle gives a stricter comparison: each conversation stays as it is, only the order of
the conversations changes, so turn-taking and repeated words inside a conversation are kept.
It shows whether the actual order of your conversations is unusual. It cannot show which side
tends to bring a word into a conversation; for that, see "same conversation" in the output.
"""
import argparse, collections, datetime, io, json, pathlib, random, re, statistics, sys, zipfile

WORD = re.compile(r"[一-龥々]{2,4}|[ァ-ヴー]{3,}|[가-힣]{2,}|[^\W\d_]{4,}", re.U)
CJK = re.compile(r"[぀-ヿ一-龥々]")


def words(text):
    out = set()
    for m in WORD.finditer(text):
        w = m.group(0)
        if CJK.search(w) and not re.fullmatch(r"[一-龥々]{2,4}|[ァ-ヴー]{3,}", w):
            out.update(re.findall(r"[一-龥々]{2,4}|[ァ-ヴー]{3,}", w))
        else:
            out.add(w.lower())
    return out


def files(path):
    p = pathlib.Path(path)
    if p.is_dir():
        for f in sorted(p.glob("conversations*.json")):
            yield json.loads(f.read_text(encoding="utf-8"))
    elif p.suffix == ".zip":
        with zipfile.ZipFile(p) as z:
            for n in sorted(z.namelist()):
                if re.search(r"(^|/)conversations[^/]*\.json$", n):
                    yield json.load(io.TextIOWrapper(z.open(n), encoding="utf-8"))
    else:
        yield json.loads(p.read_text(encoding="utf-8"))


def messages(path, all_branches=False):
    """(time, conversation, position, 'person'|'ai', text), in order of time."""
    out = []
    for chats in files(path):
        for k, chat in enumerate(chats):
            m = chat.get("mapping") or {}
            ids = list(m)
            if not all_branches and chat.get("current_node") in m:
                ids, n = [], chat["current_node"]
                while n in m:
                    ids.append(n)
                    n = m[n].get("parent")
                ids.reverse()
            for i, n in enumerate(ids):
                x = m[n].get("message") or {}
                role = (x.get("author") or {}).get("role")
                if role not in ("user", "assistant") or not x.get("create_time"):
                    continue
                parts = (x.get("content") or {}).get("parts") or []
                text = "\n".join(p if isinstance(p, str) else (p.get("text") or "") if isinstance(p, dict) else "" for p in parts)
                if text.strip():
                    out.append((x["create_time"], chat.get("conversation_id") or str(k), i, "person" if role == "user" else "ai", text))
    return sorted(out, key=lambda o: o[:3])


def count(msgs, max_chars=300, least=(3, 5, 10)):
    """All the numbers, as a dictionary."""
    use = [o for o in msgs if o[3] == "ai" or len(o[4]) <= max_chars]
    first, n = {"person": {}, "ai": {}}, {"person": collections.Counter(), "ai": collections.Counter()}
    for i, (_, _, _, who, text) in enumerate(use):
        for w in words(text):
            first[who].setdefault(w, i)
            n[who][w] += 1
    c, a, fc, fa = n["person"], n["ai"], first["person"], first["ai"]
    size = {w: sum(len(o[4]) for o in use if o[3] == w) for w in ("person", "ai")}
    r = {"messages_person": sum(o[3] == "person" for o in use), "messages_ai": sum(o[3] == "ai" for o in use),
         "left_out_as_pasted": len(msgs) - len(use), "characters_person": size["person"], "characters_ai": size["ai"],
         "ai_characters_per_person_character": round(size["ai"] / max(1, size["person"]), 1), "by_threshold": []}
    for k in least:
        both = [w for w in c if c[w] >= k and a[w] >= k]
        from_ai = [w for w in a if a[w] >= k and (w not in fc or fa[w] < fc[w])]
        from_person = [w for w in c if c[w] >= k and (w not in fa or fc[w] < fa[w])]
        pct = lambda x, y: round(100 * x / y, 1) if y else None
        r["by_threshold"].append({
            "used_at_least": k, "words_used_by_both": len(both),
            "ai_first_percent": pct(sum(fa[w] < fc[w] for w in both), len(both)),
            "expected_from_volume_percent": pct(sum(a[w] / (a[w] + c[w]) for w in both), len(both)),
            "words_introduced_by_ai": len(from_ai), "of_these_person_ever_used_percent": pct(sum(w in fc for w in from_ai), len(from_ai)),
            "words_introduced_by_person": len(from_person), "of_these_ai_ever_used_percent": pct(sum(w in fa for w in from_person), len(from_person))})
    return r, use


BANDS = ((0, .75), (.75, .9), (.9, .97), (.97, 1.01))


def shuffle(use, k=5, times=1000, names=(), seed=1):
    """Share of words first used by the AI when whole conversations are put in random order."""
    found = [words(o[4]) for o in use]
    c, a = collections.Counter(), collections.Counter()
    for o, ws in zip(use, found):
        (c if o[3] == "person" else a).update(ws)
    both = {w for w in c if c[w] >= k and a[w] >= k}
    band = {w: next(i for i, (lo, hi) in enumerate(BANDS) if lo <= a[w] / (a[w] + c[w]) < hi) for w in both}
    size = collections.Counter(band.values())
    chats, named, used = {}, {}, {}
    for o, ws in zip(use, found):                     # in each conversation: who used the word first?
        chat = chats.setdefault(o[1], {})
        for w in ws & both:
            chat.setdefault(w, o[3] == "ai")
            used.setdefault((o[1], w), set()).add(o[3])
        for t in names:
            if t.lower() in o[4].lower():
                named.setdefault(o[1], {}).setdefault(t, o[3] == "ai")

    def share(order):
        got, hit = {}, {}
        for i in order:
            for w, ai in chats[i].items():
                got.setdefault(w, ai)
            for t, ai in named.get(i, {}).items():
                hit.setdefault(t, ai)
        per = collections.Counter(band[w] for w, ai in got.items() if ai)
        return 100 * sum(got.values()) / len(got), [100 * per[b] / size[b] if size[b] else None for b in range(len(BANDS))], sum(hit.values())

    same = [[chats[i][w] for (i, w), who in used.items() if len(who) == 2 and band[w] == b] for b in range(len(BANDS))]
    part = lambda x: round(100 * sum(x) / len(x), 1) if x else None
    real, order, rnd, runs = share(list(chats)), list(chats), random.Random(seed), []
    for _ in range(times):
        rnd.shuffle(order)
        runs.append(share(order))
    runs_all = sorted(r[0] for r in runs)
    cut = lambda q: runs_all[min(times - 1, int(q * times))]
    return {"times": times, "used_at_least": k, "words": len(both), "observed_percent": round(real[0], 1),
            "shuffled_median_percent": round(statistics.median(runs_all), 1), "shuffled_middle_95_percent": [round(cut(.025), 1), round(cut(.975), 1)],
            "same_conversation_cases": sum(map(len, same)), "same_conversation_ai_first_percent": part([x for q in same for x in q]),
            "by_volume_share": [{"ai_share_of_messages": f"{lo:.0%} to {min(hi, 1):.0%}", "words": size[b], "observed_percent": round(real[1][b], 1),
                                 "expected_from_volume_percent": part([a[w] / (a[w] + c[w]) for w in both if band[w] == b]),
                                 "same_conversation_cases": len(same[b]), "same_conversation_ai_first_percent": part(same[b]),
                                 "shuffled_median_percent": round(statistics.median(r[1][b] for r in runs), 1)} for b, (lo, hi) in enumerate(BANDS) if size[b]],
            **({"terms_first_ai": real[2], "terms": len(names), "shuffled_runs_with_at_least_as_many": sum(r[2] >= real[2] for r in runs),
                "shuffled_median_terms_first_ai": statistics.median(r[2] for r in runs)} if names else {})}


def terms(use, names):
    """First use of each term, found as a part of the text."""
    out = []
    for t in names:
        hit = {"person": [], "ai": []}
        for i, o in enumerate(use):
            if t.lower() in o[4].lower():
                hit[o[3]].append(i)
        p, a = hit["person"], hit["ai"]
        month = lambda x: datetime.datetime.fromtimestamp(use[x[0]][0], datetime.timezone.utc).strftime("%Y-%m") if x else None
        out.append({"term": t, "first": None if not (p or a) else "ai" if a and (not p or a[0] < p[0]) else "person",
                    "person_month": month(p), "ai_month": month(a), "messages_person": len(p), "messages_ai": len(a),
                    "chance_ai_first": round(len(a) / (len(a) + len(p)), 3) if p or a else None})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path"); ap.add_argument("--terms", default=""); ap.add_argument("--until", default="9999")
    ap.add_argument("--max-chars", type=int, default=300); ap.add_argument("--all-branches", action="store_true"); ap.add_argument("--shuffle", type=int, default=0); ap.add_argument("--json", action="store_true")
    g = ap.parse_args()
    ms = [o for o in messages(g.path, g.all_branches) if datetime.datetime.fromtimestamp(o[0], datetime.timezone.utc).strftime("%Y-%m") < g.until]
    if not ms:
        sys.exit("No messages found.")
    r, use = count(ms, g.max_chars)
    names = [t.strip() for t in g.terms.split(",") if t.strip()]
    if names:
        r["terms"] = terms(use, names)
    if g.shuffle:
        r["shuffle"] = shuffle(use, times=g.shuffle, names=names)
    if g.json:
        print(json.dumps(r, ensure_ascii=False, indent=1)); return
    print(f"You: {r['messages_person']:,} messages, {r['characters_person']:,} characters ({r['left_out_as_pasted']:,} longer messages left out)")
    print(f"AI:  {r['messages_ai']:,} messages, {r['characters_ai']:,} characters")
    print(f"For each character you typed, the AI wrote {r['ai_characters_per_person_character']}.\n")
    for b in r["by_threshold"]:
        print(f"Words both of you used in {b['used_at_least']}+ messages: {b['words_used_by_both']:,}. The AI was first in {b['ai_first_percent']}%. Volume alone would give {b['expected_from_volume_percent']}%.")
    for t in r.get("terms", []):
        print(f"{t['term']}: first {t['first']}; you {t['messages_person']} ({t['person_month']}), AI {t['messages_ai']} ({t['ai_month']}); chance of AI first {t['chance_ai_first']}")
    if g.shuffle:
        h = r["shuffle"]
        print(f"\nConversations in random order, {h['times']:,} times: the AI was first in {h['shuffled_median_percent']}% (middle 95%: {h['shuffled_middle_95_percent'][0]} to {h['shuffled_middle_95_percent'][1]}). In your history: {h['observed_percent']}%.")
        print(f"Same conversation, used by both sides: the AI was first in {h['same_conversation_ai_first_percent']}% of {h['same_conversation_cases']:,} cases.")


if __name__ == "__main__":
    main()
