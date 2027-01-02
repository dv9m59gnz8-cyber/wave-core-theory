import csv, io, json, os, subprocess, sys, tempfile, unittest
from contextlib import redirect_stderr, redirect_stdout
import between as b


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def call(*args):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = b.main(list(args))
    return code, out.getvalue(), err.getvalue()


class Check(unittest.TestCase):
    def test_no_hit_in_thirty(self):
        lo, hi = b.share_range(0, 30)
        self.assertEqual(lo, 0.0)
        self.assertAlmostEqual(hi, 1 - 0.05 ** (1 / 30), places=9)

    def test_known_interval(self):  # 3 of 30: exact interval 2.11 to 26.53 percent
        lo, hi = b.share_range(3, 30)
        self.assertAlmostEqual(lo, 0.0211, places=3)
        self.assertAlmostEqual(hi, 0.2653, places=3)

    def test_all_hits(self):
        lo, hi = b.share_range(10, 10)
        self.assertEqual(hi, 1.0)
        self.assertTrue(0.7 < lo < 0.75)

    def test_bad_input(self):
        for h, n in ((-1, 5), (6, 5), (0, 0)):
            with self.assertRaises(ValueError):
                b.share_range(h, n)


class Contrast(unittest.TestCase):
    def test_additive_effects_give_no_mutual_part(self):
        y = {"apart": [0, 2], "person_reads": [1, 3], "ai_reads": [2, 4], "both": [3, 5]}
        c = b.contrast(y)
        self.assertEqual(c["level2_both_minus_apart"], 3)
        self.assertEqual(c["level4_more_than_the_sum"], 0)
        self.assertEqual(c["best_other_arm"], "ai_reads")
        self.assertEqual(c["level3_both_minus_best_other"], 1)

    def test_mutual_part(self):
        y = {"apart": [0, 0], "person_reads": [0, 0], "ai_reads": [0, 0], "both": [4, 6]}
        self.assertEqual(b.contrast(y)["level4_more_than_the_sum"], 5)

    def test_sum_can_be_exceeded_although_the_exchange_is_worse(self):
        y = {"apart": [10, 10], "person_reads": [6, 6], "ai_reads": [9, 9], "both": [7, 7]}
        c = b.contrast(y)
        self.assertGreater(c["level4_more_than_the_sum"], 0)
        self.assertLess(c["level3_both_minus_best_other"], 0)

    def test_missing_arm(self):
        with self.assertRaises(ValueError):
            b.contrast({"apart": [1, 2]})


class Files(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.data, self.ref = os.path.join(self.d, "d.csv"), os.path.join(self.d, "r.csv")

    def test_items(self):
        rows = [["unit", "arm", "item"]]
        n = {"apart": 0, "person_reads": 1, "ai_reads": 1, "both": 4}
        for a in b.ARMS:
            for u in range(3):
                rows.append([a + str(u), a, "known"])
                rows += [[a + str(u), a, "x%d" % i] for i in range(n[a])] + [[a + str(u), a, "x0"]] * (n[a] > 0)
        write(self.data, rows)
        write(self.ref, [["run", "item"], ["1", "known"], ["2", "known"]])
        code, out, _ = call("analyse", self.data, "--reference", self.ref)
        r = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual([r["means"][a] for a in b.ARMS], [0, 1, 1, 4])
        self.assertEqual(r["level4_more_than_the_sum"], 2)
        self.assertEqual(r["reference_runs"], 2)

    def test_values(self):
        write(self.data, [["unit", "arm", "value"]] + [["%s%d" % (a, i), a, i] for a in b.ARMS for i in range(3)])
        code, out, _ = call("analyse", self.data)
        self.assertEqual((code, json.loads(out)["level4_more_than_the_sum"]), (0, 0))

    def test_errors(self):
        write(self.data, [["unit", "arm", "value"], ["1", "together", "3"]])
        self.assertEqual(call("analyse", self.data)[0], 2)
        write(self.data, [["unit", "arm", "value"], ["1", "both", "nan"]])
        self.assertEqual(call("analyse", self.data)[0], 2)
        write(self.data, [["unit", "value"], ["1", "3"]])
        code, _, err = call("analyse", self.data)
        self.assertEqual(code, 2)
        self.assertIn("arm", err)
        write(self.data, [["unit", "arm", "value"], ["1", "both", "1"], ["1", "both", "2"]])
        self.assertEqual(call("analyse", self.data)[0], 2)

    def test_row_without_unit_and_empty_reference(self):
        write(self.data, [["unit", "arm", "item"], ["", "both", "a"]])
        write(self.ref, [["run", "item"], ["1", "z"]])
        self.assertEqual(call("analyse", self.data, "--reference", self.ref)[0], 2)
        write(self.data, [["unit", "arm", "item"]] + [["%s%d" % (a, i), a, "x"] for a in b.ARMS for i in range(2)])
        self.assertEqual(call("analyse", self.data, "--reference", self.ref)[0], 0)
        write(self.ref, [["run", "item"]])
        self.assertEqual(call("analyse", self.data, "--reference", self.ref)[0], 2)

    def test_range_of_the_calculation(self):
        for a in (("--units", "0"), ("--known", "5"), ("--gap", "nan")):
            self.assertEqual(call("simulate", "image", *a)[0], 2)

    def test_same_unit_in_two_arms(self):
        write(self.data, [["unit", "arm", "item"], ["1", "both", "a"], ["1", "apart", "b"]])
        write(self.ref, [["run", "item"], ["1", "z"]])
        self.assertEqual(call("analyse", self.data, "--reference", self.ref)[0], 2)


class Calculations(unittest.TestCase):
    def test_same_seed_same_result(self):
        self.assertEqual(b.simulate_image(50, seed=3), b.simulate_image(50, seed=3))
        self.assertEqual(b.simulate_ideas(20, seed=3, ref_runs=5), b.simulate_ideas(20, seed=3, ref_runs=5))

    def test_gap_is_needed_for_the_mutual_part(self):
        with_gap, without = b.simulate_image(1500, seed=5), b.simulate_image(1500, seed=5, gap=0.0)
        self.assertGreater(with_gap["level3_both_minus_best_other"], 0.1)
        self.assertLess(abs(without["level3_both_minus_best_other"]), 0.04)

    def test_image_known_to_the_ai(self):
        k = b.simulate_image(1500, seed=5, known=1.0)
        self.assertLess(k["level3_both_minus_best_other"], 0.05)


if __name__ == "__main__":
    unittest.main()
