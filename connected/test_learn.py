import math, unittest, learn as L
class T(unittest.TestCase):
    def test_rates(self):
        h, f = L.rates(0, 0); self.assertAlmostEqual(h, .5); self.assertAlmostEqual(f, .5)
    def test_same_number_reported(self):
        x = L.two_reasons(1., 2., .15, .3); self.assertAlmostEqual(x['before']['false_alarm_rate'], .15); self.assertAlmostEqual(x['better']['reported'], x['readier']['reported'], places=6)
        self.assertGreater(x['better']['share_correct'], x['readier']['share_correct'])
    def test_feeling_solves_equation(self):
        s, e, k, r, dt = .2, .8, .3, .2, 1e-4; u, t = s, 0.
        while t < 6: u += dt*r*(L.level(t, s, e, k)-u); t += dt
        self.assertAlmostEqual(L.level(6, s, e, k)-u, L.feeling(6, s, e, k, r), places=3)
    def test_peak(self):
        t, f = L.peak(.2, .8, .3, .2); self.assertGreaterEqual(f, max(L.feeling(t+x, .2, .8, .3, .2) for x in (-.5, -.1, .1, .5)))
        self.assertAlmostEqual(f, .6*(.3/.2)**(.2/(.2-.3)), places=9)
    def test_equal_rates(self):
        self.assertAlmostEqual(L.feeling(3, 0, 1, .2, .2), L.feeling(3, 0, 1, .2, .2000001), places=5)
    def test_sizes(self):
        self.assertEqual(L.n_for_r(.3), 85); self.assertEqual(L.n_for_d(.5), 63); self.assertEqual(L.needed(30, .5), 20)
    def test_chain(self):
        self.assertAlmostEqual(L.strength(1.2, 10), 6.1917, places=3); self.assertAlmostEqual(L.all_conditions(.9, 10), .3487, places=3)
        self.assertAlmostEqual(L.after_uses(1), .01); self.assertGreater(L.after_uses(300), .95)
    def test_group(self):
        self.assertAlmostEqual(L.steps_known(1), 3.0); self.assertAlmostEqual(L.steps_known(5), 10*(1-.7**5)); self.assertAlmostEqual(L.steps_known(7, comparable=0), 3.0)
if __name__ == '__main__': unittest.main()
