import unittest
from pulse.hmom_preflight import panel


class Panel(unittest.TestCase):
    def test_frozen_survivors(self):
        rows=[dict(market=k+"-EUR",status="trading",quote="EUR",feeCategory="A")
              for k in ["BTC","ETH","BANANA","ICNT"]+[str(i) for i in range(70)]]
        self.assertEqual(panel(rows),panel(rows[::-1]))
        self.assertEqual(len(set(panel(rows))),60)
        self.assertNotIn("ICNT-EUR",panel(rows))
        rows[0]["status"]="halted"
        with self.assertRaises(ValueError):
            panel(rows)
