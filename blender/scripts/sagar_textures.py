"""Sagar Nagar apartment block - tileable weathered PBR textures.

Run inside Blender (uses bpy + numpy). Every texture is seamless because the
noise is built by filtering white noise in the frequency domain (periodic FFT).
Outputs PNGs to blender-assets/Textures with UE-style names:
  *_BC  base colour (sRGB)
  *_N   normal map, OpenGL / +Y (tick "Flip Green Channel" in UE)
  *_R   roughness (linear) - used by the Blender/glTF material
  *_ORM AO / Roughness / Metallic packed (linear) - for a UE material
"""
import os
import bpy
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if "__file__" in globals() else None
TEX = os.path.join(ROOT, "Textures")
os.makedirs(TEX, exist_ok=True)


# ---------------------------------------------------------------- noise utils
def fnoise(res, feat_px, seed, aniso=1.0):
    """Seamless gaussian-filtered noise, ~N(0,1). aniso>1 stretches along v (rows)."""
    r = np.random.default_rng(seed)
    F = np.fft.rfft2(r.standard_normal((res, res)).astype(np.float32))
    fy = np.fft.fftfreq(res)[:, None]
    fx = np.fft.rfftfreq(res)[None, :]
    f2 = (fx * feat_px) ** 2 + (fy * feat_px * aniso) ** 2
    n = np.fft.irfft2(F * np.exp(-f2 * 4.0), s=(res, res))
    return ((n - n.mean()) / (n.std() + 1e-9)).astype(np.float32)


def fbm(res, base_px, octaves, seed, aniso=1.0, gain=0.5):
    out = np.zeros((res, res), np.float32)
    amp = 1.0
    for i in range(octaves):
        out += amp * fnoise(res, max(base_px / (2 ** i), 0.75), seed + 101 * i, aniso)
        amp *= gain
    return (out - out.mean()) / (out.std() + 1e-9)


def sstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    if np.ndim(t) == 2:
        t = t[..., None]
    return a + (b - a) * t


def normal_from_height(h, strength):
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 0.5   # d/du
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 0.5   # d/dv (row 0 = bottom in Blender)
    k = strength / (np.sqrt((gx ** 2 + gy ** 2).mean()) + 1e-9)
    n = np.stack([-gx * k, -gy * k, np.ones_like(h)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return n * 0.5 + 0.5


def col(rgb):
    return np.array(rgb, np.float32)[None, None, :]


def save(name, arr, noncolor):
    arr = np.clip(arr, 0, 1).astype(np.float32)
    if arr.ndim == 2:
        arr = np.repeat(arr[..., None], 3, 2)
    h, w, _ = arr.shape
    rgba = np.ones((h, w, 4), np.float32)
    rgba[..., :3] = arr
    for im in [i for i in bpy.data.images if i.name.startswith(name)]:
        bpy.data.images.remove(im)
    img = bpy.data.images.new(name, w, h, alpha=False)
    img.colorspace_settings.name = "Non-Color" if noncolor else "sRGB"
    img.pixels.foreach_set(rgba.ravel())
    path = os.path.join(TEX, name + ".png")
    img.filepath_raw = path
    img.file_format = "PNG"
    img.save()
    bpy.data.images.remove(img)
    print("saved", path)


# ------------------------------------------------- painted concrete family
def wall_family(res=2048):
    """Tile = 3 m x 3 m. Monsoon-weathered painted plaster: blotchy grime,
    vertical rain streaks with black mould, small paint-peel patches."""
    h_micro = fbm(res, 36, 4, 11)
    h_broad = fbm(res, 420, 3, 12)
    grime = sstep(-0.3, 1.6, fbm(res, 520, 3, 13))
    s_lines = fnoise(res, 9, 14, aniso=45)                        # soft vertical rain runs
    s_fade = sstep(-0.6, 1.2, fnoise(res, 90, 19, aniso=3))       # runs start / stop
    s_cluster = sstep(0.1, 1.4, fnoise(res, 160, 15, aniso=6))    # where streaks gather
    streak = np.clip(s_lines * 0.45 + 0.1, 0, 1) * s_cluster * s_fade
    mould = sstep(0.4, 2.0, fbm(res, 220, 4, 16, aniso=2.5)) * (0.4 + 0.6 * s_cluster)
    peel = sstep(2.05, 2.35, fbm(res, 70, 3, 17))
    speck = fnoise(res, 1.2, 18) * 0.025

    concrete = col((0.50, 0.49, 0.46))
    mould_c = col((0.16, 0.17, 0.14))

    def bc(paint, grime_amt=0.55, mould_amt=1.0):
        c = col(paint) * (1 + 0.03 * h_micro + speck + 0.03 * h_broad)[..., None]
        c = lerp(c, c * 0.70, grime * grime_amt)
        c = lerp(c, mould_c, np.clip((0.65 * mould + 0.45 * streak) * mould_amt, 0, 0.85))
        c = lerp(c, concrete * (1 + 0.05 * h_micro)[..., None], peel)
        return c

    save("T_PaintedConcrete_Peach_BC", bc((0.80, 0.60, 0.49)), False)
    save("T_PaintedConcrete_Cream_BC", bc((0.85, 0.81, 0.69), 0.5, 0.8), False)
    save("T_PaintedConcrete_Grey_BC", bc((0.58, 0.57, 0.54), 0.6, 0.9), False)
    save("T_RoofConcrete_BC", bc((0.52, 0.51, 0.48), 1.0, 1.3), False)

    rough = np.clip(0.80 + 0.06 * grime + 0.10 * mould + 0.03 * h_micro + 0.12 * peel, 0, 1)
    height = h_micro + 0.25 * h_broad - 2.5 * peel
    ao = np.clip(0.92 + 0.05 * h_micro - 0.25 * peel - 0.06 * mould, 0, 1)
    save("T_PaintedConcrete_R", rough, True)
    save("T_PaintedConcrete_N", normal_from_height(height, 0.22), True)
    save("T_PaintedConcrete_ORM", np.stack([ao, rough, np.zeros_like(ao)], -1), True)


# ------------------------------------------------------- rolling shutter
def shutter(res=1024):
    """Tile = 1 m. 14 horizontal slats per metre, galvanised with rust + grime."""
    v = np.arange(res, dtype=np.float32)[:, None] / res
    phase = (v * 14.0) % 1.0
    prof = np.sin(phase * np.pi) ** 0.6 - 0.8 * sstep(0.93, 1.0, phase)
    prof = np.repeat(prof, res, 1)
    dent = fbm(res, 60, 3, 21)
    rust = sstep(1.0, 2.1, fbm(res, 90, 4, 22))
    streak = np.clip(fnoise(res, 5, 23, aniso=80) * 0.5 + 0.3, 0, 1) * sstep(0, 1.5, fnoise(res, 200, 24))
    c = col((0.56, 0.58, 0.58)) * (1 + 0.05 * dent + 0.08 * (prof - 0.5))[..., None]
    c = lerp(c, c * 0.6, streak * 0.6)
    c = lerp(c, col((0.40, 0.21, 0.10)) * (1 + 0.1 * dent)[..., None], rust)
    r = np.clip(0.50 + 0.35 * rust + 0.1 * streak + 0.03 * dent, 0, 1)
    m = np.clip(0.75 * (1 - rust) * (1 - 0.4 * streak), 0, 1)
    save("T_ShutterMetal_BC", c, False)
    save("T_ShutterMetal_R", r, True)
    save("T_ShutterMetal_N", normal_from_height(prof * 6 + 0.15 * dent, 0.5), True)
    save("T_ShutterMetal_ORM", np.stack([np.clip(0.75 + 0.25 * prof, 0, 1), r, m], -1), True)


# ----------------------------------------------------- awning tin sheets
def awning(res=1024):
    """Tile = 1.5 m. Painted tin, sun-bleached, rust runs along the slope (v)."""
    dent = fbm(res, 50, 3, 31)
    fade = sstep(-0.5, 1.8, fbm(res, 260, 3, 32))
    rust = sstep(1.1, 2.0, fbm(res, 70, 4, 33)) + 0.6 * sstep(0.6, 1.6, fnoise(res, 4, 34, aniso=60)) * sstep(0.5, 1.5, fnoise(res, 150, 35))
    rust = np.clip(rust, 0, 1)
    dirt = sstep(-0.2, 1.8, fbm(res, 300, 3, 36))
    for name, paint in (("Blue", (0.16, 0.33, 0.55)), ("Green", (0.20, 0.42, 0.28)), ("Red", (0.62, 0.17, 0.12))):
        c = col(paint) * (1 + 0.04 * dent)[..., None]
        c = lerp(c, col((0.82, 0.82, 0.78)), fade * 0.35)
        c = lerp(c, c * 0.65, dirt * 0.5)
        c = lerp(c, col((0.38, 0.19, 0.09)), rust)
        save(f"T_AwningTin_{name}_BC", c, False)
    r = np.clip(0.55 + 0.25 * fade + 0.3 * rust, 0, 1)
    save("T_AwningTin_R", r, True)
    save("T_AwningTin_N", normal_from_height(dent - 0.6 * rust, 0.12), True)
    save("T_AwningTin_ORM", np.stack([np.ones_like(r), r, np.zeros_like(r)], -1), True)


# ------------------------------------------------------ kirana shop goods
def shop_goods(res=512):
    """Tile = 1 m. Four shelves of packets/tins/jars for the shop back walls."""
    rng = np.random.default_rng(41)
    img = np.zeros((res, res, 3), np.float32)
    img[:] = (0.20, 0.13, 0.08)  # dark wood back
    rows = 4
    rh = res // rows
    palette = [(0.85, 0.15, 0.10), (0.95, 0.75, 0.10), (0.10, 0.35, 0.75), (0.15, 0.60, 0.25),
               (0.95, 0.95, 0.90), (0.95, 0.45, 0.10), (0.55, 0.20, 0.55), (0.80, 0.80, 0.20)]
    for r in range(rows):
        y0 = r * rh
        img[y0:y0 + int(rh * 0.07)] = (0.32, 0.22, 0.14)  # shelf board
        x = 0
        while x < res:
            w = int(rng.integers(10, 34))
            hgt = int(rh * rng.uniform(0.45, 0.85))
            c = np.array(palette[rng.integers(len(palette))]) * rng.uniform(0.55, 1.0)
            x1 = min(x + w, res)
            img[y0 + int(rh * 0.07):y0 + int(rh * 0.07) + hgt, x:x1] = c
            img[y0 + int(rh * 0.07) + hgt // 3:y0 + int(rh * 0.07) + hgt // 3 + 3, x:x1] *= 0.6  # label line
            x = x1 + int(rng.integers(1, 4))
    save("T_ShopGoods_BC", img, False)


if __name__ == "__main__":
    wall_family()
    shutter()
    awning()
    shop_goods()
    print("textures done ->", TEX)
