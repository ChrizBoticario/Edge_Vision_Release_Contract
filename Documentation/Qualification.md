# Qualification decision

Candidate `MAJ-20261211-03-W02`. Workflow V2.0. Major criteria 2026-12-18.1. Review date 2026-12-27 UTC.

**Standalone Major screened out at Stage 03.** The independent Opportunity Evaluator completed a receiver replay. Both report formats let the receiver identify the inputs and diagnose the seeded faults offline.

| Check | Result | Evidence |
| --- | --- | --- |
| Problem | Confirmed | A reporter traced different labels for matching class IDs to a separate list. [Ultralytics issue resolution](https://github.com/ultralytics/ultralytics/issues/25794#issuecomment-5275268276) |
| Technical feasibility | Passed for the fixture | The exporter assertion and both controls passed. Both reversals failed at preprocessing. Both label faults had matching logits and IDs. |
| Existing software comparison | Reuse with a small extension | Stock pytest JUnit and the compact receipt both supported handoff triage. The reader used JUnit for R02 and R03 and JSON for R05 and R06. |
| Sharing benefit | Demonstrated | JUnit used 7,657 bytes. It included the host name, relative source path, sample arrays, and a function address. JSON used 3,918 bytes and omitted these details. |
| Adoption and Major scope | Standalone gate failed | A separate in-memory XML reduction also preserved all actionable results. No need for a substantial standalone application was demonstrated. |
| Rights and cost | Bounded for private research | Original generated fixtures, source-only ZIP, local CPU, and zero paid services. [Dependency notices](Dependency_Notices.md) |
| Duplicate scope | No match in the checked inventory | The critic and evaluator checked visible factory notes and project READMEs. Complete history remains unverified. |

The evaluator estimated 0.5–2 developer days for the small extension to this controlled workflow. This estimate excludes integration with a release pipeline and validation with intended users. The owner accepted the research kit as V1 on 2026-12-27. This acceptance covers the fixture workflow. Publication is pending.

## Reproduction record

| Item | Value |
| --- | --- |
| Reference environment | Windows x64, CPython 3.11.5, PyTorch 2.16.0+cpu, ONNX Runtime 1.32.0 |
| Baseline source | [Pytest fixture and assertions](../Codes/test_release_baseline.py) |
| First smoke attempt | Exporter assertion could not start until the test imported `torch.onnx.testing` explicitly. The rerun passed. |
| Stock JUnit report | Local file `Baseline/pytest.xml`, SHA-256 `314490b14d7b51ba4c05cb235157643ffb3042ea9dae73d113ce9b87f321b75a` |
| Compact receipt | Local file `Baseline/receipt.json`, SHA-256 `3d5bf0762f14ce3c21f0307c86e1f74488aa1b42f47f75c22e904e1a6f5f14c8` |
| Research archive revision | SHA-256 `e71ddecddd39873e446b9aba2096d6b9c0ded27406d7331621457f25e6c2136` |

The receiver knew the experiment design before reading the artifacts. The review establishes local feasibility and representative triage. External adoption and generalization to other classifiers remain unverified.

## Package verification

The Test Engineer checked ZIP integrity and matched all nine archived files to the project copies. The engineer ran the launcher from the parent directory. The dry run collected seven tests. The experiment returned code 0. A repeat output path and an outside path returned code 2. The local evidence is in `Independent_Run/receipt.json`.

Main Codex extracted the ZIP into `Package Check`. The folder path contains spaces. Installation from the pinned requirements and `pip check` passed. The dry run collected seven tests. The launcher returned code 0. The local evidence is in `Package_Verification/receipt.json`.

The new export had a different model digest. Every other case field matched the original run. Each digest identifies the model generated in its own run. Byte-for-byte model reproducibility across locations remains unverified.

The test removed all generated PNG and ONNX samples. The recorded reports remain in the local project and are excluded from Git.

The V1 repository preparation check rebuilt the ZIP from a source-only copy without the empty `Assets` directory. The archive passed its integrity check. The extracted launcher ran with the existing pinned Python environment and reproduced all six case outcomes. The launcher rejected an outside output path and a directory that already existed. The run left only the three reports in its output directory.

The critic reviewed source claims and alternatives. The Opportunity Evaluator read the artifacts and issued the disposition. Main Codex prepared the fixtures, ran the comparison, and filed the record. The report uses ASD-STE100 Issue 9 sentence and instruction rules. A full dictionary check is open.
