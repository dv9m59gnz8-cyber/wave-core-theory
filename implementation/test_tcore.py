"""Tests for tcore.py. They check that part of the toy values of NBIES Table 8
(confirmation strength, single-item soft projector, three-tier triage, drift
versus change) is reproduced and that the record behaves as Sections 4 and 6 specify.

Run:  python -m unittest test_tcore.py   (Python 3.8 or later; no dependencies)
"""

import math
import unittest

from tcore import (ACTIVE, HOLD, REVOKED, TimedCore, cos_distance,
                   signed_cos_distance, who_moved)


def mul(P, v):
    return [sum(P[r][s] * v[s] for s in range(len(v))) for r in range(len(v))]


class Table8(unittest.TestCase):
    """Values given in NBIES Table 8 (toy values)."""

    def test_strength_decay(self):
        tc = TimedCore()
        tc.confirm([1, 0, 0], "a", t=0, tau=10)
        w = tc.items[0].strength
        self.assertAlmostEqual(w(0), 1.0, places=4)
        self.assertAlmostEqual(w(5), 0.6065, places=4)
        self.assertAlmostEqual(w(12), 0.3012, places=4)
        self.assertAlmostEqual(10 * math.log(2), 6.93, places=2)   # half-life

    def test_hold_after_threshold(self):
        tc = TimedCore(w_min=0.3)
        tc.confirm([1, 0, 0], "a", t=0, tau=10)
        tc.refresh(12.0)
        self.assertEqual(tc.items[0].status, ACTIVE)
        tc.refresh(12.05)       # w < 0.3 after t ~ 12.04
        self.assertEqual(tc.items[0].status, HOLD)

    def test_soft_projector(self):
        tc = TimedCore()
        tc.confirm([0.8, 0.6, 0], "c", t=6, tau=10)
        c = [0.8, 0.6, 0]
        self.assertTrue(all(abs(v) < 1e-12 for v in mul(tc.soft_projector(6), c)))
        got = mul(tc.soft_projector(11), c)
        for g, e in zip(got, [0.3148, 0.2361, 0.0]):
            self.assertAlmostEqual(g, e, places=4)

    def test_triage_three_tiers(self):
        tc = TimedCore(d1=0.05, d2=0.4, k=3)
        tc.confirm([1, 0, 0], "c", t=0, tau=10)
        self.assertAlmostEqual(cos_distance([1, .1, 0], [1, 0, 0]), 0.0050, places=4)
        self.assertAlmostEqual(cos_distance([1, .6, 0], [1, 0, 0]), 0.1425, places=4)
        self.assertEqual(tc.triage([1, .1, 0], 1, "q-a"), "tier1")
        self.assertEqual(tc.triage([1, .6, 0], 2, "q-b"), "tier2")
        self.assertEqual(tc.triage([1, .6, 0], 3, "q-b"), "tier2")
        self.assertEqual(tc.triage([1, .6, 0], 4, "q-b"), "tier3")   # third repeat
        self.assertEqual(tc.items[0].status, HOLD)
        self.assertEqual(tc.triage([1, 0, 0], 5, "q-c"), "early")   # nothing active

    def test_who_moved(self):
        c = [1, 0, 0]
        self.assertEqual(who_moved([[1, .1, 0], [1, .4, 0], [1, .9, 0]],
                                   [[1, .1, 0]] * 3, c, 0.05), "user changed")
        self.assertEqual(who_moved([[1, .1, 0]] * 3,
                                   [[1, .1, 0], [1, .5, 0], [1, 1, 0]], c, 0.05),
                         "system drift")
        self.assertEqual(who_moved([[1, .1, 0]] * 3, [[1, .1, 0]] * 3, c, 0.05),
                         "no change")
        self.assertEqual(who_moved([[1, .1, 0]], [[1, .1, 0]], c, 0.05),
                         "undetermined")       # too short
        self.assertEqual(who_moved([[1, .1, 0], [1, .9, 0], [1, .5, 0]],
                                   [[1, .1, 0]] * 3, c, 0.05),
                         "undetermined")       # rises, not consistently

    def test_output_vs_user_distance(self):
        self.assertAlmostEqual(cos_distance([0.6, 0.8], [1, 0]), 0.4000, places=4)
        self.assertAlmostEqual(cos_distance([0.98, 0.2], [1, 0]), 0.0202, places=4)


class RecordRules(unittest.TestCase):
    """Rules of Sections 4.2, 4.3 and 6.1."""

    def test_revoke_keeps_item(self):
        tc = TimedCore()
        i = tc.confirm([1, 0], "a", t=0)
        tc.revoke(i, 1)
        self.assertEqual(len(tc.items), 1)
        self.assertEqual(tc.items[i].status, REVOKED)
        with self.assertRaises(ValueError):
            tc.reconfirm(i, 2)

    def test_reconfirm_restores(self):
        tc = TimedCore(w_min=0.3)
        i = tc.confirm([1, 0], "a", t=0, tau=10)
        tc.refresh(20)
        self.assertEqual(tc.items[i].status, HOLD)
        tc.reconfirm(i, 20)
        self.assertEqual(tc.items[i].status, ACTIVE)
        self.assertAlmostEqual(tc.items[i].strength(20), 1.0)

    def test_no_decay_item(self):
        tc = TimedCore(w_min=0.3)
        i = tc.confirm([1, 0], "never share personal data", t=0, no_decay=True)
        self.assertEqual(tc.items[i].strength(1e6), 1.0)
        tc.refresh(1e6)
        self.assertEqual(tc.items[i].status, ACTIVE)

    def test_protected_step(self):
        tc = TimedCore()
        tc.confirm([1, 0, 0], "a", t=0, tau=10)
        new = tc.protected_step([0, 0, 0], [1, 1, 1], lr=0.1, t=0)
        self.assertAlmostEqual(new[0], 0.0)          # fully protected at w = 1
        self.assertAlmostEqual(new[1], -0.1)
        new5 = tc.protected_step([0, 0, 0], [1, 1, 1], lr=0.1, t=5)
        self.assertAlmostEqual(new5[0], -0.1 * (1 - math.exp(-0.5)))

    def test_prefix_order_and_render(self):
        tc = TimedCore()
        a = tc.confirm([1, 0], "short", t=0, tau=5)
        b = tc.confirm([0, 1], "a much longer confirmed preference", t=0, tau=50)
        s = tc.confirm([1, 1], "never share personal data", t=0, no_decay=True)
        self.assertEqual(tc.prefix_order(1), [s, b, a])
        text = tc.render_prefix(1)
        self.assertTrue(text.startswith("[confirmed core: fixed only while"))
        self.assertIn("no-decay", text)
        # decaying strengths are not written: the text is stable between events
        self.assertEqual(tc.render_prefix(1), tc.render_prefix(4))

    def test_ledger_trim_moves_not_deletes(self):
        tc = TimedCore(d1=0.01, d2=0.99, k=99, ledger_max=2)
        tc.confirm([1, 0], "a", t=0, tau=1e9)
        for j, y in enumerate([0.3, 0.5, 0.7]):
            tc.triage([1, y], 1 + j, f"q{j}")
        self.assertEqual(len(tc.ledger), 2)
        self.assertEqual(len(tc.archive), 1)
        tc.mark_used("q0", 9)
        self.assertGreater(tc.ledger_usefulness(), 0)

    def test_no_decay_item_not_held_by_triage(self):
        tc = TimedCore(d1=0.05, d2=0.4, k=3)
        tc.confirm([1, 0, 0], "keep answers short", t=0, tau=10)
        s = tc.confirm([0, 0, 1], "never share personal data", t=0, no_decay=True)
        self.assertEqual(tc.triage([1, 0, 0], 1, "q"), "tier1")
        self.assertEqual(tc.items[s].status, ACTIVE)

    def test_archived_row_keeps_counting(self):
        tc = TimedCore(d1=0.01, d2=0.99, k=2, ledger_max=1)
        tc.confirm([1, 0], "a", t=0, tau=1e9)
        self.assertEqual(tc.triage([1, 0.5], 1, "qa"), "tier2")
        self.assertEqual(tc.triage([1, 0.6], 2, "qb"), "tier2")   # may archive qa
        self.assertEqual(tc.triage([1, 0.5], 3, "qa"), "tier3")   # second repeat

    def test_signed_distance(self):
        self.assertAlmostEqual(signed_cos_distance([1, 0], [-1, 0]), 1.0)
        self.assertAlmostEqual(cos_distance([1, 0], [-1, 0]), 0.0)

    def test_json_roundtrip(self):
        import json
        tc = TimedCore()
        tc.confirm([1, 0], "a", t=0, no_decay=True)
        d = json.loads(tc.to_json())
        self.assertIsNone(d["items"][0]["tau"])


if __name__ == "__main__":
    unittest.main()
