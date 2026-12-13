import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

from pulse.data import M, Bar, collect, get, normalize
from pulse.research import features, labels, signals, study
from pulse.simulation import Costs, Rules, fill, simulate
from pulse.validation import block_interval, folds, holm, register
from pulse.experiment import compare


def series(n=125):
    return {i*M: Bar(i*M, 100, 100, 100, 100, 5000) for i in range(n)}


class Engine(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = self.temp.name
        self.b = series()
        self.panel = {"BTC-EUR": self.b, "B": series()}
        self.rules = {k: Rules(.01, 4, 5, .001) for k in self.panel}
        self.orders = {0: [("B", .02), ("BTC-EUR", .01)]}

    def test_closed(self):
        b = self.b[0]
        self.assertEqual(normalize([b,b,self.b[2*M]],0,3*M,2*M), ({0:b},[M]))
        self.assertEqual(normalize([],0,M,M,[0]), ({},[]))

    def test_invalid(self):
        for row in (Bar(0,1,1,2,1,1), self.b[0]._replace(volume=float("nan")),
                    self.b[0]._replace(t=3), self.b[0]._replace(volume=8)):
            with self.assertRaises(ValueError):
                normalize([self.b[0], row],0,M,M)

    def test_resume(self):
        pages = iter([[self.b[0]], [self.b[0]._replace(t=720*M)]])
        a = collect(self.root,"B-EUR",0,721*M,lambda _: next(pages))
        self.assertEqual(len(a[0]), 2)
        self.assertEqual(a,collect(self.root,"B-EUR",0,721*M,self.fail))
        file = next(Path(self.root).rglob("*.json"))
        file.write_text(file.read_text().replace("5000","6000"))
        with self.assertRaises(ValueError):
            collect(self.root,"B-EUR",0,721*M,self.fail)

    def test_bounds(self):
        for name in ("B-USD","../A-EUR","B-EUR"):
            with self.assertRaises(ValueError):
                collect(self.root,name,0,1441*M,self.fail)

    @patch("pulse.data.time.sleep")
    @patch("pulse.data.urlopen")
    def test_retries(self, request, sleep):
        request.side_effect = TimeoutError()
        with self.assertRaises(TimeoutError):
            get("markets")
        self.assertEqual(request.call_count,3)
        request.side_effect = HTTPError("",429,"",{},None)
        with self.assertRaises(HTTPError):
            get("markets")
        self.assertEqual(request.call_count,4)

    def test_causality(self):
        t = 60*M
        before = features(self.panel,"BTC-EUR",t)
        self.b[t+M] = Bar(t+M,100,150,80,120,20000)
        self.assertEqual(features(self.panel,"BTC-EUR",t),before)
        self.assertTrue({"momentum","breakout","volume"} <= signals(
            features(self.panel,"BTC-EUR",t+M)))
        self.assertEqual(next(labels(self.b,t)),(1,5,t+M,t+M))
        del self.b[t+M]
        self.assertEqual(list(labels(self.b,t)),[])
        self.assertIsNone(features(self.panel,"BTC-EUR",t+2*M))

    def test_negative_controls(self):
        rows = list(study(self.panel,"BTC-EUR",64*M))
        self.assertEqual(len(rows),20)
        self.assertTrue(all(r["hit"] is None for r in rows))

    def test_capacity(self):
        for slots in (1,2,4):
            result = simulate(self.panel,self.rules,self.orders,slots)
            self.assertEqual(result["trades"][0][0],2*M)
            self.assertEqual(len(result["trades"]),2*min(slots,2))
            self.assertTrue(0 < result["cash"] < 1000)
            self.assertTrue(result["drawdown"] > 0)

    def test_correlation(self):
        r = simulate(self.panel,self.rules,self.orders,2,groups=dict.fromkeys(self.panel,1))
        self.assertEqual(len(r["trades"]),2)

    def test_partial(self):
        rule = self.rules["B"]
        self.assertIsNone(fill(self.b[0],rule,4,None,Costs()))
        self.assertEqual(fill(self.b[0],rule,0,100,Costs())[0],50)

    def test_no_fill(self):
        del self.panel["B"][2*M]
        r = simulate(self.panel,self.rules,{0:[("B",0)]})
        self.assertFalse(r["trades"])
        self.assertTrue(r["missed"])

    def test_stress(self):
        def run(cost):
            return simulate(self.panel,self.rules,self.orders,costs=cost)["cash"]
        self.assertLess(run(Costs(slippage=100)),run(Costs()))
        with self.assertRaises(ValueError):
            run(Costs(latency=1))

    def test_folds(self):
        parts = list(folds(0,200*M,800*M,200*M))
        self.assertEqual(len(parts),2)
        for train, valid in parts:
            self.assertLessEqual(train[1]+60*M,valid[0])
            self.assertLess(valid[1],800*M)

    def test_statistics(self):
        self.assertEqual(holm([.1,.01]),[.1,.02])
        self.assertEqual(block_interval([1]*20,5,draws=100),(1,1))

    def test_failure_retained(self):
        with self.assertRaises(ZeroDivisionError):
            register(self.root,{},lambda: 1/0)
        self.assertTrue(list(Path(self.root).rglob("failed.json")))
        with self.assertRaises(FileExistsError):
            register(self.root,{},lambda: 0)

    def test_grid(self):
        def grid(end):
            return list(compare(self.panel,self.rules,(0,end),self.root,"test",
                                [Costs()],["cash","momentum","breakout","random","bitcoin"]))
        with self.assertRaises(ValueError):
            grid(M)
        self.assertEqual(len(grid(125*M)),13)

    def test_overlap(self):
        from pulse.research import event_rates
        row = next(study(self.panel,"BTC-EUR",64*M))
        result = event_rates([row,row],["momentum"])
        self.assertEqual(result["n"],1)
        self.assertIsNone(result["conditional"])

    def test_open_risk(self):
        from pulse.validation import diagnostics
        r = simulate(self.panel,self.rules,self.orders,holding=1000)
        self.assertIsNone(diagnostics(r)["net_return"])
        closed = diagnostics(simulate(self.panel,self.rules,self.orders))
        self.assertEqual(closed["closed"],1)
        self.assertEqual(closed["profit_factor"],0)

    def test_walk_forward(self):
        from pulse.experiment import walk_forward
        def run(lock):
            return list(walk_forward(self.panel,self.rules,[((0,10*M),(70*M,125*M))],
                                     lock,self.root,"test",[Costs()],["cash"]))
        with self.assertRaises(ValueError):
            run(124*M)
        self.assertEqual(len(run(125*M)),6)
