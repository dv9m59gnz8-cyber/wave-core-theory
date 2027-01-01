#!/usr/bin/env python3
"""Keep who decided apart from who said it first.

A record holds one decision per line (JSON Lines). This program checks each line against the
log of messages and prints what an AI agent may treat as an instruction. Standard library only.
Nothing is sent anywhere.

  python3 decision_record.py check   decisions.jsonl log.jsonl    list the problems (exit code 1 if any)
  python3 decision_record.py brief   decisions.jsonl log.jsonl    print the hand-off for the next agent
  python3 decision_record.py add     decisions.jsonl log.jsonl    add one line, read as JSON from standard input

Log line:     {"id": "m3", "by": "maria", "role": "person", "text": "..."}   role: person or ai
Record line:  {"id": "d2", "kind": "choice", "text": "...", "status": "accepted",
               "proposed_by": "agent-a", "decided_by": "maria",
               "evidence": [{"msg": "m3", "quote": "...", "answers": "m2"}],
               "why": "...", "supersedes": "d1"}

Status:  stated      a person gave it in their own words
         accepted    someone else proposed it and a person agreed
         rejected    a person refused it
         proposed    nobody has decided yet
Rule:    stated, accepted, and rejected need words copied exactly from a message of the
         person who decided. Without them the line counts as proposed. An AI system can
         propose, but it cannot decide.
Limit:   the program checks that the words exist and who wrote them, not what they mean.
         A joke, a remark taken back in the next sentence, or a condition later in the sentence
         passes. The brief prints the words, so that a person can read each line once.
"""
import json, os, re, sys

STATUS = {"stated", "accepted", "rejected", "proposed"}
KIND = {"goal", "limit", "term", "choice", "fact"}
SHORT = 12                                            # a quote this short says yes, but not to what
CUT = re.compile(r"[A-Za-z0-9][A-Za-z0-9]")
NOT = re.compile(r"\b(not|no|never|don't|doesn't|won't|can't|cannot|without|dont|doesnt|wont|cant|instead of)\b|n't\b", re.I)


def load(path, need):
    """lines of a JSON Lines file as dictionaries; stops with the line number if one is broken"""
    out = []
    with open(path, encoding="utf-8-sig") as f:
        for n, l in enumerate(f, 1):
            if not l.strip():
                continue
            try:
                d = json.loads(l)
                assert isinstance(d, dict) and all(isinstance(d.get(k), str) and d[k] for k in need)
                assert isinstance(d.get("evidence", []), list) and all(isinstance(e, dict) and isinstance(e.get("quote"), str) for e in d.get("evidence", []))
            except (ValueError, AssertionError):
                sys.exit(f"{path}, line {n}: not readable. Each line is one JSON object with {', '.join(need)} as text.")
            out.append(d)
    return out


def index(path):
    """messages by id, each with its place in the log"""
    lines = load(path, ("id", "by", "text"))
    if len({m["id"] for m in lines}) < len(lines):
        sys.exit(f"{path}: an id is used twice.")
    return {m["id"]: dict(m, n=n) for n, m in enumerate(lines)}


def flat(s):
    return re.sub(r"\s+", " ", s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')).strip()


def sentence(text, quote):
    """the sentence that contains the quote, or None if the quote begins or ends inside a word"""
    for m in re.finditer(re.escape(quote), text):
        a, b = m.span()
        if CUT.search(text[max(0, a - 1):a + 1]) or CUT.search(text[b - 1:b + 1]):
            continue
        stops = [0] + [x.end() for x in re.finditer(r"[.!?;](?=\s|$)|[。！？]", text)] + [len(text)]
        return text[max(x for x in stops if x <= a):min(x for x in stops if x >= b)].strip()


def verify(d, log):
    """(status that the log supports, problems)"""
    bad = []
    if d.get("status") not in STATUS:
        bad.append(f"unknown status {d.get('status')!r}")
    if d.get("kind") not in KIND:
        bad.append(f"unknown kind {d.get('kind')!r}")
    if not d.get("text") or not d.get("proposed_by"):
        bad.append("text and proposed_by are required")
    if d.get("status") == "proposed":
        if d.get("decided_by"):
            bad.append("a proposal has no decided_by")
        return "proposed", bad
    who, ok = d.get("decided_by"), False
    if not who:
        bad.append("decided_by is missing")
    if d.get("status") == "stated" and who != d.get("proposed_by"):
        bad.append("stated means that the person who decided also gave the words; use accepted")
    for e in d.get("evidence") or []:
        m, quote = log.get(e.get("msg")), flat(e.get("quote", ""))
        if not m:
            bad.append(f"message {e.get('msg')} is not in the log"); continue
        if m["by"] != who:
            bad.append(f"message {m['id']} is from {m['by']}, not from {who}"); continue
        if m.get("role") != "person":
            bad.append(f"message {m['id']} is not marked as written by a person; only a person can decide"); continue
        whole = sentence(flat(m["text"]), quote) if quote else None
        if not whole:
            bad.append(f"the quote is not in message {m['id']}"); continue
        if len(quote) <= SHORT and quote != flat(m["text"]):
            bad.append(f"'{quote}' is only a part of message {m['id']}: quote the whole sentence"); continue
        if len(quote) <= SHORT:
            asked = log.get(e.get("answers"))
            between = [x for x in log.values() if asked and asked["n"] < x["n"] < m["n"]]
            if not asked or asked["by"] != d.get("proposed_by") or asked["n"] >= m["n"] or between:
                bad.append(f"'{quote}' is short: add 'answers' with the message of {d.get('proposed_by')} directly before it"); continue
            if d.get("status") == "stated":
                bad.append(f"'{quote}' is too short for 'stated': quote the sentence that gives the decision"); continue
        if NOT.search(whole.replace(quote, " ", 1)):
            bad.append(f"the quote leaves out a negation in message {m['id']}: quote the whole sentence"); continue
        if whole.endswith("?") and not quote.endswith("?"):
            bad.append(f"the quote is part of a question in message {m['id']}"); continue
        if re.match(r"(if|when|unless|once|as soon as)\b", whole, re.I) and quote != whole:
            bad.append(f"the quote leaves out a condition in message {m['id']}: quote the whole sentence"); continue
        ok = True
    if not ok and not bad:
        bad.append("no quote from the person who decided")
    return (d.get("status") if ok and not bad else "proposed"), bad


def read(lines, messages):
    seen, last, out = set(), {}, []
    for d in lines:
        status, bad = verify(d, messages)
        if d.get("id") in seen or not d.get("id"):
            bad.append("the id is missing or used twice"); status = "proposed"
        if d.get("supersedes") and d["supersedes"] not in seen:
            bad.append(f"supersedes an unknown line {d['supersedes']}"); status = "proposed"
        place = [messages[e["msg"]]["n"] for e in d.get("evidence") or [] if e.get("msg") in messages]
        if d.get("supersedes") in last and status != "proposed" and max(place) <= last[d["supersedes"]]:
            bad.append(f"the quote is not later than the quote of {d['supersedes']}, so it cannot replace that line"); status = "proposed"
        if place and status != "proposed":
            last[d.get("id")] = max(place)
        seen.add(d.get("id"))
        out.append([d, status, bad])
    gone = {d["supersedes"] for d, status, _ in out if d.get("supersedes") and status in ("stated", "accepted", "rejected")}
    return [(d, "superseded" if d.get("id") in gone else s, b) for d, s, b in out]


def brief(rows):
    part = lambda s: [d for d, status, _ in rows if status in s]
    words = lambda d: " ".join(f"Words: \"{flat(e['quote'])}\" ({e['msg']})" for e in d.get("evidence") or [])
    line = lambda d: f"- [{flat(d['id'])}] {flat(d['text'])}" + (f" Reason: {flat(str(d['why']))}" if d.get("why") else "")
    out = ["DECIDED (act on these)"]
    out += [line(d) + f" ({'stated' if s == 'stated' else 'proposed by ' + d['proposed_by'] + ', accepted'} by {d['decided_by']}) {words(d)}"
            for d, s, _ in rows if s in ("stated", "accepted")] or ["- none"]
    out += ["", "REFUSED (do not bring these back as new ideas)"] + ([line(d) + f" (refused by {d['decided_by']}) {words(d)}" for d in part({"rejected"})] or ["- none"])
    out += ["", "NOT DECIDED (these are not instructions; ask before acting)"] + ([line(d) + f" (proposed by {d['proposed_by']})" for d in part({"proposed"})] or ["- none"])
    return "\n".join(out)


def main(a):
    if len(a) != 3 or a[0] not in ("check", "brief", "add"):
        sys.exit(__doc__)
    need, messages = ("id", "text", "proposed_by"), index(a[2])
    if a[0] == "add":
        new = sys.stdin.read()
        try:
            d = json.loads(new)
            assert isinstance(d, dict) and all(isinstance(d.get(k), str) and d[k] for k in need)
        except (ValueError, AssertionError):
            sys.exit(f"Not added: give one JSON object with {', '.join(need)} as text.")
        old = load(a[1], need) if os.path.exists(a[1]) else []
        d, status, bad = read(old + [d], messages)[-1]
        if bad:
            sys.exit("Not added: " + "; ".join(bad))
        with open(a[1], "a+b") as f:
            if f.tell() and (f.seek(-1, 2), f.read(1))[1] != b"\n":
                f.write(b"\n")
            f.write((json.dumps(d, ensure_ascii=False) + "\n").encode("utf-8"))
        print("Added", d["id"], "as", status); return
    rows = read(load(a[1], need), messages)
    if a[0] == "brief":
        print(brief(rows)); return
    for d, status, bad in rows:
        for b in bad:
            print(f"{d.get('id')}: {b}. Counted as {status}.")
    n = sum(bool(b) for _, _, b in rows)
    print(f"{len(rows)} lines, {n} with problems.")
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
