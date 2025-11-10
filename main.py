import os
from pathlib import Path
import numpy as np
import trimesh
import matplotlib.pyplot as plt

from utils.normalization import (
    minmax_normalize, minmax_denormalize,
    unitsphere_normalize, unitsphere_denormalize
)
from utils.quantization import (
    quantize, dequantize, map_unitsphere_to_01, map_01_to_unitsphere
)
from utils.metrics import mse, mae

DATA_DIR = Path('data')
OUTPUT_DIR = Path('outputs')
OUTPUT_DIR.mkdir(exist_ok=True)

N_BINS = 1024

def process_mesh(path):
    mesh = trimesh.load(path, process=False)
    vertices = np.array(mesh.vertices, dtype=float)
    print(f'Processing {path.name} - vertices: {vertices.shape[0]}')

    results = {}

    # --- Min-Max normalization pipeline ---
    nm, vmin, vmax = minmax_normalize(vertices)
    q_nm = quantize(nm, n_bins=N_BINS)
    deq_nm = dequantize(q_nm, n_bins=N_BINS)
    recon_nm = minmax_denormalize(deq_nm, vmin, vmax)
    results['minmax'] = {
        'normalized': nm,
        'quantized': q_nm,
        'reconstructed': recon_nm,
        'vmin': vmin, 'vmax': vmax
    }

    # Save meshes
    save_mesh(recon_nm, mesh.faces, OUTPUT_DIR / f'reconstructed_minmax_{path.stem}.obj')
    save_mesh(nm * (vmax - vmin) + vmin, mesh.faces, OUTPUT_DIR / f'normalized_minmax_{path.stem}.obj')
    # quantized as point cloud PLY for inspection
    save_pointcloud(q_nm.astype(float), OUTPUT_DIR / f'quantized_minmax_{path.stem}.ply')

    # --- Unit sphere normalization pipeline ---
    us, centroid, max_dist = unitsphere_normalize(vertices)
    # map to [0,1] so quantization is straightforward
    us_mapped = map_unitsphere_to_01(us)
    q_us = quantize(us_mapped, n_bins=N_BINS)
    deq_us = dequantize(q_us, n_bins=N_BINS)
    us_de_mapped = map_01_to_unitsphere(deq_us)
    recon_us = unitsphere_denormalize(us_de_mapped, centroid, max_dist)
    results['unitsphere'] = {
        'normalized': us,
        'quantized': q_us,
        'reconstructed': recon_us,
        'centroid': centroid, 'max_dist': max_dist
    }

    save_mesh(recon_us, mesh.faces, OUTPUT_DIR / f'reconstructed_unitsphere_{path.stem}.obj')
    save_mesh(us * max_dist + centroid, mesh.faces, OUTPUT_DIR / f'normalized_unitsphere_{path.stem}.obj')
    save_pointcloud(q_us.astype(float), OUTPUT_DIR / f'quantized_unitsphere_{path.stem}.ply')

    # Compute metrics
    metrics = {}
    for key in ['minmax', 'unitsphere']:
        orig = vertices
        recon = results[key]['reconstructed']
        per_axis_mse = mse(orig, recon)
        per_axis_mae = mae(orig, recon)
        metrics[key] = {
            'mse_per_axis': per_axis_mse.tolist(),
            'mae_per_axis': per_axis_mae.tolist(),
            'mse_overall': float(per_axis_mse.mean()),
            'mae_overall': float(per_axis_mae.mean())
        }

    # Save metrics and plots
    out_metrics_path = OUTPUT_DIR / f'metrics_{path.stem}.txt'
    with open(out_metrics_path, 'w') as f:
        import json
        json.dump(metrics, f, indent=2)

    # Plot per-axis MSE comparison
    plot_error(metrics, OUTPUT_DIR / f'error_plot_{path.stem}.png')

    print('Done. Outputs saved to', OUTPUT_DIR)
    return results, metrics

def save_mesh(vertices, faces, out_path):
    # vertices: (N,3), faces: (M,3)
    mesh = trimesh.Trimesh(vertices=vertices, faces=faces, process=False)
    mesh.export(str(out_path))

def save_pointcloud(points, out_path):
    # save simple PLY with xyz fields
    header = ['ply', 'format ascii 1.0', f'element vertex {len(points)}',
              'property float x', 'property float y', 'property float z',
              'end_header']
    with open(out_path, 'w') as f:
        f.write('\n'.join(header) + '\n')
        for p in points:
            f.write(f'{p[0]} {p[1]} {p[2]}\n')

def plot_error(metrics, out_png):
    labels = ['minmax', 'unitsphere']
    axes = ['x', 'y', 'z']
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots()
    width = 0.35
    x = range(len(axes))
    for i, key in enumerate(labels):
        vals = metrics[key]['mse_per_axis']
        ax.bar([xi + i*width for xi in x], vals, width, label=key)
    ax.set_xticks([xi + width/2 for xi in x])
    ax.set_xticklabels(axes)
    ax.set_ylabel('MSE per axis')
    ax.set_title('Reconstruction MSE per axis (minmax vs unitsphere)')
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_png)
    plt.close(fig)

if __name__ == '__main__':
    DATA_DIR.mkdir(exist_ok=True)
    # look for .obj files in data/
    obj_files = list(DATA_DIR.glob('*.obj'))
    if not obj_files:
        print('No .obj files found in data/. A sample mesh is included as data/sample_mesh.obj')
    for path in obj_files:
        process_mesh(path)
