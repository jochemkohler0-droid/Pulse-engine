import unittest
from pulse.pressure_stream import snapshots, S


class DepthTiming(unittest.TestCase):
    def test_marks_and_future_isolation(self):
        rows=[dict(received=0),dict(received=73*S,data=dict(event="snapshot",market="X",nonce=1,
              timestamp=73*S,bids=[[str(100-i),"1"] for i in range(10)],
              asks=[[str(101+i),"1"] for i in range(10)]))]
        for i in (2,3,4):
            rows.append(dict(received=(72+i)*S,data=dict(event="book",market="X",nonce=i,
                timestamp=(72+i)*S,bids=[["100",str(i*10)]],asks=[])))
        a,b,c=snapshots(rows,"X")
        self.assertLess(a,0)
        self.assertGreater(b,.2)
        self.assertGreater(c,b)
        self.assertEqual([a,b,c],snapshots(rows[:-1],"X"))
        with self.assertRaisesRegex(ValueError,"Gap"):
            snapshots(rows[:2]+rows[3:],"X")
        rows[2]["data"]["bids"]=[["100","0"]]
        with self.assertRaisesRegex(ValueError,"Unknown depth"):
            snapshots(rows,"X")
