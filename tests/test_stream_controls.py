import unittest
from pulse.stream_controls import sensitivity


class Allocation(unittest.TestCase):
    def test_paired_dates(self):
        pool=[(True,3),(False,1)]
        r=sensitivity([("a",pool),("a",pool),("b",[(True,1),(False,3)]),("c",[])])
        self.assertEqual(r["omit"],{"a":-1,"b":1})
        self.assertEqual((r["allocations"],r["tail"]),(8,4))
        self.assertEqual(r["adjusted"],1)

    def test_ties(self):
        r=sensitivity([("a",[(True,1),(False,1)])])
        self.assertEqual(r["tail"],2)
        self.assertFalse(r["omit"])
        self.assertEqual(sensitivity([("a",[(True,5)])]),{"sessions":0})
