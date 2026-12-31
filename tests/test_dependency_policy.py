"""Keep the supported cryptography floor aligned with the reviewed runtime."""
import re
import tomllib
import unittest
from pathlib import Path


class DependencyPolicyTests(unittest.TestCase):
    def test_cryptography_minimum_covers_reviewed_security_updates(self):
        project = tomllib.loads(
            (Path(__file__).resolve().parents[1] / "pyproject.toml").read_text(encoding="utf-8")
        )["project"]
        matches = [value for value in project["dependencies"]
                   if re.match(r"^cryptography(?:\W|$)", value)]
        self.assertEqual(len(matches), 1)
        # Keep a deliberate minimum and maximum; a future floor review can
        # raise either bound without weakening this regression.
        match = re.fullmatch(r"cryptography>=(\d+)(?:\.(\d+))?(?:\.(\d+))?,<(\d+)", matches[0])
        self.assertIsNotNone(match)
        minimum = tuple(int(part or 0) for part in match.groups()[:3])
        self.assertGreaterEqual(minimum, (50, 0, 2))
        self.assertGreater(int(match.group(4)), minimum[0])


if __name__ == "__main__":
    unittest.main()
