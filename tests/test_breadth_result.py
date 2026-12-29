import unittest
from pulse.breadth_result import quote,summarize
from pulse.depth_pair import rank


class Quotes(unittest.TestCase):
    def test_partial_arm(self):
        entry=dict(ask="10")
        self.assertEqual(quote(entry,None)["status"],"missing")
        complete=quote(entry,dict(bid="10",ask="11",bidSize="25"))
        self.assertEqual(complete["gross"],0)
        self.assertAlmostEqual(complete["net"]-complete["stress"],20)
        short=quote(entry,dict(bid="10",ask="11",bidSize="24.99"))
        self.assertEqual(short["status"],"insufficient")
        arm=summarize(dict(a=complete,b=short),["a","b"])
        self.assertEqual((arm["n"],arm["complete"],arm["net"]),(2,1,None))

    def test_rank_and_age(self):
        g=list("dcba")
        page=dict(received=120000000000,data=[dict(market=k,timestamp=0,closeTimestamp=0,
                  open="1",last="1") for k in g])
        self.assertEqual(rank([g],page)["bands"][0]["selected"],list("abc"))
        page["received"]+=1000000
        with self.assertRaises(ValueError):
            rank([g],page)
