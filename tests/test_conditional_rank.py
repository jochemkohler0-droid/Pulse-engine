import unittest
from pulse.conditional_rank import diagnostic
from pulse.four_slot import specification


class ConditionalRank(unittest.TestCase):
    def test_ties_and_missing(self):
        arms=[dict(members=list("ab"),selected=["a"]),dict(members=list("cd"),selected=["c"])]
        rows={k:dict(status="complete",net=n) for k,n in zip("abcd",[1,1,2,0])}
        result=diagnostic(arms,rows)
        self.assertEqual((result["allocations"],result["at_least_as_high"]),(4,2))
        rows["a"]["status"]="tick"
        self.assertEqual(diagnostic(arms,rows)["status"],"unresolved")

    def test_limit(self):
        with self.assertRaises(ValueError):
            specification(4,"entry")
