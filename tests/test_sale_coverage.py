import unittest
from pulse.sale_coverage import summarize


class SaleCoverage(unittest.TestCase):
    def test_missing_windows_retained(self):
        empty = dict(capacity=False)
        self.assertIsNone(summarize([empty])["proxy_bp"])
        observed = dict(capacity=False,gross_bp=80,proxy_bp=15,stress_bp=-10)
        result = summarize([observed,empty])
        self.assertEqual(result,dict(windows=2,prices=1,wins=1,supported=0,
                                     gross_bp=80,proxy_bp=15,stress_bp=-10))
