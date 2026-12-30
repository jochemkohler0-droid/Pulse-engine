import unittest
from decimal import Decimal as D
from pulse.slot_cash import position, basket


class SlotAccounting(unittest.TestCase):
    def test_fixed_budget_and_cash(self):
        row=position(dict(status="complete",units="1",entry="249.37",exit="252"))
        self.assertEqual(row["cash"],D("0.006575"))
        self.assertEqual(row["net"],row["gross"]-row["fees"])
        arm=basket(dict.fromkeys("abcd",row),list("abcd"))
        self.assertEqual(arm["ending"],4*(D(252)*D(".9975")+row["cash"]))
        self.assertEqual(arm["stress"],arm["net"]-D(".002")*(1000-arm["cash"]))
        self.assertEqual(arm["omit_to_cash"]["a"],3*row["net"])

    def test_no_overdraft_or_substitution(self):
        with self.assertRaises(ValueError):
            position(dict(status="complete",units="1",entry="250",exit="248"))
        bad=position(dict(status="exit_shortfall"))
        with self.assertRaises(ValueError):
            basket({},list("abcc"))
        self.assertNotIn("ending",basket(dict.fromkeys("abcd",bad),list("abcd")))
