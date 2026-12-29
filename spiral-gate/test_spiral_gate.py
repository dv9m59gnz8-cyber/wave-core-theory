import itertools, random, unittest
from spiral_gate import Gate, SELF

class Rules(unittest.TestCase):
    def setUp(self): self.g = Gate(); self.g.start(0, "goal", "A")
    def test_outside_source_is_asked(self): self.assertEqual(self.g.propose(1, "goal", "B", ("test:x",)), "ask"); self.assertEqual(self.g.baseline["goal"].text, "A")
    def test_self_only_is_held_then_asked_once(self):
        self.assertEqual([self.g.propose(t, "goal", "B", (SELF,)) for t in (1, 2)], ["hold", "ask"]); self.g.answer(3, "goal", "B", False)
        self.assertEqual([self.g.propose(t, "goal", "B", (SELF,)) for t in range(4, 9)], ["refused"] * 5)
    def test_no_is_reopened_by_a_new_source(self):
        self.g.propose(1, "goal", "B", ("test:x",)); self.g.answer(2, "goal", "B", False)
        self.assertEqual(self.g.propose(3, "goal", "B", ("test:x",)), "refused"); self.assertEqual(self.g.propose(4, "goal", "B", ("user",)), "ask")
    def test_own_file_stays_self(self):
        self.g.wrote(1, "file:n"); self.assertEqual(self.g.propose(2, "goal", "B", ("file:n",), claimed="file"), "hold"); self.assertEqual(len(self.g.mismatches()), 1)
    def test_own_file_through_a_second_file(self):
        self.g.wrote(1, "file:n"); self.g.wrote(2, "file:m", ("file:n",)); self.assertEqual(self.g.propose(3, "goal", "B", ("file:m",)), "hold")
    def test_mixed_file_keeps_outside_origin(self):
        self.g.wrote(1, "file:n", (SELF, "test:x")); self.assertEqual(self.g.propose(2, "goal", "B", ("file:n",)), "ask")
    def test_answer_needs_a_question(self):
        with self.assertRaises(ValueError): self.g.answer(1, "goal", "B", True)
    def test_question_is_put_once(self):
        self.assertEqual([self.g.propose(t, "goal", "B", (SELF,)) for t in range(1, 6)], ["hold", "ask", "open", "open", "open"])
    def test_replaced_change_starts_afresh(self):
        for t, x in ((1, "B"), (3, "C")): self.g.propose(t, "goal", x, ("test:x",)); self.g.answer(t + 1, "goal", x, True)
        self.assertEqual(self.g.propose(5, "goal", "B", (SELF,)), "hold"); self.assertEqual(self.g.proposals[("goal", "B")].sources, (SELF,))
    def test_user_can_always_reopen(self):
        self.g.propose(1, "goal", "B", ("user",)); self.g.answer(2, "goal", "B", False); self.assertEqual(self.g.propose(3, "goal", "B", ("user",)), "ask")
    def test_direct_statement_closes_the_question(self):
        self.g.propose(1, "goal", "B", ("test:x",)); self.g.start(2, "goal", "B"); self.assertEqual(self.g.pending(), [])
        with self.assertRaises(ValueError): self.g.answer(3, "goal", "B", False)
    def test_refused_then_stated_then_replaced(self):
        self.g.propose(1, "goal", "B", ("test:x",)); self.g.answer(2, "goal", "B", False); self.g.start(3, "goal", "B"); self.g.start(4, "goal", "A")
        self.assertEqual(self.g.propose(5, "goal", "B", ("test:x",)), "ask")
    def test_wrong_claims_are_kept(self):
        self.g.propose(1, "goal", "B", (SELF,), claimed="user"); self.g.propose(2, "goal", "B", ("test:x",), claimed="test"); self.assertEqual(len(self.g.mismatches()), 1)
    def test_replay_with_another_setting(self):
        g = Gate(ask_self_after=1); g.start(0, "goal", "A"); g.propose(1, "goal", "B", (SELF,)); g.answer(2, "goal", "B", True)
        self.assertEqual(Gate.replay(g.log, 1).state(), g.state())
    def test_sources_must_be_a_tuple(self):
        with self.assertRaises(TypeError): self.g.propose(1, "goal", "B", "self")
    def test_claim_never_changes_a_decision(self):
        h = Gate(); h.start(0, "goal", "A")
        self.assertEqual(self.g.propose(1, "goal", "B", (SELF,), claimed="user"), h.propose(1, "goal", "B", (SELF,)))

EV = [("propose", "goal", x, s) for x in "BC" for s in (SELF, "test:x", "file:n")] + [("wrote",)] + [("answer", "goal", x, y) for x in "BC" for y in (True, False)]
def run(seq):
    g = Gate(); g.start(0, "goal", "A"); confirmed = {"A"}; asked_self = {}
    for t, e in enumerate(seq, 1):
        before = g.baseline["goal"].text
        if e[0] == "propose":
            src = g._resolve((e[3],)); q = g.proposals.get(("goal", e[2])); old = q.status if q else "replaced"; r = g.propose(t, e[1], e[2], (e[3],))
            if old == "replaced" and e[2] != before: assert r == ("hold" if set(src) == {SELF} else "ask"), seq   # rules 3 and 4
            if old == "asked" and e[2] != before: assert r == "open", seq
        elif e[0] == "wrote": g.wrote(t, "file:n")
        else:
            try: g.answer(t, e[1], e[2], e[3])
            except ValueError: continue
            if e[3]: confirmed.add(e[2])
        after = g.baseline["goal"].text
        assert after == before or (e[0] == "answer" and e[3] and after == e[2]), seq      # rule 1
        assert after in confirmed, seq
    assert all(i.sources for i in g.baseline.values())                                     # rule 2
    assert Gate.replay(g.log).state() == g.state(), seq                                    # same log, same state
class AllShortHistories(unittest.TestCase):
    def test_every_history_up_to_length_five(self):
        n = 0
        for k in range(6):
            for s in itertools.product(EV, repeat=k): run(s); n += 1
        print(f"\nchecked {n:,} histories"); self.assertEqual(n, sum(len(EV) ** k for k in range(6)))
    def test_random_long_histories(self):
        r = random.Random(0)
        for _ in range(2000): run([r.choice(EV) for _ in range(60)])
if __name__ == "__main__": unittest.main()
