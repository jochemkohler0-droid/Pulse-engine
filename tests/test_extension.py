import unittest
from pulse.data import Bar,M
from pulse.depth import flow
from pulse.duration import BEGIN,DEV_END,Rules,trade
from pulse.flow_study import stats


class Extension(unittest.TestCase):
    def test_past_only(self):
        row = dict(received=400000*10**6,data=[
            dict(id=i,timestamp=t,price="5",amount="2",side="buy")
            for i,t in enumerate([99999,100000,340000,400000])])
        self.assertEqual(flow(row)["observed"],1)
        self.assertEqual(flow(row,5)["observed"],2)
        self.assertTrue(flow(row,5)["spans_start"])

    def test_missing_path(self):
        s = {t:Bar(t,10,11,9,10,5000) for t in (BEGIN,BEGIN+5*M)}
        rule = Rules(.01,6,5,.01)
        result = trade(s,BEGIN,5,rule)
        self.assertNotIn("mfe",result)
        self.assertEqual(result["gross"],0)
        self.assertLess(result["conservative"],result["base"])
        self.assertEqual(trade(s,BEGIN,1,rule)["status"],"missing")
        with self.assertRaises(ValueError):
            trade(s,DEV_END-M,1,rule)

    def test_empty(self):
        self.assertEqual(stats([]),dict(n=0))

    def test_partial(self):
        s = {t:Bar(t,10,11,9,10,100) for t in (BEGIN,BEGIN+M)}
        result = trade(s,BEGIN,1,Rules(.01,6,5,.01))
        self.assertEqual(result["status"],"capacity")
        self.assertNotIn("base",result)
        self.assertAlmostEqual(result["mfe"],1000)

    def test_nonce_gap(self):
        import json
        import tempfile
        from pathlib import Path
        from pulse.ws_audit import audit
        with tempfile.TemporaryDirectory() as root:
            path = Path(root)/"test.jsonl"
            path.write_text("\n".join(json.dumps(dict(received=100,data=dict(
                market="ETH-EUR",event="book",nonce=n,timestamp=90))) for n in (1,2,4)))
            result = audit(path)["markets"]["ETH-EUR"]
            self.assertEqual(result["nonconsecutive"],1)
            self.assertEqual(result["unique_books"],3)
