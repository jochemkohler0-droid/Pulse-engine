import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from pulse.stream_exit import ASSETS, run, window


class StreamExit(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(window(1999999,5),(300002,360001))
        self.assertEqual(window(2000000,5),(300003,360002))

    def test_no_sale_credit_and_stress(self):
        records = {k:dict(buy_eur="100",sell_eur="0",trade_count=n,
                   outcomes={"10":dict(status="complete",units="1",entry_vwap="100")})
                   for k,n in zip(ASSETS,(5,4,4))}
        def tape(path):
            if not path.startswith(ASSETS[0]):
                return []
            return [dict(id="1",timestamp=int(path.split("start=")[1].split("&")[0]),
                         price="100",side="sell",amount="100")]
        with tempfile.TemporaryDirectory() as root, patch("pulse.stream_exit.get",tape):
            r=run(str(Path(root)/"test"),0,records)
        self.assertEqual(r["selected"],[ASSETS[0]])
        self.assertEqual(r["eligible"],r["random"])
        self.assertNotIn("proxy_bp",r["data"][ASSETS[1]][5])
        self.assertTrue(r["data"][ASSETS[0]][1440]["capacity"])
        self.assertAlmostEqual(r["data"][ASSETS[0]][5]["stress_bp"],
                               10000*(.996*.9975/1.0025-1))
