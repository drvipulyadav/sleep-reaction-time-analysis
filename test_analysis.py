import unittest
import tempfile
from pathlib import Path
from analyze import ROOT, load, summarize

class SleepTest(unittest.TestCase):
    def test_pairs(self):
        data = load(ROOT/'sleepstudy.csv')
        s = summarize(data)
        self.assertEqual(s['n'], 18)
        self.assertEqual(s['slower'], 16)
        self.assertAlmostEqual(s['mean_change_ms'], s['final_ms']-s['baseline_ms'])
        self.assertAlmostEqual(s['mean_change_ms'], 85.489, places=3)
        self.assertTrue(s['lower_ms'] < s['mean_change_ms'] < s['upper_ms'])
        self.assertGreater(s['min_leave_one_out_ms'], 0)
        self.assertAlmostEqual(s['last_three_vs_baseline_ms'],70.049,places=3)

    def test_bad_rows(self):
        csv = (ROOT/'sleepstudy.csv').read_text().splitlines()
        with tempfile.TemporaryDirectory(dir=ROOT) as folder:
            path = Path(folder)/'test.csv'
            for rows in [csv[:-1],csv+[csv[1]],csv+['999,nan,7,450']]:
                path.write_text('\n'.join(rows))
                with self.assertRaises(ValueError):
                    load(path)
