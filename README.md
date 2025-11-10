# SeamGPT_Mesh_Processor

Ready-to-run project for mesh normalization, quantization, reconstruction, and error analysis.

## What's included
- `main.py` : main pipeline (load .obj, normalize, quantize, dequantize, denormalize, compute errors, save outputs and plots)
- `visualize.py` : optional Open3D visualizer to preview meshes
- `utils/normalization.py` : normalization helpers (min-max and unit-sphere)
- `utils/quantization.py` : quantize/dequantize helpers
- `utils/metrics.py` : error metrics (MSE, MAE)
- `data/sample_mesh.obj` : small cube mesh you can test immediately
- `outputs/` : generated outputs after running `main.py`
- `requirements.txt` : pip dependencies

## Quick start
1. Create a Python virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux / macOS
   venv\Scripts\activate    # Windows PowerShell
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Put your `.obj` meshes in the `data/` folder. (A `sample_mesh.obj` is included.)
4. Run the pipeline:
   ```bash
   python main.py
   ```
5. Optional: preview meshes with Open3D:
   ```bash
   python visualize.py outputs/reconstructed_minmax.obj
   ```

## Notes
- The pipeline runs two normalization methods: Min-Max and Unit Sphere.
- Quantization uses `n_bins = 1024` by default.
- Outputs (normalized, quantized, reconstructed meshes and error plots) are saved in `outputs/`.
