"""Sagar Nagar - Apartment Block A (Mumbai-style mid-rise) for Bharat Open World / UE5.

Run inside Blender 4.5 after sagar_textures.py. Rebuilds everything from scratch:
  * a modular kit (SM_Kit_* meshes, 4 m x 3.4 m facade modules + props)
  * the building assembled from linked instances of the kit
  * one merged, world-UV'd export mesh SM_SagarNagar_ApartmentA + UCX_ collision
Real-world metres, +Z up, front facade (shops) faces -Y, pivot at ground centre.
"""
import math
import os

import bmesh
import bpy
from mathutils import Matrix, Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX = os.path.join(ROOT, "Textures")

FH = 3.4            # floor-to-floor height
NF = 6              # floors (ground + 5)
W, D = 20.0, 16.0   # footprint
T = 0.2             # wall thickness
MW = 4.0            # module width
HW, HD = W / 2, D / 2
ROOF = FH * NF      # 20.4 m
ASSET = "SM_SagarNagar_ApartmentA"

WALL_KEYS = {"peach", "cream", "grey", "roof"}
TILE = {"peach": 4.0, "cream": 4.0, "grey": 4.0, "roof": 4.0,   # kit: divides the 4 m module
        "shutter": 1.0, "awn_blue": 1.5, "awn_green": 1.5, "awn_red": 1.5, "goods": 1.0}
WORLD_TILE = 3.0    # merged mesh: world-space UVs, tile not aligned to modules -> less repetition


# ------------------------------------------------------------------ materials
def load_img(name, noncolor):
    path = os.path.join(TEX, name + ".png")
    img = bpy.data.images.load(path, check_existing=True)
    img.reload()
    img.colorspace_settings.name = "Non-Color" if noncolor else "sRGB"
    return img


def make_mat(name, color=(0.8, 0.8, 0.8), rough=0.8, metal=0.0, bc=None, r=None, n=None,
             nstr=1.0, emit=None, emit_str=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for nd in list(nt.nodes):
        if nd.type not in ("BSDF_PRINCIPLED", "OUTPUT_MATERIAL"):
            nt.nodes.remove(nd)
    bsdf = next(nd for nd in nt.nodes if nd.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    y = 300
    if bc:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = load_img(bc, False); t.location = (-600, y)
        nt.links.new(t.outputs["Color"], bsdf.inputs["Base Color"]); y -= 300
    if r:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = load_img(r, True); t.location = (-600, y)
        nt.links.new(t.outputs["Color"], bsdf.inputs["Roughness"]); y -= 300
    if n:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = load_img(n, True); t.location = (-800, y)
        nm = nt.nodes.new("ShaderNodeNormalMap"); nm.location = (-400, y)
        nm.inputs["Strength"].default_value = nstr
        nt.links.new(t.outputs["Color"], nm.inputs["Color"])
        nt.links.new(nm.outputs["Normal"], bsdf.inputs["Normal"])
    if emit:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1)
        bsdf.inputs["Emission Strength"].default_value = emit_str
    m.diffuse_color = (*color, 1)
    return m


def build_materials():
    wall = dict(r="T_PaintedConcrete_R", n="T_PaintedConcrete_N")
    awn = dict(r="T_AwningTin_R", n="T_AwningTin_N")
    return {
        "peach": make_mat("M_PaintedConcrete_Peach", (0.8, 0.6, 0.49), bc="T_PaintedConcrete_Peach_BC", **wall),
        "cream": make_mat("M_PaintedConcrete_Cream", (0.85, 0.81, 0.69), bc="T_PaintedConcrete_Cream_BC", **wall),
        "grey": make_mat("M_Plaster_Grey", (0.58, 0.57, 0.54), bc="T_PaintedConcrete_Grey_BC", **wall),
        "roof": make_mat("M_RoofConcrete", (0.52, 0.51, 0.48), bc="T_RoofConcrete_BC", **wall),
        "shutter": make_mat("M_ShutterMetal", (0.56, 0.58, 0.58), metal=0.6, bc="T_ShutterMetal_BC",
                            r="T_ShutterMetal_R", n="T_ShutterMetal_N"),
        "awn_blue": make_mat("M_AwningTin_Blue", (0.16, 0.33, 0.55), bc="T_AwningTin_Blue_BC", **awn),
        "awn_green": make_mat("M_AwningTin_Green", (0.2, 0.42, 0.28), bc="T_AwningTin_Green_BC", **awn),
        "awn_red": make_mat("M_AwningTin_Red", (0.62, 0.17, 0.12), bc="T_AwningTin_Red_BC", **awn),
        "goods": make_mat("M_ShopGoods", (0.5, 0.3, 0.2), 0.7, bc="T_ShopGoods_BC"),
        "glass": make_mat("M_WindowGlass", (0.045, 0.06, 0.07), 0.06),
        "alu": make_mat("M_AluminiumFrame", (0.62, 0.62, 0.64), 0.4, 1.0),
        "rail": make_mat("M_RailingPaintedSteel", (0.05, 0.11, 0.09), 0.45),
        "steel": make_mat("M_GateSteel", (0.11, 0.11, 0.12), 0.5, 0.6),
        "wood": make_mat("M_DoorWood", (0.27, 0.15, 0.08), 0.65),
        "interior": make_mat("M_ShopInterior", (0.72, 0.70, 0.64), 0.85),
        "dark": make_mat("M_InteriorDark", (0.03, 0.03, 0.03), 0.9),
        "tube": make_mat("M_TubeLight", (1, 1, 0.95), 0.3, emit=(1, 0.98, 0.92), emit_str=6.0),
        "tank": make_mat("M_WaterTank_BlackPlastic", (0.025, 0.025, 0.025), 0.5),
        "ac": make_mat("M_ACUnit_Plastic", (0.78, 0.78, 0.74), 0.55),
        "pvc": make_mat("M_Pipe_PVC", (0.45, 0.45, 0.43), 0.5),
        "sign_yellow": make_mat("M_ShopSign_Yellow", (0.92, 0.72, 0.08), 0.5),
        "sign_red": make_mat("M_ShopSign_Red", (0.72, 0.07, 0.05), 0.5),
        "sign_blue": make_mat("M_ShopSign_Blue", (0.07, 0.22, 0.58), 0.5),
        "sign_green": make_mat("M_ShopSign_Green", (0.08, 0.42, 0.18), 0.5),
        "sign_white": make_mat("M_ShopSign_White", (0.88, 0.87, 0.82), 0.5),
    }


# ---------------------------------------------------------------- mesh builder
class MB:
    """Collects quads/ngons with material keys; builds a mesh with box-projected UVs."""

    def __init__(self):
        self.v, self.f, self.fm, self.keys = [], [], [], []
        self.off = Vector((0, 0, 0))

    def face(self, pts, key):
        i = len(self.v)
        self.v.extend([tuple(Vector(p) + self.off) for p in pts])
        self.f.append(tuple(range(i, i + len(pts))))
        if key not in self.keys:
            self.keys.append(key)
        self.fm.append(self.keys.index(key))

    def box(self, x0, y0, z0, x1, y1, z1, key, skip=()):
        c = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
             (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
        F = {"-z": (0, 3, 2, 1), "+z": (4, 5, 6, 7), "-y": (0, 1, 5, 4),
             "+y": (2, 3, 7, 6), "-x": (3, 0, 4, 7), "+x": (1, 2, 6, 5)}
        for k, idx in F.items():
            if k not in skip:
                self.face([c[i] for i in idx], key)

    def cyl(self, p0, p1, r, seg, key, caps=True):
        p0, p1 = Vector(p0), Vector(p1)
        ax = (p1 - p0).normalized()
        t = ax.orthogonal().normalized()
        b = ax.cross(t)
        ring = lambda p: [p + (t * math.cos(2 * math.pi * k / seg) + b * math.sin(2 * math.pi * k / seg)) * r
                          for k in range(seg)]
        r0, r1 = ring(p0), ring(p1)
        for k in range(seg):
            k2 = (k + 1) % seg
            self.face([r0[k], r0[k2], r1[k2], r1[k]], key)
        if caps:
            self.face(r0[::-1], key)
            self.face(r1, key)

    def revolve(self, profile, seg, key, c=(0, 0, 0)):
        c = Vector(c)
        rings = []
        for r, z in profile:
            if r < 1e-6:
                rings.append([c + Vector((0, 0, z))] * seg)
            else:
                rings.append([c + Vector((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), z))
                              for k in range(seg)])
        for a, b in zip(rings, rings[1:]):
            for k in range(seg):
                k2 = (k + 1) % seg
                pts = [a[k], a[k2], b[k2], b[k]]
                uniq = []
                for p in pts:
                    if not any((p - q).length < 1e-7 for q in uniq):
                        uniq.append(p)
                if len(uniq) >= 3:
                    self.face(uniq, key)

    def build(self, name, M, tile=None):
        me = bpy.data.meshes.get(name)
        if me:
            bpy.data.meshes.remove(me)
        me = bpy.data.meshes.new(name)
        me.from_pydata(self.v, [], self.f)
        for k in self.keys:
            me.materials.append(M[k])
        me.polygons.foreach_set("material_index", self.fm)
        me.update()
        box_uv(me, lambda poly: TILE.get(self.keys[poly.material_index], 1.0))
        bm = bmesh.new(); bm.from_mesh(me)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
        bm.to_mesh(me); bm.free()
        finish_normals(me)
        return me


def box_uv(me, tile_fn, world=False, only=None):
    uv = me.uv_layers.get("UVMap") or me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        if only is not None and not only(poly):
            continue
        n = poly.normal
        s = tile_fn(poly)
        ax, ay, az = abs(n.x), abs(n.y), abs(n.z)
        for li in poly.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            if az >= ax and az >= ay:
                u, v = co.x, (co.y if n.z > 0 else -co.y)
            elif ax >= ay:
                u, v = (co.y if n.x > 0 else -co.y), co.z
            else:
                u, v = (-co.x if n.y > 0 else co.x), co.z
            uv.data[li].uv = (u / s, v / s)


def finish_normals(me):
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    try:
        me.set_sharp_from_angle(angle=math.radians(30))
    except Exception:
        me.polygons.foreach_set("use_smooth", [False] * len(me.polygons))
    me.update()


# ------------------------------------------------------------ module helpers
def wall_panel(mb, x0, x1, z0, z1, t, openings, key):
    """Flat wall slab, outer face at y=0 (exterior -Y), inner face at y=t, with
    rectangular openings (ox0, oz0, ox1, oz1) and reveal faces. No end caps."""
    xs = sorted({x0, x1, *[o[0] for o in openings], *[o[2] for o in openings]})
    zs = sorted({z0, z1, *[o[1] for o in openings], *[o[3] for o in openings]})
    for i in range(len(xs) - 1):
        for j in range(len(zs) - 1):
            cx, cz = (xs[i] + xs[i + 1]) / 2, (zs[j] + zs[j + 1]) / 2
            if any(o[0] < cx < o[2] and o[1] < cz < o[3] for o in openings):
                continue
            a, b, c, d = xs[i], xs[i + 1], zs[j], zs[j + 1]
            mb.face([(a, 0, c), (b, 0, c), (b, 0, d), (a, 0, d)], key)
            mb.face([(b, t, c), (a, t, c), (a, t, d), (b, t, d)], key)
    for ox0, oz0, ox1, oz1 in openings:
        mb.face([(ox0, 0, oz0), (ox1, 0, oz0), (ox1, t, oz0), (ox0, t, oz0)], key)
        mb.face([(ox0, 0, oz1), (ox0, t, oz1), (ox1, t, oz1), (ox1, 0, oz1)], key)
        mb.face([(ox0, 0, oz0), (ox0, t, oz0), (ox0, t, oz1), (ox0, 0, oz1)], key)
        mb.face([(ox1, t, oz0), (ox1, 0, oz0), (ox1, 0, oz1), (ox1, t, oz1)], key)


def inner_room(mb, x0, x1, y0, y1, z0, z1, back, side, floor, ceil):
    mb.face([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], back)
    mb.face([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], floor)
    mb.face([(x0, y0, z1), (x0, y1, z1), (x1, y1, z1), (x1, y0, z1)], ceil)
    mb.face([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], side)
    mb.face([(x1, y1, z0), (x1, y0, z0), (x1, y0, z1), (x1, y1, z1)], side)


def window_insert(mb, ox0, oz0, ox1, oz1, door=False, mullion=True):
    f = 0.06
    gz0 = oz0 if door else oz0 + f
    mb.box(ox0, 0.05, oz0, ox0 + f, 0.11, oz1, "alu", skip=("-z", "+z", "+y"))
    mb.box(ox1 - f, 0.05, oz0, ox1, 0.11, oz1, "alu", skip=("-z", "+z", "+y"))
    mb.box(ox0 + f, 0.05, oz1 - f, ox1 - f, 0.11, oz1, "alu", skip=("-x", "+x", "+y"))
    if not door:
        mb.box(ox0 + f, 0.05, oz0, ox1 - f, 0.11, oz0 + f, "alu", skip=("-x", "+x", "+y"))
    if mullion:
        cx = (ox0 + ox1) / 2
        mb.box(cx - 0.025, 0.05, gz0, cx + 0.025, 0.08, oz1 - f, "alu", skip=("-z", "+z", "+y"))
    if door:  # timber lower panel, glazed upper
        mb.face([(ox0 + f, 0.085, 0), (ox1 - f, 0.085, 0), (ox1 - f, 0.085, 0.95), (ox0 + f, 0.085, 0.95)], "wood")
        gz0 = 0.95
    mb.face([(ox0 + f, 0.08, gz0), (ox1 - f, 0.08, gz0), (ox1 - f, 0.08, oz1 - f), (ox0 + f, 0.08, oz1 - f)], "glass")


def sill_and_chajja(mb, ox0, oz0, ox1, oz1, chajja=True):
    mb.box(ox0 - 0.06, -0.06, oz0 - 0.05, ox1 + 0.06, 0.0, oz0, "cream", skip=("+y",))
    if chajja:  # the classic Indian concrete sunshade over the window
        mb.box(ox0 - 0.3, -0.6, oz1 + 0.06, ox1 + 0.3, 0.0, oz1 + 0.14, "cream", skip=("+y",))


def railing(mb, segs, h=1.0, key="rail", spacing=0.12):
    for (ax, ay), (bx, by) in segs:
        x0, x1, y0, y1 = min(ax, bx), max(ax, bx), min(ay, by), max(ay, by)
        mb.box(x0 - 0.025, y0 - 0.025, h - 0.05, x1 + 0.025, y1 + 0.025, h, key)
        mb.box(x0 - 0.01, y0 - 0.01, 0.08, x1 + 0.01, y1 + 0.01, 0.11, key)
        L = max(x1 - x0, y1 - y0)
        n = int(L / spacing)
        for i in range(1, n):
            px = ax + (bx - ax) * i / n
            py = ay + (by - ay) * i / n
            mb.box(px - 0.009, py - 0.009, 0, px + 0.009, py + 0.009, h - 0.05, key, skip=("-z", "+z"))
        for px, py in ((ax, ay), (bx, by)):
            mb.box(px - 0.03, py - 0.03, 0, px + 0.03, py + 0.03, h - 0.05, key, skip=("-z", "+z"))


def corr_sheet(mb, x0, x1, back, front, period, amp, thick, key):
    """Corrugated sheet spanning x0..x1, sloping from back(y,z) to front(y,z)."""
    by, bz = back
    fy, fz = front
    d = Vector((0, fy - by, fz - bz)).normalized()
    n = Vector((0, d.z, -d.y))
    if n.z < 0:
        n = -n
    N = int(round((x1 - x0) / period)) * 4
    top_b, top_f, bot_b, bot_f = [], [], [], []
    for i in range(N + 1):
        x = x0 + (x1 - x0) * i / N
        h = amp * math.sin(2 * math.pi * i / 4)
        top_b.append(Vector((x, by, bz)) + n * h)
        top_f.append(Vector((x, fy, fz)) + n * h)
        bot_b.append(Vector((x, by, bz)) + n * (h - thick))
        bot_f.append(Vector((x, fy, fz)) + n * (h - thick))
    for i in range(N):
        mb.face([top_b[i], top_f[i], top_f[i + 1], top_b[i + 1]], key)
        mb.face([bot_b[i], bot_b[i + 1], bot_f[i + 1], bot_f[i]], key)
        mb.face([top_f[i], bot_f[i], bot_f[i + 1], top_f[i + 1]], key)


# ------------------------------------------------------------------ kit pieces
WIN = (1.1, 0.9, 2.9, 2.3)


def kit_wall_window():
    mb = MB()
    wall_panel(mb, 0, MW, 0, FH, T, [WIN], "peach")
    window_insert(mb, *WIN)
    sill_and_chajja(mb, *WIN)
    return mb


def kit_wall_balcony():
    mb = MB()
    win, door = (0.7, 0.9, 1.7, 2.3), (2.1, 0.0, 3.2, 2.3)
    wall_panel(mb, 0, MW, 0, FH, T, [win, door], "peach")
    window_insert(mb, *win)
    sill_and_chajja(mb, *win, chajja=False)
    window_insert(mb, *door, door=True, mullion=True)
    mb.box(0.5, -1.0, -0.15, 3.5, 0.0, 0.0, "cream", skip=("+y",))          # balcony slab
    mb.box(0.5, -1.0, 0.0, 3.5, -0.9, 0.12, "cream", skip=("-z",))          # upstand kerb
    railing(mb, [((0.55, -0.02), (0.55, -0.95)), ((0.55, -0.95), (3.45, -0.95)), ((3.45, -0.95), (3.45, -0.02))])
    return mb


def kit_wall_vent(ground=False):
    mb = MB()
    vent = (2.6, 1.9, 3.2, 2.35)
    wall_panel(mb, 0, MW, 0, FH, T, [vent], "peach")
    window_insert(mb, *vent, mullion=False)
    sill_and_chajja(mb, *vent, chajja=False)
    mb.box(2.45, -0.35, 2.4, 3.35, 0.0, 2.46, "cream", skip=("+y",))       # small hood
    if ground:
        mb.box(0, -0.06, 0, MW, 0.0, 0.45, "grey", skip=("+y", "-z"))      # plinth
    return mb


def kit_entrance():
    mb = MB()
    op = (1.3, 0.0, 2.7, 2.4)
    wall_panel(mb, 0, MW, 0, FH, T, [op], "peach")
    inner_room(mb, 1.3, 2.7, T, 2.2, 0.0, 2.4, "dark", "grey", "grey", "dark")
    mb.box(0, -0.06, 0, 1.3, 0.0, 0.45, "grey", skip=("+y", "-z"))
    mb.box(2.7, -0.06, 0, MW, 0.0, 0.45, "grey", skip=("+y", "-z"))
    mb.box(1.1, -0.5, 0.0, 2.9, 0.0, 0.15, "grey", skip=("+y", "-z"))      # step
    mb.box(1.0, -0.9, 2.5, 3.0, 0.0, 2.6, "cream", skip=("+y",))           # canopy
    # collapsible steel gate
    for i in range(14):
        x = 1.36 + i * 0.1
        mb.box(x - 0.012, 0.04, 0.02, x + 0.012, 0.065, 2.36, "steel", skip=("-z", "+z"))
    for z in (0.05, 1.2, 2.33):
        mb.box(1.3, 0.035, z, 2.7, 0.07, z + 0.04, "steel", skip=("-x", "+x"))
    return mb


def kit_shop(state):
    mb = MB()
    op = (0.5, 0.15, 3.5, 2.6)
    wall_panel(mb, 0, MW, 0, FH, T, [op], "cream")
    mb.box(0, -0.6, 0, MW, 0.0, 0.15, "grey", skip=("+y", "-z"))            # shop plinth / step
    inner_room(mb, 0.5, 3.5, T, 1.6, 0.15, 2.6, "goods", "goods", "grey", "interior")
    mb.box(1.2, 1.0, 2.53, 2.8, 1.06, 2.58, "tube", skip=("+z",))          # tube light
    mb.box(0.7, 0.35, 0.15, 3.3, 0.8, 1.0, "wood", skip=("-z",))           # counter
    mb.box(0.45, -0.28, 2.38, 3.55, 0.0, 2.62, "shutter", skip=("+y",))    # shutter box
    for gx in (0.45, 3.45):                                                # shutter guides
        mb.box(gx, -0.08, 0.15, gx + 0.1, 0.0, 2.38, "shutter", skip=("+y", "-z", "+z"))
    if state in ("closed", "half"):
        z0 = 0.15 if state == "closed" else 1.45
        mb.face([(0.55, -0.05, z0), (3.45, -0.05, z0), (3.45, -0.05, 2.38), (0.55, -0.05, 2.38)], "shutter")
        mb.box(0.55, -0.07, z0, 3.45, -0.03, z0 + 0.05, "shutter", skip=("+y",))  # bottom bar
    return mb


def kit_sign(key):
    mb = MB()
    mb.box(0.2, -0.18, 2.66, 3.8, 0.0, 3.28, key, skip=("+y",))
    return mb


def kit_awning(key):
    mb = MB()
    corr_sheet(mb, 0.1, 3.9, (-0.28, 2.64), (-1.55, 2.36), 0.2, 0.018, 0.012, key)
    mb.box(0.1, -0.32, 2.6, 3.9, -0.26, 2.66, "steel")                    # wall batten
    for x in (0.25, 3.75):                                                 # tie rods
        mb.cyl((x, -0.02, 1.95), (x, -1.48, 2.34), 0.012, 6, "steel", caps=False)
    return mb


def kit_band():
    mb = MB()
    mb.box(0, -0.08, -0.10, MW, 0.15, 0.15, "cream", skip=("+y", "-x", "+x"))
    return mb


def kit_parapet():
    mb = MB()
    mb.box(0, 0, 0, MW, T, 1.0, "peach", skip=("-z", "-x", "+x", "+z"))
    mb.box(0, -0.05, 1.0, MW, T + 0.05, 1.07, "cream", skip=("-x", "+x"))
    return mb


def kit_pilaster(h, cap=False):
    mb = MB()
    mb.box(-0.3, -0.3, 0, 0.3, 0.3, h, "cream", skip=("-z",) if cap else ("-z", "+z"))
    return mb


def kit_tank():
    mb = MB()
    prof = [(0, 0), (0.50, 0), (0.56, 0.05)]
    for z in (0.24, 0.50, 0.76, 1.00):
        prof += [(0.56, z - 0.04), (0.585, z - 0.015), (0.585, z + 0.015), (0.56, z + 0.04)]
    prof += [(0.56, 1.12), (0.50, 1.24), (0.36, 1.31), (0.24, 1.33), (0.24, 1.41), (0.21, 1.43), (0, 1.44)]
    mb.revolve(prof, 20, "tank")
    mb.cyl((0.0, -0.5, 0.15), (0.0, -0.75, 0.15), 0.025, 8, "pvc")         # outlet
    mb.cyl((0.0, -0.75, 0.15), (0.0, -0.75, -0.3), 0.025, 8, "pvc")
    return mb


def kit_ac():
    mb = MB()
    mb.box(-0.4, -0.33, 0, 0.4, -0.05, 0.55, "ac")
    mb.cyl((0.12, -0.33, 0.275), (0.12, -0.335, 0.275), 0.2, 16, "steel", caps=True)  # fan grille
    for x in (-0.3, 0.27):
        mb.box(x, -0.36, -0.04, x + 0.03, 0.0, 0.0, "steel")
        mb.box(x, -0.03, -0.3, x + 0.03, 0.0, -0.04, "steel", skip=("+y",))
    return mb


def roof_and_mumty():
    """Roof slab, stair headroom (mumty), tank platform, ladder - one-off piece."""
    mb = MB()
    mb.face([(-HW, -HD, ROOF), (HW, -HD, ROOF), (HW, HD, ROOF), (-HW, HD, ROOF)], "roof")
    # mumty 4.4 x 5.2 x 2.8
    mx0, mx1, my0, my1, mh = -2.2, 2.2, 2.3, 7.5, 2.8
    mb.off = Vector((mx0, my0, ROOF))
    wall_panel(mb, 0, mx1 - mx0, 0, mh, 0.2, [(1.6, 0.0, 2.6, 2.2)], "grey")
    mb.face([(1.6, 0.1, 0), (2.6, 0.1, 0), (2.6, 0.1, 2.2), (1.6, 0.1, 2.2)], "wood")
    mb.box(1.3, -0.6, 2.3, 2.9, 0.0, 2.38, "cream", skip=("+y",))
    mb.off = Vector((0, 0, 0))
    mb.box(mx0, my0 + 0.2, ROOF, mx1, my1, ROOF + mh, "grey", skip=("-y", "-z", "+z"))
    mb.box(mx0 - 0.2, my0 - 0.2, ROOF + mh, mx1 + 0.2, my1 + 0.1, ROOF + mh + 0.15, "cream")
    # steel ladder on the mumty side
    lx = mx1 + 0.25
    for y in (3.2, 3.65):
        mb.box(lx - 0.02, y - 0.02, ROOF, lx + 0.02, y + 0.02, ROOF + mh + 0.9, "steel", skip=("-z",))
    z = ROOF + 0.3
    while z < ROOF + mh + 0.8:
        mb.cyl((lx, 3.2, z), (lx, 3.65, z), 0.012, 6, "steel", caps=False)
        z += 0.3
    # second tank platform on the main roof
    mb.box(4.9, -6.6, ROOF, 8.5, -4.8, ROOF + 0.45, "grey", skip=("-z",))
    return mb


def drain_pipes():
    mb = MB()
    for x, y in ((-HW - 0.14, HD - 0.9), (HW + 0.14, HD - 0.9), (-2.0, HD + 0.14), (2.0, HD + 0.14)):
        mb.cyl((x, y, 0.05), (x, y, ROOF + 0.35), 0.055, 10, "pvc")
        for z in range(1, NF + 1):                                         # clamps at each floor
            mb.cyl((x, y, z * FH - 0.6), (x, y, z * FH - 0.55), 0.07, 10, "steel")
    return mb


# --------------------------------------------------------------- assembly
def facade_frames():
    """(side, index, matrix of module origin at z=0) for every 4 m facade slot."""
    out = []
    rot = lambda a: Matrix.Rotation(math.radians(a), 4, "Z")
    for i in range(5):
        out.append(("front", i, Matrix.Translation((-HW + MW * i, -HD, 0)) @ rot(0)))
        out.append(("back", i, Matrix.Translation((HW - MW * i, HD, 0)) @ rot(180)))
    for i in range(4):
        out.append(("left", i, Matrix.Translation((-HW, HD - MW * i, 0)) @ rot(-90)))
        out.append(("right", i, Matrix.Translation((HW, -HD + MW * i, 0)) @ rot(90)))
    return out


PATTERN = {  # upper floors
    "front": ["balcony", "window", "balcony", "window", "balcony"],
    "back": ["window", "vent", "window", "vent", "window"],
    "left": ["window", "vent", "vent", "window"],
    "right": ["window", "vent", "vent", "window"],
}
SHOPS = [("open", "sign_yellow", "awn_blue"), ("half", "sign_red", "awn_green"),
         ("open", "sign_blue", "awn_red"), ("closed", "sign_green", "awn_blue"),
         ("open", "sign_white", "awn_green")]


def get_coll(name, parent):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if c.name not in parent.children:
        parent.children.link(c)
    return c


def reset_scene():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for c in list(bpy.data.collections):
        bpy.data.collections.remove(c)
    for blk in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights, bpy.data.worlds):
        for b in list(blk):
            if b.users == 0:
                blk.remove(b)


def build():
    reset_scene()
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    sc.unit_settings.scale_length = 1.0
    M = build_materials()

    kit = {
        "window": kit_wall_window().build("SM_Kit_Wall_Window", M),
        "balcony": kit_wall_balcony().build("SM_Kit_Wall_Balcony", M),
        "vent": kit_wall_vent().build("SM_Kit_Wall_Vent", M),
        "vent_gf": kit_wall_vent(True).build("SM_Kit_Wall_Vent_GF", M),
        "entrance": kit_entrance().build("SM_Kit_Wall_Entrance_GF", M),
        "shop_open": kit_shop("open").build("SM_Kit_Shop_Open", M),
        "shop_half": kit_shop("half").build("SM_Kit_Shop_HalfShutter", M),
        "shop_closed": kit_shop("closed").build("SM_Kit_Shop_Closed", M),
        "band": kit_band().build("SM_Kit_FloorBand", M),
        "parapet": kit_parapet().build("SM_Kit_Parapet", M),
        "pilaster": kit_pilaster(FH).build("SM_Kit_CornerPilaster", M),
        "pilaster_cap": kit_pilaster(1.15, cap=True).build("SM_Kit_CornerPilaster_Roof", M),
        "tank": kit_tank().build("SM_Kit_Prop_WaterTank1000L", M),
        "ac": kit_ac().build("SM_Kit_Prop_ACUnit", M),
        "roof": roof_and_mumty().build("SM_Kit_Roof_Mumty", M),
        "pipes": drain_pipes().build("SM_Kit_DrainPipes", M),
    }
    for s in ("sign_yellow", "sign_red", "sign_blue", "sign_green", "sign_white"):
        kit[s] = kit_sign(s).build("SM_Kit_ShopSign_" + s.split("_")[1].title(), M)
    for a in ("awn_blue", "awn_green", "awn_red"):
        kit[a] = kit_awning(a).build("SM_Kit_Awning_" + a.split("_")[1].title(), M)

    top = get_coll("SagarNagar_ApartmentA", sc.collection)
    inst_c = get_coll("Modular_Instances", top)
    count = {}

    def inst(key, mat):
        count[key] = count.get(key, 0) + 1
        ob = bpy.data.objects.new(f"{kit[key].name}.{count[key]:03d}", kit[key])
        ob.matrix_world = mat
        inst_c.objects.link(ob)
        return ob

    up = lambda z: Matrix.Translation((0, 0, z))
    import random
    rnd = random.Random(3)
    for side, i, Mx in facade_frames():
        for f in range(NF):
            Mf = up(f * FH) @ Mx
            if f == 0:
                if side == "front":
                    state, sign, awn = SHOPS[i]
                    inst("shop_" + state, Mf); inst(sign, Mf); inst(awn, Mf)
                elif side == "right" and i == 0:
                    inst("entrance", Mf)
                else:
                    inst("vent_gf", Mf)
            else:
                kind = PATTERN[side][i]
                inst(kind, Mf)
                if kind == "window" and side != "front" and rnd.random() < 0.45:
                    inst("ac", Mf @ Matrix.Translation((2.0, 0, 0.22)))
            inst("band", up((f + 1) * FH) @ Mx)
        inst("parapet", up(ROOF) @ Mx)
    for cx, cy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        for f in range(NF):
            inst("pilaster", Matrix.Translation((cx * (HW - 0.2), cy * (HD - 0.2), f * FH)))
        inst("pilaster_cap", Matrix.Translation((cx * (HW - 0.2), cy * (HD - 0.2), ROOF)))
    inst("roof", Matrix())
    inst("pipes", Matrix())
    for x in (-1.35, 0.0, 1.35):
        inst("tank", Matrix.Translation((x, 4.9, ROOF + 2.95)) @ Matrix.Rotation(math.radians(rnd.uniform(0, 360)), 4, "Z"))
    for x in (5.8, 7.6):
        inst("tank", Matrix.Translation((x, -5.7, ROOF + 0.45)) @ Matrix.Rotation(math.radians(rnd.uniform(0, 360)), 4, "Z"))

    merged = merge_instances(inst_c, top, M)
    make_collision(top)
    inst_c.hide_viewport = True
    inst_c.hide_render = True
    return merged


def merge_instances(src, top, M):
    out_c = get_coll("Export_Merged", top)
    mats = []
    bm = bmesh.new()
    for ob in src.objects:
        tmp = ob.data.copy()
        tmp.transform(ob.matrix_world)
        remap = []
        for m in tmp.materials:
            if m not in mats:
                mats.append(m)
            remap.append(mats.index(m))
        idx = [0] * len(tmp.polygons)
        tmp.polygons.foreach_get("material_index", idx)
        tmp.polygons.foreach_set("material_index", [remap[i] for i in idx])
        bm.from_mesh(tmp)  # keep tmp.materials: clearing them resets material_index to 0
        bpy.data.meshes.remove(tmp)
    me = bpy.data.meshes.get(ASSET)
    if me:
        bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(ASSET)
    bm.to_mesh(me); bm.free()
    for m in mats:
        me.materials.append(m)
    me.update()
    # world-space UVs on the painted-concrete surfaces: continuous across modules
    wall_names = {M[k].name for k in WALL_KEYS}
    box_uv(me, lambda p: WORLD_TILE, only=lambda p: me.materials[p.material_index].name in wall_names)
    finish_normals(me)
    ob = bpy.data.objects.new(ASSET, me)
    out_c.objects.link(ob)
    return ob


def make_collision(top):
    col_c = get_coll("Collision_UCX", top)
    boxes = [(-HW - 0.1, -HD - 0.1, 0, HW + 0.1, HD + 0.1, ROOF + 1.07),
             (-2.4, 2.1, ROOF, 2.4, 7.6, ROOF + 2.95),
             (-HW, -HD - 0.6, 0, HW, -HD, 0.15)]
    for i, b in enumerate(boxes):
        mb = MB()
        mb.box(*b, "c")
        me = bpy.data.meshes.new(f"UCX_{ASSET}_{i:02d}")
        me.from_pydata(mb.v, [], mb.f)
        bmw = bmesh.new(); bmw.from_mesh(me)
        bmesh.ops.remove_doubles(bmw, verts=bmw.verts, dist=1e-4)
        bmw.to_mesh(me); bmw.free()
        ob = bpy.data.objects.new(me.name, me)
        ob.display_type = "WIRE"
        ob.hide_render = True
        col_c.objects.link(ob)
    col_c.hide_viewport = True


if __name__ == "__main__":
    ob = build()
    me = ob.data
    print("merged:", ob.name, "verts", len(me.vertices), "faces", len(me.polygons),
          "tris", sum(len(p.vertices) - 2 for p in me.polygons), "mats", len(me.materials))
    print("dims", tuple(round(v, 2) for v in ob.dimensions))
