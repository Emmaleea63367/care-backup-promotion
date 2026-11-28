"""核对各资料源约定的基础引用和编码。"""
import hashlib
import json
import unittest

from peer import ROOT, load_fixture


class SourceContractTest(unittest.TestCase):
    def setUp(self):
        self.events = load_fixture(ROOT / "data" / "exchange.json")["events"]

    def stream(self, name):
        return [record["body"] for record in self.events if record["stream"] == name]

    def test_shared_block_and_volume_parentage(self):
        blocks = {r["block"]: r["hex"] for r in self.stream("blocks")}
        volumes = {r["version"]: r for r in self.stream("catalog")}
        for digest, raw in blocks.items():
            self.assertEqual(hashlib.sha256(bytes.fromhex(raw)).hexdigest(), digest)
        for volume in volumes.values():
            if volume["parent"] is not None:
                self.assertEqual(volumes[volume["parent"]]["volume"], volume["volume"])
            self.assertTrue(set(volume["blocks"]) <= blocks.keys())
        self.assertEqual(set(volumes["n2"]["blocks"]), set(volumes["q2"]["blocks"]))
