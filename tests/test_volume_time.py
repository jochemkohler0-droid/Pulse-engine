import unittest
from decimal import Decimal as D
from pulse.volume_time import benchmark


class Timing(unittest.TestCase):
    def test_partial_and_order(self):
        a=dict(timestamp=10,id=1,side="sell",amount="50",price="100")
        b=dict(a,timestamp=30,id=2,amount="200",price="102")
        self.assertEqual(benchmark([a,a,dict(b,side="buy")],1,D(1),D(100)),dict(coverage=.5))
        r=benchmark([b,a],1,D(1),D(100))
        self.assertEqual(r["ms"],29)
        self.assertEqual(r["gross_bp"],100)
        self.assertLess(r["stress_bp"],r["net_bp"])
        with self.assertRaises(ValueError):
            benchmark([a,dict(a,price="110")],1,D(1),D(100))
