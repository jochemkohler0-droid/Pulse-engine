import unittest
from decimal import Decimal as D
from pulse.exit_audit import inspect


class TapeAudit(unittest.TestCase):
    def test_deduplication(self):
        x=dict(id=1,side="sell",amount="100",price="10",timestamp=100)
        result=inspect([x,x,dict(x,id=2,side="buy")],100,D(1),D(10))
        self.assertEqual(result["sales"],1)
        self.assertEqual(result["gross_bp"],0)
        self.assertTrue(result["capacity"])
        self.assertLess(result["proxy_bp"],0)
        self.assertFalse(inspect([x],100,D(2),D(10))["capacity"])

    def test_invalid(self):
        self.assertNotIn("proxy_bp",inspect([],0,D(1),D(10)))
        self.assertEqual(inspect([dict(timestamp=60000,id=1)],0,D(1),D(10))["status"],"invalid time")
        self.assertEqual(inspect([dict(id=1)]*1000,0,D(1),D(10))["status"],"truncated")
