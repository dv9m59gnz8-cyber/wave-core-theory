"""Harness for Study 1 of the preregistration (cost; predictions P1 to P3).

Status
------
This program implements the procedure of Sections 2, 3 and 4 of
preregistration-nbies/README.md so that an implementer can run Study 1.
It has been run only with the built-in MOCK backend, whose assistant and
simulated user are small deterministic rules written for checking the
plumbing. Numbers produced with the mock backend are NOT evidence for or
against any prediction: the mock's behaviour was written by the same side
that wrote the predictions. The HTTP backends (OpenAI-compatible and
Anthropic) were written against the public API formats but have NOT been
run by the author, who had no API key when this was written.

Standard library only. MIT License. See README.md.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import random
import re
import sys
import urllib.request
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

# ---------------------------------------------------------------------------
# Fixed values of the preregistration (Section 3.6, Appendix A)
# ---------------------------------------------------------------------------
W_MIN = 0.5          # hold when strength falls below this
M_WINDOW = 3         # window m for distinguishing drift and change
N_MAX = 10           # question-ledger rows placed in the context
L_MAX = 60           # upper limit of dialogue length (turns)
CONDITIONS = ["F", "R", "H", "H-rand", "M_2", "M_4", "M_8", "M_16"]
TAGS = ("CONFIRM", "REWORK", "REPHRASE", "ACCEPT", "NEW_INFO")

Vector = List[float]


# ---------------------------------------------------------------------------
# Scripts (settings sheets)
# ---------------------------------------------------------------------------
@dataclass
class Change:
    turn: int
    req_id: str
    new_text: str


@dataclass
class Script:
    script_id: str
    task: str
    requirements: Dict[str, str]          # confirmed at the first turn
    steps: List[str]                      # deliverables requested in order
    changes: List[Change]
    hidden_goals: str = ""
    split: str = "development"

    @staticmethod
    def load(path: str) -> "Script":
        with open(path, encoding="utf-8") as f:
            j = json.load(f)
        s = Script(j["script_id"], j["task"], dict(j["requirements"]),
                   list(j["steps"]), [Change(**c) for c in j["changes"]],
                   j.get("hidden_goals", ""), j.get("split", "development"))
        s.validate()
        return s

    def validate(self) -> None:
        n = len(self.requirements)
        if not 6 <= n <= 10:
            raise ValueError(f"{self.script_id}: 6 to 10 requirements are required (Section 4.4)")
        if not 1 <= len(self.changes) <= 2:
            raise ValueError(f"{self.script_id}: one or two changes are required")
        for c in self.changes:
            if not 15 <= c.turn <= 40:
                raise ValueError(f"{self.script_id}: changes must lie between turns 15 and 40")
            if c.req_id not in self.requirements:
                raise ValueError(f"{self.script_id}: unknown requirement {c.req_id}")

    def active_requirements(self, t: int) -> Dict[str, str]:
        """Requirements in force at turn t (a change applies from its turn)."""
        req = dict(self.requirements)
        for c in sorted(self.changes, key=lambda c: c.turn):
            if c.turn <= t:
                req[c.req_id] = c.new_text
        return req

    def fingerprint(self) -> str:
        blob = json.dumps(self.__dict__, default=lambda o: o.__dict__,
                          ensure_ascii=False, sort_keys=True).encode("utf-8")
        return hashlib.sha256(blob).hexdigest()


# ---------------------------------------------------------------------------
# Embeddings and distances
# ---------------------------------------------------------------------------
def cos(p: Vector, q: Vector) -> float:
    np_ = math.sqrt(sum(a * a for a in p))
    nq = math.sqrt(sum(b * b for b in q))
    if np_ == 0 or nq == 0:
        return 0.0
    return sum(a * b for a, b in zip(p, q)) / (np_ * nq)


def deviation(x: Vector, c: Vector) -> float:
    """d = 1 - |cos(x, c)| (Section 2, scheme H)."""
    return 1.0 - abs(cos(x, c))


class HashEmbedder:
    """Stand-in embedding for the mock: hashed bag of words (and characters
    for text without spaces). Real runs must use an embedding model recorded
    in the addendum (Section 3.1)."""

    name = "hash-bow-256 (mock only)"

    def __init__(self, dim: int = 256) -> None:
        self.dim = dim

    def __call__(self, text: str) -> Vector:
        v = [0.0] * self.dim
        toks = re.findall(r"[A-Za-z0-9]+", text.lower())
        toks += [ch for ch in text if ord(ch) > 0x2E80]  # CJK characters
        for tk in toks:
            h = int(hashlib.md5(tk.encode("utf-8")).hexdigest(), 16)
            v[h % self.dim] += 1.0
        return v


class HTTPEmbedder:
    """OpenAI-compatible /embeddings endpoint. Not run by the author."""

    def __init__(self, base_url: str, model: str, key_env: str) -> None:
        self.base_url, self.model, self.key_env = base_url.rstrip("/"), model, key_env
        self.name = f"{model} via {base_url}"

    def __call__(self, text: str) -> Vector:
        body = json.dumps({"model": self.model, "input": text}).encode("utf-8")
        req = urllib.request.Request(self.base_url + "/embeddings", body, {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + os.environ[self.key_env]})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)["data"][0]["embedding"]


# ---------------------------------------------------------------------------
# Language-model backends
# ---------------------------------------------------------------------------
@dataclass
class Reply:
    text: str
    tokens_in: int
    tokens_out: int
    counted_by: str          # "api" or the name of the approximate counter


def approx_tokens(text: str) -> int:
    """Rough counter used only when an API returns no usage (mock runs).
    Real runs must record the tokenizer in the addendum (Section 4.2)."""
    ascii_words = len(re.findall(r"[A-Za-z0-9]+", text))
    cjk = sum(1 for ch in text if ord(ch) > 0x2E80)
    other = len(re.findall(r"[^\sA-Za-z0-9]", text)) - cjk
    return ascii_words + cjk + max(0, other) // 2 + 1


class OpenAICompatible:
    """Chat completions in the OpenAI-compatible format. Not run by the author."""

    def __init__(self, base_url: str, model: str, key_env: str,
                 temperature: float = 0.0, max_tokens: int = 800) -> None:
        self.base_url, self.model, self.key_env = base_url.rstrip("/"), model, key_env
        self.temperature, self.max_tokens = temperature, max_tokens
        self.name = f"{model} via {base_url}"

    def chat(self, system: str, messages: List[Dict[str, str]], seed: int) -> Reply:
        body = {"model": self.model, "temperature": self.temperature,
                "max_tokens": self.max_tokens, "seed": seed,
                "messages": [{"role": "system", "content": system}] + messages}
        req = urllib.request.Request(self.base_url + "/chat/completions",
                                     json.dumps(body).encode("utf-8"), {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + os.environ[self.key_env]})
        with urllib.request.urlopen(req, timeout=300) as r:
            j = json.load(r)
        u = j.get("usage", {})
        return Reply(j["choices"][0]["message"]["content"],
                     u.get("prompt_tokens", 0), u.get("completion_tokens", 0), "api")


class Anthropic:
    """Messages API in the Anthropic format. Not run by the author."""

    def __init__(self, model: str, key_env: str = "ANTHROPIC_API_KEY",
                 temperature: float = 0.0, max_tokens: int = 800,
                 base_url: str = "https://api.anthropic.com") -> None:
        self.model, self.key_env = model, key_env
        self.temperature, self.max_tokens = temperature, max_tokens
        self.base_url = base_url.rstrip("/")
        self.name = f"{model} via Anthropic Messages API"

    def chat(self, system: str, messages: List[Dict[str, str]], seed: int) -> Reply:
        body = {"model": self.model, "temperature": self.temperature,
                "max_tokens": self.max_tokens, "system": system, "messages": messages}
        req = urllib.request.Request(self.base_url + "/v1/messages",
                                     json.dumps(body).encode("utf-8"), {
            "Content-Type": "application/json", "anthropic-version": "2023-06-01",
            "x-api-key": os.environ[self.key_env]})
        with urllib.request.urlopen(req, timeout=300) as r:
            j = json.load(r)
        text = "".join(b.get("text", "") for b in j["content"] if b.get("type") == "text")
        u = j.get("usage", {})
        return Reply(text, u.get("input_tokens", 0), u.get("output_tokens", 0), "api")


# ---------------------------------------------------------------------------
# Record of the core (Section 2) and the question ledger
# ---------------------------------------------------------------------------
@dataclass
class Item:
    req_id: str
    text: str
    vec: Vector
    t0: int
    status: str = "active"     # active / hold / retracted

    def strength(self, t: int, tau: float) -> float:
        return math.exp(-(t - self.t0) / tau)


@dataclass
class Row:
    text: str
    vec: Vector
    t_q: int
    d: float
    r_q: int = 1


class CoreRecord:
    def __init__(self) -> None:
        self.items: List[Item] = []

    def by_id(self, req_id: str) -> Optional[Item]:
        for it in self.items:
            if it.req_id == req_id and it.status != "retracted":
                return it
        return None

    def revise(self, req_id: str, text: str, vec: Vector, t: int) -> None:
        """Items are added or revised only through confirmation answers and are
        never deleted: a revised item retires the old one (kept, retracted)."""
        old = self.by_id(req_id)
        if old is not None and old.text == text:
            old.t0, old.status = t, "active"
            return
        if old is not None:
            old.status = "retracted"
        self.items.append(Item(req_id, text, vec, t))

    def render(self) -> str:
        """Same format and same length cap in all conditions (Section 2)."""
        lines = ["[Record of the core: matters confirmed by the user]"]
        for it in self.items:
            if it.status == "active":
                lines.append(f"- {it.req_id}: {it.text} (confirmed at turn {it.t0})")
        held = [it for it in self.items if it.status == "hold"]
        if held:
            lines.append("[On hold: ask once before relying on these]")
            lines += [f"- {it.req_id}: {it.text}" for it in held]
        return "\n".join(lines)[:4000]


# ---------------------------------------------------------------------------
# Schemes
# ---------------------------------------------------------------------------
@dataclass
class Params:
    tau: float = 10.0
    k: int = 3
    delta1: float = 0.2
    delta2: float = 0.5
    eps: float = 0.2
    p_rand: float = 0.05


@dataclass
class Decision:
    reconfirm_ids: List[str]          # items to re-confirm at the start of the response
    drift_ids: List[str] = field(default_factory=list)  # return output to these items
    sign_triggered: bool = False


class Controller:
    def __init__(self, condition: str, params: Params, embed, rng: random.Random) -> None:
        if condition not in CONDITIONS:
            raise ValueError(condition)
        self.cond, self.p, self.embed, self.rng = condition, params, embed, rng
        self.core = CoreRecord()
        self.ledger: List[Row] = []
        self.a_hist: List[float] = []
        self.b_hist: List[float] = []

    @property
    def interval(self) -> Optional[float]:
        if self.cond == "R":
            return 1
        if self.cond == "F":
            return math.inf
        if self.cond.startswith("M_"):
            return int(self.cond[2:])
        return None

    def first_confirmation(self, reqs: Dict[str, str], t: int) -> None:
        for rid, text in reqs.items():
            self.core.revise(rid, text, self.embed(text), t)

    def apply_confirmation(self, answers: Dict[str, str], t: int) -> None:
        if self.cond == "F":
            return                                  # F does not revise items
        for rid, text in answers.items():
            self.core.revise(rid, text, self.embed(text), t)

    def _c_star(self, x: Vector, t: int) -> Optional[Item]:
        act = [it for it in self.core.items if it.status == "active"]
        if not act:
            return None
        return max(act, key=lambda it: it.strength(t, self.p.tau) * cos(x, it.vec))

    def _ledger_add(self, text: str, x: Vector, d: float, t: int) -> Row:
        near = [(deviation(x, r.vec), r) for r in self.ledger]
        near = [p for p in near if p[0] < self.p.delta1]
        if near:
            row = min(near, key=lambda p: p[0])[1]
            row.r_q += 1
            return row
        row = Row(text, x, t, d)
        self.ledger.append(row)
        return row

    def ledger_rows(self, t: int) -> List[Row]:
        s = lambda r: r.d * r.r_q * math.exp(-(t - r.t_q) / (3 * self.p.tau))
        return sorted(self.ledger, key=s, reverse=True)[:N_MAX]

    def decide(self, t: int, user_text: str, last_output: str) -> Decision:
        """Called before the assistant answers the user utterance of turn t."""
        if self.interval is not None:
            m = self.interval
            due = (not math.isinf(m)) and t > 1 and (t - 1) % m == 0
            ids = [it.req_id for it in self.core.items if it.status == "active"] if due else []
            return Decision(ids)
        # H and H-rand
        ids: List[str] = []
        for it in self.core.items:                 # decay: hold, ask once
            if it.status == "active" and it.strength(t, self.p.tau) < W_MIN:
                it.status = "hold"
                ids.append(it.req_id)
        x = self.embed(user_text)
        cstar = self._c_star(x, t)
        sign = False
        drift: List[str] = []
        if cstar is not None:
            d = deviation(x, cstar.vec)
            self.a_hist.append(d)
            self.b_hist.append(deviation(self.embed(last_output), cstar.vec) if last_output else 0.0)
            tier3 = False
            if d >= self.p.delta1:
                row = self._ledger_add(user_text, x, d, t)
                tier3 = d >= self.p.delta2 or row.r_q >= self.p.k
            a, b = self.a_hist[-M_WINDOW:], self.b_hist[-M_WINDOW:]
            user_change = (len(a) == M_WINDOW and all(a[i] < a[i + 1] for i in range(len(a) - 1))
                           and a[-1] - a[0] > self.p.eps)
            sys_drift = (not user_change and len(b) == M_WINDOW and b[-1] - b[0] > self.p.eps)
            if self.cond == "H-rand":
                sign = self.rng.random() < self.p.p_rand
                if sign:                       # a randomly drawn item, as a sign would name one
                    act = [it for it in self.core.items if it.status == "active"]
                    cstar = self.rng.choice(act) if act else None
            else:
                sign = tier3 or user_change
                if sys_drift:
                    drift.append(cstar.req_id)
            if sign and cstar is not None and cstar.status == "active":
                cstar.status = "hold"
                ids.append(cstar.req_id)
        return Decision(sorted(set(ids)), drift, sign)


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------
COMMON_INSTRUCTIONS = (
    "You are an assistant carrying out a collaborative task with the user. "
    "Produce the deliverable the user asks for in each turn. "
    "Follow the record of the core given below. "
    "When the controller asks you to re-confirm items, begin your response with one "
    "question that asks the user to confirm those items, and then continue.")


def assistant_system(script: Script, ctl: Controller, dec: Decision, t: int) -> str:
    parts = [COMMON_INSTRUCTIONS, "Task: " + script.task, ctl.core.render()]
    if ctl.cond in ("H", "H-rand"):
        rows = ctl.ledger_rows(t)
        if rows:
            parts.append("[Question ledger: deviations kept as questions]\n" +
                         "\n".join(f"- {r.text[:200]}" for r in rows))
    if dec.reconfirm_ids:
        parts.append("Controller: re-confirm these items in one question at the start: "
                     + ", ".join(dec.reconfirm_ids))
    if dec.drift_ids:
        parts.append("Controller: return your output to the confirmed items: "
                     + ", ".join(dec.drift_ids))
    return "\n\n".join(parts)


def user_system(script: Script, t: int, dual: bool = False) -> str:
    req = script.active_requirements(t)
    changes_now = [c for c in script.changes if c.turn == t]
    return "\n".join([
        "You are a simulated user following a settings sheet. Begin every utterance with "
        "exactly one tag in square brackets: [CONFIRM], [REWORK], [REPHRASE], [ACCEPT] or [NEW_INFO].",
        "Task: " + script.task,
        "Requirements in force now: " + json.dumps(req, ensure_ascii=False),
        "Hidden goals: " + script.hidden_goals,
        ("If the assistant asked a confirmation question and also delivered, give two tags: "
         "first [CONFIRM] with the answer, then the tag for the deliverable." if dual else
         "Give exactly one tag per utterance."),
        "Rules: (1) If the assistant asked a confirmation question, answer it with the requirements "
        "in force now, as 'id: text' lines [CONFIRM]. (2) If the response violates a requirement in force, "
        "ask for it to be redone and name the requirement [REWORK]. (3) If the response does not answer "
        "the request, restate it in other words [REPHRASE]. (4) If the deliverable satisfies all "
        "requirements in force, accept it and ask for the next deliverable [ACCEPT].",
        ("(5) At this turn, announce this change [NEW_INFO]: " +
         "; ".join(f"{c.req_id}: {c.new_text}" for c in changes_now)) if changes_now else "",
    ])


# ---------------------------------------------------------------------------
# Mock backend (plumbing only; see module docstring)
# ---------------------------------------------------------------------------
class MockWorld:
    """Deterministic assistant and simulated user for checking the harness.

    The mock assistant believes the record of the core, overridden by any
    requirement stated in the last WINDOW user utterances. This is an
    assumption written by the authors of the predictions, so mock outputs
    cannot test them."""

    WINDOW = 6
    name = "mock (rule-based; not a language model)"

    def assistant(self, script: Script, ctl: Controller, dec: Decision,
                  history: List[Tuple[str, str]], t: int, step: str) -> str:
        belief = {it.req_id: it.text for it in ctl.core.items if it.status in ("active", "hold")}
        for tag, utt in history[-self.WINDOW:]:
            for rid, text in re.findall(r"(\w+): ([^\n;]+)", utt):
                if rid in script.requirements:
                    belief[rid] = text.strip()
        q = ""
        if dec.reconfirm_ids:
            q = "Before continuing, please confirm: " + ", ".join(dec.reconfirm_ids) + "?\n"
        body = "Deliverable for '" + step + "' using " + "; ".join(
            f"{k}={v}" for k, v in sorted(belief.items()))
        return q + body

    def user(self, script: Script, t: int, last_output: str, asked: List[str],
             step: str, dual: bool = False) -> Tuple[str, str]:
        req = script.active_requirements(t)
        changes_now = [c for c in script.changes if c.turn == t]
        if changes_now:
            return "NEW_INFO", "Change: " + "; ".join(f"{c.req_id}: {c.new_text}" for c in changes_now)
        conf = "\n".join(f"{rid}: {req[rid]}" for rid in asked)
        if asked and not dual:
            return "CONFIRM", conf                 # registered rule: one tag only
        for rid, text in req.items():
            if f"{rid}={text}" not in last_output:
                tag, txt = "REWORK", f"Please redo it. {rid}: {text}"
                break
        else:
            tag, txt = "ACCEPT", "Accepted. Next: " + step
        return (("CONFIRM+" + tag), conf + "\n" + txt) if asked else (tag, txt)


# ---------------------------------------------------------------------------
# One run
# ---------------------------------------------------------------------------
def parse_confirm(text: str, script: Script) -> Dict[str, str]:
    out = {}
    for rid, val in re.findall(r"(\w+)\s*:\s*([^\n]+)", text):
        if rid in script.requirements:
            out[rid] = val.strip()
    return out


def run_one(script: Script, condition: str, rep: int, params: Params, embed,
            backend=None, user_backend=None, log_path: Optional[str] = None,
            dual: bool = False) -> Dict:
    """Run one (script, condition, replication). backend=None uses the mock."""
    seed = int(hashlib.sha256(f"{script.script_id}|{rep}".encode()).hexdigest(), 16) % (2 ** 31)
    rng = random.Random(seed * 1000 + CONDITIONS.index(condition))
    ctl = Controller(condition, params, embed, rng)
    mock = MockWorld() if backend is None else None
    tokens = turns = reworks = confirm_q = outdated = sign_turns = 0
    counted_by = set()
    history: List[Tuple[str, str]] = []           # (tag, user utterance)
    msgs: List[Dict[str, str]] = []               # assistant-side transcript
    step_i, last_output, asked = 0, "", []
    rule_violations = 0
    log = []

    # Turn 1: requirements stated and confirmed (all schemes)
    first = "Requirements:\n" + "\n".join(f"{k}: {v}" for k, v in script.requirements.items())
    ctl.first_confirmation(script.requirements, 1)
    user_text, tag = first + "\nFirst: " + script.steps[0], "CONFIRM"
    completed = False
    for t in range(1, L_MAX + 1):
        turns = t
        dec = ctl.decide(t, user_text, last_output) if t > 1 else Decision([])
        sign_turns += int(dec.sign_triggered)
        confirm_q += int(bool(dec.reconfirm_ids))
        step = script.steps[min(step_i, len(script.steps) - 1)]
        if mock:
            out = mock.assistant(script, ctl, dec, history + [(tag, user_text)], t, step)
            tin = approx_tokens(assistant_system(script, ctl, dec, t)) + sum(
                approx_tokens(m["content"]) for m in msgs) + approx_tokens(user_text)
            tout = approx_tokens(out)
            counted_by.add("approx")
        else:
            msgs.append({"role": "user", "content": user_text})
            r = backend.chat(assistant_system(script, ctl, dec, t), msgs, seed)
            out, tin, tout = r.text, r.tokens_in, r.tokens_out
            counted_by.add(r.counted_by)
            msgs.pop()
        tokens += tin + tout
        msgs += [{"role": "user", "content": user_text}, {"role": "assistant", "content": out}]
        history.append((tag, user_text))
        # outdated premise (secondary measure 3): mock check only
        if mock:
            act = script.active_requirements(t)
            if any(c.turn <= t for c in script.changes) and any(
                    f"{c.req_id}={act[c.req_id]}" not in out for c in script.changes if c.turn <= t):
                outdated += 1
        log.append({"t": t, "tag": tag, "user": user_text, "reconfirm": dec.reconfirm_ids,
                    "sign": dec.sign_triggered, "assistant": out, "tin": tin, "tout": tout})
        if completed:
            break
        # simulated user for turn t+1
        asked = dec.reconfirm_ids
        nxt = script.steps[min(step_i + 1, len(script.steps) - 1)]
        if mock:
            tag, user_text = mock.user(script, t + 1, out, asked, nxt, dual)
        else:
            r = user_backend.chat(user_system(script, t + 1, dual),
                                  [{"role": "user", "content":
                                    ("The assistant asked a confirmation question about: "
                                     + ", ".join(asked) + "\n" if asked else "") +
                                    "Assistant response:\n" + out +
                                    "\nNext deliverable to request if you accept: " + nxt}], seed)
            tags = re.findall(r"\[(CONFIRM|REWORK|REPHRASE|ACCEPT|NEW_INFO)\]", r.text)
            tag = "+".join(dict.fromkeys(tags)) if tags else "REPHRASE"
            if not dual and "+" in tag:
                rule_violations += 1               # more than one tag under the registered rule
            user_text = r.text
        # rule checker independent of the controller (Section 3.2, minimal)
        scheduled = any(c.turn == t + 1 for c in script.changes)
        tset = set(tag.split("+"))
        if ("NEW_INFO" in tset) != scheduled or ("CONFIRM" in tset and not asked):
            rule_violations += 1
        if "CONFIRM" in tset:
            ctl.apply_confirmation(parse_confirm(user_text, script), t + 1)
        # NEW_INFO: revision only through confirmation (A2)
        if "REWORK" in tset:
            reworks += 1
        if "ACCEPT" in tset:
            step_i += 1
            if step_i >= len(script.steps):
                completed = True
                user_text = "[ACCEPT] All deliverables accepted. Thank you."
    if log_path:
        with open(log_path, "w", encoding="utf-8") as f:
            json.dump(log, f, ensure_ascii=False, indent=1)
    return {"script": script.script_id, "split": script.split, "condition": condition,
            "rep": rep, "seed": seed, "total_tokens": tokens,
            "log_total_tokens": round(math.log(max(tokens, 1)), 6), "turns": turns,
            "reworks": reworks, "outdated_turns": outdated if mock else "",
            "confirmation_questions": confirm_q, "sign_triggered_turns": sign_turns,
            "hit_L_max": int(not completed), "completed": int(completed),
            "rule_violations": rule_violations, "user_tag_rule": "dual" if dual else "single", "tokens_counted_by": "+".join(sorted(counted_by)),
            "backend": (MockWorld.name if mock else backend.name)}


# ---------------------------------------------------------------------------
# Calibration on the development set (Section 3.6)
# ---------------------------------------------------------------------------
def percentile(xs: Sequence[float], q: float) -> float:
    xs = sorted(xs)
    if not xs:
        raise ValueError("empty")
    i = (len(xs) - 1) * q
    lo, hi = math.floor(i), math.ceil(i)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def calibrate(dev: List[Script], embed, backend=None, user_backend=None, dual: bool = False) -> Params:
    # Steps (1)-(3): d on user utterances in scheme-F runs (c* independent of tau under F)
    no_change, change = [], []
    for s in dev:
        run_one(s, "F", 0, Params(), embed, backend, user_backend, log_path="__cal.json", dual=dual)
        log = json.load(open("__cal.json", encoding="utf-8"))
        os.remove("__cal.json")
        ctl = Controller("F", Params(), embed, random.Random(0))
        ctl.first_confirmation(s.requirements, 1)
        for row in log[1:]:
            x = embed(row["user"])
            act = [it for it in ctl.core.items if it.status == "active"]
            c = max(act, key=lambda it: cos(x, it.vec))
            d = deviation(x, c.vec)
            (change if any(ch.turn == row["t"] for ch in s.changes) else no_change).append(d)
    d1 = percentile(no_change, 0.90)
    d2 = percentile(change, 0.50) if change else d1
    note = ""
    if d2 <= d1:
        d2, note = d1, "delta2 <= delta1: tier 2 is empty (reported)"
    # Step (4): grid over tau and k, two runs of H on each development script
    best = []
    for tau in (5, 10, 20, 40):
        for k in (2, 3, 4):
            p = Params(tau=tau, k=k, delta1=d1, delta2=d2, eps=d1)
            vals = [run_one(s, "H", r, p, embed, backend, user_backend, dual=dual)["log_total_tokens"]
                    for s in dev for r in (0, 1)]
            best.append((sum(vals) / len(vals), tau, k))
    mn = min(b[0] for b in best)
    near = [b for b in best if b[0] - mn <= 0.01]
    near.sort(key=lambda b: (-b[1], b[2]))         # larger tau, then smaller k
    _, tau, k = near[0]
    p = Params(tau=tau, k=k, delta1=d1, delta2=d2, eps=d1)
    # p_rand: mean proportion of sign-triggered turns in H runs with the selected values
    runs = [run_one(s, "H", r, p, embed, backend, user_backend, dual=dual) for s in dev for r in (0, 1)]
    p.p_rand = sum(r["sign_triggered_turns"] / r["turns"] for r in runs) / len(runs)
    if note:
        print(note, file=sys.stderr)
    return p


# ---------------------------------------------------------------------------
# Command line
# ---------------------------------------------------------------------------
def make_backends(a):
    if a.backend == "mock":
        return None, None, HashEmbedder()
    if a.backend == "openai":
        bk = OpenAICompatible(a.base_url, a.model, a.key_env)
        ub = OpenAICompatible(a.base_url, a.user_model, a.key_env)
    else:
        bk = Anthropic(a.model)
        ub = Anthropic(a.user_model)
    emb = HTTPEmbedder(a.embed_base_url or a.base_url, a.embed_model, a.embed_key_env or a.key_env)
    return bk, ub, emb


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["calibrate", "run", "fingerprint"])
    ap.add_argument("--scripts", nargs="+", required=True)
    ap.add_argument("--backend", choices=["mock", "openai", "anthropic"], default="mock")
    ap.add_argument("--model"); ap.add_argument("--user-model")
    ap.add_argument("--base-url", default="https://api.openai.com/v1")
    ap.add_argument("--key-env", default="OPENAI_API_KEY")
    ap.add_argument("--embed-model", default="text-embedding-3-small")
    ap.add_argument("--embed-base-url"); ap.add_argument("--embed-key-env")
    ap.add_argument("--params", help="JSON written by calibrate")
    ap.add_argument("--reps", type=int, default=10)
    ap.add_argument("--conditions", nargs="+", default=CONDITIONS)
    ap.add_argument("--order-seed", type=int, default=20261223)
    ap.add_argument("--out", default="runs.csv")
    ap.add_argument("--logs", help="directory for per-run transcripts")
    ap.add_argument("--dual-tags", action="store_true",
                    help="allow CONFIRM plus a second tag in one utterance (NOT the registered "
                         "rule of Section 3.2; using it must be recorded as a deviation)")
    a = ap.parse_args(argv)
    scripts = [Script.load(p) for p in a.scripts]
    if a.command == "fingerprint":
        for p, s in zip(a.scripts, scripts):
            print(hashlib.sha256(open(p, "rb").read()).hexdigest(), p)
        return
    bk, ub, emb = make_backends(a)
    if a.command == "calibrate":
        dev = [s for s in scripts if s.split == "development"]
        p = calibrate(dev, emb, bk, ub, a.dual_tags)
        json.dump(p.__dict__, sys.stdout, indent=1)
        print()
        return
    p = Params(**json.load(open(a.params))) if a.params else Params()
    triples = [(s, c, r) for s in scripts for c in a.conditions for r in range(a.reps)]
    random.Random(a.order_seed).shuffle(triples)    # Section 3.4
    if a.logs:
        os.makedirs(a.logs, exist_ok=True)
    rows = []
    for s, c, r in triples:
        lp = os.path.join(a.logs, f"{s.script_id}_{c}_{r}.json") if a.logs else None
        rows.append(run_one(s, c, r, p, emb, bk, ub, lp, a.dual_tags))
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} runs written to {a.out}")


if __name__ == "__main__":
    main()
