import json, random

EP = "episodes/2026-12-06-mr-five-percent"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"
random.seed(5)


def W(n, **kw):
    d = {"word": n}; d.update(kw); return d


def cam(pos, look, fov, push=0.25, dur=70):
    p2 = [pos[0] + (look[0] - pos[0]) * push / 4, pos[1], pos[2] - push]
    return [{"pos": pos, "look": look, "fov": fov, "beat": -1}, {"pos": p2, "look": look, "fov": fov, "beat": 0, "dur": dur}]


def tag(text, size=84, x=520, y=1440, tone=None):
    t = {"text": text, "x": x, "y": y, "size": size, "pill": True}
    w = len(text) * (size * 0.66 + 4) + size
    assert w <= 800 and x - w / 2 >= 120 and x + w / 2 <= 920 and y < 1540, (text, w)
    if tone: t["tone"] = tone
    return t


def box(at, size, color, glow=None, rot=None):
    d = {"shape": "box", "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    if rot: d["rot"] = rot
    return d


def cyl(at, size, color, rot=None, glow=None):
    d = {"shape": "cyl", "at": at, "size": size, "color": color}
    if rot: d["rot"] = rot
    if glow: d["glow"] = glow
    return d


def cone(at, size, color, glow=None, rot=None):
    d = {"shape": "cone", "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    if rot: d["rot"] = rot
    return d


def ball(at, r, color, glow=None):
    d = {"shape": "ball", "at": at, "size": [r], "color": color}
    if glow: d["glow"] = glow
    return d


def H(a): return dict(a, hidden=True)
def at(a, **kw): return dict(a, **kw)


COPPER, COPPER2, COPPER3 = "#c9703a", "#a85a2c", "#e08b4f"
INK, CREAM, GOLD, RED, NAVY = "#1d2230", "#f3ead6", "#f2c230", "#c8323a", "#27375e"

# ---------------------------------------------------------------- place 1: the copper yard at dusk
TOP = 1.0   # the hero stands on a stack of copper this high


def stack(cx, cz, w, layers, d=0.9, h=0.25):
    """a pile of copper slabs: each layer a bright slab with a darker gap line; narrower towards the top"""
    out = []
    for i in range(layers):
        ww = w - i * 0.22
        y = h * i + h / 2
        out.append(box([cx, y, cz], [ww, h - 0.03, d - i * 0.06], COPPER if i % 2 == 0 else COPPER3))
        out.append(box([cx, y - h / 2 + 0.012, cz], [ww + 0.02, 0.024, d - i * 0.06 + 0.02], COPPER2))
    return out


def yard():
    out = [box([0, -0.02, -6], [60, 0.04, 60], "#5a4a63")]
    out += stack(0, 0, 2.0, 4)                       # his
    for cx, cz, w, n in [(-2.4, -1.6, 1.8, 3), (2.5, -1.9, 1.8, 3), (-1.2, -3.6, 1.8, 4), (1.4, -4.0, 1.8, 3), (-3.9, -4.4, 1.8, 2),
                         (3.9, -4.6, 1.8, 4), (0.2, -6.4, 1.8, 3), (-2.7, -7.0, 1.8, 3), (2.9, -7.4, 1.8, 2), (-5.4, -2.6, 1.8, 3), (5.3, -2.4, 1.8, 2)]:
        out += stack(cx, cz, w, n)
    # the city behind: dark towers with a few lit windows, and a low sun
    for i, (x, hh, ww) in enumerate([(-9, 7, 2.2), (-6.2, 10, 2.0), (-3.6, 6, 2.4), (-0.8, 12, 2.2), (2.2, 8, 2.6), (5.0, 11, 2.0), (7.8, 6.5, 2.4), (10.4, 9, 2.2)]):
        out.append(box([x, hh / 2, -17], [ww, hh, 2], "#3a2f52"))
        for k in range(3):
            out.append(box([x - 0.5 + (k % 2) * 0.9, hh * (0.35 + 0.2 * k), -15.95], [0.35, 0.5, 0.02], "#ffd98a", glow=1))
    out.append(ball([-3.2, 2.6, -24], 2.6, "#ffb45e", glow=1))
    return out


YARD = yard()
# the lanyard (he stands still for it): a blue strap in a V and a white badge
LANYARD = [box([-0.055, TOP + 1.33, 0.115], [0.016, 0.24, 0.01], "#3b6cf6", rot=[0, 0, 24]),
           box([0.055, TOP + 1.33, 0.115], [0.016, 0.24, 0.01], "#3b6cf6", rot=[0, 0, -24]),
           box([0, TOP + 1.17, 0.125], [0.085, 0.115, 0.012], "#ffffff"),
           box([0, TOP + 1.195, 0.133], [0.04, 0.04, 0.004], "#8c98ad"),
           box([0, TOP + 1.14, 0.133], [0.06, 0.012, 0.004], "#3b6cf6")]

HERO = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [0, TOP, 0], "yaw": 0.0, "pose": "proud"}
Y_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [6, 0, 3], "yaw": 0, "pose": "relax", "hidden": True}

Y_WIDE = ([1.6, 1.9, 7.6], [0.0, 1.75, 0.0], 36)
Y_LOW = ([1.1, 0.9, 3.9], [0.0, 2.25, 0.0], 36)
Y_WAIST = ([0.5, TOP + 1.45, 2.6], [0, TOP + 1.3, 0], 28)
Y_HIGH = ([-2.6, 4.4, 5.2], [0.2, 0.9, -2.2], 42)
Y_SLABS = ([1.5, 0.7, 2.6], [0.0, 0.62, 0.0], 30)
Y_BADGE = ([0.1, TOP + 1.3, 1.75], [0, TOP + 1.26, 0], 26)

# ---------------------------------------------------------------- place 2: the office
WZ = -1.7
WALL, WALL_N, CARPET, CARPET_N, WOOD, WOOD_D = "#d9e4e8", "#3d4a63", "#6f8196", "#2c3547", "#b98552", "#7b5330"
PX, PY = 1.75, 1.75          # the poster on the wall
DX, DZ, DH = 0.0, 0.55, 0.78  # your desk
NB_COL = ["#c8323a", "#2f7d4f", "#27375e", "#e0a526", "#7b4aa0", "#1d2230", "#d9713a", "#3b8fb5"]


def poster(lit=False):
    z = WZ + 0.06
    out = [box([PX, PY, z], [0.98, 1.3, 0.04], GOLD, glow=0.6 if lit else None),
           box([PX, PY, z + 0.02], [0.86, 1.18, 0.02], "#8fd0f0", glow=0.5 if lit else None),
           # the cape he doesn't have
           box([PX, PY - 0.2, z + 0.035], [0.52, 0.5, 0.01], RED, rot=[0, 0, 0]),
           box([PX - 0.2, PY - 0.3, z + 0.036], [0.2, 0.42, 0.01], RED, rot=[0, 0, -22]),
           box([PX + 0.2, PY - 0.3, z + 0.036], [0.2, 0.42, 0.01], RED, rot=[0, 0, 22]),
           # him: suit, shirt, tie, head, hair
           box([PX, PY - 0.2, z + 0.045], [0.3, 0.44, 0.01], NAVY),
           box([PX, PY - 0.08, z + 0.05], [0.08, 0.2, 0.01], "#ffffff"),
           box([PX, PY - 0.1, z + 0.055], [0.03, 0.17, 0.01], RED),
           cyl([PX, PY + 0.14, z + 0.05], [0.105, 0.012], "#f1c9a5", rot=[90, 0, 0]),
           box([PX, PY + 0.225, z + 0.058], [0.2, 0.05, 0.01], "#3a2a1c"),
           # fists on hips
           box([PX - 0.2, PY - 0.18, z + 0.05], [0.07, 0.26, 0.01], NAVY, rot=[0, 0, -35]),
           box([PX + 0.2, PY - 0.18, z + 0.05], [0.07, 0.26, 0.01], NAVY, rot=[0, 0, 35])]
    # the gold star over his head
    for r in (0, 60, 120):
        out.append(box([PX, PY + 0.43, z + 0.05], [0.26, 0.05, 0.012], GOLD if not lit else "#fff0a0", glow=1 if lit else 0.5, rot=[0, 0, r]))
    return out


def notebooks(x, z, y0, n, seed=1, lean=0.0):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        out.append(box([x + rnd.uniform(-0.025, 0.025) + lean * i, y0 + 0.02 + i * 0.04, z + rnd.uniform(-0.02, 0.02)], [0.24, 0.036, 0.32],
                       NB_COL[rnd.randrange(len(NB_COL))], rot=[0, rnd.uniform(-14, 14), 0]))
    return out


def office(night=False, nb_desk=3, nb_floor=0, form=None, tray_paper=False, open_book=False, lit_poster=False):
    wall, carpet = (WALL_N, CARPET_N) if night else (WALL, CARPET)
    out = [box([0, -0.02, 1.0], [16, 0.04, 12], carpet), box([0, 2.6, WZ], [16, 5.2, 0.1], wall),
           box([0, 0.06, WZ + 0.06], [16, 0.12, 0.03], "#ffffff" if not night else "#566179")]
    # a window on the left: the city
    out += [box([-2.0, 1.85, WZ + 0.06], [1.5, 1.3, 0.04], "#1c2444" if night else "#ffc98a", glow=0.25 if night else 0.7),
            box([-2.0, 1.85, WZ + 0.09], [0.05, 1.3, 0.03], "#ffffff"), box([-2.0, 1.85, WZ + 0.09], [1.5, 0.05, 0.03], "#ffffff"),
            box([-2.0, 1.17, WZ + 0.1], [1.66, 0.07, 0.12], "#ffffff")]
    for k, (bx, bh) in enumerate([(-2.5, 0.5), (-2.15, 0.8), (-1.75, 0.4), (-1.45, 0.65)]):
        out.append(box([bx, 1.22 + bh / 2, WZ + 0.085], [0.26, bh, 0.01], "#3a2f52" if not night else "#0d1226"))
    # the shelf of company books: tidy, identical, in order
    out += [box([-0.1, 2.05, WZ + 0.2], [1.5, 0.05, 0.3], WOOD_D)]
    for i in range(9):
        out.append(box([-0.74 + i * 0.16, 2.26, WZ + 0.2], [0.13, 0.38, 0.24], "#2e62b8"))
        out.append(box([-0.74 + i * 0.16, 2.33, WZ + 0.325], [0.09, 0.07, 0.005], "#ffffff"))
    out += poster(lit_poster)
    # your desk
    out += [box([DX, DH / 2, DZ], [1.7, DH, 0.75], WOOD), box([DX, DH + 0.015, DZ], [1.8, 0.04, 0.85], WOOD_D),
            box([DX - 0.62, DH + 0.2, DZ - 0.1], [0.34, 0.26, 0.04], INK), box([DX - 0.62, DH + 0.05, DZ - 0.1], [0.06, 0.1, 0.06], INK),
            box([DX - 0.62, DH + 0.2, DZ - 0.078], [0.3, 0.22, 0.005], "#35d0a0", glow=0.8)]
    out += notebooks(DX + 0.62, DZ + 0.05, DH + 0.035, nb_desk, seed=3)
    if nb_floor:
        out += notebooks(DX + 1.25, DZ + 0.1, 0.0, nb_floor, seed=7, lean=0.002)
    if open_book:   # one notebook open on the desk: a red line going down
        bx, bz, by = DX + 0.05, DZ + 0.1, DH + 0.04
        out += [box([bx - 0.13, by, bz], [0.25, 0.012, 0.34], "#ffffff", rot=[0, 0, 4]), box([bx + 0.13, by, bz], [0.25, 0.012, 0.34], "#ffffff", rot=[0, 0, -4]),
                box([bx, by + 0.004, bz], [0.012, 0.014, 0.34], "#c8323a")]
        pts = [(-0.21, -0.11), (-0.12, -0.06), (-0.04, -0.09), (0.05, 0.0), (0.13, 0.03), (0.22, 0.12)]
        for (x1, z1), (x2, z2) in zip(pts, pts[1:]):
            import math
            L = math.hypot(x2 - x1, z2 - z1)
            out.append(box([bx + (x1 + x2) / 2, by + 0.02, bz + (z1 + z2) / 2], [L + 0.01, 0.006, 0.016], "#e02030", glow=0.6,
                           rot=[0, -math.degrees(math.atan2(z2 - z1, x2 - x1)), 0]))
    if form:        # the form that needs the boss's signature
        fx, fz, fy = DX + 0.05, DZ + 0.12, DH + 0.04
        out += [box([fx, fy, fz], [0.3, 0.008, 0.4], "#ffffff"), box([fx, fy + 0.006, fz - 0.14], [0.2, 0.004, 0.03], "#27375e")]
        for k in range(4):
            out.append(box([fx - 0.01 + (k % 2) * 0.02, fy + 0.006, fz - 0.08 + k * 0.04], [0.22, 0.004, 0.008], "#9aa3b5"))
        out += [box([fx, fy + 0.006, fz + 0.15], [0.22, 0.004, 0.006], INK), box([fx - 0.125, fy + 0.006, fz + 0.125], [0.03, 0.004, 0.008], RED, rot=[0, 45, 0]),
                box([fx - 0.125, fy + 0.006, fz + 0.125], [0.03, 0.004, 0.008], RED, rot=[0, -45, 0])]
        if form == "signed":
            sx = fx - 0.07
            for k, (dx, r, L) in enumerate([(0.0, 55, 0.05), (0.03, -50, 0.05), (0.06, 60, 0.045), (0.085, -40, 0.04), (0.11, 50, 0.035), (0.15, -8, 0.07)]):
                out.append(box([sx + dx, fy + 0.008, fz + 0.118], [L, 0.004, 0.009], "#1b3fb0", rot=[0, r, 0]))
        out += [cyl([fx + 0.2, fy + 0.012, fz + 0.1], [0.008, 0.15], INK, rot=[90, 0, 25])]
    # the out-tray on the corner of the desk
    tx, tz = DX - 0.2, DZ + 0.22
    out += [box([tx, DH + 0.045, tz], [0.3, 0.02, 0.38], "#8c98ad"), box([tx - 0.15, DH + 0.07, tz], [0.012, 0.06, 0.38], "#8c98ad"),
            box([tx + 0.15, DH + 0.07, tz], [0.012, 0.06, 0.38], "#8c98ad"), box([tx, DH + 0.07, tz - 0.19], [0.3, 0.06, 0.012], "#8c98ad")]
    if tray_paper:
        out.append(box([tx, DH + 0.066, tz], [0.24, 0.008, 0.32], "#fff6c8", glow=0.45, rot=[0, 6, 0]))
        for k in range(5):
            out.append(box([tx, DH + 0.072, tz - 0.1 + k * 0.05], [0.17, 0.004, 0.008], "#59657c", rot=[0, 6, 0]))
        out.append(box([tx + 0.07, DH + 0.072, tz - 0.14], [0.06, 0.004, 0.02], RED, rot=[0, 6, 0]))
    # the filing cabinet: taller than anyone needs
    cx, cz = -3.4, -0.9
    out += [box([cx, 1.45, cz], [1.1, 2.9, 0.7], "#7d8799" if not night else "#4a5468")]
    for k in range(5):
        out += [box([cx, 0.33 + k * 0.56, cz + 0.36], [0.98, 0.5, 0.02], "#9aa5b8" if not night else "#5d6a82"),
                box([cx, 0.42 + k * 0.56, cz + 0.38], [0.3, 0.05, 0.03], INK),
                box([cx, 0.24 + k * 0.56, cz + 0.375], [0.2, 0.09, 0.01], "#ffffff")]
    return out


# ---------------------------------------------------------------- place 3: accounting (the far end of the same floor)
AX = 6.2


def accounting():
    out = [box([AX, -0.02, 1.0], [8, 0.04, 12], "#4a5a78"), box([AX, 2.6, WZ], [8, 5.2, 0.1], "#6a7da3")]
    out += [box([AX, 0.39, 0.3], [1.9, 0.78, 0.8], "#b98552"), box([AX, 0.795, 0.3], [2.0, 0.04, 0.9], "#7b5330")]
    # the green lamp
    out += [cyl([AX - 0.6, 0.83, 0.2], [0.1, 0.03], "#b08d3c"), cyl([AX - 0.6, 1.02, 0.2], [0.014, 0.36], "#b08d3c"),
            box([AX - 0.5, 1.22, 0.2], [0.42, 0.1, 0.16], "#1f8a5a", glow=0.5), box([AX - 0.5, 1.165, 0.2], [0.36, 0.02, 0.1], "#fff3c0", glow=1)]
    # the secret deal, lit
    out += [box([AX - 0.1, 0.83, 0.42], [0.3, 0.008, 0.4], "#fff6c8", glow=1, rot=[0, -8, 0])]
    for k in range(4):
        out.append(box([AX - 0.1, 0.836, 0.3 + k * 0.05], [0.2, 0.004, 0.008], "#59657c", rot=[0, -8, 0]))
    # a calculator with a paper roll, a mug, a stack of ledgers, a stamp
    out += [box([AX + 0.45, 0.85, 0.42], [0.2, 0.05, 0.28], "#1d2230"), box([AX + 0.45, 0.88, 0.33], [0.16, 0.012, 0.06], "#9be7c0", glow=0.7),
            cyl([AX + 0.45, 0.92, 0.26], [0.045, 0.14], "#ffffff", rot=[0, 0, 90])]
    for r in range(3):
        for c in range(3):
            out.append(box([AX + 0.39 + c * 0.06, 0.88, 0.4 + r * 0.05], [0.04, 0.012, 0.035], "#8c98ad"))
    out += [cyl([AX + 0.78, 0.87, 0.2], [0.05, 0.11], "#c8323a")]
    for i in range(5):
        out.append(box([AX - 0.75, 0.83 + i * 0.05, 0.55], [0.26, 0.046, 0.34], "#2e62b8"))
    # the door sign and two tall cabinets behind
    out += [box([AX, 2.35, WZ + 0.07], [1.9, 0.42, 0.04], "#1d2230"), box([AX, 2.35, WZ + 0.095], [1.8, 0.33, 0.01], "#e9f0f7")]
    for sx in (-1.6, 1.6):
        out.append(box([AX + sx, 1.1, WZ + 0.4], [0.9, 2.2, 0.6], "#59657c"))
        for k in range(4):
            out.append(box([AX + sx, 0.32 + k * 0.52, WZ + 0.71], [0.8, 0.46, 0.02], "#6e7b94"))
            out.append(box([AX + sx, 0.4 + k * 0.52, WZ + 0.73], [0.24, 0.04, 0.03], INK))
    return out


O_DAY = office()
O_SECRET = office(nb_desk=4, open_book=True)
O_BOOKS = office(nb_desk=6, nb_floor=18)
O_FORM = office(nb_desk=6, nb_floor=18, form="blank")
O_SIGNED = office(nb_desk=6, nb_floor=18, form="signed")
O_FILING = office(nb_desk=7, nb_floor=30)
O_TRAY = office(nb_desk=7, nb_floor=30, tray_paper=True)
O_NIGHT = office(night=True, nb_desk=7, nb_floor=30)
O_END = office(night=True, nb_desk=7, nb_floor=30, lit_poster=True)
ACC = accounting()

YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [0, 0, 0], "yaw": 0.0, "pose": "relax"}
BOSS = {"id": "stonks", "model": STK, "tall": 1.6, "at": [1.0, 0, -0.75], "yaw": 0.25, "pose": "beg", "look": 25}   # under the poster
BOSS_DESK = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.95, 0, 0.35], "yaw": -0.75, "pose": "beg"}       # at your desk

O_POSTER = ([0.7, 1.45, 3.6], [1.35, 1.35, WZ], 38)
O_POSTER_CU = ([1.55, 1.7, 1.2], [PX, PY + 0.05, WZ], 36)
O_BOSS = ([1.3, 1.45, 1.6], [1.0, 1.36, -0.75], 30)
O_DESK = ([0.5, 1.5, 3.3], [0.0, 1.25, 0.1], 34)
O_YOU = ([0.45, 1.55, 2.5], [0, 1.42, 0], 28)
O_TOP = ([DX + 0.05, 2.05, DZ + 0.8], [DX + 0.05, DH, DZ + 0.1], 36)
O_SHELF = ([-0.9, 1.6, 2.6], [-0.1, 2.2, WZ], 34)
O_STACKS = ([2.2, 1.3, 3.4], [0.6, 0.95, 0.3], 40)
O_TWO = ([0.75, 1.5, 3.7], [0.45, 1.3, 0.2], 36)
O_BOSS2 = ([0.3, 1.45, 2.3], [0.95, 1.36, 0.35], 30)
O_WIDE = ([0.2, 1.6, 5.4], [1.15, 1.4, -0.5], 38)
O_CAB = ([-1.9, 0.5, 2.9], [-3.05, 1.8, -0.9], 42)
O_TRAYC = ([DX - 0.75, 1.5, DZ + 1.25], [DX - 0.2, DH + 0.05, DZ + 0.2], 30)
A_DESK = ([AX + 0.5, 1.75, 3.4], [AX - 0.05, 1.25, 0.0], 40)
A_CU = ([AX + 0.3, 1.45, 1.7], [AX - 0.1, 0.85, 0.4], 34)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, tags=None, sfx=None, stamp=None, long=False, transition="cut", backdrop="wall"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


def yd(anchor, beats, actions, cam_, actor, tags=None, sfx=None, extra=None, transition="cut", long=False):
    return sc(anchor, beats, YARD + (extra or []), actions, cam_, "pink", "light", [actor, Y_STO], tags=tags, sfx=sfx, transition=transition, backdrop="sky", long=long)


URL = "cftc.gov/sites/default/files/opa/enf98/opa4144-98.htm"

scenes = [
    # 1 A Tokyo trader hid two point six billion dollars     (the hero on his copper, the city behind)
    yd(W(0), [W(0), W(1), W(4)], ["suit:proud", "label:0", "suit:look:-15"], cam(*Y_WIDE, push=1.3, dur=100), HERO,
       tags=[tag("$2.6 BILLION", 82, y=1460, tone="warm")]),
    # 2 of losses for ten years.
    yd(W(9), [W(9), W(11), W(12)], ["suit:genius", "suit:look:20", "label:0"], cam(*Y_LOW, push=0.4, dur=60), at(HERO, pose="proud"),
       tags=[tag("HIDDEN 10 YEARS", 64, y=1470, tone="warm")]),
    # 3 Every hero has a name.
    yd(W(14), [W(14), W(16), W(18)], ["suit:proud", "suit:look:-25", "suit:look:0"], cam(*Y_HIGH, push=0.6, dur=50), HERO, transition="whip",
       sfx=[{"name": "whoosh", "gain": 0.3}]),
    # 4 Yours: Mr Five Percent,
    yd(W(19), [W(19), W(20), W(22)], ["suit:point", "label:0", "suit:proud"], cam(*Y_WAIST, push=0.3, dur=50), HERO,
       tags=[tag("MR 5%", 150, y=1450, tone="warm")]),
    # 5 said to control five percent
    yd(W(23), [W(23), W(25), W(27)], ["cam", "cam", "cam"], cam(*Y_SLABS, push=0.5, dur=70), HERO),
    # 6 of the world's copper.
    yd(W(28), [W(28), W(30), W(31)], ["suit:genius", "cam", "suit:proud"], cam([2.8, 3.6, 6.4], [-0.4, 0.9, -2.6], 44, push=0.7, dur=60), HERO),
    # 7 No cape.
    yd(W(32), [W(32), W(33)], ["suit:shrug", "suit:look:20"], cam(*Y_WAIST, push=0.2, dur=30), at(HERO, pose="relax"), extra=LANYARD),
    # 8 A lanyard.
    yd(W(34), [W(34), W(35)], ["suit:relax", "cam"], cam(*Y_BADGE, push=0.15, dur=30), at(HERO, pose="relax"), extra=LANYARD,
       sfx=[{"name": "ding", "beat": 1, "gain": 0.25, "offset": 0.1}]),
    # 9 Your boss keeps your poster up.
    sc(W(36), [W(36), W(38), W(40)], O_DAY, ["stonks:beg", "stonks:look:35", "cam"], cam(*O_POSTER, push=0.5, dur=60), "teal", "light", [H(YOU), BOSS], transition="whip"),
    # 10 [stonks] My hero.
    sc(W(42), [W(42), W(43, at="end", plus=0.1)], O_DAY, ["stonks:talk:0.6", "stonks:look:35"], cam(*O_BOSS, push=0.2, dur=25), "teal", "light", [H(YOU), at(BOSS, look=0)]),
    # 11 Every hero has a secret.
    sc(W(44), [W(44), W(46), W(48)], O_SECRET, ["suit:look:-35", "suit:look:35", "suit:think"], cam(*O_YOU, push=0.3, dur=50), "teal", "light", [YOU, H(BOSS)], transition="whip"),
    # 12 Yours: losing bets on copper's price
    sc(W(49), [W(49), W(50), W(53)], O_SECRET, ["cam", "cam", "cam"], cam(*O_TOP, push=0.2, dur=70), "teal", "light", [H(YOU), H(BOSS)],
       sfx=[{"name": "trombone", "beat": 1, "gain": 0.22, "offset": 0.1}]),
    # 13 since nineteen eighty-five.
    sc(W(55), [W(55), W(56), W(57)], O_SECRET, ["suit:facepalm", "label:0", "suit:shrug"], cam(*O_DESK, push=0.4, dur=50), "teal", "light", [YOU, H(BOSS)],
       tags=[tag("SINCE 1985", 84, y=1470)]),
    # 14 Not in the company's books.
    sc(W(58), [W(58), W(61), W(62)], O_BOOKS, ["cam", "cam", "cam"], cam(*O_SHELF, push=0.4, dur=50), "teal", "light", [H(YOU), H(BOSS)]),
    # 15 In your notebooks.
    sc(W(63), [W(63), W(65), W(65, at="end", plus=0.2)], O_BOOKS, ["suit:lean", "cam", "suit:proud"], cam(*O_STACKS, push=0.4, dur=45), "teal", "light", [YOU, H(BOSS)],
       sfx=[{"name": "slam", "beat": 1, "gain": 0.25}]),
    # 16 New trading accounts need the boss's signature.
    sc(W(66), [W(66), W(69), W(72)], O_FORM, ["cam", "cam", "cam"], cam(*O_TOP, push=0.25, dur=80), "teal", "light", [H(YOU), H(BOSS)], transition="whip"),
    # 17 [stonks] Autograph?
    sc(W(73), [W(73), W(73, at="end", plus=0.1)], O_FORM, ["stonks:talk:0.7+suit:look:35", "stonks:beg"], cam(*O_TWO, push=0.3, dur=25), "teal", "light", [YOU, BOSS_DESK]),
    # 18 You sign.
    sc(W(74), [W(74), W(75)], O_FORM, ["suit:click", "suit:type"], cam(*O_YOU, push=0.2, dur=25), "teal", "light", [at(YOU, pose="type"), H(BOSS)]),
    # 19 His name.  (+ pause: the signature)
    sc(W(76), [W(76), W(77), W(77, at="end", plus=0.5)], O_SIGNED, ["cam", "cam", "cam"], cam(*O_TOP, push=0.35, dur=60), "teal", "light", [H(YOU), H(BOSS)],
       sfx=[{"name": "crickets", "beat": 2, "gain": 0.25, "dur": 0.7}]),
    # 20 [stonks] Nice handwriting.
    sc(W(78), [W(78), W(79, at="end", plus=0.1)], O_SIGNED, ["stonks:talk:0.9+stonks:think", "suit:proud"], cam(*O_BOSS2, push=0.2, dur=30), "teal", "light",
       [YOU, at(BOSS_DESK, pose="think", look=-20)]),
    # 21 Every hero has a weakness.
    yd(W(80), [W(80), W(82), W(84)], ["suit:genius", "suit:look:15", "suit:proud"], cam([-1.2, 0.8, 3.8], [0.0, 2.3, 0.0], 36, push=0.4, dur=50), HERO, transition="whip",
       sfx=[{"name": "dun", "beat": 2, "gain": 0.3, "offset": 0.3}]),
    # 22 Yours is filing.
    sc(W(85), [W(85), W(87), W(87, at="end", plus=0.15)], O_FILING, ["suit:panic", "cam", "suit:beg"], cam(*O_CAB, push=0.3, dur=40), "teal", "light",
       [at(YOU, at=[-2.5, 0, 0.2], yaw=-0.9, pose="panic", look=-20), H(BOSS)]),
    # 23 One secret deal goes through normal paperwork.
    sc(W(88), [W(88), W(91), W(94)], O_TRAY, ["cam", "cam", "cam"], cam(*O_TRAYC, push=0.35, dur=80), "teal", "light", [H(YOU), H(BOSS)]),
    # 24 Accounting reads it.
    sc(W(95), [W(95), W(96), W(97)], ACC, ["label:0", "cam", "cam"], cam(*A_DESK, push=0.6, dur=50), "blue", "dark", [H(YOU), H(BOSS)], transition="whip",
       tags=[tag("ACCOUNTING", 84, y=1470)], sfx=[{"name": "ding", "beat": 1, "gain": 0.25}]),
    # 25 [suit] Not accounting!   (+ pause)
    sc(W(98), [W(98), W(99), W(99, at="end", plus=0.3)], O_TRAY, ["suit:panic+suit:talk:1.1", "shake", "suit:facepalm"], cam(*O_YOU, push=0.25, dur=30), "teal", "light",
       [at(YOU, pose="panic"), H(BOSS)]),
    # 26 True story: Yasuo Hamanaka, copper chief at Japanese trading giant Sumitomo,   (the regulator's own page)
    {"anchor": W(100), "component": "Shot", "theme": "light", "transition": "zoom", "long": True, "beats": [W(100), W(102), W(104), W(105), W(107), W(110)],
     "props": {"src": "cftc-head.png", "url": URL, "chrome": "browser", "source": "CFTC press release #4144-98, 11 May 1998",
               "cam": [{"x": 0.5, "y": 0.22, "zoom": 1.08}, {"x": 0.5, "y": 0.25, "zoom": 1.14}, {"x": 0.5, "y": 0.28, "zoom": 1.2}, {"x": 0.5, "y": 0.3, "zoom": 1.24},
                       {"x": 0.5, "y": 0.3, "zoom": 1.27}, {"x": 0.5, "y": 0.29, "zoom": 1.3}],
               "marks": [{"beat": 3, "kind": "underline", "x": 330, "y": 392, "w": 580, "h": 8},
                         {"beat": 5, "kind": "box", "x": 180, "y": 268, "w": 470, "h": 56}]}},
    # 27 caught in nineteen ninety-six.
    sc(W(111), [W(111), W(113), W(114)], O_NIGHT, ["suit:facepalm", "label:0", "suit:slump"], cam(*O_DESK, push=0.4, dur=60), "night", "dark", [at(YOU, pose="facepalm"), H(BOSS)],
       tags=[tag("1996", 150, y=1450)], transition="whip"),
    # 28 Eight years for fraud and forgery.
    sc(W(115), [W(115), W(116), W(118)], O_NIGHT, ["suit:slump", "stamp", "cam"], cam([1.7, 1.45, 3.3], [0.35, 1.15, 0.3], 38, push=0.4, dur=70), "night", "dark", [at(YOU, pose="slump"), H(BOSS)],
       stamp={"text": "8 YEARS", "x": 520, "y": 1470, "size": 130, "tone": "alert", "rot": -6}),
    # 29 [stonks] Still my hero.   (+ pause)
    sc(W(121), [W(121), W(123), W(123, at="end", plus=0.35)], O_END, ["stonks:talk:0.8", "stonks:look:35", "cam"], cam(*O_BOSS, push=0.2, dur=40), "night", "dark",
       [H(YOU), at(BOSS, look=0)]),
    # 30 The star nobody checks
    sc(W(124), [W(124), W(125), W(127)], O_END, ["cam", "cam", "cam"], cam(*O_POSTER_CU, push=0.3, dur=50), "night", "dark", [H(YOU), H(BOSS)]),
    # 31 is the one to check.   (held: the lit poster over thirty notebooks)
    sc(W(128), [W(128), W(130), W(132, at="end", plus=0.5)], O_END, ["stonks:beg", "label:0", "stonks:look:35"], cam(*O_WIDE, push=0.9, dur=110), "night", "dark",
       [H(YOU), BOSS], tags=[tag("CHECK THE STAR", 72, y=1470, tone="warm")], long=True),
]

sb = {"slug": "mr-five-percent", "format": "skit", "genre": "superhero", "bit": "office-hero", "topic_source": "plan",
      "theme": "light", "tail": 1.6, "captionScrim": True,
      "emphasis": ["two point six billion dollars", "ten years.", "a name.", "Mr Five Percent,", "five percent", "world's copper.", "No cape.", "A lanyard.",
                   "My hero.", "a secret.", "losing bets", "nineteen eighty-five.", "company's books.", "your notebooks.", "boss's signature.", "Autograph?",
                   "His name.", "Nice handwriting.", "a weakness.", "filing.", "normal paperwork.", "Accounting reads it.", "Not accounting!",
                   "Yasuo Hamanaka,", "Sumitomo,", "nineteen ninety-six.", "Eight years", "Still my hero.", "nobody checks", "one to check."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1, ensure_ascii=False)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes), "solids")
