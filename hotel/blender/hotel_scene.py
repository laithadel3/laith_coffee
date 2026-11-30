"""MARSA hotel: tower by the sea at sunset + one sea-view suite (living, bedroom, bath).

Usage (Blender 5.x as a Python module, `pip install bpy`):
  python hotel_scene.py -- --assets DIR --out DIR --mode hero|stills|anim|save
         [--res 1280x720] [--samples 16] [--frames 0,30,60] [--start 0 --end 199]

hero   -> hero.png (tower) + floors.json (each floor's outline projected into the hero image)
stills -> chosen frames of the camera path, for checking composition
anim   -> f_0000.jpg ... f_0199.jpg (frames 0-55 fly-in, 55-199 suite tour)
save   -> hotel.blend, to open and edit the scene in Blender
"""
import argparse
import json
import math
import os
import random
import sys

import bpy  # noqa: E402  (must come before bmesh/mathutils)
import bmesh
from mathutils import Matrix, Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--assets", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--mode", default="stills")
ap.add_argument("--res", default="960x540")
ap.add_argument("--samples", type=int, default=16)
ap.add_argument("--frames", default="0")
ap.add_argument("--start", type=int, default=0)
ap.add_argument("--end", type=int, default=199)
ap.add_argument("--camera", default="tour")
ap.add_argument("--hdri", default="kloppenheim_06_puresky")
ap.add_argument("--sunrot", type=float, default=-85.3)
ap.add_argument("--exposure", type=float, default=-0.3)
ap.add_argument("--tag", default="")
ARGS = ap.parse_args(argv)
A = ARGS.assets
os.makedirs(ARGS.out, exist_ok=True)

random.seed(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---------------------------------------------------------------- constants
FLOORS = 22
PODIUM_H = 5.0
FLOOR_H = 3.5
SLAB_T = 0.4
CLEAR_H = FLOOR_H - SLAB_T          # 3.1 m glass height
SUITE_I = 11                         # floor index of the suite -> "floor 12"
GA, GB, GN = 18.0, 10.0, 5.0         # glass line superellipse
N_PTS = 256


def floor_z(i):
    """Top of slab i (finished floor level of floor i)."""
    return PODIUM_H + i * FLOOR_H


ZF = floor_z(SUITE_I)
ZC = ZF + 3.0                        # suite ceiling


# ---------------------------------------------------------------- materials
def principled(name, color=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, ior=1.45,
               emit=None, strength=0.0, coat=0.0, sheen=0.0, transmission=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    p.inputs["IOR"].default_value = ior
    p.inputs["Coat Weight"].default_value = coat
    p.inputs["Sheen Weight"].default_value = sheen
    p.inputs["Transmission Weight"].default_value = transmission
    if emit:
        p.inputs["Emission Color"].default_value = (*emit, 1)
        p.inputs["Emission Strength"].default_value = strength
    return m


def textured(name, tex, scale=1.0, tint=None, rough_mul=1.0, normal=0.6, extra=None,
             gray=False):
    """PBR material from Poly Haven maps (Diffuse / nor_gl / Rough)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale)
    # box-projected world coordinates so tiling is uniform regardless of object size
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    nt.links.new(geo.outputs["Position"], mp.inputs["Vector"])
    d = os.path.join(A, "textures", tex)

    def img(fname, noncolor):
        n = nt.nodes.new("ShaderNodeTexImage")
        n.image = bpy.data.images.load(os.path.join(d, fname), check_existing=True)
        if noncolor:
            n.image.colorspace_settings.name = "Non-Color"
        n.projection = "BOX"
        n.projection_blend = 0.2
        nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
        return n

    dif = img("Diffuse.jpg", False)
    col = dif.outputs["Color"]
    if gray:
        bw = nt.nodes.new("ShaderNodeRGBToBW")
        nt.links.new(col, bw.inputs["Color"])
        lift = nt.nodes.new("ShaderNodeMath")
        lift.operation = "MULTIPLY_ADD"
        lift.inputs[1].default_value = 1.1
        lift.inputs[2].default_value = 0.35
        nt.links.new(bw.outputs["Val"], lift.inputs[0])
        col = lift.outputs[0]
    if tint:
        mix = nt.nodes.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        mix.blend_type = "MULTIPLY"
        mix.inputs["Factor"].default_value = 1.0
        nt.links.new(col, mix.inputs["A"])
        mix.inputs["B"].default_value = (*tint, 1)
        col = mix.outputs["Result"]
    nt.links.new(col, p.inputs["Base Color"])
    r = img("Rough.jpg", True)
    if rough_mul != 1.0:
        mm = nt.nodes.new("ShaderNodeMath")
        mm.operation = "MULTIPLY"
        mm.inputs[1].default_value = rough_mul
        nt.links.new(r.outputs["Color"], mm.inputs[0])
        nt.links.new(mm.outputs[0], p.inputs["Roughness"])
    else:
        nt.links.new(r.outputs["Color"], p.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap")
    nm.inputs["Strength"].default_value = normal
    nt.links.new(img("nor_gl.jpg", True).outputs["Color"], nm.inputs["Color"])
    nt.links.new(nm.outputs["Normal"], p.inputs["Normal"])
    if extra:
        for k, v in extra.items():
            p.inputs[k].default_value = v
    return m


def thin_glass(name, tint=(0.85, 0.9, 0.92), refl_min=0.06, rough=0.02):
    """Single-surface architectural glass: transparent + fresnel reflection."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    tr.inputs["Color"].default_value = (*tint, 1)
    gl = nt.nodes.new("ShaderNodeBsdfGlossy")
    gl.inputs["Roughness"].default_value = rough
    gl.inputs["Color"].default_value = (1, 1, 1, 1)
    fr = nt.nodes.new("ShaderNodeFresnel")
    fr.inputs["IOR"].default_value = 1.52
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = refl_min
    nt.links.new(fr.outputs[0], mr.inputs["Value"])
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mr.outputs["Result"], mix.inputs["Fac"])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(gl.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return m


def fake_rooms(name):
    """Behind-the-glass hotel rooms: random lit / dim bays with sheer curtains."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Roughness"].default_value = 0.8
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    add = nt.nodes.new("ShaderNodeVectorMath")
    add.operation = "ADD"
    nt.links.new(geo.outputs["Position"], add.inputs[0])
    sc = nt.nodes.new("ShaderNodeVectorMath")
    sc.operation = "SCALE"
    sc.inputs["Scale"].default_value = 37.0
    nt.links.new(oi.outputs["Random"], sc.inputs[0])
    nt.links.new(sc.outputs[0], add.inputs[1])
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1 / 4.2, 1 / 4.2, 0.0)
    nt.links.new(add.outputs[0], mp.inputs["Vector"])
    vo = nt.nodes.new("ShaderNodeTexVoronoi")
    vo.inputs["Randomness"].default_value = 0.0
    nt.links.new(mp.outputs["Vector"], vo.inputs["Vector"])
    sep = nt.nodes.new("ShaderNodeSeparateColor")
    nt.links.new(vo.outputs["Color"], sep.inputs["Color"])
    lit = nt.nodes.new("ShaderNodeMath")
    lit.operation = "GREATER_THAN"
    lit.inputs[1].default_value = 0.6
    nt.links.new(sep.outputs["Red"], lit.inputs[0])
    var = nt.nodes.new("ShaderNodeMapRange")
    var.inputs["To Min"].default_value = 0.6
    var.inputs["To Max"].default_value = 1.6
    nt.links.new(sep.outputs["Green"], var.inputs["Value"])
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    nt.links.new(lit.outputs[0], mul.inputs[0])
    nt.links.new(var.outputs["Result"], mul.inputs[1])
    s = nt.nodes.new("ShaderNodeMath")
    s.operation = "MULTIPLY"
    s.inputs[1].default_value = 1.0
    nt.links.new(mul.outputs[0], s.inputs[0])
    nt.links.new(s.outputs[0], p.inputs["Emission Strength"])
    p.inputs["Emission Color"].default_value = (1.0, 0.62, 0.32, 1)
    cr = nt.nodes.new("ShaderNodeMapRange")
    cr.inputs["To Min"].default_value = 0.02
    cr.inputs["To Max"].default_value = 0.09
    nt.links.new(sep.outputs["Blue"], cr.inputs["Value"])
    comb = nt.nodes.new("ShaderNodeCombineColor")
    nt.links.new(cr.outputs["Result"], comb.inputs["Red"])
    m2 = nt.nodes.new("ShaderNodeMath")
    m2.operation = "MULTIPLY"
    m2.inputs[1].default_value = 0.88
    nt.links.new(cr.outputs["Result"], m2.inputs[0])
    nt.links.new(m2.outputs[0], comb.inputs["Green"])
    m3 = nt.nodes.new("ShaderNodeMath")
    m3.operation = "MULTIPLY"
    m3.inputs[1].default_value = 0.74
    nt.links.new(cr.outputs["Result"], m3.inputs[0])
    nt.links.new(m3.outputs[0], comb.inputs["Blue"])
    nt.links.new(comb.outputs[0], p.inputs["Base Color"])
    return m


def water_mat(name, color=(0.012, 0.045, 0.06), scale=0.06, bump=0.18, rough=0.03, ripples=0.0):
    m = principled(name, color, rough=rough, ior=1.33)
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    prev = None
    for sc_, st_ in ((scale, bump), (scale * 18, ripples)):
        if st_ <= 0:
            continue
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (sc_, sc_ * 2.2, sc_)
        nt.links.new(geo.outputs["Position"], mp.inputs["Vector"])
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 1.0
        nz.inputs["Detail"].default_value = 8.0
        nz.inputs["Roughness"].default_value = 0.6
        nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = st_
        nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
        if prev is not None:
            nt.links.new(prev.outputs["Normal"], bp.inputs["Normal"])
        prev = bp
    nt.links.new(prev.outputs["Normal"], p.inputs["Normal"])
    return m


M = {}
M["slab"] = principled("slab", (0.86, 0.84, 0.79), rough=0.38)
M["soffit"] = principled("soffit", (0.8, 0.78, 0.74), rough=0.55)
M["glass"] = thin_glass("facade_glass", tint=(0.62, 0.68, 0.7), refl_min=0.05)
M["rail"] = thin_glass("rail_glass", tint=(0.93, 0.96, 0.96), refl_min=0.03)
M["mullion"] = principled("mullion", (0.13, 0.11, 0.09), rough=0.35, metal=0.85)
M["rooms"] = fake_rooms("fake_rooms")
M["sea"] = water_mat("sea", (0.01, 0.035, 0.05), scale=0.12, bump=0.7, rough=0.1, ripples=0.45)
M["pool"] = water_mat("pool", (0.03, 0.32, 0.36), scale=0.5, bump=0.05)
M["deck"] = principled("deck", (0.42, 0.33, 0.25), rough=0.6)
M["stone"] = principled("stone", (0.36, 0.33, 0.3), rough=0.7)
M["lobby"] = principled("lobby", (0.08, 0.06, 0.05), rough=0.6, emit=(1, 0.64, 0.36), strength=1.2)

# interior
M["parquet"] = textured("parquet", "herringbone_parquet", 0.45, tint=(0.95, 0.85, 0.75), rough_mul=0.8)
M["marble"] = textured("marble", "marble_01", 0.35, rough_mul=0.35, normal=0.2,
                       extra={"Coat Weight": 0.3})
M["walnut"] = textured("walnut", "smoked_walnut_veneer", 0.5, rough_mul=0.7, normal=0.3)
M["plaster"] = textured("plaster", "beige_wall_001", 0.35, tint=(1.0, 0.95, 0.88), normal=0.25)
M["ceiling"] = principled("ceiling", (0.82, 0.8, 0.76), rough=0.9)
M["velvet"] = textured("velvet", "velour_velvet", 1.2, tint=(0.52, 0.45, 0.37), normal=0.4,
                       extra={"Sheen Weight": 0.6}, gray=True)
M["velvet_rust"] = textured("velvet_rust", "velour_velvet", 1.2, tint=(0.5, 0.2, 0.1),
                            normal=0.4, extra={"Sheen Weight": 0.6}, gray=True)
M["velvet_teal"] = textured("velvet_teal", "velour_velvet", 1.2, tint=(0.08, 0.22, 0.24),
                            normal=0.4, extra={"Sheen Weight": 0.6}, gray=True)
M["linen"] = textured("linen", "rough_linen", 1.6, tint=(0.86, 0.84, 0.8), normal=0.5,
                      extra={"Sheen Weight": 0.3}, gray=True)
M["linen_sand"] = textured("linen_sand", "rough_linen", 1.6, tint=(0.62, 0.52, 0.4), normal=0.5, gray=True)
M["rug"] = textured("rug", "rough_linen", 0.8, tint=(0.5, 0.44, 0.37), normal=0.8, gray=True)
M["bathwater"] = water_mat("bathwater", (0.3, 0.38, 0.37), scale=2.0, bump=0.02, rough=0.02)
M["sheer"] = principled("sheer", (0.92, 0.88, 0.8), rough=0.9, transmission=0.0)
M["canvas"] = principled("canvas", (0.5, 0.4, 0.3), rough=0.85)
M["brass"] = principled("brass", (0.8, 0.6, 0.32), rough=0.25, metal=1.0)
M["black"] = principled("black_gloss", (0.01, 0.01, 0.012), rough=0.08)
M["porcelain"] = principled("porcelain", (0.93, 0.92, 0.9), rough=0.08, coat=0.5)
M["mirror"] = principled("mirror", (0.95, 0.95, 0.95), rough=0.0, metal=1.0)
M["led"] = principled("led", (1, 1, 1), emit=(1.0, 0.7, 0.42), strength=18.0)
M["led_soft"] = principled("led_soft", (1, 1, 1), emit=(1.0, 0.72, 0.46), strength=6.0)
M["shade"] = principled("lamp_shade", (0.95, 0.88, 0.78), rough=0.8,
                        emit=(1.0, 0.7, 0.45), strength=3.5)
M["dark_wood"] = principled("dark_wood", (0.08, 0.05, 0.035), rough=0.4)


# ---------------------------------------------------------------- geometry helpers
def link(obj):
    scene.collection.objects.link(obj)
    return obj


def mesh_obj(name, bm, mat=None):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = link(bpy.data.objects.new(name, me))
    if mat:
        me.materials.append(mat)
    return o


def superellipse(a, b, n, count=N_PTS):
    pts = []
    for k in range(count):
        t = 2 * math.pi * k / count
        c, s = math.cos(t), math.sin(t)
        x = a * math.copysign(abs(c) ** (2 / n), c)
        y = b * math.copysign(abs(s) ** (2 / n), s)
        pts.append((x, y, t))
    return pts


def normals2d(pts):
    out = []
    n = len(pts)
    for k in range(n):
        x0, y0 = pts[k - 1][0], pts[k - 1][1]
        x1, y1 = pts[(k + 1) % n][0], pts[(k + 1) % n][1]
        tx, ty = x1 - x0, y1 - y0
        ln = math.hypot(tx, ty) or 1
        out.append((ty / ln, -tx / ln))   # outward for CCW loop
    return out


GLASS = superellipse(GA, GB, GN)
GNORM = normals2d(GLASS)


def slab_outline(i):
    out = []
    for (x, y, t), (nx, ny) in zip(GLASS, GNORM):
        d = 2.5 + 1.25 * math.sin(3 * t + 0.42 * i) + 0.3 * math.sin(7 * t - 0.3 * i)
        out.append((x + nx * d, y + ny * d))
    return out


def prism(bm, loop, z0, z1, cap_top=True, cap_bot=True, smooth=True):
    """Extrude a closed 2D loop between z0 and z1 into bm (fan caps)."""
    bot = [bm.verts.new((x, y, z0)) for x, y in loop]
    top = [bm.verts.new((x, y, z1)) for x, y in loop]
    n = len(loop)
    for k in range(n):
        f = bm.faces.new((bot[k], bot[(k + 1) % n], top[(k + 1) % n], top[k]))
        f.smooth = smooth
    cx = sum(p[0] for p in loop) / n
    cy = sum(p[1] for p in loop) / n
    if cap_top:
        c = bm.verts.new((cx, cy, z1))
        for k in range(n):
            bm.faces.new((c, top[k], top[(k + 1) % n]))
    if cap_bot:
        c = bm.verts.new((cx, cy, z0))
        for k in range(n):
            bm.faces.new((c, bot[(k + 1) % n], bot[k]))
    for k in range(n):
        for e in (bm.edges.get((top[k], top[(k + 1) % n])), bm.edges.get((bot[k], bot[(k + 1) % n]))):
            if e:
                e.smooth = False


def rbox(name, size, loc, mat, bevel=0.02, seg=3, rot=(0, 0, 0), parent=None):
    """Rounded box with origin at bottom-center."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, 0.5))
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    for f in bm.faces:
        f.smooth = True
    o = mesh_obj(name, bm, mat)
    if bevel > 0:
        b = o.modifiers.new("bevel", "BEVEL")
        b.width = min(bevel, min(size) * 0.49)
        b.segments = seg
        b.harden_normals = True
        b.limit_method = "NONE"
    o.location = loc
    o.rotation_euler = rot
    if parent:
        o.parent = parent
    return o


def cyl(name, r, h, loc, mat, verts=48, parent=None, r2=None, cap=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=cap, segments=verts, radius1=r, radius2=r2 if r2 is not None else r, depth=h)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, h / 2))
    for f in bm.faces:
        f.smooth = True
    o = mesh_obj(name, bm, mat)
    o.location = loc
    if parent:
        o.parent = parent
    return o


def empty(name, loc=(0, 0, 0), rot_z=0.0):
    e = link(bpy.data.objects.new(name, None))
    e.location = loc
    e.rotation_euler = (0, 0, math.radians(rot_z))
    return e


def area_light(name, loc, size, energy, color=(1.0, 0.75, 0.5), rot=(0, 0, 0), shape="DISK",
               spread=None):
    ld = bpy.data.lights.new(name, "AREA")
    ld.energy = energy
    ld.size = size
    ld.shape = shape
    ld.color = color
    if spread is not None:
        ld.spread = math.radians(spread)
    o = link(bpy.data.objects.new(name, ld))
    o.location = loc
    o.rotation_euler = rot
    return o


def point_light(name, loc, energy, color=(1.0, 0.7, 0.45), radius=0.05):
    ld = bpy.data.lights.new(name, "POINT")
    ld.energy = energy
    ld.color = color
    ld.shadow_soft_size = radius
    o = link(bpy.data.objects.new(name, ld))
    o.location = loc
    return o


_model_cache = {}


def model(asset, loc, rot_z=0.0, scale=1.0, parent=None, emissive=None):
    """Append a Poly Haven model; returns an empty parenting its objects."""
    d = os.path.join(A, "models", asset)
    path = os.path.join(d, f"{asset}_1k.blend")
    before = set(bpy.data.images)
    with bpy.data.libraries.load(path, link=False) as (src, dst):
        dst.objects = [n for n in src.objects]
    for im in set(bpy.data.images) - before:
        fp = im.filepath
        if fp.startswith("//"):
            im.filepath = os.path.join(d, fp[2:])
            im.reload()
    root = empty(f"{asset}_root", loc, rot_z)
    root.scale = (scale, scale, scale)
    if parent:
        root.parent = parent
    for o in dst.objects:
        if o is None:
            continue
        link(o)
        if o.parent is None:
            o.parent = root
        if emissive and o.type == "MESH":
            for slot in o.material_slots:
                if slot.material and emissive[0] in slot.material.name:
                    p = slot.material.node_tree.nodes.get("Principled BSDF")
                    if p:
                        p.inputs["Emission Color"].default_value = (1.0, 0.72, 0.45, 1)
                        p.inputs["Emission Strength"].default_value = emissive[1]
    return root


# ---------------------------------------------------------------- tower
def build_tower():
    # slabs
    bm = bmesh.new()
    for i in range(FLOORS + 1):
        z = floor_z(i)
        prism(bm, slab_outline(i), z - SLAB_T, z)
    mesh_obj("slabs", bm, M["slab"])

    # glass skin (one band per floor) + railings + mullions
    bm = bmesh.new()
    loop = [(x, y) for x, y, _ in GLASS]
    for i in range(FLOORS):
        z = floor_z(i)
        prism(bm, loop, z, z + CLEAR_H, cap_top=False, cap_bot=False)
    mesh_obj("facade_glass", bm, M["glass"])

    bm = bmesh.new()
    for i in range(FLOORS):
        z = floor_z(i)
        rl = []
        for (x, y, t), (nx, ny), (sx, sy) in zip(GLASS, GNORM, slab_outline(i)):
            rl.append((sx - nx * 0.12, sy - ny * 0.12))
        prism(bm, rl, z, z + 1.05, cap_top=False, cap_bot=False)
    mesh_obj("railings", bm, M["rail"])

    # mullions every ~1.5 m of perimeter
    seglen = [math.dist(GLASS[k][:2], GLASS[(k + 1) % N_PTS][:2]) for k in range(N_PTS)]
    per = sum(seglen)
    count = int(per / 1.5)
    step = per / count
    # phase so a mullion-free bay is centred on x=-6 at the front
    targets, acc, k = [], 0.0, 0
    marks = []
    for j in range(count):
        marks.append(j * step)
    pos = []
    acc = 0.0
    k = 0
    for m_ in marks:
        while acc + seglen[k] < m_:
            acc += seglen[k]
            k += 1
        f = (m_ - acc) / seglen[k]
        x0, y0, _ = GLASS[k]
        x1, y1, _ = GLASS[(k + 1) % N_PTS]
        pos.append((x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, GNORM[k]))
    # shift so that front bays are centred on x = -6
    front = [p for p in pos if p[1] < -9.5]
    if front:
        nearest = min(front, key=lambda p: abs(p[0] - (-6.0)))
        dx = (-6.0 - step / 2) - nearest[0]
        pos = [(x + dx if y < -9.5 else x, y, n) for x, y, n in pos]
    bm = bmesh.new()
    for i in range(FLOORS):
        z = floor_z(i)
        for x, y, (nx, ny) in pos:
            ang = math.atan2(ny, nx)
            mat_ = (Matrix.Translation((x, y, z + CLEAR_H / 2)) @ Matrix.Rotation(ang, 4, "Z")
                    @ Matrix.Diagonal((0.14, 0.06, CLEAR_H, 1)))
            bmesh.ops.create_cube(bm, size=1.0, matrix=mat_)
    mesh_obj("mullions", bm, M["mullion"])

    # fake rooms behind the glass on every floor except the suite floor front
    inset = superellipse(GA - 1.4, GB - 1.4, GN)
    il = [(x, y) for x, y, _ in inset]
    for i in range(FLOORS):
        z = floor_z(i)
        bm = bmesh.new()
        if i == SUITE_I:
            back = [(x, max(y, -2.9)) for x, y in il]
            prism(bm, back, z, z + CLEAR_H, smooth=False)
            o = mesh_obj(f"rooms_{i}", bm, M["rooms"])
            for sx in (-1, 1):
                rbox(f"rooms_side_{sx}", (4.8, 5.4, CLEAR_H), (sx * 12.8, -5.9, z), M["rooms"], bevel=0)
            continue
        prism(bm, il, z, z + CLEAR_H)
        mesh_obj(f"rooms_{i}", bm, M["rooms"])

    # roof crown
    top = floor_z(FLOORS)
    bm = bmesh.new()
    crown = superellipse(GA - 3, GB - 3, GN)
    prism(bm, [(x, y) for x, y, _ in crown], top, top + 4.0)
    mesh_obj("crown", bm, M["mullion"])
    bm = bmesh.new()
    canopy = superellipse(GA + 2.5, GB + 2.5, GN)
    prism(bm, [(x, y) for x, y, _ in canopy], top + 4.0, top + 4.6)
    mesh_obj("canopy", bm, M["slab"])

    # podium: lit lobby glass box + deck + pool
    bm = bmesh.new()
    pod = superellipse(GA + 2, GB + 2, GN)
    prism(bm, [(x, y) for x, y, _ in pod], 0.6, PODIUM_H - SLAB_T)
    mesh_obj("lobby", bm, M["lobby"])
    bm = bmesh.new()
    deck = superellipse(48, 34, 4)
    prism(bm, [(x, y) for x, y, _ in deck], -1.0, 0.6)
    mesh_obj("island", bm, M["stone"])
    rbox("pool", (26, 7, 0.05), (0, -21.5, 0.6), M["pool"], bevel=0)
    rbox("pool_edge", (27.2, 8.2, 0.04), (0, -21.5, 0.59), M["deck"], bevel=0)
    for k in range(8):
        rbox(f"lounger_{k}", (0.7, 1.9, 0.35), (-11.5 + k * 3.3, -27.0, 0.6), M["slab"], bevel=0.08)
    rnd = random.Random(5)
    ring = superellipse(42, 28, 4, count=34)
    for k, (x, y, t) in enumerate(ring):
        if -14 < x < 14 and y < 0:
            continue
        sc = rnd.uniform(5.0, 7.5)
        model("potted_plant_02", (x, y, 0.6 - 0.32 * sc), rot_z=rnd.uniform(0, 360), scale=sc)


def build_sea():
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=6000)
    mesh_obj("sea", bm, M["sea"])


# ---------------------------------------------------------------- suite interior
def wall(name, x0, y0, x1, y1, mat, t=0.2, z0=ZF, h=3.0):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    sx = abs(x1 - x0) if abs(x1 - x0) > 0 else t
    sy = abs(y1 - y0) if abs(y1 - y0) > 0 else t
    return rbox(name, (sx, sy, h), (cx, cy, z0), mat, bevel=0)


def sofa(name, loc, rot_z, width=2.8):
    root = empty(name, loc, rot_z)
    d, h = 1.0, 0.78
    rbox("plinth", (width - 0.1, d - 0.1, 0.1), (0, 0, 0.0), M["dark_wood"], bevel=0.01, parent=root)
    rbox("base", (width, d, 0.3), (0, 0, 0.1), M["velvet"], bevel=0.05, seg=4, parent=root)
    rbox("back", (width, 0.24, h - 0.1), (0, d / 2 - 0.12, 0.1), M["velvet"], bevel=0.07, seg=4, parent=root)
    for s in (-1, 1):
        rbox(f"arm{s}", (0.22, d, 0.62), (s * (width / 2 - 0.11), 0, 0.1), M["velvet"], bevel=0.08, seg=4, parent=root)
    n = 3
    cw = (width - 0.44) / n
    for k in range(n):
        x = -width / 2 + 0.22 + cw * (k + 0.5)
        rbox(f"seat{k}", (cw - 0.02, d - 0.3, 0.17), (x, -0.13, 0.4), M["velvet"], bevel=0.07, seg=5, parent=root)
        b = rbox(f"backc{k}", (cw - 0.04, 0.2, 0.42), (x, d / 2 - 0.3, 0.52), M["velvet"], bevel=0.08, seg=5, parent=root)
        b.rotation_euler = (math.radians(-10), 0, 0)
    for k, (x, mt) in enumerate(((-width / 2 + 0.5, M["velvet_rust"]), (width / 2 - 0.5, M["linen_sand"]))):
        p = rbox(f"pillow{k}", (0.48, 0.16, 0.44), (x, d / 2 - 0.42, 0.55), mt, bevel=0.07, seg=5, parent=root)
        p.rotation_euler = (math.radians(-18), 0, math.radians(8 * (1 if k else -1)))
    return root


def bed(name, loc, rot_z):
    root = empty(name, loc, rot_z)
    W, L = 2.0, 2.15
    rbox("frame", (W + 0.1, L, 0.3), (0, 0, 0.0), M["velvet"], bevel=0.04, parent=root)
    rbox("mattress", (W, L - 0.05, 0.26), (0, 0.0, 0.3), M["linen"], bevel=0.08, seg=5, parent=root)
    rbox("duvet", (W + 0.08, L * 0.7, 0.08), (0, -L * 0.15, 0.52), M["linen"], bevel=0.04, seg=4, parent=root)
    rbox("throw", (W + 0.12, 0.55, 0.05), (0, -L * 0.36, 0.585), M["velvet_rust"], bevel=0.025, seg=3, parent=root)
    for k, x in enumerate((-0.48, 0.48)):
        p = rbox(f"pil_back{k}", (0.8, 0.22, 0.5), (x, L / 2 - 0.25, 0.52), M["linen"], bevel=0.1, seg=5, parent=root)
        p.rotation_euler = (math.radians(-15), 0, 0)
        p = rbox(f"pil_front{k}", (0.62, 0.18, 0.36), (x, L / 2 - 0.48, 0.55), M["linen_sand"], bevel=0.08, seg=5, parent=root)
        p.rotation_euler = (math.radians(-25), 0, 0)
    return root


def table_lamp(name, loc):
    root = empty(name, loc)
    cyl("base", 0.07, 0.36, (0, 0, 0), M["brass"], parent=root)
    cyl("shade", 0.19, 0.28, (0, 0, 0.36), M["shade"], parent=root, r2=0.15, cap=False)
    pl = point_light(f"{name}_light", (0, 0, 0.5), 30)
    pl.parent = root
    return root


def tub(name, loc, rot_z):
    root = empty(name, loc, rot_z)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(1.75, 0.85, 0.6), verts=bm.verts)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, 0.3))
    top = [f for f in bm.faces if f.normal.z > 0.9]
    bmesh.ops.delete(bm, geom=top, context="FACES")
    for f in bm.faces:
        f.smooth = True
    o = mesh_obj("tub_shell", bm, M["porcelain"])
    so = o.modifiers.new("solid", "SOLIDIFY")
    so.thickness = 0.07
    so.offset = -1
    bv = o.modifiers.new("bevel", "BEVEL")
    bv.width = 0.03
    bv.segments = 3
    sub = o.modifiers.new("subsurf", "SUBSURF")
    sub.levels = 2
    sub.render_levels = 2
    o.parent = root
    w = rbox("water", (1.5, 0.62, 0.01), (0, 0, 0.42), M["bathwater"], bevel=0, parent=root)
    cyl("spout", 0.025, 1.0, (0.98, 0, 0), M["brass"], parent=root)
    return root


def curtain(name, x0, x1, y=-9.5, z0=None, h=2.95):
    z0 = ZF + 0.03 if z0 is None else z0
    bm = bmesh.new()
    n = max(12, int((x1 - x0) / 0.02))
    rows = []
    for r_, z in enumerate((z0, z0 + h)):
        row = []
        for k in range(n + 1):
            x = x0 + (x1 - x0) * k / n
            yy = y + 0.06 * math.sin((x - x0) * 2 * math.pi / 0.2)
            row.append(bm.verts.new((x, yy, z)))
        rows.append(row)
    for k in range(n):
        f = bm.faces.new((rows[0][k], rows[0][k + 1], rows[1][k + 1], rows[1][k]))
        f.smooth = True
    o = mesh_obj(name, bm, M["sheer"])
    so = o.modifiers.new("solid", "SOLIDIFY")
    so.thickness = 0.01
    return o


def painting(name, loc, w, h):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Roughness"].default_value = 0.85
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1.6
    nz.inputs["Detail"].default_value = 3.0
    nz.inputs["Distortion"].default_value = 1.4
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    el = cr.color_ramp.elements
    el[0].position, el[0].color = 0.3, (0.62, 0.3, 0.16, 1)
    el[1].position, el[1].color = 0.7, (0.86, 0.78, 0.64, 1)
    e = el.new(0.5)
    e.color = (0.16, 0.24, 0.24, 1)
    nt.links.new(nz.outputs["Fac"], cr.inputs["Fac"])
    nt.links.new(cr.outputs["Color"], p.inputs["Base Color"])
    rbox(f"{name}_frame", (w + 0.08, 0.05, h + 0.08), (loc[0], loc[1] - 0.02, loc[2] - 0.04), M["dark_wood"], bevel=0.008)
    c = rbox(f"{name}_canvas", (w, 0.02, h), (loc[0], loc[1] - 0.05, loc[2]), m, bevel=0)
    return c


def build_suite():
    # floors
    rbox("floor_parquet", (15.0, 7.3, 0.02), (-2.5, -6.6, ZF), M["parquet"], bevel=0)
    rbox("floor_marble", (5.0, 7.3, 0.02), (7.5, -6.6, ZF), M["marble"], bevel=0)
    rbox("ceiling", (20.0, 7.4, 0.05), (0, -6.6, ZC), M["ceiling"], bevel=0)
    # walls
    wall("wall_back", -10, -3, 10, -3, M["plaster"])
    wall("wall_left", -10.1, -3, -10.1, -10.1, M["plaster"])
    wall("wall_right", 10.1, -3, 10.1, -10.1, M["marble"])
    wall("part_lb", -2, -3, -2, -6.4, M["walnut"], t=0.25)
    wall("part_bb", 5, -3, 5, -6.4, M["marble"], t=0.25)
    rbox("bath_backwall", (4.9, 0.05, 3.0), (7.5, -3.13, ZF), M["marble"], bevel=0)

    # ceiling LED coves (visible lines) + soft fill lights
    for x0, x1 in ((-9.8, -2.2), (-1.8, 4.8), (5.2, 9.8)):
        rbox(f"cove_{x0}", (x1 - x0, 0.04, 0.02), ((x0 + x1) / 2, -3.25, ZC - 0.03), M["led"], bevel=0)
        area_light(f"fill_{x0}", ((x0 + x1) / 2, -4.2, ZC - 0.08), 1.2, 140, shape="RECTANGLE",
                   rot=(0, 0, 0))
        for k in range(3):
            x = x0 + (x1 - x0) * (k + 0.5) / 3
            cyl(f"dl_{x0}_{k}", 0.05, 0.01, (x, -7.8, ZC - 0.012), M["led"])
            area_light(f"down_{x0}_{k}", (x, -7.8, ZC - 0.03), 0.12, 45, spread=60)

    # ---- living (x -10..-2)
    rbox("tv_wall", (0.06, 6.4, 3.0), (-9.97, -6.4, ZF), M["walnut"], bevel=0)
    rbox("tv", (0.04, 1.95, 1.1), (-9.9, -6.3, ZF + 1.15), M["black"], bevel=0.005)
    rbox("tv_glow", (0.02, 2.3, 0.02), (-9.93, -6.3, ZF + 1.08), M["led_soft"], bevel=0)
    model("modern_wooden_cabinet", (-9.6, -6.3, ZF + 0.02), rot_z=-90)
    model("ceramic_vase_01", (-9.65, -7.2, ZF + 0.7))
    model("ceramic_vase_03", (-9.65, -5.3, ZF + 0.7))
    rbox("rug_living", (4.2, 3.2, 0.012), (-6.0, -5.6, ZF + 0.02), M["rug"], bevel=0.01)
    sofa("sofa", (-6.0, -3.75, ZF + 0.02), 0, width=3.0)
    model("modern_coffee_table_01", (-6.0, -5.5, ZF + 0.02))
    for x in (-8.05, -3.95):
        model("side_table_01", (x, -3.75, ZF + 0.02), rot_z=90)
        table_lamp(f"sofa_lamp{x}", (x, -3.75, ZF + 0.57))
    model("mid_century_lounge_chair", (-8.3, -7.1, ZF + 0.02), rot_z=160)
    model("modern_arm_chair_01", (-3.7, -7.0, ZF + 0.02), rot_z=205)
    model("potted_plant_02", (-9.3, -3.7, ZF + 0.02), scale=1.6)
    model("potted_plant_02", (-2.6, -9.3, ZF + 0.02), rot_z=70, scale=1.4)
    model("ceramic_vase_01", (-6.3, -5.5, ZF + 0.41))
    painting("art_living", (-6.0, -3.06, ZF + 1.35), 2.2, 1.15)
    for k, (dx, drop) in enumerate(((-0.5, 0.0), (0.0, 0.22), (0.5, 0.08))):
        model("modern_ceiling_lamp_01", (-6.0 + dx, -5.5, ZC - 1.17 + 0.55 - drop),
              emissive=("globe", 6.0))
        point_light(f"pend_{k}", (-6.0 + dx, -5.5, ZC - 0.62 - drop), 16)
    for x0, x1 in ((-9.95, -9.05), (-2.95, -2.2)):
        curtain(f"cur_l{x0}", x0, x1)

    # ---- bedroom (x -2..5)
    rbox("headboard_wall", (6.4, 0.06, 3.0), (1.5, -3.13, ZF), M["walnut"], bevel=0)
    for k in range(5):
        rbox(f"headpanel{k}", (0.6, 0.1, 1.35), (1.5 + (k - 2) * 0.62, -3.22, ZF + 0.35),
             M["velvet"], bevel=0.05, seg=4)
    for x0, x1 in ((-1.85, -1.1), (4.1, 4.85), (5.15, 5.7), (9.35, 9.95)):
        curtain(f"cur_b{x0}", x0, x1)
    rbox("head_led", (3.2, 0.02, 0.02), (1.5, -3.2, ZF + 1.73), M["led"], bevel=0)
    area_light("head_wash", (1.5, -3.45, ZF + 1.8), 1.0, 60, shape="RECTANGLE",
               rot=(math.radians(-60), 0, 0))
    bed("bed", (1.5, -4.3, ZF + 0.02), 0)
    for s in (-1, 1):
        x = 1.5 + s * 1.45
        rbox(f"night{s}", (0.55, 0.42, 0.5), (x, -3.5, ZF + 0.02), M["walnut"], bevel=0.015)
        table_lamp(f"lamp{s}", (x, -3.5, ZF + 0.52))
    rbox("bench", (1.5, 0.45, 0.45), (1.5, -5.75, ZF + 0.02), M["velvet_teal"], bevel=0.05, seg=4)
    rbox("rug_bed", (3.2, 3.6, 0.012), (1.5, -4.9, ZF + 0.02), M["rug"], bevel=0.01)
    model("modern_arm_chair_01", (3.9, -8.7, ZF + 0.02), rot_z=150)
    model("side_table_01", (4.4, -7.9, ZF + 0.02))
    model("ceramic_vase_01", (4.4, -7.9, ZF + 0.57))

    # ---- bathroom (x 5..10)
    tub("tub", (7.6, -8.6, ZF + 0.02), 0)
    rbox("vanity", (2.6, 0.55, 0.45), (7.5, -3.45, ZF + 0.4), M["walnut"], bevel=0.01)
    rbox("vanity_top", (2.7, 0.6, 0.04), (7.5, -3.45, ZF + 0.85), M["marble"], bevel=0.005)
    for s in (-1, 1):
        cyl(f"basin{s}", 0.22, 0.14, (7.5 + s * 0.65, -3.45, ZF + 0.89), M["porcelain"], r2=0.2)
    rbox("mirror", (2.4, 0.02, 1.1), (7.5, -3.18, ZF + 1.15), M["mirror"], bevel=0)
    rbox("mirror_led", (2.5, 0.01, 0.02), (7.5, -3.2, ZF + 2.27), M["led"], bevel=0)
    rbox("vanity_led", (2.5, 0.01, 0.02), (7.5, -3.75, ZF + 0.39), M["led_soft"], bevel=0)
    model("potted_plant_02", (9.4, -9.2, ZF + 0.02), rot_z=200, scale=1.3)
    area_light("bath_fill", (7.5, -5.0, ZC - 0.06), 1.0, 90, shape="RECTANGLE")


# ---------------------------------------------------------------- world + render
def build_world():
    w = bpy.data.worlds.new("sky")
    scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes["Background"]
    env = nt.nodes.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(os.path.join(A, "hdri", f"{ARGS.hdri}_4k.hdr"))
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (0, 0, math.radians(SUN_ROT))
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], env.inputs["Vector"])
    nt.links.new(env.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 1.0


SUN_ROT = ARGS.sunrot


def setup_render(res, samples):
    w, h = (int(v) for v in res.split("x"))
    r = scene.render
    r.engine = "CYCLES"
    r.resolution_x, r.resolution_y = w, h
    r.resolution_percentage = 100
    r.use_persistent_data = True
    c = scene.cycles
    c.device = "CPU"
    c.samples = samples
    c.use_adaptive_sampling = True
    c.adaptive_threshold = 0.04
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.max_bounces = 8
    c.diffuse_bounces = 3
    c.glossy_bounces = 3
    c.transmission_bounces = 4
    c.transparent_max_bounces = 12
    c.sample_clamp_indirect = 6.0
    c.caustics_reflective = False
    c.caustics_refractive = False
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Punchy"
    r.image_settings.file_format = "PNG"


# ---------------------------------------------------------------- cameras
def look_cam(name, loc, target, lens):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.clip_start = 0.05
    cd.sensor_width = 36
    cd.clip_end = 10000
    cam = link(bpy.data.objects.new(name, cd))
    cam.location = loc
    tgt = empty(f"{name}_target", target)
    tc = cam.constraints.new("TRACK_TO")
    tc.target = tgt
    tc.track_axis = "TRACK_NEGATIVE_Z"
    tc.up_axis = "UP_Y"
    return cam, tgt


HERO = dict(loc=(-95.0, -265.0, 34.0), target=(20.0, 0.0, 40.0), lens=42)

# (frame, camera position, look-at target, exposure)
EY = ZF + 1.5
TOUR = [
    (0,   (-6.0, -78.0, ZF + 5.0), (-6.0, -10.0, ZF + 1.2), 0.0),
    (25,  (-6.0, -32.0, EY + 0.7), (-6.0, -4.0, ZF + 1.3), 0.15),
    (43,  (-6.0, -13.4, EY + 0.15), (-6.0, -3.0, ZF + 1.2), 0.45),
    (55,  (-6.0, -9.2, EY), (-6.0, -3.0, ZF + 1.05), 0.75),
    (80,  (-5.6, -8.4, EY), (-9.8, -5.6, ZF + 1.1), 0.8),
    (105, (-4.4, -8.7, EY), (-1.0, -5.4, ZF + 1.0), 0.8),
    (128, (-1.6, -8.4, EY), (2.0, -4.8, ZF + 0.95), 0.8),
    (152, (0.6, -8.7, EY), (1.5, -3.2, ZF + 0.9), 0.8),
    (172, (3.0, -8.2, EY), (8.2, -6.0, ZF + 1.0), 0.8),
    (188, (5.9, -6.6, EY), (8.0, -9.6, ZF + 0.7), 0.6),
    (199, (6.6, -6.0, EY - 0.05), (7.6, -10.0, ZF + 0.95), 0.5),
]
FLYIN_END = 55


def animate_tour(cam, tgt):
    for f, p, t, ev in TOUR:
        cam.location = p
        cam.keyframe_insert("location", frame=f)
        tgt.location = t
        tgt.keyframe_insert("location", frame=f)
        scene.view_settings.exposure = ev
        scene.view_settings.keyframe_insert("exposure", frame=f)
    for ob in (cam, tgt):
        ad = ob.animation_data
        if ad and ad.action:
            for fc in getattr(ad.action, "fcurves", []):
                for kp in fc.keyframe_points:
                    kp.interpolation = "BEZIER"
                    kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"
    scene.frame_start, scene.frame_end = 0, TOUR[-1][0]


def export_floors(cam, path):
    """Project each floor band (slab + glass) into the hero camera: normalised polygons."""
    bpy.context.view_layer.update()
    floors = []
    for i in range(FLOORS):
        pts = []
        for j, z in ((i, floor_z(i) - SLAB_T), (i, floor_z(i)), (i + 1, floor_z(i + 1) - SLAB_T)):
            for x, y in slab_outline(j)[::4]:
                v = world_to_camera_view(scene, cam, Vector((x, y, z)))
                pts.append((v.x, 1 - v.y))
        hull = convex_hull(pts)
        floors.append({"floor": i + 1, "poly": [[round(a, 5), round(b, 5)] for a, b in hull]})
    with open(path, "w") as f:
        json.dump({"width": scene.render.resolution_x, "height": scene.render.resolution_y,
                   "suite_floor": SUITE_I + 1, "floors": floors}, f)


def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


# ---------------------------------------------------------------- main
build_world()
build_tower()
build_sea()
build_suite()
setup_render(ARGS.res, ARGS.samples)

hero_cam, _ = look_cam("hero_cam", HERO["loc"], HERO["target"], HERO["lens"])
tour_cam, tour_tgt = look_cam("tour_cam", TOUR[0][1], TOUR[0][2], 26)
if ARGS.mode != "hero":
    animate_tour(tour_cam, tour_tgt)

if ARGS.mode == "hero":
    scene.camera = hero_cam
    scene.frame_set(0)
    scene.view_settings.exposure = ARGS.exposure
    scene.render.filepath = os.path.join(ARGS.out, f"hero{ARGS.tag}.png")
    export_floors(hero_cam, os.path.join(ARGS.out, "floors.json"))
    bpy.ops.render.render(write_still=True)
elif ARGS.mode == "stills":
    scene.camera = hero_cam if ARGS.camera == "hero" else tour_cam
    for f in [int(x) for x in ARGS.frames.split(",")]:
        scene.frame_set(f)
        scene.render.filepath = os.path.join(ARGS.out, f"still_{ARGS.camera}_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
elif ARGS.mode == "anim":
    scene.camera = tour_cam
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.cycles.adaptive_threshold = 0.05
    scene.frame_start, scene.frame_end = ARGS.start, ARGS.end
    scene.render.filepath = os.path.join(ARGS.out, "f_")
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 95
    bpy.ops.render.render(animation=True)
elif ARGS.mode == "save":
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ARGS.out, "hotel.blend"))
print("DONE")
