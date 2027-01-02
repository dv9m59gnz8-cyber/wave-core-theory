#!/usr/bin/env python3
"""Keep who decided apart from who said it first.

A record holds one decision per line (JSON Lines). This program checks each line against the
log of messages and prints what an AI agent may treat as an instruction. Standard library only.
Nothing is sent anywhere. Negations, questions, and conditions are checked in English and Japanese.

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
         can pass. The Japanese checks are lists of words and miss what is not in them.
         The brief prints the words, so that a person can read each line once.
"""
import bisect, json, os, re, sys

STATUS = {"stated", "accepted", "rejected", "proposed"}
KIND = {"goal", "limit", "term", "choice", "fact"}
SHORT = 12                                            # a quote this short says yes, but not to what
CUT = re.compile(r"[A-Za-z0-9][A-Za-z0-9]")
NOT = re.compile(r"\b(not|no|never|don't|doesn't|won't|can't|cannot|without|dont|doesnt|wont|cant|instead of)\b|n't\b", re.I)

# Japanese: the verb, its negation, and the question come at the end of the sentence. The part after the
# quote is therefore compared with a short list of harmless endings; everything else is refused.
# Before the quote only a condition matters, because a negation there belongs to another verb.
# All patterns work on short pieces of text, so that the time grows with the length of a message and not faster.
KANA = re.compile(r"[\u3040-\u30ff\uff66-\uff9f]")
KANJI = re.compile(r"[\u4e00-\u9fff]")
LONG, PLACES, LIST = 2000, 20, 200                     # characters before a quote, places, and list lines that are examined
MARKS = str.maketrans({"\u2753": "？", "\u2754": "？", "\u2049": "？", "\u203c": "！", "\u2757": "！", "\u2755": "！", "\ufe0e": None, "\ufe0f": None})
REFUSE_MARK = re.compile("[×\u2715\u2717\u2718\u274c\u274e\u2716\u26d4\U0001f6ab\U0001f645\U0001f44e\U0001f914\U0001f937\U0001f6d1\U0001f196\U0001f232\U0001f928\U0001f644]")
FILL = re.compile("[\\s、。．.,!！」』）)（(…〜～ー♪笑wｗ^＾\u200d\u20e3\u2190-\u21ff\u2600-\u27bf\u2b00-\u2bff\U0001f000-\U0001faff]+")
END_JA = re.compile(r"(て)?(ください|下さい|ほしいです|欲しいです|ほしい|欲しい|くれますか|もらえますか|おきます|いきます|(で|を)?お願い(します|いたします|致します))?"
                    r"(です|ます|にします|にしてください|にして|で)?(ね|よ|わ)?")
BYE_JA = re.compile(r"(どうぞ)?(よろしく|宜しく)?(お願い(します|いたします|致します|申し上げます)?)?(ね|です)?|ありがとう(ございます)?|助かります|以上(です)?|すみません")
SOFT_JA = re.compile(r"^(そういえば|例えば|たとえば|それなら|それだったら|だったら|できれば|できたら|よければ|よかったら|可能なら|可能であれば|これまで|今まで|(それと)?(あと|後)は?[、,\s])|ながら|さようなら|同時に|もしもし|限りが|限りなく|実際|国際|今後|午後|最後|前後")
OPEN_JA = re.compile(r"(?<!か)[、,はがをにの]\s*$")
NEXT_JA = re.compile(r"[?？]|は([、,\u4e00-\u9fff]|いけ|だめ|ダメ|なし|なく|ない|やめ(て|ま|よ|る|と)|しな|せず|まだ)|[がをにでともの](?!$)|って|ください|下さい|ない|ません|いけ|だめ|ダメ|駄目|(禁止|不可|不要|中止)(で|$|[。\s])"
                     r"|いい(です)?(か|よね|[?？])|大丈夫(です)?(か|[?？])|よろしいで|か[?？。\n]|かどうか|かは|かも|(予定|必要|つもり|わけ|べき|方向|件|話|案)[はがもでにな]|場合|前に|まで|なら|なんて|など"
                     r"|ほしく|欲しく|しまう|しまわ|おか(ない|なく)|もらって[はも]|もらっちゃ|もらうと")
NEW_JA = re.compile(r"はい(?!け)|はじめ|はっきり|はやく|はやめに|はがき|がんば|でも(?!い)|では(?!な|だめ|ダメ|いけ)|でき|ですので|ですから|にんじん|にもつ|とりあえず|とりいそぎ|ところで|とても|とにかく|ときどき|ともかく|ともだち|もし|もう|もっと|ものすご|もちろん|もともと|もらっ(?!て[はも]|ちゃ)|とくに|で[、,]|のちほど|のんびり|のこり|のりもの|にちよう|どようび")
IF_JA = re.compile(r"(たら(?![いの])|だら|なら(?![べぶびずな])|[れえけせてめべげ]ば|場合|次第|しだい(?!に)|限り|かぎり|以外|もし|たぶん|多分|おそらく|きっと|言うには|話だと|話では|仮に|いわく|によると|によれば|除いて|除き|前提[でにと]|条件[でにと]|に応じ|(時点|段階|タイミング)で|(承認|許可|同意|了承)のもと|必要(です|だ)?が|まだ[^、。]{1,20}(が|けど)|待って)"
                   r"|(とき|(?<![0-9０-９〇一二三四五六七八九十半])時|際|まで|うち|以降|てから|後|のち|あと|[うえ上]で|だけ|のみ)(は|に|には|で|だけ|のみ|にだけ|にのみ|も)?([、,\s]|$)"
                   r"|(承認|許可|確認|了承|了解|同意|合意|承諾|OK|返事|返答|回答|返信|連絡|合格|入金|サイン|署名|見て)(を|が)?(し|もらっ|貰っ|得|え|いただい|頂い|取っ|とっ|取れ|とれ|出|で|来|き|届い|受け|おり|下り|済ん|すん|終わっ|おわっ)[てで](?!い|る|ます|お)"
                   r"|[うくぐすつぬぶむるい]と[、,\s]")
SAID_JA = re.compile(r"(ください|下さい|ないで|[しいっんけげえせてねべめれ]て|ます|ません|しない|いらない(です)?|お願い|にする)[ねよ]?[。．.!！\s]*$")
OPEN_WORD_JA = re.compile(r"考え|検討|相談|迷|保留|未定|まだ|たぶん|多分|おそらく|きっと")
OBJECT_JA = re.compile(r"[\u4e00-\u9fff\u30a1-\u30faー々A-Za-z0-9]{2,}(は|を)")
POINT_JA = re.compile(r"(前者|後者|両方|最初|最後|全部|今回|以上|番目|一番|二番|三番|提案|今|案|側)(は|を|に|も)")
ITEM = re.compile(r"[・･•●○■□◆◇*＊‐–—-]|[0-9０-９]{1,2}[.．)）、]|[①-⑳]")
HEAD_NO = re.compile(r"ない|ません|なし|禁|NG|だめ|ダメ|駄目|不可|不要|未定|未決|保留|ペンディング|検討|対象外|除外|やめ|却下|見送|見合わせ|中止|延期|後回し|避け|断る|ボツ|迷|相談|質問|要確認|確認待|反対|悪い|候補|案(?!件|内)|[?？]|(?<![今午前最])後|\b(not|no|don't)\b", re.I)
HEAD_OK = re.compile(r"(忘れ|問題|間違い|間違え|足り|少)ない|忘れずに|提案書|ご?案内")
HEAD_END = re.compile(r"(こと|事|もの|物|点|項目|リスト|一覧|禁止|NG|不可|不要|却下|保留|未定|候補|案|[:：】])[（(〉》」\])）\s]*([（(][^（()）]{1,20}[)）])?$|^(#|【)|以下|下記|次[はの]", re.I)
LABEL = re.compile(r"(.{1,30})[:：]$|[【\[［（(]([^】\]］）)]{1,20})[】\]］）)]$")
SPEAKER = re.compile(r"(さん|くん|君|ちゃん|氏|様|先生|[部課社係店]長|例)$")
# Before the quote: a noun that loses the words directly before it ('unused accounts', 'the old log').
TRIMMED = re.compile(r"(ない|(?<!まし)(?<!でし)た|[るうくすつぬむぐぶ]|(?<!は)い|(?<![あこそ])の|(?<!そう)な)$")
NOUN = re.compile(r"[\u4e00-\u9fff\u30a1-\u30faA-Za-z]")
PART_WORD = re.compile(r"[非未不無][\u4e00-\u9fff\u30a1-\u30faA-Za-z]|[\u30a1-\u30faー][\u30a1-\u30faー]")
# The next sentence takes the decision back or limits it.
BACK_JA = re.compile(r"(あ|えっと|いや|え)?[ーっ、,…\s]*(すみません|すいません|ごめん(なさい|ね)?)?[、,。\s]*(ただし|ただ[、,]|やっぱ|やはり)|※|[（(][^）)]*(たら|後|場合|だけ|まで)")
ASIDE = re.compile(r"いつ|ほか|他|どこ|誰|だれ|何|お昼|どう思")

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
                assert isinstance(d.get("evidence", []), list) and all(isinstance(e, dict) and isinstance(e.get("quote"), str) and not isinstance(e.get("msg"), (list, dict)) and not isinstance(e.get("answers"), (list, dict)) for e in d.get("evidence", []))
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


def clean(s):
    """text for the screen: one line, without control characters"""
    return re.sub(r"[\x00-\x1f\x7f-\x9f\u202a-\u202e\u2066-\u2069\ud800-\udfff]", "", flat(str(s)))


def sentence(text, quote):
    """the sentence that contains the quote, or None if the quote begins or ends inside a word"""
    for m in re.finditer(re.escape(quote), text):
        a, b = m.span()
        if CUT.search(text[max(0, a - 1):a + 1]) or CUT.search(text[b - 1:b + 1]):
            continue
        stops = [0] + [x.end() for x in re.finditer(r"[.!?;](?=\s|$)|[。！？]", text)] + [len(text)]
        return text[max(x for x in stops if x <= a):min(x for x in stops if x >= b)].strip()


def line_ends(text, at):
    """does the line break at this place end a Japanese sentence?"""
    last, after = text[max(0, at - 30):at], text[at + 1:at + 12]
    if OPEN_JA.search(last) or any(m.end() == len(last) for m in IF_JA.finditer(last)):
        return False
    return not NEXT_JA.match(after) or bool(NEW_JA.match(after))


def part_ja(text, quote):
    """(start, part of the sentence before the quote, part after it, next sentence) for the first places in a Japanese message"""
    stops = sorted({0, len(text)} | {x.end() for x in re.finditer(r"[。！？!?]+|\.(?=\s)|\n", text) if x.group() != "\n" or line_ends(text, x.start())})
    places = 0
    for m in re.finditer(re.escape(quote.replace("\n", " ")), text.replace("\n", " ")):      # a quote may run over a line break
        a, b = m.span()
        if CUT.search(text[max(0, a - 1):a + 1]) or CUT.search(text[b - 1:b + 1]):
            continue
        places += 1
        if places > PLACES:
            return
        start, k = stops[bisect.bisect_right(stops, a) - 1], bisect.bisect_left(stops, b)
        end = stops[k]
        n = end                                       # the next sentence starts here
        while n < len(text) and text[n] in " \n":
            n += 1
        follow = text[n:min(stops[bisect.bisect_right(stops, n)], n + 200)] if n < len(text) else ""
        yield a, text[start:a].strip(), text[b:end].strip(), ("\n" if "\n" in text[end - 1:n] else "") + follow.strip()


def harmless(after):
    """is the rest of the sentence only a polite ending, a greeting, or decoration?"""
    if len(after) > LONG or REFUSE_MARK.search(after):
        return False
    first, *rest = FILL.split(after)
    return bool(END_JA.fullmatch(first)) and all(BYE_JA.fullmatch(x) for x in rest)


def refuses(head):
    """does a heading or a label refuse, postpone, or limit what stands under it?"""
    head = HEAD_OK.sub("", head)
    return bool(HEAD_NO.search(head) or REFUSE_MARK.search(head) or IF_JA.search(SOFT_JA.sub("", head)))


def heading(text, a):
    """the line that the quoted line stands under, or an empty text; None if the list is too long to examine"""
    lines = text[max(0, a - LONG * 10):a].split("\n")
    mark = ITEM.match(lines[-1])
    kind = lambda m: re.sub(r"[0-9０-９①-⑳]+", "1", m.group())
    for n, l in enumerate(reversed(lines[:-1])):
        if a > LONG * 10 and n == len(lines) - 2:      # the first line is cut, and its heading may be missing
            return None if mark else ""
        if n >= (LIST if mark else 10):
            return None if mark else ""
        m = ITEM.match(l)
        body = l[m.end():].strip() if m else l
        if (mark and (not m or kind(m) != kind(mark))) or (len(body) <= 40 and HEAD_END.search(body)):
            return body
    return ""


def problem_ja(text, quote, latin=False):
    """what a Japanese quote leaves out, or None; the first place without a problem counts
    latin: the quoted line itself has no kana, and only what stands around it is checked"""
    found, text, quote = None, text.translate(MARKS), quote.translate(MARKS)
    for a, before, after, follow in part_ja(text, quote):
        label = LABEL.search(before[-40:])
        label = (label.group(1) or label.group(2)) if label else ""
        nxt = follow.strip()
        if not harmless(after) and not (latin and not KANA.search(after) and not KANJI.search(after) and not REFUSE_MARK.search(after)):
            found = f"the quote stops before the end of the sentence ('{after[:40]}')"
        elif len(before) > LONG:
            found = f"the sentence has more than {LONG} characters before the quote"
        elif before.startswith((">", "＞")) or SPEAKER.search(label):
            found = "the quote is in a line quoted from somebody else"
        elif PART_WORD.match(text[max(0, a - 1):a + 1]) if a else False:
            found = f"the quote begins inside a word ('{text[a - 1]}' stands before it)"
        elif IF_JA.search(SOFT_JA.sub("", before)):
            found = "the quote leaves out a condition"
        elif NOT.search(before) or REFUSE_MARK.search(before) or (label and refuses(label)):
            found = "the quote leaves out a negation"
        elif TRIMMED.search(before) and NOUN.match(quote) and text[a - 1] == before[-1]:
            found = f"the quote leaves out words that belong to its first noun ('{before[-10:]}')"
        elif follow.startswith("\n") and nxt.endswith(("?", "？")) and len(nxt) <= SHORT and not OBJECT_JA.search(nxt) and not ASIDE.match(nxt):
            found = "a question about the quote follows in the next line"
        elif BACK_JA.match(nxt) or REFUSE_MARK.match(nxt):
            found = f"the next sentence changes it ('{nxt[:20]}')"
        else:
            head = heading(text, a)
            if head is not None and not refuses(head):
                return None
            found = "the quote stands under a heading that may refuse it, limit it, or leave it open"
    return found or "the quote is not one whole piece of the text"


def whole_ja(text, quote):
    """a short Japanese sentence that names its object, such as '\u540d\u524d\u306f\u9001\u3089\u306a\u3044\u3067', says what is decided"""
    if not (KANA.search(quote) and OBJECT_JA.search(quote) and SAID_JA.search(quote)) or POINT_JA.search(quote) or OPEN_WORD_JA.search(quote):
        return False
    for a, before, after, _ in part_ja(text, quote):
        last = text[max(0, a - 30):a].rstrip("\n")
        if not before and not after.strip("。！!. ") and (not last or re.search(r"[。！？!?]\s*$|です[ねよ]?$|ます[ねよ]?$", last) or SAID_JA.search(last)):
            return True
    return False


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
        lines = "\n".join(x for x in map(flat, m["text"].splitlines()) if x)
        brief_ja = len(quote) <= SHORT and whole_ja(lines, quote)
        if len(quote) <= SHORT and not brief_ja and quote != flat(m["text"]):
            bad.append(f"'{quote}' is only a part of message {m['id']}: quote the whole sentence"); continue
        if len(quote) <= SHORT and not brief_ja:
            asked = log.get(e.get("answers"))
            between = [x for x in log.values() if asked and asked["n"] < x["n"] < m["n"]]
            if not asked or asked["by"] != d.get("proposed_by") or asked["n"] >= m["n"] or between:
                bad.append(f"'{quote}' is short: add 'answers' with the message of {d.get('proposed_by')} directly before it"); continue
            if d.get("status") == "stated":
                bad.append(f"'{quote}' is too short for 'stated': quote the sentence that gives the decision"); continue
        piece = next((p for p in (sentence(x, quote) for x in lines.split("\n") if quote in x) if p), lines)
        if KANA.search(lines):
            left = problem_ja(lines, quote, latin=not KANA.search(piece))
            if left:
                more = "read the whole message before you record it" if left.startswith(("the next sentence", "the quote stands under")) else "quote the whole sentence"
                bad.append(f"{left} in message {m['id']}: {more}"); continue
        if NOT.search(whole.replace(quote, " ", 1)):
            bad.append(f"the quote leaves out a negation in message {m['id']}: quote the whole sentence"); continue
        asks = ("?", "？") if KANJI.search(whole) and not KANA.search(piece) else "?"
        if whole.endswith(asks) and not quote.endswith(asks):
            bad.append(f"the quote is part of a question in message {m['id']}"); continue
        first = piece if KANA.search(lines) else whole      # in a message with Japanese, a line break ends a sentence
        if any(re.match(r"(if|when|unless|once|as soon as)\b", x, re.I) and quote != x for x in (whole, first)):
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
    words = lambda d: " ".join(f"Words: \"{clean(e['quote'])}\" ({clean(e['msg'])})" for e in d.get("evidence") or [])
    line = lambda d: f"- [{clean(d['id'])}] {clean(d['text'])}" + (f" Reason: {clean(d['why'])}" if d.get("why") else "")
    out = ["DECIDED (act on these)"]
    out += [line(d) + f" ({'stated' if s == 'stated' else 'proposed by ' + clean(d['proposed_by']) + ', accepted'} by {clean(d['decided_by'])}) {words(d)}"
            for d, s, _ in rows if s in ("stated", "accepted")] or ["- none"]
    out += ["", "REFUSED (do not bring these back as new ideas)"] + ([line(d) + f" (refused by {clean(d['decided_by'])}) {words(d)}" for d in part({"rejected"})] or ["- none"])
    out += ["", "NOT DECIDED (these are not instructions; ask before acting)"] + ([line(d) + f" (proposed by {clean(d['proposed_by'])})" for d in part({"proposed"})] or ["- none"])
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
            print(clean(f"{d.get('id')}: {b}. Counted as {status}."))
    n = sum(bool(b) for _, _, b in rows)
    print(f"{len(rows)} lines, {n} with problems.")
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
