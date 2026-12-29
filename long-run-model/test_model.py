import unittest
from model import *
class T(unittest.TestCase):
    def test_closed_form(self):
        for t in (1, 7, 40): self.assertAlmostEqual(ordinary(t), 500 * t * (t + 1) / 2 * 1.1)
    def test_even_points(self): self.assertEqual((even(), even(P(k=.1)), even(P(k=.25))), (12, 118, 47))
    def test_short_matters_are_untouched_when_the_record_starts_late(self):
        for k in (1, .1):
            for t in range(1, 21): self.assertEqual(block(t, P(k=k), 20, 21), ordinary(t, P(k=k)))
    def test_rewriting_rarely(self): self.assertEqual([even(P(k=.1), f=lambda t, m=m: block(t, P(k=.1), m)) for m in (5, 10, 20, 40)], [47, 35, 30, 45])
    def test_late_start(self): self.assertEqual(even(P(k=.1), f=lambda t: block(t, P(k=.1), 20, 21)), 29)
if __name__ == "__main__": unittest.main()
