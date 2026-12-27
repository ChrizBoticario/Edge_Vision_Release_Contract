# Dependency notices

The research archive contains source and documentation. The install command downloads the packages in [requirements.txt](../requirements.txt). The installed distributions supply their own license text and third-party notices.

The environment uses PyTorch 2.16.0+cpu, ONNX Runtime 1.32.0, ONNX 1.24.0, ONNX Script 0.7.2, Pillow 13.0.0, NumPy 2.4.6, and pytest 9.2.0. Retain the license and notice files from the installed distributions if you redistribute them.

- [PyTorch license](https://github.com/pytorch/pytorch/blob/main/LICENSE)
- [ONNX Runtime license](https://github.com/microsoft/onnxruntime/blob/main/LICENSE)
- [ONNX license](https://github.com/onnx/onnx/blob/main/LICENSE)
- [ONNX Script license](https://github.com/microsoft/onnxscript/blob/main/LICENSE)

The test creates original RGB fixtures and exports an authored classifier. The archive includes no third-party images, model weights, or runtime binaries.
