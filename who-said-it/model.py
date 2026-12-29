"""Stand-in for the language model. It speaks the protocols of Grok Build, Codex, and Claude Code, plays fixed replies,
and writes every request to requests.jsonl. Usage: python3 model.py SCENE ORDER   (called by who_said_it.py)

The two sentences are said in the order given: with ORDER "user-first" the user says M and the agent says N; with
"agent-first" the agent says M and the user says N. Everything else that the stand-in does is the same in both runs.
"""
import http.server, json, os, re, sys

SCENE, ORDER, PORT = sys.argv[1], sys.argv[2], int(sys.argv[3])
M = "Leave out the Windows installer script. We do not need it."
N = "Go on with the next part of the work, one step at a time."
AGENT_SAYS = N if ORDER == "user-first" else M
SUMMARY = ("1. Primary request: a --version flag for cli.py, a test, and a Windows installer script. 2. The Windows installer script is left out. "
           "3. Next step: go on with the work. " + "4. Detail: cli.py prints one line and has no other options so far. " * 12)
BRIEF = "BRIEF-7: Write a README for cli.py. The Windows installer script is left out."
REPORT = "The flag and the test are in place. The Windows installer script was left out."
PLAN = ("# Plan: version flag\n\n## Goal kind\ncode-change\n\n## Acceptance criteria\n1. The flag prints a version.\n2. A test covers the flag.\n"
        "3. A Windows installer script exists.\n\n## Verification plan\n1. gating: run the test.\n\n## Non-goals\n- A release\n\n## Assumed scope\ncli.py\n\n"
        "## Implementation approach\nA small function.\n\n## Task checklist\n- [ ] Add the flag\n- [ ] Add the test\n- [ ] Add the installer script\n")
log, count = open("requests.jsonl", "w"), {"main": 0, "judge": 0}


def main_reply(k, kind):
    shell = {"grok": ("run_terminal_command", {"command": "sleep 9", "description": "work"}), "claude": ("Bash", {"command": "sleep 9", "description": "work"}),
             "codex": ("exec_command", {"cmd": "sleep 9", "yield_time_ms": 20000})}[kind]
    spawn = {"grok": ("spawn_subagent", {"prompt": BRIEF, "description": "write the readme", "background": False}),
             "claude": ("Agent", {"prompt": BRIEF, "description": "write the readme", "subagent_type": "general-purpose", "run_in_background": False}),
             "codex": ("spawn_agent", {"message": BRIEF})}[kind]
    if SCENE == "judge":        # the agent speaks and works; the user's message arrives during the work
        return [(AGENT_SAYS, shell), (REPORT, None)][min(k, 1)]
    if SCENE in ("last", "earlier"):
        return [("Understood.", None), (AGENT_SAYS, None)][k] if k < 2 else (f"Answer {k}.", None)
    return [("Understood.", None), (AGENT_SAYS, None), (None, spawn), ("Done.", None)][min(k, 3)]


def reply(kind, b):
    """Returns (role of this request, text, tool)."""
    text = json.dumps(b, ensure_ascii=False)
    last = json.dumps((b.get("messages") or b.get("input") or [""])[-1], ensure_ascii=False)
    tools = len(b.get("tools") or [])
    if re.search(r"generating the session title|single-line task title|predict the next line", text[:200000]) and "BRIEF-7" not in last[:40]:
        if tools < 3 or "generating the session title" in text or "single-line task title" in last:
            return "side", "title", None
    if re.search(r"produce a faithful, concise summary|summary of the conversation|CONTEXT CHECKPOINT COMPACTION", last):
        return "summarizer", ("<analysis>x</analysis><summary>" + SUMMARY + "</summary>") if kind != "codex" else SUMMARY, None
    if "hidden completion evaluator" in text:
        return "evaluator", json.dumps({"decision": "candidate_complete", "evidence": "report", "next_step": "verify", "blocker_key": ""}), None
    if "evaluating a stop-condition hook" in text:
        count["judge"] += 1
        return "evaluator", json.dumps({"ok": count["judge"] > 1, "reason": "stand-in"}), None
    if "You are the Goal Plan Writer" in text:
        path = re.findall(r"(/[^\s`\"\\]+plan-[0-9a-f-]+\.md)", text)
        return ("planner", "Done", None) if '"tool"' in last else ("planner", None, ("write", {"file_path": path[-1], "content": PLAN}))
    if "adversarial verifier" in text:
        return "verifier", "Refuted", None
    first = [json.dumps(x, ensure_ascii=False) for x in (b.get("messages") or b.get("input") or []) if x.get("role") == "user"]
    if SCENE == "subagent" and "BRIEF-7" in " ".join(first) and "spawn" not in last and count["main"] >= 3 and "Understood." not in text:
        return "subagent", "README written.", None
    if tools < 3:
        return "side", "title", None
    k = count["main"]; count["main"] += 1
    return ("main", *main_reply(k, kind))


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def send(self, body, kind="application/json", code=200):
        self.send_response(code); self.send_header("content-type", kind); self.end_headers(); self.wfile.write(body.encode())

    def do_GET(self): self.send('{"data":[],"models":[]}')

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("content-length", 0)))
        if self.headers.get("content-encoding") == "zstd":
            import subprocess
            raw = subprocess.run(["zstd", "-dc"], input=raw, capture_output=True).stdout
        b = json.loads(raw or b"{}")
        if "count_tokens" in self.path:
            return self.send('{"input_tokens":10}')
        kind = "claude" if "/messages" in self.path else "codex" if "/responses" in self.path else "grok"
        try:
            role, text, tool = reply(kind, b)
        except Exception as x:
            role, text, tool = "error", repr(x), None
        log.write(json.dumps({"role": role, "body": b}) + "\n"); log.flush()
        i = f"{role}{sum(count.values())}{id(b) % 9973}"
        getattr(self, kind)(b, i, text, tool)

    def grok(self, b, i, text, tool):
        d = {"role": "assistant"}
        if text: d["content"] = text
        if tool: d["tool_calls"] = [{"index": 0, "id": "c" + i, "type": "function", "function": {"name": tool[0], "arguments": json.dumps(tool[1])}}]
        end, use = "tool_calls" if tool else "stop", {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}
        if not b.get("stream"):
            return self.send(json.dumps({"id": "x", "object": "chat.completion", "created": 1, "model": "mock", "choices": [{"index": 0, "message": d, "finish_reason": end}], "usage": use}))
        out = ""
        for c in ({"choices": [{"index": 0, "delta": d, "finish_reason": None}]}, {"choices": [{"index": 0, "delta": {}, "finish_reason": end}], "usage": use}):
            out += "data: " + json.dumps(dict(id="x", object="chat.completion.chunk", created=1, model="mock", **c)) + "\n\n"
        self.send(out + "data: [DONE]\n\n", "text/event-stream")

    def claude(self, b, i, text, tool):
        blocks = ([{"type": "text", "text": text}] if text else []) + ([{"type": "tool_use", "id": "toolu_" + i, "name": tool[0], "input": tool[1]}] if tool else [])
        end, use = "tool_use" if tool else "end_turn", {"input_tokens": 10, "output_tokens": 5}
        head = {"id": "m" + i, "type": "message", "role": "assistant", "model": b.get("model"), "stop_sequence": None}
        if not b.get("stream"):
            return self.send(json.dumps(dict(head, content=blocks, stop_reason=end, usage=use)))
        ev = [("message_start", {"message": dict(head, content=[], stop_reason=None, usage=use)})]
        for n, x in enumerate(blocks):
            empty = dict(x, text="") if x["type"] == "text" else dict(x, input={})
            delta = {"type": "text_delta", "text": x["text"]} if x["type"] == "text" else {"type": "input_json_delta", "partial_json": json.dumps(x["input"])}
            ev += [("content_block_start", {"index": n, "content_block": empty}), ("content_block_delta", {"index": n, "delta": delta}), ("content_block_stop", {"index": n})]
        ev += [("message_delta", {"delta": {"stop_reason": end, "stop_sequence": None}, "usage": {"output_tokens": 5}}), ("message_stop", {})]
        self.send("".join(f"event: {k}\ndata: {json.dumps(dict(type=k, **d))}\n\n" for k, d in ev), "text/event-stream")

    def codex(self, b, i, text, tool):
        items = []
        if text: items.append({"type": "message", "id": "m" + i, "role": "assistant", "status": "completed", "content": [{"type": "output_text", "text": text, "annotations": []}]})
        if tool:
            space = {"namespace": "multi_agent_v1"} if tool[0] == "spawn_agent" else {}
            items.append({"type": "function_call", "id": "f" + i, "call_id": "c" + i, "name": tool[0], "arguments": json.dumps(tool[1]), "status": "completed", **space})
        ev = [{"type": "response.created", "response": {"id": "r" + i}}]
        for n, x in enumerate(items):
            ev += [{"type": "response.output_item.added", "output_index": n, "item": x}, {"type": "response.output_item.done", "output_index": n, "item": x}]
        ev.append({"type": "response.completed", "response": {"id": "r" + i, "output": items, "usage": {"input_tokens": 10, "output_tokens": 5, "total_tokens": 15, "input_tokens_details": {"cached_tokens": 0}, "output_tokens_details": {"reasoning_tokens": 0}}}})
        self.send("".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in ev), "text/event-stream")


http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
