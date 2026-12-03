# Blender probe: import the 911 and print its size, orientation and where each material sits.
import bpy, sys
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:]
glb = argv[0]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
meshes = [o for o in bpy.data.objects if o.type == 'MESH']
lo = Vector((1e9, 1e9, 1e9)); hi = -lo
mat_pos = {}
for o in meshes:
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c)
        lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    ctr = sum((o.matrix_world @ Vector(c) for c in o.bound_box), Vector()) / 8
    for s in o.material_slots:
        if s.material:
            mat_pos.setdefault(s.material.name, []).append(ctr)
print('MESHES', len(meshes), 'BBOX', tuple(round(v, 3) for v in lo), tuple(round(v, 3) for v in hi))
for k, v in sorted(mat_pos.items()):
    c = sum(v, Vector()) / len(v)
    print('MAT', k, len(v), tuple(round(x, 2) for x in c))
print('VERSION', bpy.app.version_string)
