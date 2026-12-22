"""Tests of the Study 1 harness with the mock backend (plumbing only)."""
import glob
import json
import math
import os
import random
import tempfile
import unittest

import study1 as S

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = [S.Script.load(p) for p in sorted(glob.glob(os.path.join(HERE, "scripts", "*.json")))]
EMB = S.HashEmbedder()
TRIP = next(x for x in SCRIPTS if x.script_id == "dev-example-trip")
EVENT = next(x for x in SCRIPTS if x.script_id == "dev-example-event")


class TestScripts(unittest.TestCase):
    def test_examples_valid(self):
        self.assertEqual(len(SCRIPTS), 2)

    def test_validation(self):
        s = TRIP
        bad = S.Script(s.script_id, s.task, dict(list(s.requirements.items())[:3]), s.steps, s.changes)
        with self.assertRaises(ValueError):
            bad.validate()
        bad = S.Script(s.script_id, s.task, s.requirements, s.steps, [S.Change(10, "budget", "x")])
        with self.assertRaises(ValueError):
            bad.validate()

    def test_active_requirements(self):
        s = EVENT
        c = s.changes[0]
        self.assertEqual(s.active_requirements(c.turn - 1)[c.req_id], s.requirements[c.req_id])
        self.assertEqual(s.active_requirements(c.turn)[c.req_id], c.new_text)


class TestSchemes(unittest.TestCase):
    def ctl(self, cond, **kw):
        c = S.Controller(cond, S.Params(**kw), EMB, random.Random(0))
        c.first_confirmation(TRIP.requirements, 1)
        return c

    def test_F_never_reconfirms_or_revises(self):
        c = self.ctl("F")
        for t in range(2, 61):
            self.assertEqual(c.decide(t, "anything", "").reconfirm_ids, [])
        c.apply_confirmation({"budget": "changed"}, 5)
        self.assertEqual(c.core.by_id("budget").text, TRIP.requirements["budget"])

    def test_R_every_turn_and_M_interval(self):
        r = self.ctl("R")
        self.assertTrue(all(r.decide(t, "x", "").reconfirm_ids for t in range(2, 20)))
        m = self.ctl("M_4")
        due = [t for t in range(2, 30) if m.decide(t, "x", "").reconfirm_ids]
        self.assertEqual(due, [5, 9, 13, 17, 21, 25, 29])

    def test_H_decay_holds_items(self):
        c = self.ctl("H", tau=5, delta1=0.99, delta2=0.999)
        tau = 5
        t_hold = 1 + math.ceil(-tau * math.log(S.W_MIN))      # first t with w < 0.5
        self.assertEqual(c.decide(t_hold - 1, "budget total budget 80000 yen", "").reconfirm_ids, [])
        self.assertTrue(c.decide(t_hold, "budget total budget 80000 yen", "").reconfirm_ids)

    def test_revision_keeps_history(self):
        c = self.ctl("H")
        c.apply_confirmation({"budget": "total budget 60000 yen"}, 10)
        texts = [(it.text, it.status) for it in c.core.items if it.req_id == "budget"]
        self.assertIn(("total budget 80000 yen", "retracted"), texts)
        self.assertIn(("total budget 60000 yen", "active"), texts)

    def test_H_rand_probability(self):
        c = self.ctl("H-rand", tau=1e9, p_rand=0.3, delta1=0.99, delta2=0.999)
        n = 0
        for t in range(2, 2002):
            dec = c.decide(t, "x", "")
            n += dec.sign_triggered
            c.apply_confirmation({i: TRIP.requirements[i] for i in dec.reconfirm_ids}, t)
        self.assertTrue(0.25 < n / 2000 < 0.35)


class TestRuns(unittest.TestCase):
    def test_all_conditions_run_and_fields(self):
        for cond in S.CONDITIONS:
            r = S.run_one(TRIP, cond, 0, S.Params(), EMB, dual=True)
            self.assertEqual(r["condition"], cond)
            self.assertGreater(r["total_tokens"], 0)
            self.assertEqual(r["rule_violations"], 0)
            self.assertLessEqual(r["turns"], S.L_MAX)

    def test_same_seed_same_result(self):
        a = S.run_one(EVENT, "H-rand", 3, S.Params(p_rand=0.2), EMB)
        b = S.run_one(EVENT, "H-rand", 3, S.Params(p_rand=0.2), EMB)
        self.assertEqual(a, b)

    def test_registered_single_tag_rule_stalls_R(self):
        """Documented finding: under the single-tag rule of Section 3.2 the mock
        simulated user can only answer CONFIRM when asked every turn, so scheme R
        never reaches ACCEPT and runs to L_max."""
        r = S.run_one(TRIP, "R", 0, S.Params(), EMB, dual=False)
        self.assertEqual(r["hit_L_max"], 1)
        r = S.run_one(TRIP, "R", 0, S.Params(), EMB, dual=True)
        self.assertEqual(r["hit_L_max"], 0)

    def test_cli_run_writes_csv(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "runs.csv")
            S.main(["run", "--scripts"] + sorted(glob.glob(os.path.join(HERE, "scripts", "*.json")))
                   + ["--reps", "1", "--conditions", "F", "H", "--out", out, "--dual-tags"])
            with open(out, encoding="utf-8") as f:
                self.assertEqual(len(f.read().strip().splitlines()), 1 + 2 * 2)


if __name__ == "__main__":
    unittest.main()
