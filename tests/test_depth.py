import unittest
from decimal import Decimal as D
from pulse.depth import book, estimate, flow, walk


class DepthTest(unittest.TestCase):
    def setUp(self):
        self.row = dict(received=10**10,data=dict(market="A-EUR",timestamp=10**10,
                        bids=[["99","1"]],asks=[["100","2"]]))
        self.rule = dict(feeCategory="A",status="trading",quote="EUR",quantityDecimals=6,
                         minOrderInBaseAsset=".001",minOrderInQuoteAsset="5")
        self.level = [(D(100),D(10))]

    def test_book(self):
        bids, asks = book(self.row,"A-EUR")
        self.assertEqual(asks,[(D(100),D(2))])
        self.assertLess(bids[0][0],asks[0][0])

    def test_stale(self):
        self.row["received"] *= 2
        with self.assertRaises(ValueError):
            book(self.row,"A-EUR")

    def test_crossed(self):
        self.row["data"]["bids"] = [["101","2"]]
        with self.assertRaises(ValueError):
            book(self.row,"A-EUR")

    def test_sweep(self):
        levels = [(D(10),D(1)),(D(12),D(2))]
        self.assertEqual(walk(levels,D(17),True,2),(D("1.58"),D("16.96")))
        self.assertEqual(walk(levels,D("2.5"),False,2),(D("2.5"),D(28)))

    def test_fees_once(self):
        row = estimate(self.level,self.level,100,self.rule)
        self.assertEqual(row["net_bp"],D("-49.875"))
        self.assertEqual(row["gross_bp"],0)

    def test_insufficient(self):
        thin = [(D(100),D(".1"))]
        for asks,bids,status in [(thin,self.level,"entry_shortfall"),
                                 (self.level,thin,"exit_shortfall")]:
            row = estimate(asks,bids,100,self.rule)
            self.assertEqual(row["status"],status)
            self.assertNotIn("net_bp",row)

    def test_minimum(self):
        self.assertEqual(estimate(self.level,self.level,4,self.rule)["status"],"minimum")

    def test_tape(self):
        trade = dict(id=1,price="20",amount="2",side="buy",timestamp=99000)
        data = [trade,trade,dict(trade,id=2,timestamp=100000),
                dict(trade,id=3,side="sell",amount="1"),dict(trade,id=4,timestamp=100)]
        r = flow(dict(received=100000*10**6,data=data))
        self.assertEqual(r["observed"],2)
        self.assertEqual(r["imbalance"],D(".3333"))
        self.assertTrue(r["spans_start"])

    def test_no_trades(self):
        self.assertIsNone(flow(dict(received=10**12,data=[]))["imbalance"])
