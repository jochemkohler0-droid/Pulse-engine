import unittest
from pulse.endpoint import matched, verify, HOUR


class Endpoint(unittest.TestCase):
    def test_incomplete_or_duplicate(self):
        for ids in ([i*6*HOUR for i in range(29)], [0]*30):
            with self.assertRaises(ValueError):
                verify(ids)

    def test_weight_attempts_before_strata(self):
        def row(session,market,group,value,slot=0):
            return dict(session=session,market=market,group=group,net_bp=value,
                        band=1,date=session,round=slot)
        rows=[row(1,"a","strong",10),row(1,"a","strong",20,1),
              row(2,"a","strong",5),row(3,"a","neutral",1),
              row(1,"b","neutral",2),row(4,"b","strong",3)]
        self.assertEqual(matched(rows,False)["difference_bp"],5)
        self.assertEqual(matched(rows,True)["difference_bp"],8)
        self.assertEqual(matched(rows[:3],False)["matched"],0)
