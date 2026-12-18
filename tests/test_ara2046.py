import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara2046.core import DEMO, analyze, band_of, demo_result, grafico_svg, score_item
from ara2046.server import make_server
from ara2046.web import I18N, pagina_html

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_deterministic(self):
        self.assertEqual(demo_result(), demo_result())
        self.assertEqual(demo_result()["summary"]["count"], 6)

    def test_bands(self):
        self.assertEqual(band_of(80), "excellent")
        self.assertEqual(band_of(65), "good")
        self.assertEqual(band_of(50), "watch")
        self.assertEqual(band_of(49.9), "critical")

    def test_score_bounds_and_flags(self):
        keys = [k for k in DEMO[0] if k != "name"]
        hi = score_item(dict(name="hi", **{k: 100 for k in keys}))
        lo = score_item(dict(name="lo", **{k: 0 for k in keys}))
        self.assertTrue(0 <= lo["score"] <= 100 and 0 <= hi["score"] <= 100)
        self.assertNotEqual(hi["score"], lo["score"])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            analyze({"items": []})
        with self.assertRaises(ValueError):
            score_item({"name": "x"})

    def test_grafico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#a3e635", grafico_svg())


class I18nTest(unittest.TestCase):
    def test_same_keys(self):
        self.assertEqual(sorted(I18N["en"]), sorted(I18N["pt"]))
        self.assertEqual(sorted(I18N["en"]), sorted(I18N["es"]))
        for lang in ("en", "pt", "es"):
            for value in I18N[lang].values():
                self.assertTrue(value)

    def test_page_selector_and_storage(self):
        html = pagina_html()
        for s in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                  "localStorage", "ara2046-lang", '<html lang="en">'):
            self.assertIn(s, html)

    def test_readmes_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            self.assertTrue(os.path.exists(os.path.join(ROOT, f)), f)
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            en = fh.read()
        self.assertIn("README.pt-BR.md", en)
        self.assertIn("README.es.md", en)


class ServerTest(unittest.TestCase):
    def test_api(self):
        server = make_server(0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{port}"
            with urllib.request.urlopen(base + "/api/health") as r:
                self.assertEqual(json.load(r), {"ok": True, "agente": "ara2046", "porta": 20460})
            with urllib.request.urlopen(base + "/api/demo") as r:
                self.assertEqual(len(json.load(r)["items"]), 6)
            with urllib.request.urlopen(base + "/") as r:
                self.assertIn('data-lang="es"', r.read().decode("utf-8"))
            req = urllib.request.Request(base + "/api/evaluate", method="POST",
                data=json.dumps({"items": [DEMO[0]]}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["items"][0]["name"], DEMO[0]["name"])
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
