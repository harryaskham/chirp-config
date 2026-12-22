#!/usr/bin/env python3
"""Kill the Flywheel. Four clamps and a rising alarm, then thirteen teeth against four.
Blender 5 background script. Camera, jaws, hot rings, light and axial travel are all editable.
Export the evaluated rigid parts for fast dailies; no per-frame scripting in the .blend.
"""

import random
import sys
from math import ceil, cos, pi, radians, sin
from pathlib import Path

import bpy
import numpy as np
from mathutils import Quaternion, Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from visblender import attach, curves

bus, dest, bars = sys.argv[sys.argv.index("--") + 1 :]
root = Path(dest).resolve()
root.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
sc.render.resolution_percentage = 100
sc.render.engine = "CYCLES"
sc.cycles.samples = 8
sc.world = bpy.data.worlds.new("Soot")
sc.world.color = (0.015, 0.019, 0.027)
controls, rows, meta = attach(
    bus,
    float(bars),
    [
        "jaw",
        "pawl",
        "boot",
        "rotor",
        "crack",
        "hook",
        "inverter",
        "iron",
        "shell",
        "belt",
        "plate",
        "ram",
    ],
)
if meta["song"] != "chirpers17-t1":
    raise ValueError("wrong score")
TAU = 2 * pi
rng = random.Random(313)
rand = rng.uniform


def channel(name, param="pulse"):
    return np.array([r[f"track.{name}.{param}"] for r in rows])


def field(name):
    return np.array([r[name] for r in rows])


beat, bar = field("beat"), field("bar")
jaw, pawl, boot, crack, iron, rotor, hook, belt, motor, roll = map(
    channel,
    [
        "jaw",
        "pawl",
        "boot",
        "crack",
        "iron",
        "rotor",
        "hook",
        "belt",
        "inverter",
        "shell",
    ],
)
alarm = np.maximum(channel("rotor", "gate"), channel("hook", "gate"))
sub, bite, air = (field("audio." + k) for k in ("sub", "bite", "air"))
# Let the low drums impart angular momentum, the picks ratchet it in 1/13 turns.
turn = np.cumsum((0.42 + 0.46 * sub + 0.4 * boot + 0.6 * alarm) / meta["fps"])
steps = (channel("jaw", "count") - jaw * 0.67) * TAU / 13
heat = 0.03 + 0.85 * jaw + 0.74 * crack + 0.38 * bite
for k in (0, 1, 2, 3, 4, 6, 7, 8, 10, 12, 14, 16):
    idx = np.searchsorted(bar, k)
    if idx < len(rows):
        sc.timeline_markers.new(
            f"{k + 1:02} | " + ("Ignition" if k < 8 else "Piston"), frame=int(idx) + 1
        )

# Carbon, freshly machined titanium, warning lacquer, tungsten, arc, porcelain, brass.
palette = [
    (0.052, 0.064, 0.072),
    (0.38, 0.42, 0.43),
    (0.7, 0.07, 0.008),
    (1, 0.105, 0.006),
    (0.45, 0.89, 1),
    (0.86, 0.82, 0.66),
    (0.42, 0.26, 0.12),
]
mats = []
for i, rgb in enumerate(palette):
    mat = bpy.data.materials.new(
        ["Carbon", "Nickel", "Oxide", "Furnace", "Arc", "Porcelain", "Bearing"][i]
    )
    mat.diffuse_color = (*rgb, 1)
    mat.use_nodes = True
    p = mat.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*rgb, 1)
    p.inputs["Metallic"].default_value = 0.78 if i not in (2, 3, 4) else 0.21
    p.inputs["Roughness"].default_value = 0.32
    if i in (3, 4):
        p.inputs["Emission Color"].default_value = (*rgb, 1)
        p.inputs["Emission Strength"].default_value = 6
    mats.append(mat)


def link(name, data):
    o = bpy.data.objects.new(name, data)
    sc.collection.objects.link(o)
    return o


parts = []


class Lathe:
    """Closed, chamfered sectors of a lathe. Build a rigid assembly as a single mesh."""

    def __init__(self):
        self.v, self.f, self.m = [], [], []

    def arc(
        self,
        r,
        R,
        z,
        h,
        m=0,
        angle=0,
        span=TAU,
        chamfer=0.028,
        twist=0,
        x=0,
        y=0,
        n=None,
    ):
        d = min(chamfer, h * 0.36, (R - r) * 0.31)
        a, b = z - h / 2, z + h / 2
        profile = (
            [
                (r + d, a),
                (R - d, a),
                (R, a + d),
                (R, b - d),
                (R - d, b),
                (r + d, b),
                (r, b - d),
                (r, a + d),
            ]
            if d
            else [(r, a), (R, a), (R, b), (r, b)]
        )
        k = len(profile)
        n = n or max(1, ceil(span * 26))
        start = len(self.v)
        for j in range(n + 1):
            t = angle + span * (j / n - 0.5)
            for radius, height in profile:
                u = t + twist * (radius - r) / (R - r)
                self.v.append((x + radius * cos(u), y + radius * sin(u), height))
            if j:
                base = start + (j - 1) * k
                for l in range(k):
                    i = base + l
                    q = base + (l + 1) % k
                    self.f.append((i, i + k, q + k, q))
                    self.m.append(m)
        if span < TAU - 1e-5:
            self.f.extend(
                (
                    tuple(range(start, start + k)),
                    tuple(reversed(range(start + n * k, start + (n + 1) * k))),
                )
            )
            self.m.extend([m, m])

    def teeth(self, count, r, R, z, h, m, duty=0.55, phase=0, **kw):
        for i in range(count):
            self.arc(r, R, z, h, m, phase + TAU * i / count, TAU * duty / count, **kw)

    def bolts(self, count, r, z, size, phase=0):
        for i in range(count):
            a = phase + i * TAU / count
            self.arc(
                size * 0.42,
                size,
                z,
                size * 0.75,
                1,
                x=r * cos(a),
                y=r * sin(a),
                n=6,
                chamfer=size * 0.1,
            )

    def finish(self, name, **motion):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(self.v, [], self.f)
        for m in mats:
            mesh.materials.append(m)
        mesh.polygons.foreach_set("material_index", np.asarray(self.m, dtype=np.int32))
        mesh.update()
        o = link(name, mesh)
        parts.append(o)
        if motion:
            curves(
                o,
                {
                    (
                        "location" if len(k) == 1 else "rotation_euler",
                        "xyz".index(k[-1]),
                    ): v
                    for k, v in motion.items()
                },
            )
        return o


def bind(o, prop, axis, signal, expression):
    drv = o.driver_add(prop, axis).driver
    v = drv.variables.new()
    v.name = "hit"
    v.targets[0].id = controls
    v.targets[0].data_path = f'["track.{signal}.pulse"]'
    drv.expression = expression


# Repeating steel vault. The apertures are real holes, not an image on a plane.
L = Lathe()
for i in range(8):
    z = -2.5 - i * 1.8
    L.arc(3.35, 5.5, z, 0.65, 0)
    L.arc(3.31, 3.44, z + 0.33, 0.038, 3 if i % 3 == 0 else 1)
    L.teeth(32, 3.36, 5.3, z + 0.46, 0.21, 1, 0.32, phase=i * 0.1, twist=0.16)
    L.teeth(16, 3.5, 5, z + 0.57, 0.03, 4, 0.026, phase=i * 0.1, twist=0.16)
    L.arc(1.7, 2.1, z, 0.41, 0)
    L.arc(1.7, 1.74, z + 0.23, 0.02, 3)
L.teeth(28, 4.99, 5.4, -1, 18, 0, 0.76)
L.teeth(28, 4.97, 4.99, -1, 17.9, 4, 0.019)
L.arc(0.025, 5.4, -17, 0.2, 4)
L.finish("The bore")

# Pressure housing. Spacing is deliberately asymmetric around the inspection windows.
L = Lathe()
L.arc(2.98, 4.9, -0.57, 0.61, 0)
for r, w, z, m in [
    (3, 0.1, -0.18, 1),
    (3.12, 0.04, -0.18, 3),
    (3.22, 0.25, -0.24, 6),
    (3.6, 0.7, -0.1, 0),
    (4.29, 0.04, 0.1, 4),
    (4.4, 0.45, -0.02, 1),
]:
    L.arc(r, r + w, z, 0.28, m)
L.teeth(96, 3.21, 3.45, -0.01, 0.19, 0, 0.66)
L.teeth(24, 3.5, 4.22, 0.11, 0.45, 1, 0.93)
L.teeth(24, 3.55, 4.07, 0.35, 0.2, 0, 0.82)
L.teeth(24, 3.77, 4.03, 0.47, 0.05, 6, 0.64)
L.teeth(24, 3.8, 3.85, 0.50, 0.04, 3, 0.65)
L.bolts(48, 4.13, 0.38, 0.059, pi / 48)
for i in range(96):
    L.arc(4.42, 4.71 if i % 4 == 0 else 4.56, 0.135, 0.021, 5, i * TAU / 96, 0.009, 0)
for i in range(8):
    a = i * TAU / 8 + pi / 8
    L.arc(4.77, 6.3, 0.4, 2, 0, a, 0.23)
    L.arc(4.74, 5, 1.05, 0.5, 2, a, 0.19)
    L.arc(4.75, 4.84, 1.32, 0.04, 4, a, 0.16)
L.finish("Stationary pressure vessel")

L = Lathe()
L.arc(2.42, 2.94, -0.1, 0.39, 0)
L.arc(2.64, 2.69, 0.148, 0.1, 3)
L.teeth(13, 2.14, 2.97, 0.22, 0.46, 1, 0.81, twist=0.13)
L.teeth(13, 2.16, 2.91, 0.47, 0.28, 0, 0.7, twist=0.13)
L.teeth(13, 2.29, 2.8, 0.63, 0.09, 2, 0.52, twist=0.075)
L.teeth(13, 2.31, 2.42, 0.688, 0.045, 3, 0.54)
L.teeth(13, 2.47, 2.76, 0.693, 0.038, 0, 0.5)
L.bolts(13, 2.6, 0.72, 0.092, 0.068)
L.teeth(52, 2.8, 2.95, 0.65, 0.09, 6, 0.47)


def sweep(start, stop):
    u = np.clip((bar - start) / (stop - start), 0, 1)
    return u * u * (3 - 2 * u)


openwork = (sweep(32, 36) - sweep(40, 44)) + 0.74 * (sweep(96, 100) - sweep(104, 108))
openwork *= 1.0 + 0.109 * hook + 0.063 * crack
L.finish(
    "Thirteen • escapement",
    rz=-0.4 * turn - steps,
    z=0.11 * boot + 1.78 * openwork,
    rx=0.21 * openwork,
)

L = Lathe()
L.arc(0.82, 1.05, 0.05, 0.6, 1)
L.arc(1.98, 2.12, 0.1, 0.37, 1)
L.arc(2.02, 2.05, 0.3, 0.04, 4)
L.teeth(39, 0.94, 2.01, 0, 0.25, 1, 0.42, twist=0.63)
L.teeth(13, 1.04, 1.99, 0.154, 0.07, 6, 0.11, twist=0.62)
L.teeth(13, 1.16, 1.86, 0.21, 0.04, 3, 0.022, twist=0.44)
L.teeth(39, 1.86, 1.99, 0.23, 0.18, 0, 0.51)
L.finish(
    "Inverter • vanes",
    rz=turn * 1.73 + steps * 0.12,
    z=0.11 + 0.33 * motor + 2.71 * openwork,
    ry=-0.31 * openwork,
)
L = Lathe()
L.teeth(24, 0.72, 2.15, -0.48, 0.21, 0, 0.61, twist=-0.72)
L.teeth(24, 0.92, 2.17, -0.62, 0.06, 3, 0.22, twist=-0.64)
L.finish("Oil shutter", rz=-1.81 * turn)

L = Lathe()
for r, R, z, h, m in [
    (0.34, 0.84, 0.18, 0.93, 0),
    (0.77, 0.93, 0.46, 0.43, 6),
    (0.9, 0.96, 0.69, 0.16, 1),
    (0.86, 0.9, 0.74, 0.04, 3),
    (0.63, 0.83, 0.64, 0.25, 1),
    (0.54, 0.61, 0.64, 0.21, 3),
    (0.37, 0.54, 0.65, 0.3, 0),
    (0.34, 0.38, 0.79, 0.1, 1),
]:
    L.arc(r, R, z, h, m)
L.bolts(13, 0.73, 0.79, 0.055)
L.teeth(64, 0.4, 0.51, 0.81, 0.06, 1, 0.58)
L.teeth(8, 0.36, 0.55, 0.86, 0.09, 0, 0.35)
L.finish(
    "Rotor • pilot",
    rz=turn + steps * 0.23,
    rx=alarm * 0.105 * sin(0.9),
    ry=-alarm * 0.22,
    z=alarm * 0.28 + 0.08 * boot + 3.68 * openwork,
)
L = Lathe()
L.arc(0.21, 0.33, 0.14, 0.29, 3)
L.arc(0.001, 0.23, 0.1, 0.4, 1, n=12)
L.arc(0.001, 0.17, 0.33, 0.1, 0, n=6)
L.arc(0.002, 0.067, 0.386, 0.03, 4)
needle = L.finish("Ram • direct driver")
bind(needle, "location", 2, "boot", ".35 + .48*hit")

for i, signal in enumerate(("jaw", "crack", "pawl", "shell")):
    a = i * pi / 2
    L = Lathe()
    L.arc(2.27, 5.4, 1.02, 0.52, 0, a, 0.33)
    L.arc(2.17, 2.61, 1.02, 0.55, 6, a, 0.39)
    L.arc(2.14, 2.22, 1.06, 0.37, 3, a, 0.38)
    L.arc(2.3, 2.51, 1.305, 0.055, 1, a, 0.35)
    L.arc(2.67, 4.5, 1.29, 0.17, 2, a, 0.24)
    L.arc(2.73, 4.5, 1.39, 0.08, 0, a, 0.20)
    for s in (-1, 1):
        L.arc(2.78, 4.47, 1.45, 0.08, 1, a + s * 0.071, 0.036)
        L.arc(2.7, 4.43, 1.44, 0.055, 3, a + s * 0.038, 0.013)
    for j in range(9):
        L.arc(
            2.67 + j * 0.15,
            2.72 + j * 0.15,
            1.52,
            0.038,
            5 if j % 3 == 0 else 1,
            a,
            0.17,
            twist=-0.015,
        )
    o = L.finish("Press | " + signal)
    bind(o, "location", i % 2, signal, ("" if i < 2 else "-") + "(1.28 - 1.26*hit)")

# Insulated bus bars wind through the foreground.
L = Lathe()
for i in range(38):
    a = rand(-pi, pi)
    r = rand(3.3, 5.1)
    L.arc(
        r,
        r + rand(0.02, 0.085),
        rand(1.6, 3.7),
        rand(0.025, 0.1),
        rng.choice([0, 0, 1, 6]),
        a,
        rand(0.4, 1.6),
        0,
    )
L.finish("Commutator leads")

for j, (pos, rgb, w) in enumerate(
    [
        ((-2, 4, 5), (0.63, 0.84, 1), 810),
        ((4, -2, 3), (1, 0.18, 0.045), 610),
        ((0, 0, -2), (1, 0.16, 0.01), 480),
    ]
):
    light = bpy.data.lights.new("Work light", "AREA")
    light.color = rgb
    light.energy = w
    light.size = 3
    o = link("Light " + str(j), light)
    o.location = pos
    o.rotation_euler = (-Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    curves(light, {("energy", 0): w * (0.55 + 0.55 * heat + 0.12 * air)})

# Block in shots on bars. Keep the wheel turning across the cut, never restart the simulation.
shots = [
    (0, (0.7, -2.2, 3.36), (2.12, 0, 0.87), 31, -22),
    (1, (0.22, -0.2, 9.3), (0, 0, 0), 30, 3),
    (2, (-0.54, 1.5, 3.2), (-2.09, 0.1, 0.9), 35, 42),
    (3, (0.7, 3.3, 4.3), (0.6, 1.2, 0.15), 29, -36),
    (4, (0.04, -0.1, 10.9), (0, 0, 0.6), 29, 0),
    (6, (3, -1.5, 3.5), (1.5, -0.32, 0.4), 27, 62),
    (7.75, (-0.3, 0.4, 4), (0, 0, 0.6), 42, 0),
    (8, (-2.01, -0.45, 2.54), (1.54, 0.46, 0.4), 23, 14),
    (10, (0.02, 0.1, 12.5), (0, 0, 0.4), 26, -8),
    (12, (1.7, 0.4, 3.12), (0, 0, 0.45), 38, 7),
    (14, (-1.55, -0.87, 6.68), (-0.38, 0.28, 0.4), 28, -14),
    (16, (0, 0, 9), (0, 0, 0.4), 32, 0),
    (18, (1.8, 1.17, 3.21), (-1.2, 0.5, 0.32), 27, 39),
    (20, (-1.0, -0.8, 3.7), (-1.9, -0.4, 0.63), 37, -22),
    (22, (0.24, -0.01, 11.9), (0.0, 0.0, 0.4), 29, 3),
    (24, (-1.6, 0.6, 3.71), (-3.14, 0.0, 0.76), 38, -4),
    (26, (1.6, -0.6, 3.71), (3.14, 0.0, 0.76), 38, 4),
    (28, (1.13, 1.17, 4.25), (-0.91, -0.66, 0.73), 28, 45),
    (30, (0.07, 0.09, 9.63), (0.0, 0.0, 0.49), 26, 2),
    # Pull the escapement clear of the casing in Sky. Pass the lens between the layers.
    (32, (0.51, -0.46, 13.81), (0.0, 0.0, 1.1), 32, -1),
    (36, (-1.42, 2.07, 5.19), (0.66, -0.42, 2.91), 23, -19),
    (38, (0.43, 0.13, 8.11), (1.66, 0.41, 3.1), 31, 36),
    (40, (-1.41, -0.19, 5.11), (0.0, 0.0, 0.31), 24, -8),
    (42, (0.0, 0.46, 10.3), (0.0, 0.0, 0.42), 25, -3),
    (44, (-0.11, -0.34, 4.31), (1.98, 0.0, 0.61), 27, 34),
    (46, (1.8, 0.7, 3.21), (-1.99, 0.17, 0.56), 26, -44),
    (48, (0.0, 0.0, 8.61), (0.0, 0.0, 0.47), 22, 2),
    (52, (1.07, -1.78, 3.17), (0.0, 2.72, 0.72), 29, -71),
    (54, (-1.0, 0.13, 3.11), (1.98, 0.16, 0.59), 28, -5),
    (56, (1.06, 1.21, 5.84), (0.0, 0.0, 0.63), 31, 36),
    (58, (0.23, -0.11, 7.11), (0.0, 0.0, 0.31), 26, -7),
    (60, (1.3, 0.2, 4.79), (1.91, -0.06, 0.76), 37, 0),
    (62, (0.3, -0.07, 4.37), (0.0, 0.0, 1.72), 24, 0),
    (64, (0.0, 0.0, 9.81), (0.0, 0.0, 1.73), 26, 0),
    (66, (0.0, 0.0, 4.91), (0.0, 0.0, 1.42), 31, 0),
    # The eight bars of Coast have their own underwater lens in the film renderer.
    (68, (0.0, 0.0, 14.0), (0.0, 0.0, 0.4), 33, 0),
    (76, (0.0, 0.0, 12.0), (0.0, 0.0, 0.4), 31, 0),
    (78, (-1.31, 0.09, 4.82), (0.0, 0.0, 0.4), 32, -13),
    (80, (1.47, 0.3, 3.11), (1.91, -0.39, 0.53), 35, 13),
    (82, (0.0, 0.0, 8.41), (0.0, 0.0, 0.41), 29, 1),
    (84, (-1.77, -0.8, 4.3), (2.43, 0.43, 0.31), 27, 54),
    (86, (0.0, 0.0, 7.41), (0.0, 0.0, 0.42), 31, 0),
    (88, (0.81, 1.54, 3.13), (0.1, 2.81, 0.91), 32, -26),
    (90, (0.14, 0.0, 8.79), (0.21, 0.0, 0.36), 29, -8),
    (92, (0.3, -0.71, 4.16), (1.13, 0.04, 0.52), 28, 49),
    (94, (1.8, 0.43, 4.68), (-0.67, 0.22, 0.63), 28, -8),
    (96, (0.0, 0.0, 12.91), (0.0, 0.0, 0.91), 28, 0),
    (100, (-1.67, 0.18, 6.08), (1.71, 0.0, 0.76), 23, 34),
    (102, (0.19, 0.0, 5.81), (1.81, 0.0, 1.47), 32, 4),
    (104, (-0.93, -1.9, 4.03), (0.19, 0.71, 0.39), 29, -29),
    (106, (0.0, 0.0, 10.61), (0.0, 0.0, 0.42), 31, 9),
    (108, (0.46, -1.19, 4.91), (1.41, 0.0, 0.53), 27, 24),
    (110, (0.0, 0.0, 7.41), (0.0, 0.0, 0.6), 26, 0),
    (112, (0.77, 0.0, 4.66), (0.0, 0.0, 0.62), 38, 31),
    (114, (-0.19, 0.71, 6.81), (-0.61, 0.0, 0.52), 29, -17),
    (116, (0.0, 0.0, 10.11), (0.0, 0.0, 0.81), 27, -1),
    (118, (0.22, 0.0, 5.7), (0.0, 0.0, 0.56), 35, 0),
    (120, (0.0, 0.0, 4.0), (0.0, 0.0, 0.0), 37, 0),
]
for start, *_ in shots:
    if start > 16 and start < bar[-1]:
        sc.timeline_markers.new(
            f"Camera | {start + 1}", frame=int(np.searchsorted(bar, start)) + 1
        )
cam = link("Spindle camera", bpy.data.cameras.new("Variable prime"))
sc.camera = cam
cam.rotation_mode = "QUATERNION"
locs, rots, lenses = [], [], []
for k, b in enumerate(bar):
    j = max(i for i, s in enumerate(shots) if s[0] <= b)
    start, org, tgt, lens, bank = shots[j]
    u = (b - start) / (shots[j + 1][0] - start if j + 1 < len(shots) else 2)
    a = beat[k] * TAU
    pos = Vector(org)
    pos.z *= 1 + 0.24 * (0.5 - u) - 0.053 * boot[k] - 0.026 * sub[k]
    pos.x += 0.29 * sin(b * 1.63) + 0.1 * crack[k] * cos(a * 3)
    pos.y += 0.18 * cos(b * 2.4) + 0.085 * jaw[k] * sin(a * 3)
    target = Vector(tgt) + Vector((0.1 * hook[k], -0.1 * rotor[k], 0))
    q = Vector((0, 0, -1)).rotation_difference(
        (target - pos).normalized()
    ) @ Quaternion(
        (0, 0, 1), radians(bank + (u - 0.5) * 14 + crack[k] * 3.5 + alarm[k] * 5)
    )
    locs.append(tuple(pos))
    rots.append(tuple(q))
    lenses.append(lens * (1 + 0.056 * jaw[k] + 0.027 * roll[k]))
curves(
    cam,
    {
        (path, i): v
        for path, seq in [("location", locs), ("rotation_quaternion", rots)]
        for i, v in enumerate(zip(*seq))
    },
)
curves(cam.data, {("lens", 0): lenses})
sc.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(root / "flywheel.blend"))

# Extract mesh data once. Matrices come from the evaluated Blender scene including its drivers.
chunks = []
for index, o in enumerate(parts):
    me = o.data
    me.calc_loop_triangles()
    v = np.array([tuple(p.co) for p in me.vertices])
    tri = me.loop_triangles
    xyz = v[[tuple(t.vertices) for t in tri]].reshape(-1, 3)
    ns = np.repeat([tuple(t.normal) for t in tri], 3, axis=0)
    ids = np.repeat([[t.material_index, index] for t in tri], 3, axis=0)
    chunks.append(np.column_stack((xyz, ns, ids)))
models, vp, eye, mix = [], [], [], []
for k in range(len(rows)):
    sc.frame_set(k + 1)
    dg = bpy.context.evaluated_depsgraph_get()
    c = cam.evaluated_get(dg)
    vp.append(
        np.array(c.calc_matrix_camera(dg, x=1280, y=720) @ c.matrix_world.inverted())
    )
    eye.append(tuple(c.matrix_world.translation))
    models.append([np.array(o.evaluated_get(dg).matrix_world) for o in parts])
    amp = controls.evaluated_get(dg)["track.boot.pulse"]
    assert (
        abs(amp - boot[k]) < 1e-5
        and abs(needle.evaluated_get(dg).location.z - (0.35 + 0.48 * amp)) < 1e-5
    )
    mix.append(
        [
            heat[k],
            air[k],
            alarm[k],
            crack[k],
            beat[k],
            jaw[k],
            boot[k],
            hook[k],
            sub[k],
            belt[k],
            roll[k],
            iron[k],
        ]
    )
# Individual contact sparks know their parent, age and strike strength; no random simulation state.
bursts = []
for i, name in enumerate(("jaw", "crack", "pawl", "shell")):
    for a, b, key, vel in meta["events"][name]:
        if vel > 55 and a * meta["fps"] < len(rows) * meta["rate"]:
            bursts.append([a / meta["rate"], i, vel / 127.0, key])
np.savez(
    root / "rig.npz",
    **{
        name: np.asarray(x, dtype="f4")
        for name, x in {
            "bursts": bursts,
            "mesh": np.concatenate(chunks),
            "models": models,
            "vp": vp,
            "eye": eye,
            "mix": mix,
        }.items()
    },
    fps=meta["fps"],
    plan=meta["plan"],
    audio=meta["audio_sha256"],
)
print("Rig", len(parts), "parts", len(rows), "poses, driver verified on every pose")
