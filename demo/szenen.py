"""3D scenes of the BergVision demo video, built and rendered with Blender.

blender -b -P demo/szenen.py -- <shot> <output dir> [--frames 0,80] [--scale 50]

Shots: berg, cluster, kurve, dashboard. Every frame is a pure function of its
number, so a stopped render continues where it left off.
"""

import argparse
import csv
import math
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path

import bpy
from mathutils import Vector, noise

HERE = Path(__file__).resolve().parent
FPS = 25
CYAN, ORANGE, GREEN = (0.05, 0.55, 1.0), (1.0, 0.32, 0.06), (0.18, 0.8, 0.25)
WHITE, DARK = (0.9, 0.94, 1.0), (0.012, 0.018, 0.032)


# ---------- helpers ----------
def ease(t, a=0.0, b=1.0):
    """Smooth 0..1 while t runs from a to b."""
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * x * (x * (6 * x - 15) + 10)


def lerp(a, b, x):
    return Vector(a).lerp(Vector(b), x)


def material(color, rough=0.45, metal=0.0, glow=0.0):
    m = bpy.data.materials.new("m")
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    p.inputs["Emission Color"].default_value = (*color, 1)
    p.inputs["Emission Strength"].default_value = glow
    return m


def set_glow(m, value):
    m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = value


def finish(mat, bevel=0.0, smooth=False):
    o = bpy.context.object
    o.data.materials.append(mat)
    if smooth:
        bpy.ops.object.shade_smooth()
    if bevel:
        b = o.modifiers.new("bevel", "BEVEL")
        b.width, b.segments, b.limit_method = bevel, 4, "ANGLE"
    return o


def box(loc, size, mat, bevel=0.03, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    bpy.context.object.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(mat, bevel)


def cyl(loc, r, h, mat, verts=64, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=verts, radius=r, depth=h, location=loc, rotation=rot
    )
    return finish(mat, bevel)


def rod(a, b, r, mat):
    a, b = Vector(a), Vector(b)
    o = cyl((a + b) / 2, r, (b - a).length, mat, 16)
    o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    return o


def ball(loc, r, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=32, ring_count=16)
    return finish(mat, smooth=True)


def text(body, loc, size, mat, align="CENTER", rot=(math.pi / 2, 0, 0), bold=False):
    c = bpy.data.curves.new("t", "FONT")
    c.body, c.size, c.align_x, c.extrude = body, size, align, size * 0.012
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    c.font = bpy.data.fonts.load(f"C:/Windows/Fonts/{name}", check_existing=True)
    o = bpy.data.objects.new("t", c)
    o.location, o.rotation_euler = loc, rot
    c.materials.append(mat)
    bpy.context.collection.objects.link(o)
    return o


def area(loc, target, size, power, color, shine=1.0):
    d = bpy.data.lights.new("a", "AREA")
    d.size, d.energy, d.color, d.specular_factor = size, power, color, shine
    o = bpy.data.objects.new("a", d)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.collection.objects.link(o)
    return o


def camera(lens, fstop=None):
    d = bpy.data.cameras.new("c")
    d.lens, d.clip_end = lens, 500
    if fstop:
        d.dof.use_dof, d.dof.aperture_fstop = True, fstop
    o = bpy.data.objects.new("c", d)
    bpy.context.collection.objects.link(o)
    bpy.context.scene.camera = o
    return o


def aim(cam, pos, target, focus=None):
    pos, target = Vector(pos), Vector(target)
    cam.location = pos
    cam.rotation_euler = (target - pos).to_track_quat("-Z", "Y").to_euler()
    cam.data.dof.focus_distance = (Vector(focus or target) - pos).length


def world(stops, strength=1.0):
    """Sky as a vertical gradient; stops are (height 0..1, color)."""
    w = bpy.data.worlds.new("w")
    w.use_nodes = True
    n, link = w.node_tree.nodes, w.node_tree.links
    coord, sep = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeSeparateXYZ")
    ramp = n.new("ShaderNodeValToRGB")
    el = ramp.color_ramp.elements
    while len(el) < len(stops):
        el.new(0.5)
    for e, (pos, col) in zip(el, stops, strict=True):
        e.position, e.color = pos, (*col, 1)
    link.new(coord.outputs["Generated"], sep.inputs[0])
    link.new(sep.outputs["Z"], ramp.inputs[0])
    link.new(ramp.outputs[0], n["Background"].inputs[0])
    n["Background"].inputs[1].default_value = strength
    bpy.context.scene.world = w


def studio():
    """Dark, slightly glossy floor with soft light for the technical scenes."""
    back = (0.010, 0.018, 0.035)
    world([(0.02, back), (1.0, (0.03, 0.05, 0.10))])
    bpy.ops.mesh.primitive_plane_add(size=600)
    m = material((0.008, 0.012, 0.022), rough=0.28)
    haze_out(m, 14, 60, 1.0, back)
    finish(m)


def haze_out(m, near, far, amount, color):
    """Fade a material into the background color with distance from the camera."""
    nd, link = m.node_tree.nodes, m.node_tree.links
    cam, rng = nd.new("ShaderNodeCameraData"), nd.new("ShaderNodeMapRange")
    rng.inputs["From Min"].default_value, rng.inputs["From Max"].default_value = near, far
    rng.inputs["To Max"].default_value = amount
    haze, mix = nd.new("ShaderNodeEmission"), nd.new("ShaderNodeMixShader")
    haze.inputs[0].default_value = (*color, 1)
    link.new(cam.outputs["View Distance"], rng.inputs["Value"])
    link.new(rng.outputs[0], mix.inputs[0])
    link.new(nd["Principled BSDF"].outputs[0], mix.inputs[1])
    link.new(haze.outputs[0], mix.inputs[2])
    link.new(mix.outputs[0], nd["Material Output"].inputs["Surface"])


def snow_terrain():
    """Procedural mountains; flat around the origin, where the station stands."""
    n, size = 640, 170.0
    verts = []
    for j in range(n):
        for i in range(n):
            x, y = (i / (n - 1) - 0.5) * size, (j / (n - 1) - 0.12) * size
            d = math.hypot(x, y)
            far = ease(d, 9, 75)
            warp = noise.noise_vector(Vector((x, y, 0)) * 0.02) * 9
            p = Vector((x + warp.x, y + warp.y, 3.7)) * 0.026
            ridge = noise.ridged_multi_fractal(p, 0.95, 2.1, 9, 1.0, 2.0)
            drift = noise.fractal(Vector((x, y, 9)) * 0.16, 1.0, 2.0, 4) * 0.35
            verts.append((x, y, far * (ridge * 13 - 5) + drift * min(1, d / 5) - d * 0.03))
    faces = [
        (j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i)
        for j in range(n - 1)
        for i in range(n - 1)
    ]
    mesh = bpy.data.meshes.new("terrain")
    mesh.from_pydata(verts, [], faces)
    mesh.shade_smooth()
    o = bpy.data.objects.new("terrain", mesh)
    bpy.context.collection.objects.link(o)

    m = material((0.82, 0.88, 0.97), rough=0.6)
    nt = m.node_tree
    nd, link = nt.nodes, nt.links
    p = nd["Principled BSDF"]
    # Steep faces show rock, flat ones carry snow
    geo, sep = nd.new("ShaderNodeNewGeometry"), nd.new("ShaderNodeSeparateXYZ")
    grain = nd.new("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value, grain.inputs["Detail"].default_value = 0.9, 10
    add = nd.new("ShaderNodeMath")
    add.operation = "MULTIPLY_ADD"
    add.inputs[1].default_value = 0.35
    ramp = nd.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[1].position = 0.80, 0.90
    ramp.color_ramp.elements[0].color = (0.045, 0.045, 0.06, 1)
    ramp.color_ramp.elements[1].color = (0.82, 0.88, 0.97, 1)
    pos = nd.new("ShaderNodeTexCoord")
    link.new(pos.outputs["Object"], grain.inputs["Vector"])
    link.new(geo.outputs["Normal"], sep.inputs[0])
    link.new(grain.outputs[0], add.inputs[0])
    link.new(sep.outputs["Z"], add.inputs[2])
    link.new(add.outputs[0], ramp.inputs[0])
    link.new(ramp.outputs[0], p.inputs["Base Color"])
    fine = nd.new("ShaderNodeTexNoise")
    fine.inputs["Scale"].default_value, fine.inputs["Detail"].default_value = 3.0, 12
    bump = nd.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value, bump.inputs["Distance"].default_value = 0.35, 0.12
    link.new(pos.outputs["Object"], fine.inputs["Vector"])
    link.new(fine.outputs[0], bump.inputs["Height"])
    link.new(bump.outputs[0], p.inputs["Normal"])
    # Distant mountains fade into the sky color
    haze_out(m, 30, 190, 0.7, (0.36, 0.25, 0.36))
    mesh.materials.append(m)


def weather_station():
    """Mast with sensors; returns the rotating cups and the signal lamp."""
    steel = material((0.55, 0.58, 0.62), rough=0.3, metal=1.0)
    white = material((0.85, 0.87, 0.9), rough=0.35)
    black = material((0.02, 0.025, 0.05), rough=0.15)
    cyl((0, 0, 1.4), 0.035, 3.4, steel, 32)
    for a in (0.5, 2.6, 4.7):
        rod((0, 0, 1.9), (1.2 * math.cos(a), 1.2 * math.sin(a), -0.15), 0.006, steel)
    rod((-0.62, 0, 2.75), (0.62, 0, 2.75), 0.02, steel)
    for i in range(8):  # radiation shield around the thermometer
        cyl((0.38, 0, 2.02 + i * 0.045), 0.10, 0.022, white, 48, 0.008)
    rod((0, 0, 2.18), (0.38, 0, 2.18), 0.014, steel)
    box((0, -0.10, 1.25), (0.32, 0.17, 0.42), white, 0.02)
    box((-0.28, -0.16, 1.72), (0.5, 0.025, 0.36), black, 0.006, (math.radians(-35), 0, 0))
    rod((0.6, 0, 2.75), (0.6, 0, 3.0), 0.014, steel)  # wind vane
    box((0.6, 0.10, 3.02), (0.012, 0.42, 0.03), white, 0.003)
    box((0.6, 0.28, 3.05), (0.012, 0.14, 0.15), white, 0.003)
    rod((-0.6, 0, 2.75), (-0.6, 0, 2.98), 0.014, steel)
    hub = bpy.data.objects.new("hub", None)
    hub.location = (-0.6, 0, 3.0)
    bpy.context.collection.objects.link(hub)
    for k in range(3):
        a = k * math.tau / 3
        end = (0.17 * math.cos(a), 0.17 * math.sin(a), 0)
        rod((0, 0, 0), end, 0.007, steel).parent = hub
        ball(end, 0.045, black).parent = hub
    lamp = material(CYAN, glow=5)
    ball((0, 0, 3.14), 0.045, lamp)
    return hub, lamp


# ---------- shots: each returns (seconds, update function) ----------
def shot_berg():
    world([(0.0, (0.95, 0.48, 0.30)), (0.10, (0.62, 0.38, 0.48)),
           (0.28, (0.14, 0.20, 0.42)), (1.0, (0.02, 0.05, 0.16))], 0.5)
    snow_terrain()
    hub, lamp = weather_station()
    sun = bpy.data.lights.new("sun", "SUN")
    sun.energy, sun.color, sun.angle = 6.0, (1.0, 0.60, 0.34), 0.01
    so = bpy.data.objects.new("sun", sun)
    so.rotation_euler = Vector((0.9, 0.35, -0.30)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.collection.objects.link(so)
    rnd = random.Random(4)
    flake = material(WHITE, glow=0.5)
    proto = ball((0, 0, -50), 0.008, flake).data
    flakes = []
    for _ in range(420):
        o = bpy.data.objects.new("f", proto)
        bpy.context.collection.objects.link(o)
        flakes.append((o, rnd.uniform(-7, 7), rnd.uniform(-7, 9), rnd.random(), rnd.random()))
    cam = camera(32, 5.6)

    def update(t):
        s = t / 7
        hub.rotation_euler.z = t * 7
        set_glow(lamp, 3 + 22 * max(0, math.sin(t * math.pi)) ** 6)
        for o, x, y, p, q in flakes:
            o.location = (x + 0.9 * t + 0.2 * math.sin(t * 2 + 9 * q), y,
                          5.5 * ((p - t * (0.10 + 0.05 * q)) % 1) - 0.3)
        k = ease(s, -0.25, 1.1)
        aim(cam, lerp((4.6, -9.5, 2.9), (1.5, -5.9, 2.0), k),
            lerp((-1.6, 0, 3.2), (-1.25, 0, 2.55), k), (0, 0, 2.2))

    return 7, update


def shot_cluster():
    studio()
    base = material((0.03, 0.05, 0.09), rough=0.35, metal=0.6)
    body = material((0.10, 0.13, 0.19), rough=0.35, metal=0.4)
    rim = material(CYAN, glow=2.2)
    label, soft = material(WHITE, glow=1.1), material((0.45, 0.6, 0.8), glow=0.8)
    # The cluster: one plate that carries everything Kubernetes runs
    box((2.6, -0.6, 0.12), (13.2, 6.6, 0.24), base, 0.10)
    box((2.6, -0.6, 0.03), (13.32, 6.72, 0.05), rim, 0.02)
    face = (math.radians(68), 0, 0)
    text("Kubernetes-Cluster  ·  Namespace plattform", (-3.7, -3.6, 0.26), 0.30, soft,
         "LEFT", (0, 0, 0))
    xs = (-8.2, -1.6, 2.6, 6.8)
    names = [("GeoSphere Austria", "Messwerte alle 10 Minuten"),
             ("Sammler", "CronJob, Python"),
             ("PostgreSQL", "StatefulSet mit Volume"),
             ("Grafana", "Deployment, liest nur")]
    for x, (a, b) in zip(xs, names, strict=True):
        z = 0.26 if x > -5 else 0.02
        text(a, (x, -1.75, z + 0.36), 0.38, label, rot=face, bold=True)
        text(b, (x, -2.05, z + 0.06), 0.235, soft, rot=face)
    glow = [material(c, glow=0.6) for c in (WHITE, CYAN, CYAN, GREEN)]
    # Source: a small mountain with a mast
    snow, rock = material((0.8, 0.87, 0.97), 0.6), material((0.10, 0.12, 0.17), 0.8)
    for dx, dy, h, r in ((0, 0.3, 2.3, 1.35), (-0.95, 0.6, 1.5, 0.95), (0.95, 0.55, 1.3, 0.9)):
        for mat, lo, hi in ((rock, 0.0, 0.62), (snow, 0.62, 1.0)):
            bpy.ops.mesh.primitive_cone_add(
                vertices=7, radius1=r * (1 - lo) * (1.04 if lo else 1), radius2=r * (1 - hi),
                depth=h * (hi - lo), location=(xs[0] + dx, dy, h * (lo + hi) / 2),
                rotation=(0, 0, 0.4 * dx + 0.2))
            finish(mat)
    ball((xs[0], 0.3, 2.42), 0.09, glow[0])
    # Collector: a cube with a ten-minute clock on its front
    box((xs[1], 0, 1.24), (1.7, 1.7, 1.9), body, 0.12)
    for k in range(6):
        a = k * math.tau / 6
        box((xs[1] + 0.56 * math.sin(a), -0.87, 1.24 + 0.56 * math.cos(a)),
            (0.07, 0.04, 0.17), label, 0.01, (0, a, 0))
    hand = box((0, 0, 0.2), (0.055, 0.04, 0.42), glow[1], 0.01)
    pivot = bpy.data.objects.new("p", None)
    pivot.location = (xs[1], -0.90, 1.24)
    bpy.context.collection.objects.link(pivot)
    hand.parent = pivot
    # Database: stacked discs
    for k in range(3):
        cyl((xs[2], 0, 0.56 + k * 0.62), 0.98, 0.52, body, 96, 0.06)
        cyl((xs[2], 0, 0.86 + k * 0.62), 0.93, 0.07, glow[2], 96)
    # Grafana: a screen with the real dashboard
    box((xs[3], 0, 0.30), (1.1, 0.7, 0.08), body, 0.03)
    rod((xs[3], 0.1, 0.3), (xs[3], 0.1, 1.2), 0.07, body)
    screen((xs[3], 0, 1.55), 2.9, 1.0)
    # Data travels as glowing drops along thin lines
    paths = [((xs[0], 0.3, 2.42), (xs[1], 0, 2.2), 0.55),
             ((xs[1] + 0.85, 0, 1.3), (xs[2] - 0.98, 0, 1.3), 0.0),
             ((xs[2] + 0.98, 0, 1.3), (xs[3] - 1.45, 0, 1.5), 0.0)]

    def along(path, x):
        a, b, arc = path
        return lerp(a, b, x) + Vector((0, 0, arc * 4 * x * (1 - x)))

    line, drop = material(CYAN, glow=0.35), material(ORANGE, glow=9)
    for p in paths:
        for k in range(24):
            rod(along(p, k / 24), along(p, (k + 1) / 24), 0.012, line)
    drops = [ball((0, 0, -9), 0.085, drop) for _ in range(18)]
    area((-4, -7, 8), (0, 0, 1), 5, 900, (0.75, 0.87, 1.0), 0.15)
    area((9, 5, 6), (3, 0, 1), 4, 800, (0.25, 0.5, 1.0), 0.0)
    area((-12, 4, 5), (-8, 0, 1), 3, 450, (1.0, 0.6, 0.35), 0.0)
    cam = camera(38, 4.0)
    # Arrival time at each station, in seconds
    seg = ((0.9, 3.0), (4.0, 5.1), (6.0, 7.1))

    def update(t):
        for n, (p, (a, b)) in enumerate(zip(paths, seg, strict=True)):
            for k in range(6):
                x = (t - a - k * 0.13) / (b - a)
                o = drops[n * 6 + k]
                o.location = along(p, ease(x)) if 0 < x < 1 else (0, 0, -9)
        for m, at in zip(glow, (0.7, 3.2, 5.3, 7.3), strict=True):
            calm = 1 - 0.6 * ease(t, at + 0.3, at + 1.5)
            set_glow(m, 0.6 + 2.4 * ease(t, at - 0.2, at + 0.2) * calm)
        pivot.rotation_euler.y = math.tau * ease(t, 2.6, 4.2)
        go, back = ease(t, 0.8, 7.6), ease(t, 7.7, 10.6)
        pos = lerp((-8.4, -10.2, 3.6), (6.0, -9.4, 3.3), go)
        tgt = lerp((-6.6, 0, 1.45), (5.9, 0, 1.15), go)
        aim(cam, pos.lerp(Vector((0.0, -21.8, 8.4)), back), tgt.lerp(Vector((0.0, 0, 0.3)), back))

    return 11, update


def screen(center, width, glow, rot=(0, 0, 0)):
    """Flat panel facing -Y that shows the real Grafana screenshot."""
    h = width * 9 / 16
    shell = material((0.02, 0.025, 0.035), 0.3, 0.7)
    frame = box(center, (width + 0.10, 0.07, h + 0.10), shell, 0.03)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -0.04, 0), rotation=(math.pi / 2, 0, 0))
    o = bpy.context.object
    o.scale = (width, h, 1)
    m = bpy.data.materials.new("screen")
    m.use_nodes = True
    nd, link = m.node_tree.nodes, m.node_tree.links
    img, em = nd.new("ShaderNodeTexImage"), nd.new("ShaderNodeEmission")
    img.image = bpy.data.images.load(str(HERE / "dashboard-2026-12-17.png"), check_existing=True)
    em.inputs[1].default_value = glow
    link.new(img.outputs[0], em.inputs[0])
    link.new(em.outputs[0], nd["Material Output"].inputs["Surface"])
    o.data.materials.append(m)
    o.parent = frame
    frame.rotation_euler = rot
    return frame


def shot_kurve():
    studio()
    with open(HERE / "messwerte-2026-12-17.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    first = datetime.fromisoformat(rows[0]["measured_at_utc"])
    points = []
    for r in rows:
        if r["temperature_c"]:  # an empty value means "missing" and gets no column
            slot = round((datetime.fromisoformat(r["measured_at_utc"]) - first).seconds / 600)
            points.append((slot, float(r["temperature_c"])))
    step, zero, scale = 0.30, 2.35, 0.62
    last = points[-1][0]

    def px(slot):
        return (slot - last / 2) * step

    bars = []
    for slot, v in points:
        w = (v + 1.9) / 5.0
        col = tuple(lerp((0.0, 0.10, 0.95), (1.0, 0.13, 0.0), ease(w)))
        o = box((0, 0, 0.5), (0.20, 0.20, 1.0), material(col, 0.3, 0, 0.45), 0.0)
        bpy.context.scene.cursor.location = (0, 0, 0)
        bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
        o.location = (px(slot), 0, zero)
        bars.append((o, slot, v))
    label, soft = material(WHITE, glow=1.1), material((0.45, 0.6, 0.8), glow=0.8)
    line = material((0.45, 0.6, 0.8), glow=0.5)
    left, right = px(-1.2), px(last + 1.2)
    for deg in (-2, 0, 2):
        z = zero + deg * scale
        rod((left, 0.35, z), (right, 0.35, z), 0.012 if deg == 0 else 0.004, line)
        text(f"{deg} °C", (left - 0.12, 0.35, z - 0.09), 0.27, soft, "RIGHT")
    for slot in range(4, last + 1, 6):
        local = first + timedelta(hours=1, minutes=10 * slot)
        text(f"{local:%H:%M}", (px(slot), -0.25, 0.42), 0.24, soft)
    high = max(points, key=lambda p: p[1])
    top = zero + high[1] * scale + 0.16
    tags = [(text(f"{high[1]:.1f} °C".replace(".", ","), (px(high[0]), -0.1, top),
                  0.34, label, bold=True), high[0])]
    end = points[-1]
    tags.append((text(f"{end[1]:.1f} °C".replace(".", ","), (px(end[0]), -0.1, zero + 0.16),
                      0.34, label, bold=True), end[0]))
    slots = [p[0] for p in points]
    gap = next((a, b) for a, b in zip(slots, slots[1:], strict=False) if b - a > 1)
    mid = (gap[0] + gap[1]) / 2
    warn = material((1.0, 0.75, 0.2), glow=1.3)
    tags.append((text("Lücke", (px(mid), -0.1, zero + 1.0), 0.36, warn, bold=True), gap[1]))
    tags.append((text("keine Werte", (px(mid), -0.1, zero + 0.68), 0.22, warn), gap[1]))
    area((-5, -8, 8), (0, 0, 2), 6, 420, (0.8, 0.9, 1.0), 0.0)
    area((8, 6, 5), (0, 0, 2), 4, 500, (0.3, 0.55, 1.0), 0.0)
    cam = camera(40, 5.6)

    def update(t):
        head = -1 + (last + 5) * ease(t, 0.2, 6.0)
        for o, slot, v in bars:
            g = ease(head, slot, slot + 3.5)
            o.hide_render = g < 0.01
            o.scale.z = max(0.001, g) * v * scale
        for o, slot in tags:
            g = ease(head, slot + 1.5, slot + 4)
            o.hide_render = g < 0.02
            o.scale = (max(0.02, g),) * 3
        k, out = ease(t, 0, 6.2), ease(t, 5.2, 8.6)
        pos = lerp((-7.5, -10.0, 3.9), (4.5, -10.8, 3.6), k).lerp(Vector((0.3, -17.8, 3.8)), out)
        tgt = lerp((-4.4, 0, 2.75), (3.4, 0, 2.45), k).lerp(Vector((0, 0, 1.75)), out)
        aim(cam, pos, tgt)

    return 9, update


def shot_dashboard():
    studio()
    screen((0, 0, 2.25), 6.4, 1.0)
    metal = material((0.25, 0.27, 0.32), rough=0.3, metal=1.0)
    rod((0, 0.15, 0.05), (0, 0.15, 1.2), 0.13, metal)
    cyl((0, 0.15, 0.05), 1.0, 0.09, metal, 96, 0.03)
    area((-6, -4, 6), (0, 0, 2), 4, 300, (0.7, 0.85, 1.0))
    area((-5, 5, 4), (0, 0, 2.5), 3, 900, CYAN)
    area((5, 5, 4), (0, 0, 2.5), 3, 800, ORANGE)
    cam = camera(45, 5.6)

    def update(t):
        k = ease(t, -0.8, 6.2)
        aim(cam, lerp((-6.2, -10.8, 3.7), (0, -8.95, 2.3), k),
            lerp((0.2, 0, 1.9), (0, 0, 2.2), k), (0, 0, 2.25))

    return 8, update


SHOTS = {"berg": shot_berg, "cluster": shot_cluster, "kurve": shot_kurve,
         "dashboard": shot_dashboard}


def bloom(scene):
    """Soft glow around bright parts (compositor)."""
    tree = bpy.data.node_groups.new("bloom", "CompositorNodeTree")
    tree.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    layers, glare = tree.nodes.new("CompositorNodeRLayers"), tree.nodes.new("CompositorNodeGlare")
    out = tree.nodes.new("NodeGroupOutput")
    glare.inputs["Type"].default_value = "Bloom"
    glare.inputs["Threshold"].default_value = 1.2
    glare.inputs["Strength"].default_value = 0.35
    glare.inputs["Size"].default_value = 0.45
    tree.links.new(layers.outputs["Image"], glare.inputs["Image"])
    tree.links.new(glare.outputs["Image"], out.inputs[0])
    scene.compositing_node_group = tree


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shot", choices=SHOTS)
    ap.add_argument("out", type=Path)
    ap.add_argument("--frames", help="only these frames, comma separated")
    ap.add_argument("--scale", type=int, default=100)
    args = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = args.scale
    scene.render.fps = FPS
    scene.render.image_settings.file_format = "PNG"
    scene.eevee.taa_render_samples = 16
    scene.eevee.use_raytracing = True
    scene.view_settings.view_transform = "Standard" if args.shot == "dashboard" else "AgX"
    if args.shot != "dashboard":
        scene.view_settings.look = "AgX - Medium High Contrast"
        bloom(scene)
    seconds, update = SHOTS[args.shot]()
    frames = [int(f) for f in args.frames.split(",")] if args.frames else range(seconds * FPS)
    args.out.mkdir(parents=True, exist_ok=True)
    for f in frames:
        path = args.out / f"{args.shot}_{f:04d}.png"
        if path.exists() and not args.frames:
            continue
        update(f / FPS)
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)


main()
