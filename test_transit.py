import json
from pathlib import Path
import unittest

import transit as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_wait_once(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["transit"]["minutes"]["Central"],18)
        self.assertEqual(r["transit"]["minutes"]["Campus"],29)
        self.assertEqual(r["walking"]["jobs"],150)

    def test_cutoff(self):
        self.sample["cutoff_min"]=18
        self.assertEqual(model.analyze(self.sample)["transit"]["jobs"],850)

    def test_no_service(self):
        self.sample["edges"]=[]
        self.assertEqual(model.analyze(self.sample)["transit"]["jobs"],0)


if __name__ == "__main__":
    unittest.main()
