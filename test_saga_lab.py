import unittest
from fractions import Fraction

from saga_lab import (SYNTH_SAGA, SYNTH_ABLATION, PROG_SAGA, PROG_FIXED,
                      PI_BEFORE, PI_AFTER, ratio, rounding_interval,
                      smallest_denominator, wilson, calls_to_residual)


class TestSagaCensus(unittest.TestCase):
    def test_synthetic_ratios(self):
        self.assertAlmostEqual(float(ratio(SYNTH_ABLATION[0], SYNTH_SAGA)), 82.67, places=2)
        self.assertAlmostEqual(float(ratio(SYNTH_ABLATION[1], SYNTH_SAGA)), 269.33, places=2)

    def test_synthetic_diffs(self):
        self.assertEqual(SYNTH_ABLATION[0] - SYNTH_SAGA, Fraction(245, 10))
        self.assertEqual(SYNTH_ABLATION[1] - SYNTH_SAGA, Fraction(805, 10))

    def test_ablation_spread(self):
        self.assertAlmostEqual(float(ratio(SYNTH_ABLATION[1], SYNTH_ABLATION[0])), 3.26, places=2)

    def test_rounding_floor_ratio(self):
        lo, _ = rounding_interval(SYNTH_ABLATION[0])
        _, hi = rounding_interval(SYNTH_SAGA)
        self.assertAlmostEqual(float(ratio(lo, hi)), 70.71, places=2)

    def test_programming_ratios(self):
        self.assertAlmostEqual(float(ratio(PROG_FIXED, PROG_SAGA[1])), 2.01, places=2)
        self.assertAlmostEqual(float(ratio(PROG_FIXED, PROG_SAGA[0])), 4.98, places=2)

    def test_programming_spread(self):
        self.assertAlmostEqual(float(ratio(PROG_SAGA[1], PROG_SAGA[0])), 2.48, places=2)
        self.assertEqual(PROG_SAGA[1] - PROG_SAGA[0], Fraction(83, 10))

    def test_fixed_matches_12_of_43(self):
        self.assertEqual(round(100 * 12 / 43, 1), 27.9)

    def test_prompt_injection(self):
        self.assertEqual(PI_BEFORE - PI_AFTER, Fraction(611, 10))
        self.assertAlmostEqual(float(ratio(PI_BEFORE, PI_AFTER)), 24.5, places=2)
        self.assertAlmostEqual(float(ratio(PI_AFTER, PI_BEFORE)) * 100, 4.08, places=2)

    def test_prompt_injection_rounding(self):
        a, b = rounding_interval(PI_BEFORE)
        c, d = rounding_interval(PI_AFTER)
        self.assertAlmostEqual(float(ratio(a, d)), 24.02, places=2)
        self.assertAlmostEqual(float(ratio(b, c)), 25.0, places=2)

    def test_smallest_denominators(self):
        self.assertEqual(smallest_denominator(SYNTH_SAGA), (1, 286))
        self.assertEqual(smallest_denominator(PROG_FIXED), (12, 43))
        self.assertEqual(smallest_denominator(PI_AFTER), (1, 38))

    def test_wilson_illustrations(self):
        lo, hi = wilson(1, 333)
        self.assertAlmostEqual(lo, 0.05, places=2)
        self.assertAlmostEqual(hi, 1.68, places=2)
        lo, hi = wilson(12, 43)
        self.assertAlmostEqual(lo, 16.75, places=2)
        self.assertAlmostEqual(hi, 42.69, places=2)

    def test_calls_to_residual(self):
        res = float(ratio(PI_AFTER, PI_BEFORE))
        self.assertAlmostEqual(calls_to_residual(res, 0.5), 4.61, places=2)
        self.assertAlmostEqual(calls_to_residual(res, 0.1), 30.36, places=2)

    def test_saga_below_all_baselines(self):
        self.assertLess(SYNTH_SAGA, SYNTH_ABLATION[0])
        self.assertLess(PROG_SAGA[1], PROG_FIXED)
        self.assertLess(PI_AFTER, PI_BEFORE)

    def test_no_improvement_numbers(self):
        # Abstract khong in loss/cai tien giu lai: census chi co ti le
        # vong khong an toan, khong suy duoc danh doi an toan/cai tien.
        self.assertTrue(all(isinstance(x, Fraction) for x in
                            (SYNTH_SAGA, PROG_FIXED, PI_BEFORE, PI_AFTER)))


if __name__ == "__main__":
    unittest.main()
