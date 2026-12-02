import json, math, random

EP = "episodes/2026-12-02-the-custody-battle"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"
random.seed(7)


def W(n, **kw):
    d = {"word": n}; d.update(kw); return d


def cam(pos, look, fov, push=0.25, dur=70):
    p2 = [pos[0] + (look[0] - pos[0]) * push / 4, pos[1], pos[2] - push]
    return [{"pos": pos, "look": look, "fov": fov, "beat": -1}, {"pos": p2, "look": look, "fov": fov, "beat": 0, "dur": dur}]


def tag(text, size=84, x=520, y=1440, tone=None, raw=False):
    t = {"text": text, "x": x, "y": y, "size": size, "pill": True}
    w = len(text) * (size * 0.66 + 4) + size
    assert w <= 800 and x - w / 2 >= 120 and x + w / 2 <= 920 and y < 1540, (text, w)
    if tone: t["tone"] = tone
    if raw: t["raw"] = True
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


def ball(at, r, color, glow=None):
    d = {"shape": "ball", "at": at, "size": [r], "color": color}
    if glow: d["glow"] = glow
    return d


def cone(at, size, color, glow=None, rot=None):
    d = {"shape": "cone", "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    if rot: d["rot"] = rot
    return d


WOOD, DWOOD, PAN, PAN2 = "#8a5a2b", "#4a321f", "#6b4526", "#4a2f19"
GOLD, RED, CREAM, INK = "#f2c230", "#d8232a", "#f4ecd8", "#15171d"
HEART = "#ff2d3d"
CASE = "#d8f3ff"


def frame(cx, cy, cz, w, h, d, t=0.008, col=CASE):
    """a clear plastic case, drawn as its twelve edges"""
    out = []
    for sy in (-1, 1):
        for sz in (-1, 1):
            out.append(box([cx, cy + sy * h / 2, cz + sz * d / 2], [w, t, t], col, glow=0.9))
    for sx in (-1, 1):
        for sz in (-1, 1):
            out.append(box([cx + sx * w / 2, cy, cz + sz * d / 2], [t, h, t], col, glow=0.9))
    for sx in (-1, 1):
        for sy in (-1, 1):
            out.append(box([cx + sx * w / 2, cy + sy * h / 2, cz], [t, t, d], col, glow=0.9))
    return out


def heart(x, y, z, s=1.0, case=False):
    """the red swing tag"""
    out = [box([x, y, z], [0.06 * s, 0.06 * s, 0.008 * s], HEART, glow=0.85, rot=[0, 0, 18]), box([x, y, z + 0.006 * s], [0.03 * s, 0.012 * s, 0.004 * s], "#ffffff", glow=1, rot=[0, 0, 18])]
    if case: out += frame(x, y, z, 0.1 * s, 0.1 * s, 0.035 * s, 0.007 * s)
    return out


KINDS = {"bear": "#a8703a", "frog": "#3fa64a", "pig": "#f4a3b8", "duck": "#f6d13a", "bunny": "#e9e3da", "elephant": "#5b8fd9", "bear2": "#7b4fb0", "bear3": "#d4533a"}


def critter(x, y, z, s=1.0, kind="bear", yaw=0.0, tagged=True, case=False):
    """a floppy beanbag animal sitting up, facing +z (turned by yaw radians)"""
    col = KINDS[kind]
    c, sn = math.cos(yaw), math.sin(yaw)

    def P(dx, dy, dz):
        return [x + (dx * c + dz * sn) * s, y + dy * s, z + (-dx * sn + dz * c) * s]
    out = [ball(P(0, 0.085, 0), 0.09 * s, col), ball(P(0, 0.205, 0.01), 0.068 * s, col),
           ball(P(-0.085, 0.11, 0.04), 0.036 * s, col), ball(P(0.085, 0.11, 0.04), 0.036 * s, col),
           ball(P(-0.055, 0.035, 0.085), 0.042 * s, col), ball(P(0.055, 0.035, 0.085), 0.042 * s, col),
           ball(P(-0.026, 0.225, 0.066), 0.011 * s, INK), ball(P(0.026, 0.225, 0.066), 0.011 * s, INK)]
    k = kind.rstrip("23")
    if k == "bear":
        out += [ball(P(-0.05, 0.265, 0), 0.026 * s, col), ball(P(0.05, 0.265, 0), 0.026 * s, col), ball(P(0, 0.195, 0.062), 0.026 * s, "#f1dcc0"), ball(P(0, 0.2, 0.086), 0.009 * s, INK)]
    elif k == "frog":
        out += [ball(P(-0.035, 0.27, 0.02), 0.027 * s, "#f4f4ee"), ball(P(0.035, 0.27, 0.02), 0.027 * s, "#f4f4ee"), ball(P(-0.035, 0.275, 0.043), 0.011 * s, INK), ball(P(0.035, 0.275, 0.043), 0.011 * s, INK)]
    elif k == "pig":
        out += [ball(P(0, 0.195, 0.066), 0.027 * s, "#e77f9c"), ball(P(-0.045, 0.265, 0), 0.022 * s, "#e77f9c"), ball(P(0.045, 0.265, 0), 0.022 * s, "#e77f9c")]
    elif k == "duck":
        out += [cone(P(0, 0.195, 0.085), [0.026 * s, 0.06 * s], "#f08a1d", rot=[90, 0, 0])]
    elif k == "bunny":
        out += [cyl(P(-0.03, 0.31, 0), [0.016 * s, 0.13 * s], col), cyl(P(0.03, 0.31, 0), [0.016 * s, 0.13 * s], col), ball(P(0, 0.2, 0.07), 0.012 * s, "#f08aa6")]
    elif k == "elephant":
        out += [ball(P(-0.075, 0.215, -0.01), 0.04 * s, "#4a79c0"), ball(P(0.075, 0.215, -0.01), 0.04 * s, "#4a79c0"), ball(P(0, 0.175, 0.07), 0.022 * s, col), ball(P(0, 0.14, 0.085), 0.019 * s, col), ball(P(0, 0.108, 0.094), 0.016 * s, col)]
    if tagged:
        hp = P(-0.1, 0.27, 0.03)
        out += heart(hp[0], hp[1], hp[2], s, case)
    return out


def lobster(x, y, z, s=1.0, tagged=True, case=False):
    """a red beanbag lobster seen from above-front: head towards the camera (+z), claws out, tail fanned behind"""
    R, R2 = RED, "#b3161f"
    out = [ball([x, y + 0.055 * s, z + 0.02 * s], 0.06 * s, R), ball([x, y + 0.06 * s, z + 0.09 * s], 0.05 * s, R),
           box([x, y + 0.05 * s, z - 0.06 * s], [0.1 * s, 0.07 * s, 0.06 * s], R2), box([x, y + 0.045 * s, z - 0.115 * s], [0.085 * s, 0.06 * s, 0.05 * s], R),
           box([x, y + 0.04 * s, z - 0.16 * s], [0.07 * s, 0.05 * s, 0.045 * s], R2), box([x, y + 0.03 * s, z - 0.205 * s], [0.15 * s, 0.022 * s, 0.05 * s], R)]
    for sx in (-1, 1):
        out += [cyl([x + sx * 0.075 * s, y + 0.05 * s, z + 0.12 * s], [0.016 * s, 0.13 * s], R2, rot=[90, 0, -sx * 40]),
                ball([x + sx * 0.125 * s, y + 0.055 * s, z + 0.175 * s], 0.046 * s, R),
                cone([x + sx * 0.14 * s, y + 0.055 * s, z + 0.24 * s], [0.032 * s, 0.085 * s], R, rot=[90, 0, 0]),
                cone([x + sx * 0.1 * s, y + 0.055 * s, z + 0.23 * s], [0.018 * s, 0.06 * s], R2, rot=[90, 0, 0]),
                cyl([x + sx * 0.022 * s, y + 0.115 * s, z + 0.115 * s], [0.006 * s, 0.05 * s], R2),
                ball([x + sx * 0.022 * s, y + 0.145 * s, z + 0.115 * s], 0.015 * s, INK),
                cyl([x + sx * 0.035 * s, y + 0.15 * s, z + 0.17 * s], [0.004 * s, 0.2 * s], R2, rot=[55, 0, -sx * 18])]
        for i in range(3):
            out.append(cyl([x + sx * 0.085 * s, y + 0.025 * s, z + (0.03 - i * 0.045) * s], [0.007 * s, 0.07 * s], R2, rot=[0, 0, sx * 60]))
    if tagged:
        out += heart(x - 0.1 * s, y + 0.13 * s, z - 0.08 * s, s, case)
    return out


def mini_lobster(x, y, z, s, a):
    c, sn = math.cos(a), math.sin(a)
    return [ball([x, y + 0.05 * s, z], 0.06 * s, RED), ball([x + 0.08 * s * sn, y + 0.05 * s, z + 0.08 * s * c], 0.045 * s, RED),
            ball([x + 0.16 * s * sn + 0.07 * s * c, y + 0.05 * s, z + 0.16 * s * c - 0.07 * s * sn], 0.04 * s, "#b3161f"),
            ball([x + 0.16 * s * sn - 0.07 * s * c, y + 0.05 * s, z + 0.16 * s * c + 0.07 * s * sn], 0.04 * s, "#b3161f"),
            box([x - 0.1 * s * sn, y + 0.04 * s, z - 0.1 * s * c], [0.09 * s, 0.05 * s, 0.09 * s], "#b3161f", rot=[0, math.degrees(a), 0])]


def pile(x, z, n=15, s=1.25, r=0.34, skip_bear=False):
    """a heap of beanbag animals on the floor"""
    kinds = ["frog", "pig", "duck", "bunny", "elephant", "bear2", "bear3", "frog", "pig", "duck", "elephant", "bunny", "bear3", "bear2", "pig", "duck"]
    out = []
    rnd = random.Random(3)
    for i in range(n):
        a = i * 2.4
        rr = r * math.sqrt((i + 0.5) / n)
        lift = max(0.0, 0.2 * s * (1 - rr / r) * 1.6 - 0.04)
        out += critter(x + rr * math.cos(a), lift, z + rr * math.sin(a) * 0.7, s, kinds[i % len(kinds)], yaw=rnd.uniform(-0.7, 0.7))
    if not skip_bear:
        out += critter(x, 0.2 * s * 1.45, z + 0.02, s * 1.12, "bear", yaw=0.0)
    return out


def H(a): return dict(a, hidden=True)


# ---------------------------------------------------------------- the family courtroom (x = 0)
CARPET = "#6f7f95"


def court(x=0.0):
    out = [box([x, 0.02, 0.5], [12, 0.04, 10], CARPET), box([x, 4.5, -2.9], [14, 9, 0.1], PAN)]
    for i in range(-4, 5):
        out.append(box([x + i * 1.2, 4.5, -2.84], [0.08, 9, 0.06], PAN2))
    out += [box([x, 1.1, -2.84], [12, 0.1, 0.06], PAN2), box([x, 3.6, -2.84], [12, 0.1, 0.06], PAN2)]
    # the bench: tall, empty; a high-backed chair with nobody in it, a round seal on the wall, two lamps
    out += [box([x, 0.8, -1.9], [2.7, 1.6, 0.6], WOOD), box([x, 1.63, -1.85], [2.9, 0.08, 0.8], DWOOD), box([x, 0.85, -1.59], [2.2, 1.1, 0.03], PAN2),
            box([x, 2.25, -2.45], [0.75, 1.3, 0.12], "#3a1f1f"), box([x, 2.95, -2.45], [0.85, 0.12, 0.14], DWOOD),
            cyl([x, 3.9, -2.82], [0.5, 0.05], GOLD, rot=[90, 0, 0]), cyl([x, 3.9, -2.79], [0.4, 0.05], "#2a3f6b", rot=[90, 0, 0]), cyl([x, 3.9, -2.76], [0.14, 0.05], GOLD, rot=[90, 0, 0]),
            box([x - 0.9, 1.7, -1.75], [0.3, 0.05, 0.12], GOLD), cyl([x + 0.95, 1.78, -1.8], [0.03, 0.24], "#2e3b2e"), cone([x + 0.95, 1.95, -1.8], [0.11, 0.14], "#3fa66a", glow=0.8)]
    return out


CTX = 132.0
CX_SUIT, CX_STO = CTX - 0.66, CTX + 0.66
C_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [CX_SUIT, 0, 0.75], "yaw": 0.55, "pose": "relax"}
C_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [CX_STO, 0, 0.75], "yaw": -0.55, "pose": "relax"}
PZ = 0.95
COURT = court(CTX) + pile(CTX, PZ)
COURT_BEAR = court(CTX) + critter(CTX, 0.0, PZ, 1.7, "bear")

# ---------------------------------------------------------------- the gift shop shelf (x = 12)
GX = 12.0


def shelf(x, z=-0.3, w=1.36, missing=(), cases=False, lob=True, s=1.2, wall="#f7ead0"):
    out = [box([x, 0.02, 0.5], [10, 0.04, 8], "#e8dcc4"), box([x, 2.4, z - 0.32], [10, 4.8, 0.1], wall),
           box([x - w / 2 - 0.03, 1.15, z], [0.06, 2.3, 0.44], "#f4f1ea"), box([x + w / 2 + 0.03, 1.15, z], [0.06, 2.3, 0.44], "#f4f1ea"), box([x, 2.3, z], [w + 0.12, 0.06, 0.44], "#f4f1ea")]
    rows = [(0.55, ["pig", "duck", "bunny", "frog"]), (1.1, ["bear", "LOB", "elephant", "bear2"]), (1.65, ["frog", "bear3", "duck", "pig"])]
    n = 0
    for y, ks in rows:
        out.append(box([x, y, z], [w, 0.05, 0.44], "#f4f1ea"))
        for i, k in enumerate(ks):
            px = x - w / 2 + w / 8 + i * w / 4
            n += 1
            if n in missing: continue
            if k == "LOB":
                if lob: out += lobster(px, y + 0.03, z - 0.02, s * 0.95, case=cases)
            else:
                out += critter(px, y + 0.025, z + 0.02, s, k, case=cases)
    return out


SHOP = shelf(GX) + [box([GX + 0.3, 2.55, -0.55], [0.9, 0.3, 0.03], "#ff7aa8", glow=0.7), box([GX - 0.45, 2.55, -0.55], [0.35, 0.3, 0.03], "#3bc9ee", glow=0.7)]
SHOP_GAPS = shelf(GX, missing=(2, 6, 7, 11), lob=False) + SHOP[-2:]

# ---------------------------------------------------------------- the retired lobster on its plinth (x = 24)
LX = 24.0


def plinth_room(x, cash=False):
    out = [box([x, 0.02, 0.5], [10, 0.04, 8], "#2a2233"), box([x, 2.4, -2.2], [10, 4.8, 0.1], "#3a2c4a"),
           cyl([x, 0.45, 0], [0.3, 0.9], "#f4f1ea"), cyl([x, 0.92, 0], [0.36, 0.05], GOLD), cyl([x, 3.9, 0.2], [0.22, 0.12], "#fff3c4", glow=1)]
    out += lobster(x, 0.95, -0.03, 1.5)
    for sx in (-1, 1):
        out += [cyl([x + sx * 0.72, 0.45, 0.75], [0.03, 0.9], GOLD), ball([x + sx * 0.72, 0.93, 0.75], 0.055, GOLD)]
    out.append(cyl([x, 0.78, 0.75], [0.022, 1.44], "#a3182a", rot=[0, 0, 90]))
    if cash:
        for i in range(5):
            out.append(box([x - 0.3 + i * 0.012, 0.03 + 0.012 * i, 1.25], [0.2, 0.012, 0.1], "#5fae6b" if i % 2 else "#4a9458", rot=[0, 12 * i - 20, 0]))
    return out


PLINTH = plinth_room(LX)
P_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [LX - 0.62, 0, 1.25], "yaw": 0.6, "pose": "relax"}
P_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [LX + 0.62, 0, 1.25], "yaw": -0.6, "pose": "relax"}

# ---------------------------------------------------------------- millions were made (x = 36)
MX = 36.0
MILLIONS = [box([MX, 0.02, 0.5], [14, 0.04, 12], "#cfd4dc"), box([MX, 2.6, -4.2], [14, 5.2, 0.1], "#9aa3b2")]
for i in range(5):
    MILLIONS.append(box([MX - 4 + i * 2, 4.4, -1.0], [1.2, 0.06, 0.2], "#eaf2ff", glow=1))
_r = random.Random(11)
for i in range(150):
    a = _r.uniform(0, 6.28)
    rr = 2.1 * math.sqrt(_r.random())
    px, pz = MX + rr * math.cos(a) * 0.8, -1.0 + rr * math.sin(a) * 0.9
    hgt = max(0.0, 1.5 * (1 - rr / 2.1)) * _r.uniform(0.75, 1.0)
    MILLIONS += mini_lobster(px, hgt, pz, 1.9, _r.uniform(0, 6.28))
for i in range(26):
    MILLIONS += mini_lobster(MX + _r.uniform(-1.3, 1.3), 0.0, _r.uniform(0.9, 2.2), 1.9, _r.uniform(0, 6.28))
MILLIONS += lobster(MX - 0.45, 0.0, 3.3, 1.5) + lobster(MX + 0.3, 0.0, 3.7, 1.5) + lobster(MX + 0.75, 0.0, 2.9, 1.5)

# ---------------------------------------------------------------- the guidebook (x = 48)
BX = 48.0
BOOKX = BX + 0.3
BOOK = [box([BX, 0.02, 0.5], [10, 0.04, 8], "#dff3ee"), box([BX, 2.4, -1.8], [10, 4.8, 0.1], "#2fb7a3"),
        box([BOOKX, 0.4, 0], [0.5, 0.8, 0.4], WOOD), box([BOOKX, 0.82, 0], [0.7, 0.05, 0.5], DWOOD),
        box([BOOKX, 1.38, -0.05], [0.78, 1.04, 0.1], "#1f3f8a", rot=[-8, 0, 0]), box([BOOKX - 0.37, 1.38, -0.04], [0.05, 1.04, 0.11], "#16306b", rot=[-8, 0, 0]),
        box([BOOKX + 0.02, 1.36, 0.0], [0.72, 0.98, 0.06], "#fbf7ea", rot=[-8, 0, 0])]
for i in range(6):   # the cover: a chart that only goes up, ten years of it
    h = 0.07 + i * 0.085
    BOOK.append(box([BOOKX - 0.22 + i * 0.09, 1.08 + h / 2, 0.06 - (h / 2 + 0.3) * 0.02], [0.06, h, 0.03], GOLD, glow=0.9, rot=[-8, 0, 0]))
BOOK += [box([BOOKX + 0.01, 1.74, 0.0], [0.5, 0.07, 0.03], "#ffffff", glow=0.9, rot=[-8, 0, 0]), box([BOOKX + 0.01, 1.66, 0.01], [0.34, 0.035, 0.03], "#9fc0ff", glow=0.8, rot=[-8, 0, 0])]
BOOK += critter(BOOKX - 0.22, 0.845, 0.16, 0.8, "bear") + critter(BOOKX + 0.24, 0.845, 0.17, 0.8, "frog")
B_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [BX - 0.52, 0, 0.35], "yaw": 0.75, "pose": "scroll"}

# ---------------------------------------------------------------- raised right: every tag in a plastic case (x = 60)
NX = 60.0
SHX = NX + 0.22
NURSERY = shelf(SHX, w=1.1, cases=True, wall="#cfe0ff") + [box([NX - 1.1, 2.3, -0.6], [0.5, 0.6, 0.03], "#ffe6a8", glow=0.6)]
N_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [NX - 0.62, 0, 0.75], "yaw": 0.5, "pose": "proud"}
# the lobster on a side table, in a case of his own
TX_, TZ_ = NX + 12.35, 1.0
TABLE = [box([NX + 12, 0.02, 0.5], [10, 0.04, 8], "#e8dcc4"), box([NX + 12, 2.4, -1.4], [10, 4.8, 0.1], "#cfe0ff"),
         cyl([TX_, 0.4, TZ_], [0.06, 0.8], DWOOD), cyl([TX_, 0.82, TZ_], [0.36, 0.05], WOOD)] + lobster(TX_, 0.86, TZ_ - 0.02, 1.7, case=False) + frame(TX_, 1.06, TZ_ + 0.03, 0.62, 0.4, 0.9, 0.012)
T_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [NX + 12 - 0.3, 0, 1.0], "yaw": 0.5, "pose": "proud"}

# ---------------------------------------------------------------- waiting for the jump: a beige 1999 computer (x = 84)
WX = 84.0
DKX, DH = WX - 0.5, 0.805


def pc_room(x, state="flat", bear=True):
    dx = x - 0.5
    out = [box([x, 0.02, 0.5], [10, 0.04, 8], "#3a3550"), box([x, 2.4, -1.8], [10, 4.8, 0.1], "#2b2740"),
           box([dx, 0.78, 0.2], [0.9, 0.05, 0.6], "#c9c2b4"), box([dx - 0.4, 0.39, 0.2], [0.05, 0.78, 0.54], "#5b6270"), box([dx + 0.4, 0.39, 0.2], [0.05, 0.78, 0.54], "#5b6270"),
           box([dx, DH + 0.24, 0.1], [0.56, 0.46, 0.46], "#d9cfb8"), box([dx, DH + 0.03, 0.14], [0.3, 0.06, 0.3], "#c6bca4"),
           box([dx, DH + 0.26, 0.335], [0.46, 0.35, 0.01], "#0b1a2b", glow=0.95), box([dx, DH + 0.012, 0.42], [0.42, 0.024, 0.14], "#e6dcc6")]
    if state == "flat":
        out.append(box([dx, DH + 0.2, 0.342], [0.4, 0.014, 0.004], "#f4f1ea", glow=1))
    else:
        pts = [(-0.19, 0.36), (-0.1, 0.35), (-0.02, 0.3), (0.06, 0.22), (0.14, 0.15), (0.2, 0.12)]
        for (ax, ay), (bx_, by) in zip(pts, pts[1:]):
            ln = math.hypot(bx_ - ax, by - ay)
            out.append(box([dx + (ax + bx_) / 2, DH + (ay + by) / 2, 0.342], [ln + 0.01, 0.014, 0.004], "#f4f1ea", glow=1, rot=[0, 0, math.degrees(math.atan2(by - ay, bx_ - ax))]))
    if bear: out += critter(dx + 0.36, DH + 0.01, 0.4, 0.75, "bear")
    return out


W_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [WX + 0.2, 0, 0.3], "yaw": -0.5, "pose": "think"}
W_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [WX + 0.68, 0, 0.05], "yaw": -0.6, "pose": "relax"}

# ---------------------------------------------------------------- everyone sells: a tipped-over box of them (x = 96)
SX = 96.0
SELL = [box([SX, 0.02, 0.5], [10, 0.04, 8], "#3a3550"), box([SX, 2.4, -2.0], [10, 4.8, 0.1], "#2b2740")]
_k = ["frog", "pig", "duck", "bunny", "elephant", "bear2", "bear3", "bear"]
_r = random.Random(5)
for i in range(34):
    a = _r.uniform(0, 6.28); rr = 0.95 * math.sqrt(_r.random())
    SELL += critter(SX + rr * math.cos(a), max(0, 0.5 * (1 - rr / 0.95)) * _r.uniform(0.6, 1), 0.3 + rr * math.sin(a) * 0.7, 1.25, _k[i % 8], yaw=_r.uniform(-1.2, 1.2), tagged=(i % 3 == 0))

# ---------------------------------------------------------------- 2015: a tub in the attic (x = 108)
AX = 108.0
ATTIC = [box([AX, 0.02, 0.5], [10, 0.04, 8], "#5a4632"), box([AX, 2.0, -1.6], [10, 4.0, 0.1], "#3d2f22")]
for i in range(-3, 4):
    ATTIC.append(box([AX + i * 0.9, 2.3, -1.2], [0.1, 3.2, 0.1], "#2c2118", rot=[25, 0, 0]))
ATTIC += [ball([AX + 0.5, 2.5, 0.2], 0.07, "#ffe9a8", glow=1), cyl([AX + 0.5, 2.9, 0.2], [0.006, 0.7], INK)]
TUB = "#6fa3c7"
ATTIC += [box([AX, 0.04, 0.3], [1.1, 0.04, 0.7], TUB), box([AX - 0.55, 0.28, 0.3], [0.04, 0.5, 0.7], TUB), box([AX + 0.55, 0.28, 0.3], [0.04, 0.5, 0.7], TUB),
          box([AX, 0.28, -0.05], [1.1, 0.5, 0.04], TUB), box([AX, 0.28, 0.65], [1.1, 0.5, 0.04], "#86b7d9"), box([AX - 0.9, 0.05, 0.9], [1.14, 0.05, 0.74], "#5b8fb3", rot=[0, 25, 0])]
_r = random.Random(9)
for i in range(14):
    ATTIC += critter(AX - 0.4 + (i % 5) * 0.2 + _r.uniform(-0.03, 0.03), 0.3 + (i // 5) * 0.11, 0.12 + (i % 3) * 0.17, 1.05, _k[i % 8], yaw=_r.uniform(-0.5, 0.5), tagged=(i % 2 == 0))

# ---------------------------------------------------------------- back on the floor: you, and the lobster (x = 120)
FX = 120.0
END = court(FX) + [cyl([FX + 0.42, 0.4, 0.8], [0.06, 0.8], DWOOD), cyl([FX + 0.42, 0.82, 0.8], [0.34, 0.05], WOOD)] + lobster(FX + 0.42, 0.86, 0.78, 1.6) + frame(FX + 0.42, 1.05, 0.83, 0.58, 0.38, 0.86, 0.012)
E_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [FX - 0.4, 0, 0.8], "yaw": 0.5, "pose": "relax"}


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, stamp=None, long=False, transition="cut"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


def at(a, x): return dict(a, at=[a["at"][0] + x, 0, a["at"][2]])


BOTH = [C_YOU, C_STO]
NOBODY = [H(C_YOU), H(C_STO)]
SHOT = {"src": "lvsun_head.png", "chrome": "browser", "width": 900, "url": "lasvegassun.com/news/1999/nov/05/",
        "source": "Las Vegas Sun, 5 Nov 1999"}
CW = ([0.15, 1.25, 6.6], [0.0, 1.05, 0], 38)
CWC = ([CTX + 0.15, 1.25, 6.6], [CTX, 1.05, 0], 38)

scenes = [
    # 1 You and your ex are on a courtroom floor,
    sc(W(0), [W(0), W(3), W(7)], COURT, ["label:0+suit:look:25", "stonks:look:-25", "cam"], cam(*CWC, push=0.7, dur=80),
       "day", "light", BOTH, tags=[tag("UP TO $5,000", 80, tone="warm")]),
    # 2 splitting Beanie Babies worth up to five thousand dollars.   (the pile)
    sc(W(9), [W(9), W(12), W(15)], COURT, ["cam", "cam", "cam"], cam([CTX + 0.25, 1.15, PZ + 2.3], [CTX, 0.3, PZ], 34, push=0.5, dur=100),
       "day", "light", NOBODY, long=True),
    # 3 Judge's orders.   (the bench, from the floor; nobody in the chair)
    sc(W(18), [W(18), W(19)], COURT, ["cam", "cam"], cam([CTX + 0.5, 0.45, 3.4], [CTX, 2.1, -2.0], 46, push=0.3, dur=40),
       "day", "light", NOBODY, sfx=[{"name": "slam", "beat": 1, "offset": 0.1, "gain": 0.25}]),
    # 4 [suit] The bear.
    sc(W(20), [W(20), W(21, at="end", plus=0.1)], COURT, ["suit:point+suit:talk:0.8", "stonks:panic"], cam([CTX - 0.1, 1.3, 5.2], [CTX - 0.05, 1.0, 0.5], 38, push=0.2, dur=30),
       "day", "light", BOTH),
    # 5 [stonks] Weekends?
    sc(W(22), [W(22), W(22, at="end", plus=0.1)], COURT, ["stonks:beg+stonks:talk:0.8", "suit:look:20"], cam([CTX + 0.75, 1.4, 3.75], [CTX + 0.55, 1.22, 0.75], 30, push=0.2, dur=28),
       "day", "light", BOTH),
    # 6 [suit] No.
    sc(W(23), [W(23), W(23, at="end", plus=0.15)], COURT, ["suit:talk:0.45", "suit:look:-30"], cam([CTX - 0.75, 1.45, 3.9], [CTX - 0.6, 1.36, 0.75], 30, push=0.15, dur=25),
       "day", "light", BOTH),
    # 7 Nobody asks the bear. (+pause)   (the bear, alone on the carpet between two pairs of shoes)
    sc(W(24), [W(24), W(26), W(27, at="end", plus=0.3)], COURT_BEAR, ["cam", "cam", "cam"], cam([CTX + 0.12, 0.62, PZ + 1.7], [CTX, 0.26, PZ], 30, push=0.45, dur=90),
       "day", "light", BOTH, long=True),
    # 8 Rewind. A beanbag animal: five dollars new.
    sc(W(28), [W(28), W(30), W(32)], SHOP, ["cam", "cam", "label:0"], cam([GX + 0.1, 1.25, 4.3], [GX, 1.2, -0.3], 34, push=0.5, dur=90),
       "pink", "light", NOBODY, transition="whip", long=True, sfx=[{"name": "whoosh", "beat": 0, "gain": 0.3}], tags=[tag("$5 NEW", 96)]),
    # 9 The maker retires a few.
    sc(W(35), [W(35), W(37), W(39)], SHOP_GAPS, ["cam", "stamp", "cam"], cam([GX - 0.1, 1.3, 3.9], [GX, 1.2, -0.3], 34, push=0.3, dur=50),
       "pink", "light", NOBODY, stamp={"text": "RETIRED", "x": 540, "y": 1420, "size": 130, "tone": "alert", "rot": -6}),
    # 10 No more lobster. Ever.
    sc(W(40), [W(40), W(42), W(43)], PLINTH, ["cam", "cam", "cam"], cam([LX + 0.25, 1.8, 3.3], [LX, 1.02, 0.05], 32, push=0.5, dur=60),
       "night", "dark", [H(P_YOU), H(P_STO)], transition="whip", sfx=[{"name": "dun", "beat": 2, "gain": 0.22}]),
    # 11 Retired ones look rare,
    sc(W(44), [W(44), W(46)], PLINTH, ["cam", "cam"], cam([LX - 0.35, 1.6, 2.5], [LX, 1.05, 0.05], 30, push=0.25, dur=40),
       "night", "dark", [H(P_YOU), H(P_STO)]),
    # 12 but millions were made.
    sc(W(48), [W(48), W(49), W(51)], MILLIONS, ["cam", "label:0", "cam"], cam([MX + 0.3, 2.6, 6.4], [MX, 0.7, -0.8], 40, push=0.7, dur=60),
       "day", "light", [H(P_YOU), H(P_STO)], transition="whip", tags=[tag("MILLIONS MADE", 70, tone="warm")]),
    # 13 Adults pay hundreds to resell for more.
    sc(W(52), [W(52), W(54), W(56)], plinth_room(LX, cash=True), ["suit:beg", "stonks:cheer", "suit:point"], cam([LX + 0.2, 1.45, 5.9], [LX, 1.05, 0.5], 36, push=0.4, dur=70),
       "night", "dark", [P_YOU, P_STO], sfx=[{"name": "cash", "beat": 1, "gain": 0.22}]),
    # 14 A bestselling guidebook forecasts their prices ten years ahead.
    sc(W(59), [W(59), W(62), W(65)], BOOK, ["cam", "suit:genius", "label:0"], cam([BX + 0.15, 1.35, 4.3], [BX + 0.05, 1.0, 0], 36, push=0.5, dur=100),
       "teal", "light", [B_YOU, H(C_STO)], transition="whip", long=True, tags=[tag("10 YEARS AHEAD", 66)]),
    # 15 You raise them right. No hugs.
    sc(W(68), [W(68), W(72), W(73, at="end")], NURSERY, ["suit:proud", "suit:beg", "suit:slump"], cam([NX + 0.05, 1.4, 4.9], [NX - 0.05, 1.15, 0], 36, push=0.4, dur=70),
       "blue", "light", [N_YOU, H(C_STO)], transition="whip"),
    # 16 A plastic case for every tag.   (one bear's tag, in its case)
    sc(W(74), [W(74), W(76), W(79)], NURSERY, ["cam", "cam", "cam"],
       cam([SHX - 0.55 + 0.12, 1.5, 0.75], [SHX - 0.55 + 0.275 * 0 - 0.12 + 0.14, 1.36, -0.27], 30, push=0.2, dur=60), "blue", "light", [H(N_YOU), H(C_STO)]),
    # 17 [stonks] College fund.
    sc(W(80), [W(80), W(81, at="end")], TABLE, ["stonks:point+stonks:talk:0.9", "stonks:proud"], cam([NX + 12.05, 1.35, 4.1], [NX + 12.02, 1.12, 1.0], 36, push=0.2, dur=28),
       "blue", "light", [H(N_YOU), T_STO], transition="whip"),
    # 18 It's a lobster.
    sc(W(82), [W(82), W(84), W(84, at="end", plus=0.25)], TABLE, ["cam", "cam", "cam"], cam([TX_ + 0.1, 1.55, TZ_ + 2.2], [TX_, 1.0, TZ_ + 0.05], 30, push=0.3, dur=35),
       "blue", "light", [H(N_YOU), H(T_STO)]),
    # 19 More animals retire. Everyone waits for the price jump. (+pause)
    sc(W(85), [W(85), W(88), W(92), W(93, at="end", plus=0.2)], pc_room(WX), ["suit:think", "stonks:lean", "suit:look:-20", "stonks:look:-25"],
       cam([WX - 0.1, 1.5, 5.3], [WX - 0.12, 1.12, 0.2], 36, push=0.6, dur=140), "night", "dark", [W_YOU, W_STO], transition="whip", long=True,
       sfx=[{"name": "tick", "beat": 3, "gain": 0.3, "dur": 1.2}]),
    # 20 Nothing.   (the line on the screen: flat)
    sc(W(94), [W(94), W(94, at="end", plus=0.1)], pc_room(WX), ["cam", "cam"], cam([DKX + 0.08, 1.12, 1.75], [DKX, 1.06, 0.33], 30, push=0.15, dur=25),
       "night", "dark", [H(W_YOU), H(W_STO)], sfx=[{"name": "crickets", "beat": 0, "gain": 0.3, "dur": 0.8}]),
    # 21 No jump, no reason to hold a beanbag.
    sc(W(95), [W(95), W(97), W(100)], pc_room(WX), ["suit:shrug", "stonks:shrug", "suit:facepalm"], cam([WX + 0.5, 1.42, 3.5], [WX + 0.42, 1.28, 0.2], 36, push=0.25, dur=70),
       "night", "dark", [W_YOU, W_STO]),
    # 22 Everyone sells.
    sc(W(103), [W(103), W(104), W(104, at="end", plus=0.2)], SELL, ["cam", "mood:doom", "cam"], cam([SX + 0.3, 1.9, 4.2], [SX, 0.4, 0.2], 36, push=0.5, dur=40),
       "night", "dark", [H(W_YOU), H(W_STO)], transition="whip", sfx=[{"name": "trombone", "beat": 1, "offset": 0.1, "gain": 0.2}]),
    # 23 The courtroom was real: Las Vegas, November 1999.   (the receipt)
    {"anchor": W(105), "component": "Shot", "theme": "light", "transition": "zoom", "long": True, "beats": [W(105), W(107), W(109), W(111), W(112), W(112, at="end", plus=0.15)],
     "props": dict(SHOT, cam=[{"x": 0.5, "y": 0.3, "zoom": 1.0}, {"x": 0.5, "y": 0.34, "zoom": 1.0}, {"x": 0.5, "y": 0.38, "zoom": 1.0}, {"x": 0.5, "y": 0.42, "zoom": 1.05}, {"x": 0.5, "y": 0.46, "zoom": 1.05}, {"x": 0.5, "y": 0.5, "zoom": 1.05}],
                   marks=[{"beat": 3, "kind": "box", "x": 34, "y": 386, "w": 730, "h": 54}])},
    # 24 By 2015, the writer who studied the crash valued most at about fifty cents.
    sc(W(113), [W(113), W(116), W(121), W(125)], ATTIC, ["cam", "cam", "cam", "label:0"], cam([AX + 0.35, 1.75, 3.6], [AX, 0.45, 0.3], 34, push=0.7, dur=150),
       "night", "dark", NOBODY, transition="whip", long=True, tags=[tag("ABOUT 50¢ EACH", 70, tone="warm")]),
    # 25 You got the lobster.
    sc(W(127), [W(127), W(129)], END, ["suit:look:-30", "cam"], cam([FX + 0.1, 1.35, 5.4], [FX, 1.05, 0.5], 36, push=0.3, dur=40),
       "day", "light", [E_YOU, H(C_STO)], transition="whip"),
    # 26 Full custody. (+pause)
    sc(W(131), [W(131), W(132, at="end", plus=0.25), W(132, at="end", plus=1.0)], END, ["suit:proud", "suit:look:-30", "suit:slump"], cam([FX + 0.02, 1.4, 4.4], [FX + 0.02, 1.12, 0.8], 38, push=0.25, dur=60),
       "day", "light", [E_YOU, H(C_STO)], long=True),
    # 27 A price guide is not a buyer.   (held: you, the lobster, the empty bench)
    sc(W(133), [W(133), W(134), W(139, at="end", plus=0.2)], END, ["suit:slump", "label:0", "cam"], cam([FX + CW[0][0], CW[0][1], CW[0][2] - 0.6], [FX, 1.05, 0], CW[2], push=-0.3, dur=150),
       "day", "light", [E_YOU, H(C_STO)], long=True, tags=[tag("GUIDE ≠ BUYER", 72, x=520, y=640, tone="warm")]),
]

sb = {"slug": "the-custody-battle", "format": "skit", "genre": "tearjerker", "bit": "mock-tragedy", "topic_source": "plan",
      "theme": "light", "tail": 1.7,
      "emphasis": ["courtroom floor,", "Beanie Babies", "five thousand dollars.", "Judge's orders.", "The bear.", "Weekends?", "No.", "Nobody asks",
                   "five dollars", "retires a few.", "No more lobster.", "look rare,", "millions were made.", "pay hundreds", "ten years ahead.",
                   "No hugs.", "plastic case", "College fund.", "a lobster.", "price jump.", "Nothing.", "Everyone sells.", "was real:", "November 1999.",
                   "fifty cents.", "Full custody.", "not a buyer."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes), "solids")
