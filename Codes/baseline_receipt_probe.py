"""Research probe. Convert controlled pytest results to a compact handoff."""
import argparse
import json
from pathlib import Path
from xml.etree import ElementTree


STAGES = {
    "preprocessing": "Check the release channel order and image transform.",
    "logits": "Compare the ONNX output with the reference under the recorded tolerance.",
    "label_mapping": "Check the release label order against the reference class IDs.",
}


def convert(source):
    cases = []
    exporter_passed = False
    for test in ElementTree.parse(source).iter("testcase"):
        if any(test.find(kind) is not None for kind in ("error", "skipped")):
            raise ValueError("The research run contains an error or skipped test.")
        fields = {p.attrib["name"]: p.attrib["value"] for p in test.findall("properties/property")}
        failure = test.find("failure")
        if "case_id" not in fields:
            if test.get("name") != "test_exporter_assertion" or failure is not None or exporter_passed:
                raise ValueError("The exporter check did not pass.")
            exporter_passed = True
            continue
        stage = None
        if failure is not None:
            message = failure.get("message", "")
            stage = next((name for name in STAGES if f"{name}:" in message), None)
            if stage is None:
                raise ValueError("The raw-image check has an unclassified failure.")
        cases.append({
            "case": fields["case_id"],
            "image": fields["source_image"],
            "image_sha256": fields["image_sha256"],
            "model": fields["classifier"],
            "model_sha256": fields["model_sha256"],
            "provider": fields["provider"],
            "result": "mismatch" if stage else "pass",
            "first_failing_stage": stage,
            "logits_match": fields["logits_match"] == "true",
            "expected": {"id": int(fields["expected_id"]), "label": fields["expected_label"]},
            "observed": {"id": int(fields["actual_id"]), "label": fields["actual_label"]},
            "next_check": STAGES.get(stage),
        })
    if not exporter_passed or len(cases) != 6 or len({case["case"] for case in cases}) != 6:
        raise ValueError("The research run requires a passed exporter check and six distinct cases.")
    return {"version": 1, "source": "authored research fixtures", "exporter_assertion": "pass", "cases": cases}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("junit", type=Path)
    parser.add_argument("receipt", type=Path)
    arguments = parser.parse_args()
    receipt = convert(arguments.junit)
    with arguments.receipt.open("x", encoding="utf-8") as output:
        json.dump(receipt, output, indent=2)
        output.write("\n")
