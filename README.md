

## Mixar_Assignment

- `main.py` : main pipeline (load .obj, normalize, quantize, dequantize, denormalize, compute errors, save outputs and plots)
- `visualize.py` : optional Open3D visualizer to preview meshes
- `utils/normalization.py` : normalization helpers (min-max and unit-sphere)
- `utils/quantization.py` : quantize/dequantize helpers
- `utils/metrics.py` : error metrics (MSE, MAE)
- `data/sample_mesh.obj` : small cube mesh you can test immediately
- `outputs/` : generated outputs after running `main.py`
- `requirements.txt` : pip dependencies


1. Created a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux / macOS
   venv\Scripts\activate    # Windows PowerShell
   ```
2. Installed requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Put `.obj` meshes in the `data/` folder. (A `sample_mesh.obj` is included.)
4. Run the pipeline:
   ```bash
   python main.py
   ```
5. Optional: preview meshes with Open3D:
   ```bash
   python visualize.py outputs/reconstructed_minmax.obj
   ```
# Plagiarism is 18 percent which is mostly formulas and libraries.

