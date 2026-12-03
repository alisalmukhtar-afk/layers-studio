# Post step for the Night 911 frames: bloom on the highlights, a vignette that also sinks the flat foreground,
# then WebP for the wallpaper. Masks shrink to half size. Run: blender -b -P post.py -- <out dir> <dest dir>
import bpy, sys, os
import numpy as np
argv = sys.argv[sys.argv.index('--') + 1:]
src, dst = argv[0], argv[1]
os.makedirs(dst, exist_ok=True)

def load(p):
    im = bpy.data.images.load(p)
    im.colorspace_settings.name = 'Non-Color'  # raw encoded values, no linearising
    w, h = im.size
    a = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)
    return im, a, w, h

def blur(a, r):
    # separable box blur, three passes approximate a gaussian
    for _ in range(3):
        for ax in (0, 1):
            c = np.cumsum(np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(a.ndim)], mode='edge'), axis=ax)
            n = a.shape[ax]
            a = (np.take(c, range(2 * r + 1, 2 * r + 1 + n), axis=ax) - np.take(c, range(0, n), axis=ax)) / (2 * r + 1)
    return a

def save(a, w, h, path, fmt, q=88):
    im = bpy.data.images.new(os.path.basename(path), w, h, alpha=False, float_buffer=False)
    im.colorspace_settings.name = 'Non-Color'
    im.pixels.foreach_set(np.ascontiguousarray(a, dtype=np.float32).ravel())
    im.filepath_raw = path; im.file_format = fmt
    im.save(filepath=path, quality=q)

bpy.context.scene.view_settings.view_transform = 'Standard'
for view in ('front', 'rear'):
    p = os.path.join(src, f'final_{view}.png')
    if not os.path.exists(p): print('MISSING', p); continue
    im, a, w, h = load(p)
    rgb = a[..., :3]  # display-referred values in 0..1 (pixels are stored as loaded, already sRGB-ish in float)
    # bloom: what is bright spreads a little, at a small scale and a wide one
    small = rgb[::4, ::4]
    hi = np.clip(small - 0.62, 0, None) * 1.6
    b1 = blur(hi, 3); b2 = blur(hi, 14)
    bl = np.repeat(np.repeat(b1 * .45 + b2 * .55, 4, 0), 4, 1)[:h, :w]
    rgb = rgb + bl * 0.32
    # vignette, heavier at the bottom where the road goes flat and hazy (rows run bottom-up in Blender)
    y = np.linspace(0, 1, h)[:, None]; x = np.linspace(-1, 1, w)[None, :]
    yy = (y - .5) * 2
    v = 1 - .38 * np.clip((x ** 2) * .55 + (yy ** 2) * .5, 0, 1)
    floor = 1 - .42 * np.clip((0.34 - y) / 0.34, 0, 1) ** 1.4
    rgb = rgb * (v * floor)[..., None]
    rgb = np.clip(rgb, 0, 1)
    out = np.concatenate([rgb, np.ones((h, w, 1), np.float32)], axis=2)
    save(out, w, h, os.path.join(dst, f'{view}.webp'), 'WEBP', 88)
    # mask at half size
    mp = os.path.join(src, f'final_{view}_mask.png')
    if os.path.exists(mp):
        _, m, mw, mh = load(mp)
        m = m[::2, ::2] if mw > 1400 else m
        save(np.ascontiguousarray(m), m.shape[1], m.shape[0], os.path.join(dst, f'{view}_mask.png'), 'PNG')
    print('DONE', view)
