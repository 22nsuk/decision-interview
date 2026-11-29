"""Exercise the repository validator against raw files and expected diagnostics."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).resolve().parent / "fixtures/validator"


class ValidatorCLITests(unittest.TestCase):
    def test_file_contract(self):
        scenarios = json.loads((FIXTURES / "expectations.json").read_text(encoding="utf-8"))
        self.assertTrue(scenarios)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("scripts/validate.py", "evals/cases.schema.json"):
                target = root / name
                target.parent.mkdir(parents=True)
                shutil.copyfile(ROOT / name, target)
            metadata = root / "skills/decision-interview/agents/openai.yaml"
            metadata.parent.mkdir(parents=True)

            for name, expected in scenarios.items():
                with self.subTest(scenario=name):
                    cases_file = FIXTURES / "cases" / expected.get("cases", "valid.json")
                    metadata_file = FIXTURES / "metadata" / expected.get("metadata", "valid.yaml")
                    shutil.copyfile(cases_file, root / "evals/cases.json")
                    shutil.copyfile(metadata_file, metadata)
                    result = subprocess.run(
                        [sys.executable, "scripts/validate.py"], cwd=root, capture_output=True,
                        env={**os.environ, "PYTHONIOENCODING": "utf-8"}, encoding="utf-8", timeout=15,
                    )
                    self.assertEqual(expected["exit_code"], result.returncode, result.stderr)
                    fragments = expected["stderr_contains"]
                    if expected["exit_code"] == 0:
                        self.assertEqual([], fragments)
                        self.assertEqual("", result.stderr)
                    else:
                        self.assertTrue(fragments, "Specify the expected validation error")
                        self.assertTrue(
                            any(all(part in line for part in fragments) for line in result.stderr.splitlines()),
                            f"Expected one diagnostic containing {fragments!r}, got {result.stderr!r}",
                        )
