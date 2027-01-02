import unittest
from pulse.cohort import aggregate, classify, contrast
from pulse.screen import run, signals
from pulse.data import Bar


class Followup(unittest.TestCase):
    def test_partition(self):
        with self.assertRaises(ValueError):
            run({"BTC-EUR":{0:Bar(0,1,1,1,1,1)}},{})

    def test_signals(self):
        bars = [Bar(i,1,1,1,1,1) for i in range(12)]
        bars[-1] = bars[-1]._replace(volume=3)
        f = dict(momentum=.001,distance=0)
        self.assertEqual(list(signals(bars,f,.006)),["volume","lag"])
        f["momentum"] = -.021
        self.assertEqual(list(signals(bars,f,None)),["reversal"])

    def test_group(self):
        r = dict(observed=5,imbalance=".70",spans_start=True)
        self.assertEqual(classify(r),"strong")
        self.assertEqual(classify(dict(r,imbalance="-.20")),"neutral")
        self.assertEqual(classify(dict(r,observed=4)),"insufficient")

    def test_endpoint(self):
        with self.assertRaises(ValueError):
            aggregate([])
        self.assertIsNone(contrast({})["difference_bp"])

    def test_weight(self):
        self.assertEqual(contrast({1:dict(strong=[3,5],neutral=[0]),
                                   2:dict(strong=[0],neutral=[2])})["difference_bp"],1)
