from fractions import Fraction
from math import factorial, gcd, isqrt
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills/research-compendium"
EXAMPLE = PACKAGE / "examples/euler"
SCRIPT = PACKAGE / "scripts/audit.py"
AUDIT = runpy.run_path(str(SCRIPT))
parse = AUDIT["parse"]
audit = AUDIT["audit"]


class CompendiumTests(unittest.TestCase):
    def setUp(self):
        self.manifest = parse((EXAMPLE / "manifest.json").read_text(encoding="utf-8"))

    def test_clean_replay_from_declared_files(self):
        self.assertEqual(audit(self.manifest, EXAMPLE)["status"], "files_checked")
        work = ROOT / ".verification"
        work.mkdir(exist_ok=True)
        with TemporaryDirectory(dir=work) as directory:
            copy = Path(directory)
            for name in ["manifest.json", "replay.py", "LICENSE"]:
                shutil.copyfile(EXAMPLE / name, copy / name)
            restricted = subprocess.run([sys.executable, str(SCRIPT), "manifest.json"], cwd=copy,
                                        capture_output=True, text=True)
            self.assertEqual(restricted.returncode, 2, restricted.stderr)
            self.assertEqual(parse(restricted.stdout)["missing_files"], 1)
            shutil.copyfile(EXAMPLE / "input.json", copy / "input.json")
            replay = subprocess.run([sys.executable, "-I", "replay.py"], cwd=copy,
                                    check=True, capture_output=True, text=True)
            output = parse(replay.stdout)
            self.assertEqual(output["first_index"], 40)
            self.assertEqual(output["primes_before"], 40)
            self.assertEqual(output["factor"] ** 2, output["value"])
            self.assertEqual(output["value"], 40**2 + 40 + 41)
            # 用阶乘的最大公因数独立检查试除程序报告的首个合数。
            for n in range(output["first_index"]):
                value = n * n + n + 41
                self.assertEqual(gcd(value, factorial(isqrt(value))), 1)
            self.assertEqual(gcd(output["value"], factorial(isqrt(output["value"]))), 41)
            checked = subprocess.run([sys.executable, str(SCRIPT), "manifest.json", "--result", "-"],
                                     cwd=copy, input=replay.stdout, check=True, capture_output=True, text=True)
            self.assertEqual(parse(checked.stdout)["status"], "supplied_results_match")

    def test_changed_digest_and_unavailable_evidence(self):
        self.manifest["restricted"] = ["Input withheld from distribution"]
        self.assertEqual(audit(self.manifest, EXAMPLE)["status"], "restricted")
        files = self.manifest["files"]
        files["replay.py"]["sha256"] = files["input.json"]["sha256"]
        with self.assertRaisesRegex(ValueError, "hash changed"):
            audit(self.manifest, EXAMPLE)

    def test_missing_claim_inputs(self):
        self.manifest["claims"][0]["evidence"] = ["LICENSE"]
        with self.assertRaisesRegex(ValueError, "input and code"):
            audit(self.manifest, EXAMPLE)

    def test_reject_unsafe_path_and_ambiguous_json(self):
        for name in ("../input.json", "folder/../input.json", "C:/input.json", "/input.json", ".hidden"):
            with self.assertRaises(ValueError):
                AUDIT["portable_path"](name)
        self.manifest["command"][-1] = "../replay.py"
        with self.assertRaisesRegex(ValueError, "restricted reproduction"):
            audit(self.manifest, EXAMPLE)
        with self.assertRaises(ValueError):
            parse('{"factor":41, "factor":41}')
        with self.assertRaises(ValueError):
            parse('{"factor":NaN}')

    def test_incompatible_target_and_tolerance_arithmetic(self):
        actual = subprocess.run([sys.executable, "-I", "replay.py"], cwd=EXAMPLE, check=True,
                                capture_output=True, text=True)
        self.manifest["claims"][0]["checks"]["first_index"]["expected"] = "41"
        with self.assertRaisesRegex(ValueError, "outside tolerance"):
            audit(self.manifest, EXAMPLE, parse(actual.stdout))
        expected, tolerance = AUDIT["thresholds"]({"expected": "-2", "atol": "1/3", "rtol": "0.01"})
        self.assertEqual(expected, -2)
        self.assertEqual(tolerance, Fraction(53, 150))
