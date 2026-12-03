# List every material used by objects near the nose (imported nose is -X), with its key BSDF values,
# so the headlight lens and its housing can be identified.
import bpy, sys
from mathutils import Vector
glb = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
seen = {}
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    ctr = sum((o.matrix_world @ Vector(c) for c in o.bound_box), Vector()) / 8
    if ctr.x > -1.3: continue
    for s in o.material_slots:
        m = s.material
        if not m or m.name in seen: continue
        n = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if m.use_nodes else None
        def v(k):
            if not n or k not in n.inputs: return None
            i = n.inputs[k]
            if i.is_linked: return 'tex'
            d = i.default_value
            return round(d, 3) if isinstance(d, float) else tuple(round(x, 3) for x in d)[:3]
        seen[m.name] = (o.name, tuple(round(x, 2) for x in ctr), v('Base Color'), v('Metallic'), v('Roughness'), v('Transmission Weight'), v('Alpha'), v('Emission Strength'), m.blend_method if hasattr(m, 'blend_method') else '')
for k, x in sorted(seen.items()):
    print('LAMPMAT', k, x)
