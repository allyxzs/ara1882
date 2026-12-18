import json
import os
import re
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from hospital_transport.core import analyze, demo_result  # noqa: E402
from hospital_transport.server import Handler  # noqa: E402
from hospital_transport.web import PAGE_HTML  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_demo_leave_by_order_and_totals(self):
        res = demo_result()
        self.assertEqual([r["label"] for r in res["rows"]],
                         ["P-103 · 06:55", "P-101 · 08:15", "P-105 · 08:50",
                          "P-102 · 09:10", "P-104 · 09:55"])
        self.assertEqual([r["value"] for r in res["rows"]], [110, 75, 55, 50, 80])
        self.assertEqual(res["earliest_leave"], "06:55")
        self.assertEqual(res["special_vehicles"], 3)
        self.assertEqual(res["companions"], 3)
        self.assertEqual(res["conflicts"], ["P-105/P-102 (standard car)"])

    def test_vehicle_assignment(self):
        res = demo_result()
        details = " ".join(r["detail"] for r in res["rows"])
        self.assertIn("ambulance", details)
        self.assertIn("accessible van", details)
        self.assertIn("standard car", details)

    def test_rejects_empty_and_unknown_mobility(self):
        with self.assertRaises(ValueError):
            analyze({"appointments": []})
        with self.assertRaises(ValueError):
            analyze({"appointments": [{"code": "X", "time": "09:00", "travel_min": 1,
                                        "prep_min": 1, "mobility": "fly"}]})


class TestTrilingual(unittest.TestCase):
    def keys(self, lang):
        m = re.search(lang + r": \{([^}]*)\}", PAGE_HTML)
        self.assertIsNotNone(m, lang)
        return sorted(re.findall(r"(\w+):", m.group(1)))

    def test_dictionaries_same_keys(self):
        self.assertEqual(self.keys("pt"), self.keys("en"))
        self.assertEqual(self.keys("es"), self.keys("en"))
        self.assertIn("localStorage", PAGE_HTML)
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE_HTML)

    def test_readmes_cross_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, text, f"{name} missing {link}")


class TestServer(unittest.TestCase):
    def test_health_demo_post(self):
        server = HTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_address[1]}"
        try:
            with urllib.request.urlopen(base + "/api/health") as resp:
                self.assertEqual(json.load(resp),
                                 {"ok": True, "agente": "ara1882", "porta": 18820})
            with urllib.request.urlopen(base + "/api/demo") as resp:
                self.assertEqual(len(json.load(resp)["rows"]), 5)
            from hospital_transport.core import DEMO_INPUT
            req = urllib.request.Request(
                base + "/api/schedule", method="POST",
                data=json.dumps(DEMO_INPUT).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as resp:
                self.assertEqual(json.load(resp)["appointments"], 5)
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
