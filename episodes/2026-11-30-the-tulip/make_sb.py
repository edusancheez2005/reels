import json

EP = "episodes/2026-11-30-the-tulip"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"


def W(n, **kw):
    d = {"word": n}; d.update(kw); return d


def cam(pos, look, fov, push=0.25, dur=70):
    p2 = [pos[0] + (look[0] - pos[0]) * push / 4, pos[1], pos[2] - push]
    return [{"pos": pos, "look": look, "fov": fov, "beat": -1}, {"pos": p2, "look": look, "fov": fov, "beat": 0, "dur": dur}]


def tag(text, size=84, x=540, y=450, tone=None):
    t = {"text": text, "x": x, "y": y, "size": size, "pill": True}
    assert len(text) * (size * 0.66 + 4) + size <= 800, text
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


def ball(at, r, color, glow=None):
    d = {"shape": "ball", "at": at, "size": [r], "color": color}
    if glow: d["glow"] = glow
    return d


def cone(at, size, color, glow=None, rot=None):
    d = {"shape": "cone", "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    if rot: d["rot"] = rot
    return d


WOOD, DWOOD, BRICK = "#7a5230", "#4a321f", "#a04a32"


def pot(x, y, z, s=1.0, soil=True):
    out = [cyl([x, y + 0.07 * s, z], [0.1 * s, 0.14 * s], "#c8693a"), cyl([x, y + 0.14 * s, z], [0.118 * s, 0.035 * s], "#d97a48")]
    if soil: out.append(cyl([x, y + 0.16 * s, z], [0.098 * s, 0.012 * s], "#2e1f14"))
    return out


def house(x, y, z, s=1.0):
    """a Dutch canal house: brick, a stepped gable, lit windows"""
    out = [box([x, y + 1.5 * s, z], [1.6 * s, 3.0 * s, 1.2 * s], BRICK), box([x, y + 3.2 * s, z], [1.2 * s, 0.4 * s, 1.2 * s], BRICK),
           box([x, y + 3.6 * s, z], [0.8 * s, 0.4 * s, 1.2 * s], BRICK), box([x, y + 4.0 * s, z], [0.4 * s, 0.4 * s, 1.2 * s], BRICK),
           box([x, y + 0.5 * s, z + 0.61 * s], [0.4 * s, 1.0 * s, 0.03 * s], "#2f4f3a")]
    for r in range(2):
        for c in (-1, 1):
            out.append(box([x + c * 0.45 * s, y + (1.55 + r * 0.9) * s, z + 0.61 * s], [0.36 * s, 0.55 * s, 0.03 * s], "#ffe08a", glow=0.9))
    out.append(box([x, y + 3.3 * s, z + 0.61 * s], [0.3 * s, 0.4 * s, 0.03 * s], "#ffe08a", glow=0.9))
    return out


def table(x, z, r=0.42, h=0.8):
    return [cyl([x, h, z], [r, 0.05], WOOD), cyl([x, h / 2, z], [0.06, h], DWOOD), cyl([x, 0.02, z], [0.26, 0.04], DWOOD)]


def candle(x, y, z):
    return [cyl([x, y + 0.07, z], [0.022, 0.14], "#f4ecd8"), cone([x, y + 0.18, z], [0.02, 0.07], "#ffb347", glow=1)]


def contract(x, y, z, yaw=0):
    out = [box([x, y + 0.004, z], [0.26, 0.008, 0.34], "#f4e6c2", glow=0.45, rot=[0, yaw, 0])]
    for i in range(5):
        out.append(box([x, y + 0.01, z - 0.11 + i * 0.045], [0.18, 0.003, 0.012], "#4a3a2a", rot=[0, yaw, 0]))
    out.append(cyl([x + 0.07, y + 0.014, z + 0.12], [0.03, 0.012], "#c21f2f"))
    return out


RED, CREAM, GREEN = "#d0202f", "#fff6e6", "#3f9a4f"


def tulip(x, y0, z, s=1.0, lying=False, striped=True, col=RED):
    """a tulip: stem, two leaves, a cup of petals; striped = cream with red flames (a 'broken' tulip)"""
    def at(lx, ly, lz): return [x + ly, y0 + lx, z + lz] if lying else [x + lx, y0 + ly, z + lz]
    R = [0, 0, -90] if lying else None
    base = CREAM if striped else col
    out = [cyl(at(0, 0.25 * s, 0), [0.014 * s, 0.5 * s], GREEN, rot=R)]
    if not lying:
        out += [cone([x - 0.07 * s, y0 + 0.2 * s, z], [0.045 * s, 0.4 * s], GREEN, rot=[0, 0, 16]), cone([x + 0.07 * s, y0 + 0.17 * s, z], [0.045 * s, 0.34 * s], GREEN, rot=[0, 0, -16])]
    out += [ball(at(0, 0.53 * s, 0), 0.075 * s, base), cyl(at(0, 0.585 * s, 0), [0.075 * s, 0.11 * s], base, rot=R)]
    for i, (dx, dz) in enumerate([(-0.045, 0.02), (0, 0.045), (0.045, 0.02), (-0.03, -0.04), (0.03, -0.04)]):
        out.append(cone(at(dx * s, 0.69 * s, dz * s), [0.042 * s, 0.13 * s], (RED if i % 2 == 0 else CREAM) if striped else col, rot=R))
    if striped:
        import math
        for k in range(7):
            a = -1.3 + k * 0.43
            out.append(cyl(at(0.074 * s * math.sin(a), 0.575 * s, 0.074 * s * math.cos(a)), [0.011 * s, 0.17 * s], RED, rot=R))
    return out


def little(x, z, col, h=0.42):
    return [cyl([x, h / 2, z], [0.012, h], GREEN), cone([x, h + 0.02, z], [0.05, 0.13], col, rot=[180, 0, 0]), ball([x, h + 0.1, z], 0.045, col)]


def peg(x, z, shirt="#3d5a80", h=1.0, hat="tall"):
    out = [cyl([x, h / 2, z], [0.17, h], shirt), ball([x, h + 0.15, z], 0.16, "#e2b48c")]
    if hat == "tall":
        out += [cyl([x, h + 0.27, z], [0.3, 0.03], "#1f1f24"), cyl([x, h + 0.42, z], [0.15, 0.3], "#1f1f24"), cyl([x, h * 0.86, z], [0.19, 0.08], "#f4f1ea")]
    elif hat == "cap":
        out += [cyl([x, h + 0.29, z], [0.17, 0.07], "#f4f1ea"), cyl([x, h + 0.34, z], [0.05, 0.05], "#2a5db0")]
        for i in range(4):
            out.append(cyl([x, 0.25 + i * 0.2, z], [0.175, 0.06], "#f4f1ea"))
    return out


def barrel(x, z, h=0.9, r=0.34):
    return [cyl([x, h / 2, z], [r, h], "#8a5a2b"), cyl([x, h * 0.22, z], [r + 0.012, 0.05], "#3a2a1c"), cyl([x, h * 0.78, z], [r + 0.012, 0.05], "#3a2a1c"),
            cyl([x, h + 0.005, z], [r - 0.03, 0.02], "#a06a36")]


def room(x, floor="#5a3d26", wall="#6b4a2f"):
    out = [box([x, 0.02, 0.5], [10, 0.04, 8], floor), box([x, 2.3, -2.36], [10, 4.6, 0.1], wall)]
    for i in range(-3, 4):
        out.append(box([x + i * 1.5, 2.3, -2.3], [0.12, 4.6, 0.06], DWOOD))
    out.append(box([x, 3.3, -2.3], [10, 0.14, 0.06], DWOOD))
    return out


def window(x, y, z=-2.28):
    return [box([x, y, z], [1.0, 1.2, 0.04], DWOOD), box([x, y, z + 0.03], [0.86, 1.06, 0.02], "#8fb0ea", glow=0.9),
            box([x, y, z + 0.05], [0.05, 1.06, 0.02], DWOOD), box([x, y, z + 0.05], [0.86, 0.05, 0.02], DWOOD), ball([x + 0.2, y + 0.25, z + 0.045], 0.13, "#fdf6d8", glow=1)]


def fireplace(x, z=-2.05):
    return [box([x, 0.85, z], [1.7, 1.7, 0.5], "#7d756e"), box([x, 1.74, z + 0.05], [1.9, 0.1, 0.62], "#5a534d"), box([x, 0.55, z + 0.24], [1.0, 1.0, 0.04], "#1a1412"),
            cone([x - 0.15, 0.4, z + 0.3], [0.2, 0.6], "#ff8a2a", glow=1), cone([x + 0.18, 0.32, z + 0.32], [0.16, 0.45], "#ffc531", glow=1),
            cyl([x, 0.1, z + 0.32], [0.07, 0.8], "#3a2a1c", rot=[0, 0, 90])]


def lantern(x, y, z):
    return [cyl([x, y + 0.6, z], [0.012, 1.0], "#22252b"), box([x, y, z], [0.2, 0.26, 0.2], "#ffd27a", glow=1), cone([x, y + 0.2, z], [0.17, 0.14], "#22252b")]


def windmill(x, z, h=4.2):
    out = [cyl([x, h / 2, z], [0.95, h], "#8a6b4a"), cyl([x, 0.5, z], [1.15, 1.0], "#7a5b3c"), cone([x, h + 0.45, z], [1.05, 0.9], "#3a2a1c"),
           box([x, 0.55, z + 1.16], [0.45, 0.95, 0.04], "#2a1c12"), box([x, h * 0.6, z + 0.96], [0.3, 0.4, 0.04], "#ffe08a", glow=0.9),
           cyl([x, h * 0.92, z + 1.0], [0.12, 0.4], "#2a1c12", rot=[90, 0, 0])]
    for a in (25, 115):
        out += [box([x, h * 0.92, z + 1.2], [0.1, 5.6, 0.05], "#2a1c12", rot=[0, 0, a])]
    import math
    for a in (25, 115, 205, 295):
        r = math.radians(a)
        out.append(box([x - 1.75 * math.sin(r) + 0.17 * math.cos(r), h * 0.92 + 1.75 * math.cos(r) + 0.17 * math.sin(r), z + 1.22], [0.42, 2.0, 0.02], "#efe4c8", rot=[0, 0, a]))
    return out


# ---------------------------------------------------------------- the tavern (x = 0)
SUITX, STKX = -0.5, 0.55
YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [SUITX, 0, 0], "yaw": 0.2, "pose": "relax"}
STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [STKX, 0, 0], "yaw": -0.14, "pose": "relax"}


def H(a): return dict(a, hidden=True)


def P(a, x, **kw):
    d = dict(a, at=[a["at"][0] + x, 0, a["at"][2]]); d.update(kw); return d


NOBODY = [H(YOU), H(STO)]
TX, TZ = 1.45, 0.35
TAV = room(0) + window(-2.0, 2.1) + fireplace(2.9) + barrel(-2.9, -1.3) + barrel(-2.2, -1.6, 0.75, 0.3) + lantern(0, 3.0, -0.6) + table(TX, TZ)
SHELF = [box([0.6, 2.2, -2.2], [1.6, 0.06, 0.25], DWOOD)] + [cyl([0.0 + i * 0.3, 2.37, -2.2], [0.06, 0.28], c) for i, c in enumerate(["#3f8f4f", "#8a5a2b", "#3f8f4f", "#b0803a", "#8a5a2b"])]
TAV += SHELF
POT = pot(TX + 0.14, 0.825, TZ + 0.05)
MINI = house(TX - 0.17, 0.825, TZ, 0.1)
CANDLE = candle(TX + 0.02, 0.825, TZ - 0.25)
PAPER = contract(TX - 0.12, 0.825, TZ + 0.12, 15)
TABLES2 = table(-0.95, 0.5) + contract(-0.95, 0.825, 0.5, -20) + table(0.05, 1.5) + contract(0.1, 0.825, 1.5, 30) + contract(-0.08, 0.84, 1.45, -40) + table(1.0, 0.4) + contract(1.0, 0.825, 0.4, 10) + candle(-0.8, 0.825, 0.3) + candle(0.25, 0.825, 1.3) + candle(1.15, 0.825, 0.25)

# ---------------------------------------------------------------- winter: the mill and the garden (x = 12)
WX = 12.0
SNOW = [box([WX, 0.02, -3], [40, 0.04, 30], "#e9eff6"), ball([WX + 3.0, 3.6, -15], 1.0, "#fdf6d8", glow=1)]
MILL = SNOW + windmill(WX - 0.2, -4.5) + house(WX + 3.3, 0, -6.0, 0.8) + [ball([WX - 3, -0.5, -1], 0.9, "#f6f9fc"), ball([WX + 2.2, -0.6, 0.5], 0.9, "#f6f9fc")]
GX = WX + 8
STAKE = [box([GX + 0.25, 0.3, 0.9], [0.03, 0.6, 0.03], WOOD), box([GX + 0.25, 0.55, 0.92], [0.3, 0.2, 0.02], "#f4e6c2", glow=0.4)] + \
        [cone([GX + 0.25, 0.57, 0.935], [0.035, 0.08], RED, rot=[180, 0, 0]), box([GX + 0.25, 0.5, 0.935], [0.012, 0.07, 0.005], GREEN)]
GARDEN = [box([GX, 0.02, -3], [40, 0.04, 30], "#e9eff6"), ball([GX - 4.6, 1.5, -15], 0.8, "#fdf6d8", glow=1), ball([GX + 0.25, -0.2, 0.9], 0.36, "#f8fbfe")] + STAKE + \
         [box([GX - 3 + i * 0.9, 0.45, -2.5], [0.08, 0.9, 0.08], WOOD) for i in range(8)] + [box([GX, 0.7, -2.5], [7, 0.06, 0.05], WOOD)] + \
         [cyl([GX + 2.4, 1.0, -3.5], [0.1, 2.0], "#4a3a2e"), cyl([GX + 2.75, 2.1, -3.5], [0.04, 1.0], "#4a3a2e", rot=[0, 0, -40]), cyl([GX + 2.1, 2.2, -3.5], [0.04, 0.9], "#4a3a2e", rot=[0, 0, 35]), cyl([GX + 2.4, 2.4, -3.5], [0.04, 0.9], "#4a3a2e")]

# ---------------------------------------------------------------- the dream tulip, and the sickbed (x = -12)
DX = -12.0
PED = [box([DX, 0.02, 0], [9, 0.04, 6], "#c9a0b4"), cyl([DX, 0.35, 0.3], [0.38, 0.7], "#f4f1ea"), cyl([DX, 0.72, 0.3], [0.44, 0.05], "#e2b93a")] + pot(DX, 0.745, 0.3, 1.5)
HERO = PED + tulip(DX, 0.95, 0.3, 2.3)
BX = -24.0
BED = [box([BX, 0.02, 0], [9, 0.04, 6], "#8f9bb0"), box([BX, 0.3, 0.3], [1.9, 0.2, 0.8], WOOD), box([BX, 0.46, 0.3], [1.84, 0.14, 0.74], "#f6f6f2"),
       box([BX + 0.95, 0.62, 0.3], [0.08, 0.95, 0.8], DWOOD), box([BX - 0.95, 0.42, 0.3], [0.08, 0.5, 0.8], DWOOD),
       box([BX + 0.62, 0.57, 0.3], [0.42, 0.1, 0.5], "#ffffff"), box([BX - 0.28, 0.58, 0.3], [1.2, 0.12, 0.78], "#3d6fd0"), box([BX + 0.3, 0.6, 0.3], [0.1, 0.13, 0.78], "#f6f6f2")]
for sx in (-1, 1):
    for sz in (-1, 1):
        BED.append(box([BX + sx * 0.9, 0.1, 0.3 + sz * 0.35], [0.07, 0.2, 0.07], DWOOD))
BED += tulip(BX - 0.4, 0.69, 0.3, 1.5, lying=True)
BED += [cyl([BX + 0.78, 0.82, 0.34], [0.01, 0.26], "#ffffff", rot=[0, 0, 55]), ball([BX + 0.89, 0.9, 0.34], 0.022, RED),
        box([BX + 1.45, 0.3, 0.2], [0.4, 0.6, 0.4], WOOD), cyl([BX + 1.45, 0.7, 0.2], [0.05, 0.2], "#7fbf8f"), cyl([BX + 1.45, 0.83, 0.2], [0.02, 0.06], "#f4f1ea")] + window(BX - 1.2, 2.0) + [box([BX, 2.3, -2.36], [10, 4.6, 0.1], "#6f7f9a")]

# ---------------------------------------------------------------- the sale in Haarlem: a lectern, empty benches (x = 24)
AX = 24.0
HALL = room(AX, "#4f3a2a", "#5d4632") + [box([AX + 0.9, 0.55, -0.6], [0.6, 1.1, 0.45], DWOOD), box([AX + 0.9, 1.12, -0.6], [0.75, 0.05, 0.55], WOOD)] + pot(AX + 0.9, 1.145, -0.6, 1.2) + lantern(AX, 3.1, -0.8) + window(AX - 2.4, 2.2)
for r in range(3):
    for sx in (-1.25, 1.25):
        HALL += [box([AX + sx, 0.45, 1.0 + r * 0.95], [2.1, 0.07, 0.34], WOOD), box([AX + sx - 0.9, 0.22, 1.0 + r * 0.95], [0.07, 0.44, 0.3], DWOOD), box([AX + sx + 0.9, 0.22, 1.0 + r * 0.95], [0.07, 0.44, 0.3], DWOOD)]
ASTO = dict(STO, at=[AX - 0.1, 0, -0.6], yaw=0.0)

# ---------------------------------------------------------------- spring: the field (x = 36)
FX = 36.0
COLS = ["#e23b4a", "#ffc531", "#f08bb4", "#9a5fd0", "#ff7a2a"]
FIELD = [box([FX, 0.02, -3], [40, 0.04, 30], "#74b860"), ball([FX - 3.4, 4.6, -16], 1.2, "#fff2b0", glow=1)] + windmill(FX - 3.0, -6.5) + house(FX + 2.6, 0, -3.6, 0.72)
for r in range(5):
    for c in range(13):
        if abs(c - 6) <= 1 and r >= 3: continue
        FIELD += little(FX - 3.0 + c * 0.5, -0.9 - r * 0.55 + (2.2 if r >= 3 else 0), COLS[r])
SELLER = peg(FX + 1.0, -0.3, "#2f3a4a", 1.05)
MINE = tulip(FX + 0.03, 0, 0.75, 1.5)
FYOU, FSTO = P(YOU, FX - 0.15, yaw=0.3), P(STO, FX + 0.2, yaw=-0.3)

# ---------------------------------------------------------------- the court that stayed out of it (x = 48)
KX = 48.0
COURT = [box([KX, 0.02, 0], [9, 0.04, 6], "#8f8a80"), box([KX, 2.3, -2.36], [10, 4.6, 0.1], "#59647a"),
         box([KX, 0.85, -1.2], [2.4, 1.7, 0.6], "#6b4a2f"), box([KX, 1.73, -1.2], [2.6, 0.07, 0.75], DWOOD),
         cyl([KX, 3.0, -2.28], [0.4, 0.05], "#e2b93a", rot=[90, 0, 0], glow=0.8),
         cyl([KX + 0.4, 1.83, -1.1], [0.07, 0.2], DWOOD, rot=[0, 0, 90]), cyl([KX + 0.4, 1.9, -1.1], [0.02, 0.3], WOOD, rot=[25, 0, 0]),
         box([KX, 1.25, -1.75], [0.5, 1.1, 0.06], "#3a2a1c"), box([KX, 0.75, -1.6], [0.5, 0.07, 0.4], "#3a2a1c")]
COURT += contract(KX - 0.5, 1.77, -1.05, 20) + contract(KX - 0.75, 1.78, -1.15, -30) + contract(KX - 0.3, 1.785, -1.2, 60)

# ---------------------------------------------------------------- the book, two centuries later (x = -36)
OX = -36.0
BOOK = room(OX, "#3d2f28", "#4a3a34") + [box([OX, 0.55, 0], [0.7, 1.1, 0.55], DWOOD), box([OX, 1.13, 0], [1.5, 0.06, 0.95], "#2a2220"),
        box([OX, 1.26, 0], [1.3, 0.2, 0.82], "#f1e9d2", rot=[-10, 0, 0]), box([OX, 1.375, 0.02], [1.36, 0.04, 0.88], "#1f4d3a", rot=[-10, 0, 0]),
        box([OX, 1.4, 0.03], [0.8, 0.012, 0.16], "#e2b93a", glow=0.9, rot=[-10, 0, 0]), box([OX, 1.4, 0.27], [1.1, 0.012, 0.035], "#e2b93a", glow=0.9, rot=[-10, 0, 0]),
        box([OX, 1.4, -0.22], [1.1, 0.012, 0.035], "#e2b93a", glow=0.9, rot=[-10, 0, 0])] + candle(OX + 1.0, 1.16, 0.1) + window(OX - 2.2, 2.2) + \
       [cyl([OX - 0.95, 1.2, 0.1], [0.06, 0.1], "#22252b"), cyl([OX - 0.95, 1.42, 0.1], [0.012, 0.42], "#f4f1ea", rot=[0, 0, -20])]

# ---------------------------------------------------------------- the sailor and the "onion" (x = -48)
SX = -48.0
DOCK = [box([SX, -0.05, -9], [60, 0.04, 20], "#2f7fb5"), box([SX, 0.02, 1.5], [14, 0.3, 5], "#8a6844"),
        box([SX + 1.4, 0.5, -3.2], [4.2, 1.1, 1.3], "#6b4423"), box([SX + 1.4, 1.1, -3.2], [4.4, 0.12, 1.4], "#3a2a1c"), box([SX + 3.3, 1.5, -3.2], [0.9, 0.8, 1.3], "#6b4423"),
        cyl([SX + 1.0, 3.6, -3.2], [0.07, 5.0], "#3a2a1c"), box([SX + 1.0, 4.6, -3.15], [2.2, 1.3, 0.04], "#f4ecd8"), box([SX + 1.0, 3.0, -3.15], [2.7, 1.5, 0.04], "#efe4c8"),
        box([SX + 1.25, 6.2, -3.2], [0.5, 0.3, 0.02], "#d0202f"), cyl([SX + 2.6, 2.9, -3.2], [0.05, 3.4], "#3a2a1c"), box([SX + 2.6, 3.2, -3.15], [1.5, 1.4, 0.04], "#f4ecd8")]
DOCK += peg(SX - 0.45, 0.4, "#2a5db0", 1.05, hat="cap") + barrel(SX + 0.45, 0.6, 0.8, 0.36) + [cyl([SX + 0.45, 0.83, 0.6], [0.22, 0.02], "#f6f6f2"),
        box([SX + 0.38, 0.86, 0.56], [0.2, 0.035, 0.06], "#9fb0bf", rot=[0, 25, 0]), cone([SX + 0.5, 0.86, 0.55], [0.035, 0.07], "#9fb0bf", rot=[0, 0, -90]),
        ball([SX + 0.55, 0.9, 0.72], 0.06, "#c98f4a"), cone([SX + 0.55, 0.975, 0.72], [0.025, 0.06], "#b57a3a")] + barrel(SX - 2.3, -0.2) + [box([SX + 2.4, 0.4, 0.2], [0.7, 0.5, 0.5], WOOD)]


# ---------------------------------------------------------------- the archive (x = -60)
RX = -60.0
LEDG = ["#7a2f2a", "#2f4f6b", "#3f5f3a", "#8a6a2f", "#5a3a5f", "#3a3a3a"]
ARCH = room(RX, "#3d2f28", "#4a3a34") + lantern(RX, 3.1, 0.6)
for u in range(3):
    ux = RX - 2.4 + u * 2.4
    ARCH += [box([ux, 1.5, -1.6], [2.1, 3.0, 0.5], DWOOD)]
    for r in range(4):
        ARCH.append(box([ux, 0.35 + r * 0.72, -1.36], [2.0, 0.05, 0.1], WOOD))
        for b in range(11):
            hh = 0.42 + ((b * 7 + r * 3 + u) % 5) * 0.035
            ARCH.append(box([ux - 0.88 + b * 0.175, 0.38 + r * 0.72 + hh / 2, -1.36], [0.13, hh, 0.3], LEDG[(b + r * 2 + u) % 6]))
ARCH += table(RX + 0.6, 0.9) + contract(RX + 0.6, 0.825, 0.9, 20) + candle(RX + 0.8, 0.825, 0.8) + [box([RX + 0.4, 0.87, 1.0], [0.3, 0.08, 0.22], "#7a2f2a", rot=[0, 30, 0])]

def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, stamp=None, long=False,
       transition="cut"):
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


HOOK = tag("1 BULB = 1 HOUSE", 62, y=1440, tone="warm")
scenes = [
    # 1 You've just agreed to pay: the tavern, the table with a pot of soil and a little house
    sc(W(0), [W(0), W(2), W(4)], TAV + POT + MINI + CANDLE, ["label:0+suit:proud", "stonks:proud", "suit:genius"], cam([0.25, 1.5, 6.4], [0.08, 1.0, 0], 38, push=0.5, dur=60),
       "night", "dark", [YOU, STO], tags=[HOOK]),
    # 2 the price of a house for one tulip bulb: the table, close
    sc(W(5), [W(5), W(9), W(12)], TAV + POT + MINI + CANDLE, ["cam", "cam", "cam"], cam([TX + 0.25, 1.25, TZ + 1.5], [TX, 0.95, TZ], 30, push=0.3, dur=70),
       "night", "dark", NOBODY, sfx=[{"name": "cash", "beat": 1, "gain": 0.22}]),
    # 3 Holland, sixteen thirty-seven: a windmill in the snow
    sc(W(14), [W(14), W(15)], MILL, ["cam", "label:0"], cam([WX + 0.9, 1.3, 6.5], [WX + 0.3, 2.6, -4.5], 44, push=0.6, dur=60),
       "night", "dark", NOBODY, backdrop="sky", transition="whip", tags=[tag("HOLLAND, 1637", 62, y=1440)]),
    # 4 She isn't here. It's winter. She's underground.
    sc(W(17), [W(17), W(20), W(22)], GARDEN, ["suit:shrug", "suit:think", "suit:look:-25"], cam([GX + 0.5, 1.5, 5.2], [GX - 0.05, 0.75, 0.4], 32, push=0.6, dur=100),
       "night", "dark", [P(YOU, GX), H(STO)], backdrop="sky", long=True),
    # 5 [stonks] She's shy: pointing at the pot of soil
    sc(W(24), [W(24), W(25, at="end")], TAV + POT + CANDLE, ["stonks:point+stonks:talk:0.7", "stonks:proud"], cam([1.22, 1.25, 4.4], [1.22, 0.98, 0.2], 32, push=0.15, dur=25),
       "night", "dark", [H(YOU), P(STO, 0.4, yaw=0.35)]),
    # 6 You hold a contract: pay in spring.
    sc(W(26), [W(26), W(29), W(30)], TAV + POT + CANDLE + PAPER, ["cam", "cam", "cam"], cam([TX - 0.05, 1.75, TZ + 0.95], [TX - 0.05, 0.85, TZ + 0.05], 30, push=0.2, dur=60),
       "night", "dark", NOBODY, sfx=[{"name": "ding", "beat": 1, "gain": 0.2}]),
    # 7 Her famous stripes come from a virus.
    sc(W(33), [W(33), W(35), W(38)], HERO, ["cam", "cam", "label:0"], cam([DX + 0.3, 2.1, 6.8], [DX, 2.0, 0.3], 30, push=0.5, dur=65),
       "pink", "light", NOBODY, transition="whip", tags=[tag("A VIRUS", 84, y=1440, tone="alert")]),
    # 8 Your flower is ill. (+pause): the tulip in bed
    sc(W(40), [W(40), W(43), W(43, at="end", plus=0.3)], BED, ["cam", "cam", "cam"], cam([BX + 0.3, 2.0, 5.8], [BX, 0.65, 0.3], 33, push=0.35, dur=60),
       "blue", "dark", NOBODY, sfx=[{"name": "trombone", "beat": 2, "gain": 0.2}]),
    # 9 February third: a tulip sale in Haarlem flops.
    sc(W(44), [W(44), W(46), W(50), W(51)], HALL, ["label:0+stonks:wave", "stonks:point", "stonks:beg", "stonks:shrug"], cam([AX - 0.3, 2.3, 5.6], [AX + 0.2, 0.9, -0.3], 36, push=0.5, dur=100),
       "night", "dark", [H(YOU), ASTO], transition="whip", long=True, tags=[tag("3 FEB 1637 · HAARLEM", 50, y=1450)]),
    # 10 Prices collapse. (+pause): nobody on the benches
    sc(W(52), [W(52), W(53), W(53, at="end", plus=0.3)], HALL, ["mood:doom+stonks:slump", "cam", "cam"], cam([AX + 2.6, 1.9, 4.6], [AX - 0.3, 0.6, 1.2], 38, push=0.4, dur=60),
       "night", "dark", [H(YOU), ASTO], sfx=[{"name": "crickets", "beat": 2, "gain": 0.3, "dur": 0.9}]),
    # 11 Spring. The seller wants paying. One house.
    sc(W(54), [W(54), W(55), W(59)], FIELD + SELLER + MINE, ["suit:proud", "suit:look:35", "suit:think"], cam([FX + 0.3, 1.6, 7.2], [FX + 0.15, 1.0, 0], 38, push=0.5, dur=100),
       "teal", "light", [P(YOU, FX - 0.15, yaw=0.3), H(STO)], backdrop="sky", transition="whip", long=True),
    # 12 This is the part where you're ruined.
    sc(W(61), [W(61), W(64), W(67)], FIELD[:1] + FIELD[2:] + SELLER + MINE, ["suit:think", "cam", "cam"], cam([FX - 0.45, 1.45, 3.7], [FX - 0.65, 1.3, 0], 28, push=0.3, dur=55),
       "teal", "dark", [P(YOU, FX - 0.15, yaw=0.3), H(STO)], backdrop="sky", sfx=[{"name": "dun", "beat": 0, "gain": 0.22}]),
    # 13 [suit] What tulip? (+pause): he is standing next to it
    sc(W(68), [W(68), W(69, at="end", plus=0.1), W(69, at="end", plus=0.8)], FIELD + SELLER + MINE, ["suit:shrug+suit:talk:0.7", "suit:shrug", "suit:look:-30"],
       cam([FX - 0.1, 1.2, 5.4], [FX - 0.3, 0.95, 0.3], 30, push=0.2, dur=50), "teal", "light", [P(YOU, FX - 0.15, yaw=0.3), H(STO)], backdrop="sky",
       sfx=[{"name": "rimshot", "beat": 1, "offset": 0.25, "gain": 0.25}]),
    # 14 In real life, buyers refused to pay: the tavern, contracts left on every table
    sc(W(70), [W(70), W(73), W(74)], room(0) + window(-2.0, 2.1) + fireplace(2.9) + barrel(-2.9, -1.3) + lantern(0, 3.0, -0.6) + TABLES2, ["cam", "label:0", "cam"],
       cam([0.05, 2.9, 6.8], [0.05, 0.7, 0.8], 46, push=0.5, dur=70), "night", "dark", NOBODY, transition="whip", tags=[tag("REFUSED TO PAY", 66, y=1440, tone="warm")]),
    # 15 The courts stayed out of it: an empty bench
    sc(W(77), [W(77), W(79)], COURT, ["cam", "cam"], cam([KX + 0.6, 1.7, 7.0], [KX, 1.3, -1.2], 36, push=0.4, dur=45),
       "blue", "dark", NOBODY),
    # 16 [stonks] She moved: the pot is gone
    sc(W(83), [W(83), W(84, at="end")], TAV + CANDLE, ["stonks:shrug+stonks:talk:0.7", "stonks:look:-20"], cam([1.1, 1.25, 4.6], [1.1, 0.98, 0.2], 32, push=0.15, dur=25),
       "night", "dark", [H(YOU), P(STO, 0.4, yaw=0.35)]),
    # 17 The ruin tales were spread by a book two centuries later.
    sc(W(85), [W(85), W(92), W(93)], BOOK, ["cam", "cam", "label:0"], cam([OX + 0.3, 2.9, 3.0], [OX, 1.3, 0.05], 36, push=0.35, dur=90),
       "night", "dark", NOBODY, transition="whip", long=True, tags=[tag("THE BOOK: 1841", 66, y=1440)]),
    # 18 Like the sailor who ate a bulb as an onion. Not true.
    sc(W(96), [W(96), W(100), W(106), W(107, at="end")], DOCK, ["cam", "cam", "stamp", "shake"], cam([SX + 0.2, 1.7, 5.6], [SX, 1.05, 0.4], 38, push=0.5, dur=75),
       "teal", "light", NOBODY, backdrop="sky", transition="whip", long=True, stamp={"text": "NOT TRUE", "x": 540, "y": 1420, "size": 110, "tone": "alert", "rot": -5}),
]
# 19 A historian, Anne Goldgar, went looking: the archive (no stand-in for her; she is real)
scenes.append(sc(W(108), [W(108), W(110), W(112)], ARCH, ["cam", "label:0", "cam"], cam([RX - 1.6, 1.7, 4.6], [RX - 0.2, 1.3, -1.0], 36, push=0.6, dur=85),
       "night", "dark", NOBODY, transition="whip", tags=[tag("ANNE GOLDGAR", 60, y=1440)]))
# 19b the receipt: her own words (both article pages block automated capture, so a Quote card with the exact words)
scenes.append({"anchor": W(115), "component": "Quote", "theme": "dark", "transition": "zoom", "long": True,
               "beats": [W(115), W(116), W(119)],
               "props": {"source": "Anne Goldgar, historian \u00b7 quoted in Smithsonian Magazine", "text": "\u201cI couldn\u2019t find anybody that went bankrupt.\u201d",
                         "mark": "anybody", "note": "Her exact words"}})
scenes += [
    # 20 The bubble was real. The ruin was mostly a good story.
    sc(W(122), [W(122), W(126), W(129)], FIELD + MINE, ["suit:proud+stonks:proud", "suit:look:-20+stonks:look:20", "stonks:think"], cam([FX + 0.6, 1.7, 6.6], [FX + 0.03, 0.95, 0], 34, push=0.5, dur=100),
       "teal", "light", [FYOU, FSTO] if False else [P(YOU, FX + 0.0, yaw=0.35), P(STO, FX + 0.08, yaw=-0.35)], backdrop="sky", transition="whip", long=True),
    # 21 Money legends are fun. Check who wrote them. held
    sc(W(133), [W(133), W(137), W(140, at="end", plus=0.2)], FIELD + MINE, ["suit:think+stonks:scroll", "label:0", "suit:look:-15"],
       cam([FX + 0.1, 1.3, 5.4], [FX + 0.05, 1.0, 0.3], 36, push=-0.3, dur=140), "teal", "light", [P(YOU, FX + 0.0, yaw=0.35), P(STO, FX + 0.08, yaw=-0.35)], backdrop="sky", long=True,
       tags=[tag("WHO WROTE IT?", 76, y=640, tone="warm")]),
]

sb = {"slug": "the-tulip", "format": "skit", "genre": "period", "bit": "anticlimax", "topic_source": "plan",
      "theme": "dark", "tail": 1.7,
      "emphasis": ["price of a house", "one tulip bulb.", "sixteen thirty-seven.", "underground.", "She's shy.", "a contract:", "a virus.", "is ill.",
                   "February third:", "flops.", "collapse.", "wants paying.", "One house.", "you're ruined.", "What tulip?", "refused to pay.",
                   "stayed out of it.", "She moved.", "two centuries later.", "Not true.", "Anne Goldgar,", "nobody.", "good story.", "who wrote them."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
