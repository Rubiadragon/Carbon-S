import json
import unittest
from simulate import CONFIG, simulate


class S0(unittest.TestCase):
    def setUp(self):
        self.cfg = json.loads(CONFIG.read_text())

    def test_reference(self):
        expected = (CONFIG.parents[1] / "examples/s0.txt").read_text().splitlines()
        self.assertEqual(list(simulate(self.cfg)), expected)

    def test_rollover(self):
        self.assertEqual(list(simulate(self.cfg))[-1], "write=decode.1 free=0 evict=input.0")

    def test_overflow(self):
        self.cfg["training"]["target"] += 1
        with self.assertRaises(ValueError):
            list(simulate(self.cfg))

    def test_gqa(self):
        self.cfg["decoder"]["query_heads"] = 7
        with self.assertRaises(ValueError):
            list(simulate(self.cfg))
