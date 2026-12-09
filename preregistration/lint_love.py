#!/usr/bin/env python3
"""lint_love.py  ―  開発者向けの層の「愛」の書式を確かめる（参考実装 v0.3）

決まり（kit-spec 1-9節）：「愛」を含む段落には、同じ段落に【観測： が要る。
- コードの囲み（```）の中は数えない。
- 行頭が「引用:」「引用：」の行は、段落の中身として数えない
  （引用だけを出して観測を対にしていない段落は旗になる）。
旗を出すだけ。消すのは人。

usage: lint_love.py file.md [file.md ...]
"""
import re, sys

MARK = "【観測："
QUOTE = re.compile(r"^\s*[-*]?\s*`?引用[:：]")


def paragraphs(lines):
    buf, start, fence = [], None, False
    for no, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if not line.strip():
            if buf:
                yield start, buf
            buf, start = [], None
            continue
        if start is None:
            start = no
        buf.append(line)
    if buf:
        yield start, buf


def check(path):
    flags = []
    lines = open(path, encoding="utf-8").read().splitlines()
    for start, para in paragraphs(lines):
        body = [l for l in para if not QUOTE.match(l)]
        text = "\n".join(para)
        if any("愛" in l for l in body) or ("愛" in text and not body):
            if MARK not in text:
                flags.append((start, para[0][:60]))
        elif "愛" in text and MARK not in text:
            flags.append((start, para[0][:60]))  # 引用行だけに愛があり、観測が無い
    return flags


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    total = 0
    for p in sys.argv[1:]:
        for no, head in check(p):
            print(f"{p}:{no}: 「愛」の段落に【観測：が無い → {head}")
            total += 1
    print(f"旗 {total} 件")
