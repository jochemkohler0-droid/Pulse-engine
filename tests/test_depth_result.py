import unittest
from pulse.depth_result import compare


class DepthPair(unittest.TestCase):
    def test_capacity_and_gates(self):
        def page(t):
            return dict(received=t,data=dict(market="X",timestamp=t,
                bids=[["99","1"],["98","3"]],asks=[["100","1"],["101","3"]]))
        r=dict(quantityDecimals=5,notionalDecimals=2,tickSize="1",quote="EUR",
               feeCategory="A",status="trading",minOrderInBaseAsset="0.01",
               minOrderInQuoteAsset="5",maxOrderInBaseAsset="20",maxOrderInQuoteAsset="1000")
        a,b=page(0),page(36000*10**9)
        x=compare("X",a,b,r,r)
        self.assertEqual(x["status"],"complete")
        self.assertEqual(x["top"],"entry_shortfall")
        self.assertLess(x["net"],x["gross"])
        self.assertEqual(x["stress"],x["net"]-20)
        self.assertEqual(compare("X",a,a,r,r)["status"],"outside")
        self.assertEqual(compare("X",a,b,r,dict(r,tickSize=".1"))["status"],"precision")
        self.assertEqual(compare("X",a,b,r,dict(r,minOrderInQuoteAsset="300"))["status"],"limits")
