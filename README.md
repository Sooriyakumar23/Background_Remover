# JPG/PNG Background Remover

A small Python script that uses [`rembg`](https://github.com/danielgatis/rembg) to automatically remove the background from an image and save the result as a transparent PNG.

## How it works

`main.py` loads an input image with Pillow, passes it through `rembg.remove()`, and writes the background-removed result to disk:

```python
from rembg import remove
from PIL import Image

input_path = 'input.jpg'
output_path = 'output.png'

inp = Image.open(input_path)
output = remove(inp)
output.save(output_path)
```

Edit `input_path` and `output_path` in `main.py` to point at whatever image you want to process.

## Requirements

- Python 3.12
- [`rembg`](https://pypi.org/project/rembg/)
- [`Pillow`](https://pypi.org/project/Pillow/)

## Installation

Install the base dependencies:

```powershell
pip install rembg pillow
```

`rembg` also needs an ONNX Runtime backend to actually run the model. Installing `rembg` alone does **not** pull one in, so pick one of the following:

**CPU (recommended for most setups):**

```powershell
pip install "rembg[cpu]"
```

**GPU (NVIDIA/CUDA only):**

```powershell
pip install "rembg[gpu]"
```

> The GPU build requires a working CUDA + cuDNN installation that matches the `onnxruntime-gpu` version. Without it you'll see errors like `cublasLt64_13.dll is missing` and onnxruntime will fail to load the CUDA execution provider. If you don't need GPU acceleration, use the CPU build instead — it's simpler and has no extra system dependencies.

## Usage

Run the script directly with Python — do **not** try to "run" an image file itself (`python .\images.jpg` will fail with a syntax error, since Python tries to parse the image as source code):

```powershell
python .\main.py
```

On first run, `rembg` automatically downloads the background-removal model (`u2net.onnx`, ~176 MB) to `C:\Users\<you>\.u2net\` and caches it for future runs.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `SyntaxError: Non-UTF-8 code starting with '\xff'` | Tried to run an image file as a Python script | Run `python .\main.py`, not the image path |
| `No onnxruntime backend found` | `rembg` installed without an ONNX Runtime backend | `pip install "rembg[cpu]"` or `pip install "rembg[gpu]"` |
| `... which depends on "cublasLt64_13.dll" which is missing` | `onnxruntime-gpu` installed but CUDA/cuDNN not present or version-mismatched on the system | Install matching CUDA Toolkit/cuDNN, or switch to `pip install "rembg[cpu]"` and drop GPU support |

## Output

The processed images in this folder (`butterfly_bgcleaned.png`, `panda_bgcleaned.png`) are examples of background-removed output generated from `butterfly.jpeg` and `panda.jpg`.
