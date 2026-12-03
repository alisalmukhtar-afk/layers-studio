# Night 911: a black Porsche 911 Turbo S (992) parked on a wet city street at night, rendered in Cycles.
# blender -b -P render.py -- glb=... hdri=... out=... view=front|rear w=2560 h=1600 samples=256 [mask=1] [rot=deg]
# The beauty pass is the wallpaper; the mask pass (paint, wet ground, lamps in R, G, B) drives the live effects.
import bpy, sys, math, os
from mathutils import Vector, Euler

A = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:])
GLB, HDRI, OUT = A['glb'], A['hdri'], A['out']
VIEW = A.get('view', 'front')
W, H = int(A.get('w', 2560)), int(A.get('h', 1600))
SAMPLES = int(A.get('samples', 256))
MASK = A.get('mask') == '1'
ROT = math.radians(float(A.get('rot', 0)))
EXPO = float(A.get('expo', 0))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=GLB)
car = [o for o in bpy.data.objects if o.type == 'MESH']

# ---------- put the car on the ground, nose along +X ----------
def bbox(objs):
    lo = Vector((1e9, 1e9, 1e9)); hi = -lo
    for o in objs:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c); lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    return lo, hi
root = bpy.data.objects.new('CarRoot', None); sc.collection.objects.link(root)
for o in bpy.data.objects:
    if o.parent is None and o is not root: o.parent = root
FRONT = A.get('front', '+Y')   # which way the imported nose points, from the probe
yaw = {'+X': 0, '-X': math.pi, '+Y': -math.pi / 2, '-Y': math.pi / 2}[FRONT]
root.rotation_euler = Euler((0, 0, yaw)); bpy.context.view_layer.update()
lo, hi = bbox(car)
root.location = Vector((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)); bpy.context.view_layer.update()
lo, hi = bbox(car); L, Wd, Ht = hi.x - lo.x, hi.y - lo.y, hi.z - lo.z
print('CAR', round(L, 2), round(Wd, 2), round(Ht, 2))

# ---------- materials ----------
def bsdf(m):
    if not m or not m.use_nodes: return None
    return next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
def setin(n, name, v):
    if n and name in n.inputs:
        try: n.inputs[name].default_value = v
        except Exception: pass
paint = bpy.data.materials.get('body_main')
p = bsdf(paint)
if p:
    for l in list(p.inputs['Base Color'].links): paint.node_tree.links.remove(l)
    setin(p, 'Base Color', (0.006, 0.0065, 0.008, 1))   # jet black, a breath of blue
    setin(p, 'Metallic', float(A.get('metal', 0.08))); setin(p, 'Roughness', 0.5); setin(p, 'Specular IOR Level', 0.22)
    setin(p, 'Coat Weight', 1.0); setin(p, 'Coat Roughness', 0.015); setin(p, 'Coat IOR', 1.5)
for name, col, strength in (('red_light_main', (1, 0.004, 0.002, 1), float(A.get('red', 7))), ('lights', (1, 0.95, 0.9, 1), float(A.get('drl', 2.5))), ('headlights_pattern', (0.9, 0.95, 1, 1), float(A.get('hp', 0)))):
    n = bsdf(bpy.data.materials.get(name))
    if n: setin(n, 'Emission Color', col); setin(n, 'Emission Strength', strength)
# headlight lens: the model ships it as a grey film at 23% opacity, which reads as frosted plastic.
# hl=clear makes it real glass so the chrome projectors and the four-point light show through.
if A.get('hl') == 'clear':
    lens_m = bpy.data.materials.get('headlights_pattern'); n = bsdf(lens_m)
    if n:
        setin(n, 'Base Color', (1, 1, 1, 1)); setin(n, 'Metallic', 0.0); setin(n, 'Roughness', 0.02)
        setin(n, 'Transmission Weight', 1.0); setin(n, 'IOR', 1.5); setin(n, 'Alpha', 1.0); setin(n, 'Emission Strength', 0.0)
    n = bsdf(bpy.data.materials.get('chrom_int'))
    if n: setin(n, 'Roughness', 0.08)   # crisper projector chrome behind the glass
# the lamps that sit at the tail are red, whatever material they share with the front ones
bpy.context.view_layer.update()
red = None
for o in car:
    ctr = sum((o.matrix_world @ Vector(c) for c in o.bound_box), Vector()) / 8
    if ctr.x > -1.6: continue
    for s in o.material_slots:
        if s.material and s.material.name in ('lights', 'red_light_main', 'reflectors'):
            if red is None:
                red = s.material.copy(); red.name = 'tail_red'; n = bsdf(red)
                setin(n, 'Base Color', (0.35, 0.0, 0.0, 1)); setin(n, 'Emission Color', (1, 0.004, 0.002, 1)); setin(n, 'Emission Strength', float(A.get('red', 4)))
            s.material = red
print('TAIL', bool(red))
# inside each headlight the "lights" material is a glowing film over the whole disc; with hl=clear it goes dark there,
# while the bumper light bars (lower down) keep their glow
if A.get('hl') == 'clear':
    off = None
    for o in car:
        ctr = sum((o.matrix_world @ Vector(c) for c in o.bound_box), Vector()) / 8
        if ctr.x < 1.3 or ctr.z < 0.62: continue
        for s in o.material_slots:
            if s.material and s.material.name == 'lights':
                if off is None:
                    off = s.material.copy(); off.name = 'lights_off'; setin(bsdf(off), 'Emission Strength', 0.0)
                s.material = off
    print('HEADLIGHT HAZE OFF', bool(off))

# ---------- wet street ----------
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0)); ground = bpy.context.object; ground.name = 'Street'
gm = bpy.data.materials.new('WetAsphalt'); gm.use_nodes = True; nt = gm.node_tree; N = nt.nodes; Lk = nt.links
g = N['Principled BSDF']
tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); Lk.new(tc.outputs['Object'], mp.inputs['Vector'])
puddle = N.new('ShaderNodeTexNoise'); puddle.inputs['Scale'].default_value = 0.22; puddle.inputs['Detail'].default_value = 6; puddle.inputs['Roughness'].default_value = 0.55
Lk.new(mp.outputs['Vector'], puddle.inputs['Vector'])
ramp = N.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].position = float(A.get('wet0', 0.44)); ramp.color_ramp.elements[1].position = float(A.get('wet1', 0.53))
Lk.new(puddle.outputs['Fac'], ramp.inputs['Fac'])     # 1 = dry-ish tarmac, 0 = standing water
grain = N.new('ShaderNodeTexNoise'); grain.inputs['Scale'].default_value = 900; grain.inputs['Detail'].default_value = 2
Lk.new(mp.outputs['Vector'], grain.inputs['Vector'])
rough = N.new('ShaderNodeMapRange'); rough.inputs['To Min'].default_value = 0.025; rough.inputs['To Max'].default_value = float(A.get('dry', 0.6))
Lk.new(ramp.outputs['Color'], rough.inputs['Value']); Lk.new(rough.outputs['Result'], g.inputs['Roughness'])
colr = N.new('ShaderNodeMixRGB'); colr.inputs['Color1'].default_value = (0.004, 0.004, 0.005, 1); colr.inputs['Color2'].default_value = (0.014, 0.014, 0.016, 1)
Lk.new(ramp.outputs['Color'], colr.inputs['Fac']); Lk.new(colr.outputs['Color'], g.inputs['Base Color'])
bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.12
bmix = N.new('ShaderNodeMath'); bmix.operation = 'MULTIPLY'; Lk.new(grain.outputs['Fac'], bmix.inputs[0]); Lk.new(ramp.outputs['Color'], bmix.inputs[1])
Lk.new(bmix.outputs['Value'], bump.inputs['Height']); Lk.new(bump.outputs['Normal'], g.inputs['Normal'])
spec = N.new('ShaderNodeMapRange'); spec.inputs['To Min'].default_value = 0.9; spec.inputs['To Max'].default_value = float(A.get('gspec', 0.1))
Lk.new(ramp.outputs['Color'], spec.inputs['Value'])
if 'Specular IOR Level' in g.inputs: Lk.new(spec.outputs['Result'], g.inputs['Specular IOR Level'])
ground.data.materials.append(gm)

# a painted line on the road, for scale and a leading line
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -Wd / 2 - 2.4, 0.002)); line = bpy.context.object; line.hide_render = A.get('line') != '1'
line.scale = (60, 0.07, 1); lm = bpy.data.materials.new('Line'); lm.use_nodes = True
setin(bsdf(lm), 'Base Color', (0.55, 0.52, 0.4, 1)); setin(bsdf(lm), 'Roughness', 0.25); line.data.materials.append(lm)

# ---------- the city: HDRI light, plus out-of-frame neon and a street lamp ----------
wd = bpy.data.worlds.new('City'); sc.world = wd; wd.use_nodes = True; wn = wd.node_tree
env = wn.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(HDRI)
wmap = wn.nodes.new('ShaderNodeMapping'); wtc = wn.nodes.new('ShaderNodeTexCoord')
wn.links.new(wtc.outputs['Generated'], wmap.inputs['Vector']); wn.links.new(wmap.outputs['Vector'], env.inputs['Vector'])
wmap.inputs['Rotation'].default_value = (0, 0, ROT)
bg = wn.nodes['Background']; bg.inputs['Strength'].default_value = float(A.get('env', 0.9))
wn.links.new(env.outputs['Color'], bg.inputs['Color'])

def area(name, loc, rot, size, color, power, shape='RECTANGLE', sy=None):
    d = bpy.data.lights.new(name, 'AREA'); d.shape = shape; d.size = size
    if sy: d.size_y = sy
    d.color = color; d.energy = power
    o = bpy.data.objects.new(name, d); o.location = loc; o.rotation_euler = rot; sc.collection.objects.link(o)
    o.visible_camera = False
    return o
def aim(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat('-Z', 'Y').to_euler()
# a long soft strip overhead, like a canopy light: it draws the line along the roof and the shoulders
top = area('Strip', (0.3, 0, 3.4), (0, 0, 0), 5, (0.92, 0.95, 1.0), float(A.get('strip', 220)), sy=0.18)
# magenta neon on the left of the street, teal on the right: the paint picks them up as long streaks
neonA = area('NeonMagenta', (1.0, 6.5, 1.6), (0, 0, 0), 6, (1.0, 0.18, 0.55), float(A.get('mag', 300)), sy=0.2); aim(neonA, (0, 0, 0.6))
neonB = area('NeonTeal', (3.5, -6.5, 1.4), (0, 0, 0), 6, (0.1, 0.85, 1.0), float(A.get('teal', 180)), sy=0.12); aim(neonB, (0, 0, 0.6))
# a sodium street lamp behind, for a warm rim on the far side
rim = area('Lamp', (-7.5, 3.5, 5.5), (0, 0, 0), 1.2, (1.0, 0.62, 0.3), 1800, shape='DISK'); aim(rim, (0, 0, 0.5))

# ---------- camera ----------
cam_d = bpy.data.cameras.new('Cam'); cam = bpy.data.objects.new('Cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_width = 36
if VIEW == 'front':
    cam.location = (L * 1.02, -L * 0.82, 0.62); target = Vector((0.15, 0.05, 0.55)); cam_d.lens = float(A.get('lens', 38))
    cam_d.shift_x = float(A.get('sx', -0.1))
else:   # rear three-quarter: the full-width light bar
    cam.location = (-L * 1.12, -L * 0.86, 0.8); target = Vector((-0.25, 0.0, 0.6)); cam_d.lens = float(A.get('lens', 36))
    cam_d.shift_x = float(A.get('sx', 0.08))
cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam_d.dof.use_dof = True; cam_d.dof.focus_distance = (target - cam.location).length * 0.96; cam_d.dof.aperture_fstop = float(A.get('fstop', 2.2))
cam_d.shift_y = float(A.get('shift', -0.06))

# ---------- render ----------
sc.render.engine = 'CYCLES'; cy = sc.cycles
try:
    pr = bpy.context.preferences.addons['cycles'].preferences
    for t in ('ONEAPI', 'CUDA', 'OPTIX', 'HIP'):
        try:
            pr.compute_device_type = t; pr.get_devices()
            dev = [d for d in pr.devices if d.type == t]
            if dev:
                for d in pr.devices: d.use = d.type == t
                cy.device = 'GPU'; print('DEVICE', t, [d.name for d in dev]); break
        except Exception: pass
except Exception as e: print('no gpu prefs', e)
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100
cy.samples = SAMPLES; cy.use_denoising = True; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.02
cy.max_bounces = 8; cy.glossy_bounces = 6; cy.transmission_bounces = 8; cy.caustics_reflective = False; cy.caustics_refractive = False
cy.blur_glossy = 0.6
sc.render.film_transparent = False
sc.view_settings.view_transform = 'AgX'
for look in ('AgX - Medium High Contrast', 'Medium High Contrast', 'AgX - Punchy', 'Punchy'):
    try: sc.view_settings.look = look; break
    except Exception: pass
sc.view_settings.exposure = EXPO

if MASK:
    # flat ids: R = paint, G = street, B = lamps; everything else black. No lighting, no tone mapping.
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = 0
    cy.samples = 24; cy.use_denoising = False; cam_d.dof.use_dof = True
    wn.links.remove(bg.inputs['Color'].links[0]); bg.inputs['Color'].default_value = (0, 0, 0, 1)
    for o in [o for o in sc.objects if o.type == 'LIGHT']: o.hide_render = True
    def flat(name, col):
        m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear()
        e = t.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = col; e.inputs['Strength'].default_value = 1
        o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], o.inputs[0]); return m
    M = {'paint': flat('mPaint', (1, 0, 0, 1)), 'street': flat('mStreet', (0, 1, 0, 1)), 'lamp': flat('mLamp', (0, 0, 1, 1)), 'none': flat('mNone', (0, 0, 0, 1))}
    LAMPS = {'red_light_main', 'lights', 'headlights_pattern', 'tail_red'}
    for o in sc.objects:
        if o.type != 'MESH': continue
        for s in o.material_slots:
            n = s.material.name if s.material else ''
            s.material = M['street'] if o is ground else M['paint'] if n == 'body_main' else M['lamp'] if n in LAMPS else M['none']
    line.data.materials[0] = M['street']
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'
    sc.render.filepath = OUT
else:
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'; sc.render.image_settings.color_depth = '16'
    sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print('WROTE', OUT)
