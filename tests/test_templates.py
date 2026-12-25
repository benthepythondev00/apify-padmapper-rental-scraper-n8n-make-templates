import json
import pathlib
import subprocess
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SAMPLE_PATH = REPO_ROOT / "examples" / "live-sample-response.json"
EXPECTED_ENDPOINT = "https://api.apify.com/v2/acts/benthepythondev~padmapper-rental-scraper/run-sync-get-dataset-items?clean=true&format=json"

N8N_FILES = (
    "workflows/n8n/padmapper-rent-change-monitor.json",
    "workflows/n8n/padmapper-rental-lead-scorer.json",
    "workflows/n8n/padmapper-multi-city-market-digest.json",
)
MAKE_FILES = (
    "workflows/make/padmapper-rent-change-monitor.blueprint.json",
    "workflows/make/padmapper-rental-lead-scorer.blueprint.json",
    "workflows/make/padmapper-multi-city-market-digest.blueprint.json",
)


class TestPadmapperApifyTemplates(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.sample_rows = json.loads(SAMPLE_PATH.read_text(encoding="utf-8"))

    def test_sample_response_is_valid_live_data(self) -> None:
        self.assertEqual(len(self.sample_rows), 3)
        matched = [r for r in self.sample_rows if r.get("listing_id") == 58575010]
        self.assertEqual(len(matched), 1)
        self.assertEqual(matched[0]["city"], "San Francisco")
        self.assertEqual(matched[0]["lead_score"], 46)

    def test_n8n_workflows_structure_and_code_nodes(self) -> None:
        for rel in N8N_FILES:
            wf = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
            self.assertIn("name", wf)
            self.assertIn("nodes", wf)
            self.assertIn("connections", wf)
            http_nodes = [n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.httpRequest"]
            self.assertEqual(len(http_nodes), 1, rel)
            params = http_nodes[0]["parameters"]
            self.assertEqual(params["url"], EXPECTED_ENDPOINT)
            self.assertEqual(params["method"], "POST")
            headers = {h["name"].lower(): h["value"] for h in params["headerParameters"]["parameters"]}
            self.assertIn("APIFY_TOKEN", headers["authorization"])

            code_nodes = [n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.code"]
            self.assertEqual(len(code_nodes), 1, rel)
            js_code = code_nodes[0]["parameters"]["jsCode"]
            harness = (
                "const sample = " + json.dumps(self.sample_rows) + ";\n"
                "const $input = { all: () => [{ json: sample }] };\n"
                "const fn = new Function('$input', " + json.dumps(js_code) + ");\n"
                "const out = fn($input);\n"
                "console.log(JSON.stringify(out));\n"
            )
            proc = subprocess.run(["node", "-e", harness], text=True, capture_output=True, check=True)
            rows = json.loads(proc.stdout)
            self.assertIsInstance(rows, list, rel)
            self.assertEqual(len(rows), 3, rel)
            self.assertIn("json", rows[0], rel)
            if rel.endswith("padmapper-rental-lead-scorer.json"):
                self.assertEqual(rows[0]["json"]["lead_score"], 46)
                self.assertTrue(rows[0]["json"]["isTopLead"])
                self.assertTrue(rows[0]["json"]["isPetFriendly"])
            if rel.endswith("padmapper-multi-city-market-digest.json"):
                self.assertEqual(rows[0]["json"]["marketListingCount"], 3)
                self.assertEqual(rows[0]["json"]["marketMedianRentUsd"], 2870)

    def test_make_blueprints_structure(self) -> None:
        for rel in MAKE_FILES:
            bp = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
            self.assertIn("name", bp)
            self.assertIn("flow", bp)
            self.assertGreaterEqual(len(bp["flow"]), 3)
            http_mod = bp["flow"][0]
            self.assertEqual(http_mod["module"], "http:ActionSendData")
            self.assertEqual(http_mod["mapper"]["url"], EXPECTED_ENDPOINT)
            headers = {h["name"].lower(): h["value"] for h in http_mod["mapper"]["headers"]}
            self.assertIn("YOUR_APIFY_TOKEN", headers["authorization"])

    def test_schema_jsonld_and_hygiene(self) -> None:
        schema = json.loads((REPO_ROOT / "schema.jsonld").read_text(encoding="utf-8"))
        self.assertEqual(schema["@context"], "https://schema.org")
        self.assertEqual(schema["@graph"][0]["@type"], "SoftwareSourceCode")
        llms = (REPO_ROOT / "llms.txt").read_text(encoding="utf-8")
        self.assertIn("https://apify.com/benthepythondev/padmapper-rental-scraper", llms)

        for path in REPO_ROOT.rglob("*"):
            if not path.is_file() or "__pycache__" in path.parts or ".git" in path.parts:
                continue
            rel = path.relative_to(REPO_ROOT).as_posix()
            if rel.startswith(("examples/", "tests/")):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            self.assertNotIn("\u2014", text, f"em dash found in {rel}")
            self.assertNotIn("\u2013", text, f"en dash found in {rel}")


if __name__ == "__main__":
    unittest.main()
