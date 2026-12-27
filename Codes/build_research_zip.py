"""Build the private research ZIP with the files used by the reproducibility check."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
FILES = (
    ".gitignore",
    "README.md",
    "requirements.txt",
    "Codes/run_baseline.py",
    "Codes/baseline_receipt_probe.py",
    "Codes/test_release_baseline.py",
    "Codes/build_research_zip.py",
    "Documentation/Research_Evidence.md",
    "Documentation/Dependency_Notices.md",
)


if __name__ == "__main__":
    destination = ROOT / "Edge_Vision_Release_Contract_Research.zip"
    with ZipFile(destination, "x", compression=ZIP_DEFLATED) as archive:
        archive.mkdir("Assets")
        for entry in FILES:
            archive.write(ROOT / entry, entry)
    print(destination)
