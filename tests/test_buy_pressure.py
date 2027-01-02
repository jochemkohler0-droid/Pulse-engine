import unittest
from pulse.buy_pressure import split


class BuyPressure(unittest.TestCase):
    def test_separation(self):
        def bins(values):
            trades=[dict(timestamp=i*20000,id=i,amount=str(abs(v)),price="1",
                         side="buy" if v>0 else "sell") for i,v in enumerate(values)]
            trades.extend([dict(timestamp=1,id=4,amount="1",price="1",side="sell"),
                           dict(timestamp=2,id=5,amount="1",price="1",side="sell"),
                           dict(timestamp=-1,id=6,amount="500",price="1",side="buy")])
            return split(dict(received=60000*10**6,data=trades),.3)["flags"]
        self.assertTrue(bins([3,4,7])["joint"])
        self.assertFalse(bins([3,4,5])["accelerating"])
        self.assertTrue(bins([4,3,2])["selling_decline"])
        self.assertFalse(bins([4,3,2])["rising"])
        self.assertFalse(bins([4,3]))
