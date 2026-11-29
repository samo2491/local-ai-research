"""Synthetic test fixtures only. No fixture is a hardware measurement."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from generate_dashboard import load_results, render

class BenchmarkTests(unittest.TestCase):
    def test_empty_dashboard(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(load_results(Path(tmp)), [])
            svg = render([])
            ET.fromstring(svg)
            self.assertIn("PUBLISHED RUNS: 0", svg)
            self.assertIn("BASELINE PENDING", svg)

    def test_collector_and_dashboard_with_synthetic_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            model = root / "fixture.gguf"
            model.touch()
            bench = root / "fake-bench"
            # Synthetic output deliberately lives only in a temporary directory.
            fixture = [
                dict(n_prompt=128, n_gen=0, avg_ts=10.0, stddev_ts=0.5, build_commit="fixture"),
                dict(n_prompt=0, n_gen=128, avg_ts=2.0, stddev_ts=0.1, build_commit="fixture"),
            ]
            bench.write_text("#!" + sys.executable + "\nprint(" + repr(json.dumps(fixture)) + ")\n")
            bench.chmod(0o700)
            subprocess.run([sys.executable, str(ROOT / "scripts/collect_llama_bench.py"),
                "--host", "desktop", "--bench", str(bench), "--model", str(model),
                "--model-id", "Synthetic-fixture", "--output-dir", str(root / "runs")], check=True)
            summary = next((root / "runs").glob("*/summary.json"))
            results = root / "results"
            results.mkdir()
            (results / "fixture.json").write_text(summary.read_text())
            records = load_results(results)
            self.assertEqual(len(records), 1)
            self.assertNotIn(str(root), summary.read_text())
            svg = render(records)
            ET.fromstring(svg)
            self.assertIn("PUBLISHED RUNS: 1", svg)
            self.assertIn("tg128: 2.00", svg)
            self.assertIn("BASELINE PENDING", svg)

    def test_invalid_summary(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / "invalid.json").write_text('{"schema": 99}')
            with self.assertRaises(ValueError):
                load_results(path)

if __name__ == "__main__":
    unittest.main()
