from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib

import numpy as np
import onnxruntime as ort
from PIL import Image
import pytest
import torch
from torch.onnx.testing import assert_onnx_program


class PaletteClassifier(torch.nn.Module):
    def forward(self, pixels):
        return pixels.mean(dim=(2, 3))


EXPECTED_PREPROCESS = {
    "coral": np.array([240, 60, 20], dtype=np.float32) / 255,
    "indigo": np.array([20, 60, 240], dtype=np.float32) / 255,
}
REFERENCE_LABELS = ("red", "green", "blue")
RELEASE_PERMUTATION = ("blue", "green", "red")
CASES = [
    ("R01", "coral", False, False, (0, "red")),
    ("R02", "indigo", True, False, (2, "blue")),
    ("R03", "coral", False, True, (0, "red")),
    ("R04", "indigo", False, False, (2, "blue")),
    ("R05", "coral", True, False, (0, "red")),
    ("R06", "indigo", False, True, (2, "blue")),
]


@pytest.fixture(scope="session")
def paths():
    root = Path(__file__).resolve().parents[1]
    with TemporaryDirectory(dir=root, prefix=".research-samples-") as work:
        path = Path(work)
        for name, rgb in (("coral", (240, 60, 20)), ("indigo", (20, 60, 240))):
            Image.new("RGB", (4, 3), rgb).save(path / f"{name}.png")
        yield path


@pytest.fixture(scope="session")
def classifier(paths):
    torch.set_num_threads(1)
    reference = PaletteClassifier().eval()
    example = torch.zeros((1, 3, 2, 2), dtype=torch.float32)
    program = torch.onnx.export(
        reference, (example,), paths / "palette.onnx", input_names=["pixels"],
        output_names=["logits"], dynamo=True, external_data=False, opset_version=18,
    )
    options = ort.SessionOptions()
    options.intra_op_num_threads = 1
    options.inter_op_num_threads = 1
    release = ort.InferenceSession(
        str(paths / "palette.onnx"), sess_options=options, providers=["CPUExecutionProvider"],
    )
    return reference, program, release


def read_reference(path):
    with Image.open(path) as image:
        pixels = image.resize((2, 2), Image.Resampling.NEAREST).tobytes()
    rgb = np.frombuffer(pixels, dtype=np.uint8).reshape(4, 3)
    return rgb.astype(np.float32).T.reshape((1, 3, 2, 2)) / 255


def read_release(path, reverse):
    with Image.open(path) as image:
        pixels = np.asarray(image.resize((2, 2), Image.Resampling.NEAREST), dtype=np.float32)
    if reverse:
        pixels = pixels[:, :, ::-1]
    return pixels.transpose(2, 0, 1)[None, ...] / 255


def test_exporter_assertion(classifier, paths):
    _, program, release = classifier
    assert release.get_providers() == ["CPUExecutionProvider"]
    for image in EXPECTED_PREPROCESS:
        tensor = torch.from_numpy(read_reference(paths / f"{image}.png"))
        assert_onnx_program(program, args=(tensor,), rtol=1e-5, atol=1e-6)


@pytest.mark.parametrize("case,image,reverse,permute,expected", CASES, ids=[case[0] for case in CASES])
def test_raw_release(case, image, reverse, permute, expected, paths, classifier, record_property):
    reference, _, release = classifier
    record_property("case_id", case)
    record_property("source_image", f"{image}.png")
    record_property("classifier", "palette.onnx")
    record_property("provider", release.get_providers()[0])
    record_property("expected_id", expected[0])
    record_property("expected_label", expected[1])
    path = paths / f"{image}.png"
    record_property("image_sha256", hashlib.sha256(path.read_bytes()).hexdigest())
    record_property("model_sha256", hashlib.sha256((paths / "palette.onnx").read_bytes()).hexdigest())
    ref_pixels = read_reference(path)
    release_pixels = read_release(path, reverse)
    expected_pixels = np.broadcast_to(EXPECTED_PREPROCESS[image][None, :, None, None], (1, 3, 2, 2))
    np.testing.assert_array_equal(ref_pixels, expected_pixels)
    with torch.inference_mode():
        ref_logits = reference(torch.from_numpy(ref_pixels)).numpy()
    candidate_logits = release.run(["logits"], {"pixels": release_pixels})[0]
    class_id = int(np.argmax(candidate_logits))
    label = (RELEASE_PERMUTATION if permute else REFERENCE_LABELS)[class_id]
    numeric_match = bool(np.allclose(candidate_logits, ref_logits, atol=1e-6, rtol=1e-5))
    record_property("logits_match", str(numeric_match).lower())
    record_property("actual_id", class_id)
    record_property("actual_label", label)
    assert (int(np.argmax(ref_logits)), REFERENCE_LABELS[int(np.argmax(ref_logits))]) == expected
    assert np.array_equal(release_pixels, ref_pixels), "preprocessing: RGB tensors differ"
    assert numeric_match, "logits: numeric output differs"
    assert (class_id, label) == expected, "label_mapping: class ID or label differs"
