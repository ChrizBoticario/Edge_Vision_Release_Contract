# Edge Vision Release Contract

This research kit compares PyTorch and ONNX Runtime on two synthetic color images. It tests whether a release receiver can locate the first failure from a pytest report or a compact JSON receipt.

## Set up

Use Windows x64, PowerShell, and CPython 3.11 x64. The first install needs access to PyPI and the PyTorch CPU wheel index. Allow up to 4 GB of free space for setup and runs.

1. Open the checked-out repository or extract the research ZIP into a writable folder.
2. Open PowerShell in the folder that contains this README.
3. Create the Python environment.

   ```powershell
   py -3.11 -m venv .venv
   ```

4. Install the pinned CPU dependencies.

   ```powershell
   .\.venv\Scripts\python.exe -m pip install --no-cache-dir --no-compile --only-binary=:all: -r requirements.txt
   ```

5. Check the installed dependencies.

   ```powershell
   .\.venv\Scripts\python.exe -m pip check
   ```

## Run the experiment

From the folder that contains this README, run the launcher with a new output directory.

```powershell
.\.venv\Scripts\python.exe -B Codes\run_baseline.py --output Run-01
```

Open `Run-01\receipt.json` for the first failing stage in each case. Open `Run-01\pytest.xml` for the stock test report. The four controlled pytest failures are expected. The launcher returns exit code 0 when it observes the expected statuses. Use a new output directory for each run. The launcher closes after it writes the reports.

To collect the test cases without running the classifier, use:

```powershell
.\.venv\Scripts\python.exe -B Codes\run_baseline.py --dry-run
```

The output directory must be inside the extracted project. Choose a different name if the directory already exists. Follow the install steps if a dependency import fails.

The runner makes the images and the ONNX model for each run. The runner removes these samples when pytest completes. This experiment uses one authored classifier and takes no external model or image input. See [Research evidence](Documentation/Research_Evidence.md) and [Dependency notices](Documentation/Dependency_Notices.md).

## Rebuild the research archive

From the folder that contains this README, run `py -3.11 -B Codes\build_research_zip.py`. The builder requires a free filename for the ZIP.
