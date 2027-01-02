import unittest
from pulse.batch_check import compare
from pulse.exit_audit import run
from pathlib import Path


class Controls(unittest.TestCase):
    def test_no_contrast(self):
        self.assertEqual(compare([[],[(True,3)],[(False,5)]]),dict(clusters=0))

    def test_equal_weight(self):
        groups=[[(True,4),(True,6),(False,-1)],[(True,-3),(False,1)]]
        r=compare(groups)
        self.assertEqual(r["clusters"],2)
        self.assertEqual(r["selected"],1)
        self.assertEqual(r["eligible"],1)
        self.assertEqual(r["random_min"],-.75)
        self.assertEqual(r["random_max"],3)

    def test_unknown_panel(self):
        with self.assertRaises(ValueError):
            run(Path("data/extension/123"))
