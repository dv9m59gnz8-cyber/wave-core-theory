import csv, os, tempfile, unittest
import kit

class T(unittest.TestCase):
    def test_assign_balanced_and_reproducible(self):
        r1 = kit.assign(36, ["K1", "K2", "K3"], 7); r2 = kit.assign(36, ["K1", "K2", "K3"], 7)
        self.assertEqual(r1, r2)
        self.assertNotEqual(r1, kit.assign(36, ["K1", "K2", "K3"], 8))
        for c in "ABC":
            self.assertEqual(sum(r["condition"] == c for r in r1), 12)
        self.assertTrue(all(r["case_first"] != r["case_second"] for r in r1))
        self.assertEqual([r["pair_id"] for r in r1], list(range(1, 37)))
    def test_assign_case_position_balance(self):
        r = kit.assign(36, ["K1", "K2", "K3"], 3)
        for c in "ABC":
            for k in ("K1", "K2", "K3"):
                self.assertEqual(sum(x["condition"] == c and x["case_first"] == k for x in r), 4)
                self.assertEqual(sum(x["condition"] == c and x["case_second"] == k for x in r), 4)
    def test_assign_needs_two_cases(self):
        with self.assertRaises(ValueError): kit.assign(6, ["K1"], 1)
    def test_screen_and_mask_ja(self):
        w = kit.load_words(os.path.join(os.path.dirname(__file__), "wordlist.json"), "ja")
        t = "相互作用と作用は別に数える。状態を見る。"
        self.assertEqual(dict(kit.screen(t, w, "ja")), {"相互作用": 1, "作用": 1, "状態": 1})
        self.assertEqual(kit.mask(t, w, "ja"), "〔語〕と〔語〕は別に数える。〔語〕を見る。")
    def test_screen_en_word_boundary(self):
        w = kit.load_words(os.path.join(os.path.dirname(__file__), "wordlist.json"), "en")
        self.assertEqual(dict(kit.screen("The Core team scored a statement.", w, "en")), {"core": 1})
        self.assertEqual(kit.mask("Its state and output.", w, "en"), "Its 〔語〕 and 〔語〕.")
    def test_kappa(self):
        self.assertAlmostEqual(kit.kappa(list("aabb"), list("aabb")), 1.0)
        self.assertAlmostEqual(kit.kappa(list("aabb"), list("abab")), 0.0)
        a = ["y"] * 20 + ["y"] * 5 + ["n"] * 10 + ["n"] * 15; b = ["y"] * 20 + ["n"] * 5 + ["y"] * 10 + ["n"] * 15
        self.assertAlmostEqual(kit.kappa(a, b), 0.4, places=6)
        with self.assertRaises(ValueError): kit.kappa([], [])
    def _write(self, d, name, header, rows):
        p = os.path.join(d, name)
        with open(p, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f); w.writerow(header); w.writerows(rows)
        return p
    def test_validate(self):
        with tempfile.TemporaryDirectory() as d:
            h = ["pair_id", "case_id", "item_no", "coder", "judgement", "key_id"]
            ok = self._write(d, "coding.csv", h, [[1, "K1", 1, "c1", "hit", "K1-2"], [1, "K1", 2, "c1", "none", ""]])
            self.assertEqual(kit.validate(ok), [])
            bad = self._write(d, "coding.csv", h, [[1, "K1", 1, "c1", "hit", ""], ["x", "K1", 1, "c1", "maybe", ""]])
            self.assertEqual(len(kit.validate(bad)), 3)
            self.assertTrue(kit.validate(self._write(d, "coding.csv", h[:-1], []))[0].startswith("missing columns"))
            self.assertTrue(kit.validate(self._write(d, "other.csv", h, []))[0].startswith("unknown file name"))
            self.assertEqual(kit.validate(self._write(d, "m5.coding.csv", h, [[1, "K1", 1, "c1", "none", ""]])), [])
            two = self._write(d, "coding.csv", h, [[1, "K1", 1, "c1", "hit", "K1-1"], [1, "K1", 1, "c1", "partial", "K1-2"]])
            self.assertEqual(kit.validate(two), [])
            dup = self._write(d, "coding.csv", h, [[1, "K1", 1, "c1", "hit", "K1-1"], [1, "K1", 1, "c1", "hit", "K1-1"], [1, "K1", 1, "c1", "none", ""]])
            self.assertEqual(len(kit.validate(dup)), 2)
    def test_line_labels_two_rows(self):
        r = lambda c, j, k: {"pair_id": "1", "case_id": "K1", "item_no": "1", "coder": c, "judgement": j, "key_id": k}
        rows = [r("c1", "hit", "K1-2"), r("c1", "hit", "K1-1"), r("c2", "hit", "K1-1")]
        self.assertEqual(kit.line_labels(rows, "c1"), {("1", "K1", "1"): "hit:K1-1+hit:K1-2"})
        self.assertEqual(kit.line_labels(rows, "c2"), {("1", "K1", "1"): "hit:K1-1"})
    def test_templates_validate(self):
        t = os.path.join(os.path.dirname(__file__), "..", "templates")
        for n in kit.SCHEMAS:
            self.assertEqual(kit.validate(os.path.join(t, n)), [], n)
    def test_fingerprint(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "a.txt")
            with open(p, "w") as f: f.write("abc")
            self.assertEqual(kit.fingerprint([p])[0][0], "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")

if __name__ == "__main__":
    unittest.main()
