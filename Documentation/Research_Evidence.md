# Research evidence

Candidate `MAJ-20261211-03-W02`. Research handoff dated 2026-12-22. This kit reproduces the local experiment on Windows x64 with CPython 3.11.5.

| Case | Authored input | Expected first failure | Observed |
| --- | --- | --- | --- |
| R01 | Coral control | None | Pass, class 0, red |
| R02 | Indigo with reversed channels | Preprocessing | Preprocessing, class 0, red |
| R03 | Coral with permuted labels | Label mapping | Matching logits, class 0, blue |
| R04 | Indigo control | None | Pass, class 2, blue |
| R05 | Coral with reversed channels | Preprocessing | Preprocessing, class 2, blue |
| R06 | Indigo with permuted labels | Label mapping | Matching logits, class 2, red |

The expected results come from the published fixture RGB values and the fixed label order in the test. The classifier calculates each channel mean. Red is class 0. Blue is class 2. The reference path uses RGB. The released path can reverse channel order or permute its label list.

The official PyTorch exporter assertion passed on the reference tensor from both PNGs. The release session selected `CPUExecutionProvider`. Pytest returned code 1 for four controlled failures. The launcher checked the expected outcomes and returned code 0. The dry run collected seven tests. An output path outside the project returned code 2.

The stock JUnit report and the compact JSON receipt use the same raw-image checks. Both contain the model and input names and SHA-256 digests, class IDs and labels, the logit comparison, and the result. The JSON receipt includes a structured stage and next check. The JUnit report includes assertion detail for the technician.

## Comparison scope

- The exporter assertion compares exported output on supplied tensors. [PyTorch testing](https://docs.pytorch.org/docs/2.16/onnx_testing.html)
- Stock pytest emits JUnit XML with assertion text and recorded properties. This experiment ran that reuse option. [pytest output](https://docs.pytest.org/en/stable/how-to/output.html)
- Polygraphy compares saved run outputs under tolerances. The documented workflow uses shared inputs. Local execution was outside this probe. [Polygraphy](https://github.com/NVIDIA/TensorRT/blob/main/tools/Polygraphy/examples/cli/run/02_comparing_across_runs/README.md)
- ONNX Runtime Extensions can embed supported transforms in the graph. An externally maintained label list still needs validation. Local execution was outside this probe. [ORT Extensions](https://github.com/microsoft/onnxruntime-extensions/blob/main/onnxruntime_extensions/tools/add_pre_post_processing_to_model.py)
- A classifier issue records correct top-five IDs with a separate label list that returned wrong names. It does not establish exact logit parity. [Ultralytics issue resolution](https://github.com/ultralytics/ultralytics/issues/25794#issuecomment-5275268276)
- A detection discussion identifies resize versus resize-plus-padding as a possible source of differences. The issue author also identifies postprocessing. [D-FINE report](https://github.com/Peterande/D-FINE/issues/208#issuecomment-2768713891), [author follow-up](https://github.com/Peterande/D-FINE/issues/208#issuecomment-2774638324)

This check measures the authored scenarios and a representative handoff. Field adoption, other model families, and the archived 24-case acceptance matrix require separate evidence.
