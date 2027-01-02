import unittest

from pulse.data import M, Bar
from pulse.experiment import DEV_END, compare
from pulse.pilot import candidates
from pulse.simulation import Rules, SCENARIOS, fill, simulate
from pulse.sparse import clusters, outcome, trade_activity, window
from pulse.validation import folds


def bars():
    return {t:Bar(t,100,101,99,100,5000) for t in range(0,121*M,M)}


class Sparse(unittest.TestCase):
    def test_mask(self):
        b = bars()
        del b[57*M], b[58*M]
        f = window(b,60*M,{57*M})
        self.assertEqual(f["mask"][-4:],(0,-1,1,1))
        self.assertIsNone(f["strict"])
        self.assertEqual(f["observation"]["reference_age"],7)
        self.assertEqual(f["clock"]["reference_age"],5)
        self.assertEqual(window(b,58*M)["age_minutes"],2)
        self.assertIsNone(window(b,58*M)["clock"])

    def test_minimum_and_reference(self):
        b = {t:v for t,v in bars().items() if t <= 10*M or t == 60*M}
        self.assertIsNone(window(b,60*M)["clock"])
        self.assertEqual(window(b,60*M)["observation"]["span"],60)
        del b[0]
        self.assertIsNone(window(b,60*M)["observation"])

    def test_future(self):
        b = bars()
        f = window(b,60*M)
        del b[65*M]
        self.assertIsNone(outcome(b,60*M))
        self.assertFalse(outcome(b,60*M,{65*M}))
        b[70*M] = b[70*M]._replace(high=105)
        self.assertTrue(outcome(b,60*M))
        self.assertEqual(f,window(b,60*M))

    def test_activity(self):
        self.assertIsNone(trade_activity([],60*M,None))
        self.assertEqual(trade_activity([M,60*M,61*M],60*M,0)["last_trade_age_ms"],59*M)

    def test_cluster(self):
        self.assertEqual(clusters([0,0,59*M,70*M,130*M]),2)

    def test_thresholds(self):
        self.assertEqual(list(candidates(dict(momentum=.005,distance=0))),["anticipate50"])
        self.assertIn("confirm100",candidates(dict(momentum=.01,distance=.001)))

    def test_purge(self):
        for field in ("lookback","holding","horizon"):
            with self.assertRaises(ValueError):
                list(folds(0,300*M,900*M,200*M,embargo=60*M,**{field:90*M}))

    def test_cap(self):
        with self.assertRaises(ValueError):
            list(compare({}, {}, (0,DEV_END+M), None,"",[],[]))


class Execution(unittest.TestCase):
    def setUp(self):
        self.b = bars()
        self.rule = Rules(.01,4,5,.01)

    def ledger(self, **kw):
        return simulate({"A":self.b},{"A":self.rule},{0:[("A",0)]},
                        start=0,end=40*M,**kw)

    def test_costs(self):
        costs = list(SCENARIOS.values())
        self.assertEqual({c.fee for c in costs},{25})
        prices = [-fill(self.b[0],self.rule,1000,None,c)[1]/
                  fill(self.b[0],self.rule,1000,None,c)[0] for c in costs]
        self.assertEqual(prices,sorted(prices))
        self.assertAlmostEqual(prices[-1],101*1.0025)

    def test_retry(self):
        del self.b[19*M]
        r = self.ledger()
        self.assertEqual(r["exit_gaps"],1)
        self.assertEqual(r["trades"][-1][0],20*M)
        self.assertAlmostEqual(r["cash"],1000+sum(x[-1] for x in r["trades"]))
        self.assertGreaterEqual(r["drawdown"],1-r["cash"]/1000)

    def test_terminal(self):
        r = self.ledger(holding=999)
        self.assertEqual(r["trades"][-1][0],30*M)
        self.assertTrue(r["resolved"])
        self.b = {t:b for t,b in self.b.items() if t < 30*M}
        r = self.ledger(holding=999)
        self.assertFalse(r["resolved"])
        self.assertEqual(r["stale_minutes"],10)
        self.assertLess(r["cash_floor"],-.99)

    def test_dust(self):
        qty = self.ledger()["trades"][0][2]
        self.b[19*M] = self.b[19*M]._replace(volume=(qty-.02)*100)
        r = self.ledger()
        self.assertTrue(r["resolved"])
        self.assertLess(r["dust"][0][2],.05)
        self.assertAlmostEqual(r["cash"],1000+sum(x[-1] for x in r["trades"]))
        self.assertAlmostEqual(r["cash"],r["marked"])

    def test_pending_stop(self):
        self.b[4*M] = self.b[4*M]._replace(low=90)
        self.assertEqual(self.ledger()["trades"][-1][0],6*M)

    def test_rank_and_no_recycling(self):
        orders = {0:[("B",0),("A",0)],17*M:[("A",0)]}
        r = simulate(dict(A=self.b,B=self.b),dict(A=self.rule,B=self.rule),orders)
        self.assertEqual([x[1] for x in r["trades"]],["B","B"])
        self.assertEqual(len(r["missed"]),2)

    def test_minimum(self):
        self.assertIsNone(fill(self.b[0],Rules(.01,2,5,11),1000,None,SCENARIOS["base"]))

    def test_end_block(self):
        r = simulate({"A":self.b},{"A":self.rule},{28*M:[("A",0)]},start=0,end=40*M)
        self.assertEqual(len(r["missed"]),1)
        self.assertEqual(r["cash"],1000)

    def test_partition(self):
        from pulse.pilot import study
        with self.assertRaises(ValueError):
            study({"A":{DEV_END:self.b[0]}},{},{})

    def test_deterioration(self):
        self.b[6*M] = self.b[6*M]._replace(close=99)
        self.assertEqual(self.ledger(deterioration=True)["trades"][-1][0],8*M)
