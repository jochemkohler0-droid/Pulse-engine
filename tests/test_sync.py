import unittest
from decimal import Decimal as D
from pulse.sync_replay import S,apply,replay


class Stream(unittest.TestCase):
    def test_change(self):
        side={D(1):D(7)}
        apply(side,[["1","0"],["2","4"]])
        self.assertEqual(side,{2:4})
        with self.assertRaises(ValueError):
            apply(side,[["2","-1"]])

    def test_replay(self):
        k="ETH-EUR"
        rules=dict(status="trading",feeCategory="A",quote="EUR",quantityDecimals=6,
                   minOrderInBaseAsset="0.01",minOrderInQuoteAsset="5")
        def event(t,kind,**kw):
            return dict(received=t*S,data=dict(market=k,event=kind,timestamp=t*S,**kw))
        messages=[event(0,"subscribed",subscriptions=dict(trades=[k],book=[k])),
                  event(1,"snapshot",nonce=5,bids=[["99","50"]],asks=[["100","50"]]),
                  event(74,"trade",price="100",amount="1",side="buy",id=1),
                  event(75,"trade",price="100",amount="1",side="sell",id=2)]
        messages.extend(event(i,"book",nonce=i-68,bids=[],asks=[["100","51"]])
                        for i in range(74,137))
        messages.sort(key=lambda row:row["received"])
        r=replay(messages,k,rules)
        self.assertEqual(r["trade_count"],1)
        self.assertEqual(r["linked"],100)
        self.assertEqual(r["outcomes"][60]["gross_bp"],-100)
        slower=replay(messages,k,rules,delay_ms=1000)
        self.assertEqual(slower["entry_age_ms"],0)
        self.assertEqual(r["entry_age_ms"],250)
        self.assertEqual(slower["trade_count"],r["trade_count"])
        with self.assertRaisesRegex(ValueError,"Unregistered"):
            replay(messages,k,rules,delay_ms=-1)
        del messages[6]
        with self.assertRaisesRegex(ValueError,"Nonconsecutive"):
            replay(messages,k,rules)

    def test_followup(self):
        from pulse.mature import endpoints
        from pulse.data import Bar,M
        marks = endpoints({14*M:Bar(14*M,10,11,9,10,40)},0,10,1)
        self.assertFalse(marks[15]["capacity"])
        self.assertEqual(marks[15]["gross_bp"],0)
        self.assertLess(marks[15]["net_proxy_bp"],0)
        self.assertNotIn("mae_bp",marks[15])
        self.assertNotIn("gross_bp",marks[30])
