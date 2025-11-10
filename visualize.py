import sys
import open3d as o3d
from pathlib import Path

def load_and_show(path):
    p = Path(path)
    if not p.exists():
        print('File not found:', p)
        return
    mesh = o3d.io.read_triangle_mesh(str(p))
    if not mesh.has_vertices():
        print('No vertices in mesh:', p)
        return
    mesh.compute_vertex_normals()
    o3d.visualization.draw_geometries([mesh], window_name=str(p.name))

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python visualize.py <mesh_path.obj>')
    else:
        load_and_show(sys.argv[1])
