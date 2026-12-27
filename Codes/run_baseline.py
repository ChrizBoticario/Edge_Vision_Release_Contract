"""Run the two-image release experiment and verify its seeded outcomes."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

from baseline_receipt_probe import convert


ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "R01": (None, True, 0, "red"),
    "R02": ("preprocessing", False, 0, "red"),
    "R03": ("label_mapping", True, 0, "blue"),
    "R04": (None, True, 2, "blue"),
    "R05": ("preprocessing", False, 2, "blue"),
    "R06": ("label_mapping", True, 2, "red"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--dry-run", action="store_true", help="Collect pytest cases without running them.")
    modes.add_argument("--output", type=Path, help="New output directory inside this project.")
    args = parser.parse_args()

    command = [
        sys.executable, "-B", "-m", "pytest", "-q", "-o", "junit_family=legacy",
        "-p", "no:cacheprovider", "--tb=line", str(ROOT / "Codes" / "test_release_baseline.py"),
    ]
    if args.dry_run:
        return subprocess.run([*command, "--collect-only"], cwd=ROOT, check=False).returncode

    output = (ROOT / args.output).resolve()
    if not output.is_relative_to(ROOT) or output == ROOT:
        parser.error("--output must be a new directory inside the project")
    try:
        output.mkdir()
    except OSError as error:
        parser.error(str(error))

    junit = output / "pytest.xml"
    try:
        with TemporaryDirectory(dir=output, prefix=".runtime-") as runtime_dir:
            result = subprocess.run(
                [*command, f"--junitxml={junit}"], cwd=ROOT, check=False,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace",
                env={**os.environ, "PYTHONIOENCODING": "utf-8", "TEMP": runtime_dir, "TMP": runtime_dir},
            )
        (output / "pytest.txt").write_text(result.stdout, encoding="utf-8")
        if result.returncode != 1:
            raise ValueError(f"Expected controlled pytest exit 1, got {result.returncode}.")
        receipt = convert(junit)
        actual = {
            case["case"]: (
                case["first_failing_stage"], case["logits_match"],
                case["observed"]["id"], case["observed"]["label"],
            )
            for case in receipt["cases"]
        }
        if actual != EXPECTED:
            raise ValueError(f"Unexpected raw-image results: {actual}")
        (output / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError, KeyError, ElementTree.ParseError) as error:
        print(f"Experiment failed. {error} See {output}", file=sys.stderr)
        return 1
    print(f"PASS: exporter assertion, 2 controls, 2 preprocessing faults, 2 label faults. Reports: {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
