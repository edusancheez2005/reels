import json, math, random

EP = "episodes/2026-12-08-please-hold"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"


def W(n, **kw):
    d = {"word": n}; d.update(kw); return d


def cam(pos, look, fov, push=0.25, dur=70):
    p2 = [pos[0] + (look[0] - pos[0]) * push / 4, pos[1], pos[2] - push]
    return [{"pos": pos, "look": look, "fov": fov, "beat": -1}, {"pos": p2, "look": look, "fov": fov, "beat": 0, "dur": dur}]


def tag(text, size=84, x=520, y=1310, tone=None):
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


INK, CREAM, GOLD, RED, GREEN = "#1d2230", "#f3ead6", "#e3b341", "#c8323a", "#3f9b57"
WOOD, WOOD_D = "#9a6a3c", "#5c3a1e"


def cash(x, z, n, y0=0.0, cols=1, seed=1):
    """a stack of banknote bundles: green slabs with a paper band"""
    rnd = random.Random(seed)
    out = []
    for c in range(cols):
        for i in range(n - (c % 2)):
            cx = x + c * 0.34
            r = rnd.uniform(-7, 7)
            out.append(box([cx, y0 + 0.05 + i * 0.1, z], [0.3, 0.09, 0.17], GREEN if i % 2 else "#4bab63", rot=[0, r, 0]))
            out.append(box([cx, y0 + 0.05 + i * 0.1, z], [0.07, 0.094, 0.174], CREAM, rot=[0, r, 0]))
    return out


# ---------------------------------------------------------------- place 1: School Street, Boston, 1920
COATS = ["#3b4252", "#5a4632", "#6b2f2f", "#2f4a3f", "#46506b", "#7a6a4f", "#3a3a3a", "#5b3d5e"]
SKIN = ["#f1c9a5", "#e0ac84", "#c98f66", "#f5d6bb"]


def pawn(x, z, i, cap=None, glow=None):
    return [cone([x, 0.62, z], [0.25, 1.24], COATS[i % len(COATS)]), ball([x, 1.3, z], 0.15, SKIN[i % len(SKIN)]),
            cyl([x, 1.435, z], [0.165, 0.06], cap or "#23232b", glow=glow), box([x, 1.41, z + 0.15], [0.2, 0.025, 0.12], cap or "#23232b", glow=glow)]


def queue_pts(n=17):
    pts = []
    for i in range(n):
        z = -5.6 + i * 0.66
        x = 0.28 * math.sin(i * 0.8) + (0.0 if i < 9 else (i - 9) * 0.12)
        pts.append((x, z))
    return pts


QP = queue_pts()
YOU_I = 12   # your place in the line


def windows(cx, y, n, gap, z, w=0.7, h=1.1, lit="#ffe9b0"):
    out = []
    for k in range(n):
        x = cx + (k - (n - 1) / 2) * gap
        out += [box([x, y, z], [w + 0.16, h + 0.16, 0.04], "#efe6d2"), box([x, y, z + 0.02], [w, h, 0.04], lit, glow=0.45),
                box([x, y, z + 0.045], [0.05, h, 0.02], "#efe6d2"), box([x, y, z + 0.045], [w, 0.05, 0.02], "#efe6d2")]
    return out


def street(night=False, first_gold=False, table=False, you=True, newcomer=False):
    out = [box([0, -0.02, -2], [50, 0.04, 40], "#8b8782" if not night else "#3a3d4a"), box([0, 0.0, -5.2], [50, 0.06, 3.2], "#b5b0a6" if not night else "#4a4e5c")]
    fz = -7.0
    # the office building: brownstone, a dark door, a striped awning, a gold sign with no words you can read
    out += [box([0, 4.2, fz - 0.5], [7.2, 8.4, 1.0], "#8a4b3a"), box([0, 8.5, fz - 0.4], [7.6, 0.35, 1.3], "#6d3a2c"),
            box([0, 1.2, fz + 0.03], [1.3, 2.4, 0.08], "#24160f"), box([0, 1.2, fz + 0.08], [0.05, 2.3, 0.02], "#4a3020"),
            box([0, 2.55, fz + 0.03], [1.5, 0.14, 0.12], "#efe6d2"),
            box([0, 3.45, fz + 0.05], [3.6, 0.66, 0.06], GOLD, glow=0.35), box([0, 3.45, fz + 0.09], [3.36, 0.46, 0.02], "#24160f")]
    for k in range(7):
        out.append(box([-1.35 + k * 0.45, 3.45, fz + 0.105], [0.3 if k % 3 else 0.2, 0.16, 0.01], GOLD, glow=0.6))
    for k in range(5):   # awning stripes
        out.append(box([-0.8 + k * 0.4, 2.86, fz + 0.5], [0.4, 0.06, 1.0], RED if k % 2 == 0 else "#f6efe0", rot=[18, 0, 0]))
    out += windows(-2.45, 1.7, 1, 1, fz + 0.02, w=1.3, h=1.6) + windows(2.45, 1.7, 1, 1, fz + 0.02, w=1.3, h=1.6)
    out += windows(0, 5.2, 4, 1.6, fz + 0.02) + windows(0, 7.0, 4, 1.6, fz + 0.02)
    # neighbours
    out += [box([-7.1, 3.4, fz - 0.5], [7.0, 6.8, 1.0], "#b99b6b"), box([7.3, 5.0, fz - 0.5], [7.4, 10.0, 1.0], "#6f7d8c")]
    out += windows(-7.1, 1.8, 3, 1.9, fz + 0.02, lit="#d7e6f2") + windows(-7.1, 4.6, 3, 1.9, fz + 0.02, lit="#d7e6f2")
    out += windows(7.3, 1.8, 3, 1.9, fz + 0.02, lit="#d7e6f2") + windows(7.3, 4.6, 3, 1.9, fz + 0.02, lit="#d7e6f2") + windows(7.3, 7.4, 3, 1.9, fz + 0.02, lit="#d7e6f2")
    # two gas lamps
    for lx in (-2.9, 2.9):
        out += [cyl([lx, 1.5, -4.4], [0.05, 3.0], "#1c1c22"), box([lx, 3.1, -4.4], [0.3, 0.36, 0.3], "#fff0b8", glow=1.4 if night else 0.5),
                cone([lx, 3.38, -4.4], [0.26, 0.2], "#1c1c22")]
    # the line
    for i, (x, z) in enumerate(QP):
        if i == YOU_I and you:
            continue
        if i == 0 and first_gold:
            out += pawn(x, z, i, cap=GOLD, glow=0.9)
        else:
            out += pawn(x, z, i)
    for j in range(8):   # a second file further back, so it reads as a crowd
        x, z = QP[min(9 + j, len(QP) - 1)]
        out += pawn(x + 0.75 + 0.1 * math.sin(j), z + 0.3, j + 3)
    if newcomer:
        x, z = QP[-1]
        out += pawn(x + 0.1, z + 0.75, 5, cap="#35c46a", glow=0.9)
    # the cashier's table by the door, with the money
    out += [box([-1.25, 0.4, -5.9], [1.0, 0.8, 0.6], WOOD_D), box([-1.25, 0.82, -5.9], [1.1, 0.05, 0.7], WOOD)]
    out += cash(-1.55, -5.9, 5, 0.85, cols=2, seed=3)
    if first_gold:   # caller number one's payout, lit
        out += [box([0.62, 0.3, -5.5], [0.5, 0.6, 0.4], WOOD_D)]
        for i in range(4):
            out += [box([0.62, 0.65 + i * 0.1, -5.5], [0.3, 0.09, 0.17], "#6fe08c", glow=0.9), box([0.62, 0.65 + i * 0.1, -5.5], [0.07, 0.094, 0.174], "#ffffff", glow=0.6)]
    if table:        # the sandwiches and the coffee
        tx, tz = 1.75, -4.9
        out += [box([tx, 0.42, tz], [1.7, 0.06, 0.7], "#f6efe0"), box([tx - 0.75, 0.2, tz], [0.06, 0.4, 0.6], WOOD_D), box([tx + 0.75, 0.2, tz], [0.06, 0.4, 0.6], WOOD_D),
                box([tx, 0.2, tz], [1.7, 0.4, 0.02], "#f6efe0")]
        out = [p for p in out] + sandwich(tx - 0.45, 0.47, tz, 1.5) + sandwich(tx - 0.05, 0.47, tz + 0.05, 1.5, yaw=25) + sandwich(tx - 0.25, 0.63, tz, 1.5, yaw=-15)
        out += [cyl([tx + 0.5, 0.72, tz], [0.16, 0.5], "#b9bec9"), cone([tx + 0.5, 1.03, tz], [0.17, 0.14], "#8c93a3"), ball([tx + 0.5, 1.12, tz], 0.03, INK),
                cyl([tx + 0.5, 0.6, tz + 0.18], [0.02, 0.08], INK, rot=[90, 0, 0])]
        for k in range(3):
            out.append(cyl([tx + 0.15 + k * 0.0, 0.5 + k * 0.0, tz + 0.2 - k * 0.14], [0.045, 0.09], "#ffffff"))
    return out


def sandwich(x, y, z, s=1.0, yaw=0):
    L = [("#d9a85c", 0.035), ("#5fb34a", 0.014), ("#f08a8a", 0.02), ("#f2cf4a", 0.014), ("#d9a85c", 0.035)]
    out, yy = [], y
    for k, (c, h) in enumerate(L):
        w = 0.2 + (0.03 if k in (1, 2) else 0)
        out.append(box([x, yy + h * s / 2, z], [w * s, h * s, w * s], c, rot=[0, yaw + (8 if k == 1 else 0), 0]))
        yy += h * s
    out += [cyl([x, yy + 0.03 * s, z], [0.005 * s, 0.1 * s], WOOD_D), ball([x, yy + 0.09 * s, z], 0.022 * s, "#6b8e23")]
    return out


ST_DAY = street()
ST_NOYOU = street(you=False)
ST_ONE = street(first_gold=True)
ST_TABLE = street(table=True)
ST_NIGHT = street(night=True, newcomer=True)

YX, YZ = QP[YOU_I]
Q_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [YX, 0, YZ], "yaw": 3.0, "pose": "relax"}          # in the line, facing the door
Q_YOU_F = at(Q_YOU, yaw=0.5, pose="think")                                                                  # turned to us
OFF = {"id": "stonks", "model": STK, "tall": 1.6, "at": [30, 0, 30], "yaw": 0, "pose": "relax", "hidden": True}
OFF_S = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [30, 0, 32], "yaw": 0, "pose": "relax", "hidden": True}

T_WIDE = ([2.6, 3.0, 8.4], [0.0, 2.0, -4.0], 40)
T_DOOR = ([3.0, 3.0, -1.2], [-0.9, 0.9, -6.0], 40)
T_YOU = ([YX + 1.0, 1.85, YZ + 2.9], [YX, 1.4, YZ], 32)
T_ONE = ([2.6, 1.8, -1.9], [0.3, 0.95, -5.6], 36)
T_TABLE = ([3.6, 1.9, -1.2], [0.9, 0.9, -5.4], 40)
T_BACK = ([2.2, 4.2, 11.0], [0.5, 1.0, 0.5], 40)

# ---------------------------------------------------------------- place 2: your hallway
HZ = -1.5
BTN = [(-0.22, "#35c46a"), (0.05, "#3b8ff6"), (0.32, "#e0353f")]
CX, CZ = 0.05, 0.62


def hall(pressed=0, snack=False, night=False):
    wp, st = ("#d8c39a", "#c4ab7c") if not night else ("#5a5670", "#4c4862")
    out = [box([0, 0.0, 1.0], [30, 0.04, 16], "#a6784a" if not night else "#3d3447"), box([0, 2.6, HZ], [14, 5.2, 0.1], wp)]
    for k in range(-9, 10):
        out.append(box([k * 0.7, 3.0, HZ + 0.055], [0.16, 4.0, 0.01], st))
    out += [box([0, 0.55, HZ + 0.07], [14, 1.1, 0.06], WOOD_D), box([0, 1.13, HZ + 0.09], [14, 0.08, 0.1], WOOD)]
    # a framed picture (a ship), a wall lamp, a coat stand
    px, py = -1.75, 2.05
    out += [box([px, py, HZ + 0.08], [1.0, 0.8, 0.05], GOLD), box([px, py, HZ + 0.11], [0.84, 0.64, 0.02], "#9fd0ee"), box([px, py - 0.2, HZ + 0.125], [0.84, 0.24, 0.01], "#2f6fd0"),
            box([px, py - 0.06, HZ + 0.13], [0.34, 0.08, 0.01], INK), box([px + 0.02, py + 0.06, HZ + 0.13], [0.05, 0.18, 0.01], RED)]
    out += [box([1.55, 2.2, HZ + 0.1], [0.08, 0.2, 0.1], GOLD), ball([1.55, 2.38, HZ + 0.2], 0.13, "#fff0b8", glow=1.6 if night else 0.9)]
    out += [cyl([2.55, 0.95, -0.9], [0.035, 1.9], WOOD_D), cyl([2.55, 0.03, -0.9], [0.25, 0.06], WOOD_D), ball([2.55, 1.9, -0.9], 0.06, WOOD_D),
            cyl([2.55, 1.86, -0.9], [0.2, 0.03], "#23232b"), cyl([2.55, 1.93, -0.9], [0.12, 0.13], "#23232b"),
            box([2.4, 1.3, -0.86], [0.3, 0.9, 0.12], "#5a4632")]
    # the console: three big buttons on top, one, two and three dots on the front
    out += [box([CX, 0.5, CZ], [0.95, 1.0, 0.36], "#2c2f3a"), box([CX, 1.01, CZ], [1.02, 0.04, 0.42], "#b9bec9"), box([CX, 0.82, CZ + 0.185], [0.86, 0.3, 0.01], "#ffffff")]
    for k, (bx, col) in enumerate(BTN):
        on = pressed == k + 1
        out.append(cyl([bx, 1.035 if on else 1.055, CZ], [0.105, 0.03 if on else 0.07], col, glow=1.6 if on else 0.25))
        if on:
            out.append(cyl([bx, 1.032, CZ], [0.14, 0.012], "#ffffff", glow=1.2))
        for d in range(k + 1):
            out.append(ball([bx + (d - k / 2) * 0.065, 0.82, CZ + 0.195], 0.026, col))
    if snack:   # a sandwich arrives on a little stand next to your friend
        sx, sz = 1.02, 0.5
        out += [cyl([sx, 0.48, sz], [0.04, 0.96], "#b9bec9"), cyl([sx, 0.02, sz], [0.2, 0.04], "#b9bec9"), cyl([sx, 0.97, sz], [0.24, 0.025], "#ffffff")]
        out += sandwich(sx, 0.985, sz, 1.6, yaw=20)
    return out


HALL, HALL1, HALL2, HALL3 = hall(), hall(1), hall(2), hall(3)
HALL_S, HALL_S1 = hall(snack=True), hall(1, snack=True)
HALL_N = hall(snack=True, night=True)

YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.34, 0, 0], "yaw": 0.2, "pose": "phone"}
STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.42, 0, 0], "yaw": -0.2, "pose": "phone"}

H_TWO = ([0.15, 1.5, 4.9], [0.04, 1.12, 0.1], 34)
H_YOU = ([-0.1, 1.52, 2.5], [-0.34, 1.4, 0], 28)
H_STO = ([0.75, 1.42, 2.4], [0.42, 1.28, 0], 28)
H_TOP = ([CX, 2.25, CZ + 2.0], [CX, 0.95, CZ], 36)
H_WIDE = ([1.3, 1.7, 5.9], [0.05, 1.05, 0], 36)
H_SNACK = ([1.6, 1.6, 2.1], [1.02, 1.05, 0.5], 34)
H_STO_SN = ([1.1, 1.45, 2.9], [0.7, 1.2, 0.2], 32)

# ---------------------------------------------------------------- place 3: the company's office (nobody in)
OZ = -1.9
GX = -0.45   # the gramophone


def office(night=False, coupons=False, card=False):
    out = [box([0, 0.0, 1.0], [40, 0.04, 30], "#6e4a2a" if not night else "#2e2530"), box([0, 2.6, OZ], [16, 5.2, 0.1], "#2f5a4a" if not night else "#1f2f33"),
           box([0, 0.5, OZ + 0.07], [16, 1.0, 0.06], WOOD_D)]
    # the desk
    out += [box([0, 0.39, 0], [2.1, 0.78, 0.85], WOOD), box([0, 0.8, 0], [2.2, 0.05, 0.95], WOOD_D)]
    # the gramophone: the voice on the line
    out += [box([GX, 0.93, 0], [0.46, 0.22, 0.46], "#6b3f22"), box([GX, 0.93, 0.235], [0.3, 0.1, 0.01], GOLD),
            cyl([GX, 1.05, 0], [0.2, 0.02], "#111114"), cyl([GX, 1.062, 0], [0.065, 0.008], RED), cyl([GX, 1.07, 0], [0.012, 0.03], "#b9bec9"),
            cyl([GX + 0.2, 1.1, -0.17], [0.014, 0.16], "#b9bec9"), box([GX + 0.12, 1.085, -0.08], [0.2, 0.02, 0.03], "#b9bec9", rot=[0, 50, 0]),
            cone([GX, 1.5, 0.2], [0.34, 0.7], "#d9a63a", rot=[-120, 0, 0]),
            cyl([GX, 1.5 + 0.352 * 0.5, 0.2 + 0.352 * 0.866], [0.3, 0.01], "#7a5412", rot=[60, 0, 0]),
            cyl([GX, 1.5 + 0.36 * 0.5, 0.2 + 0.36 * 0.866], [0.16, 0.012], "#3a2706", rot=[60, 0, 0])]
    # a candlestick telephone, off the hook
    tx = 0.55
    out += [cyl([tx, 0.845, 0.1], [0.1, 0.04], "#15151a"), cyl([tx, 1.02, 0.1], [0.02, 0.32], "#15151a"), cone([tx, 1.2, 0.14], [0.06, 0.1], "#15151a", rot=[-90, 0, 0]),
            cyl([tx + 0.22, 0.86, 0.22], [0.03, 0.2], "#15151a", rot=[0, 0, 90]), cone([tx + 0.34, 0.86, 0.22], [0.05, 0.07], "#15151a", rot=[0, 0, 90])]
    if card:   # one coupon on the desk
        out += coupon(0.02, 0.84, 0.28, flat=True)
    # the money: everywhere
    out += cash(-2.3, 0.5, 9, cols=3, seed=1) + cash(1.55, 0.6, 7, cols=3, seed=2) + cash(-1.6, -0.9, 11, cols=2, seed=4) + cash(0.75, 0.0, 3, 0.83, cols=1, seed=5)
    out += cash(-3.4, -0.4, 12, cols=2, seed=6) + cash(-0.9, 1.0, 4, cols=2, seed=8)
    # the coupon cabinet
    kx, kz = 2.35, -1.45
    out += [box([kx, 1.3, kz], [1.5, 2.6, 0.5], "#4b2e1a"), box([kx, 1.35, kz + 0.24], [1.3, 2.3, 0.04], "#efe4c8" if not night else "#a79f8a"),
            box([kx, 2.66, kz + 0.1], [1.6, 0.12, 0.6], "#3a2313"), box([kx, 2.86, kz + 0.2], [0.9, 0.22, 0.04], GOLD, glow=0.4)]
    for k in range(4):
        out.append(box([kx, 0.42 + k * 0.58, kz + 0.3], [1.3, 0.04, 0.14], "#4b2e1a"))
    if coupons:   # sixty-one dollars' worth: one small pile
        for i in range(4):
            out.append(box([kx - 0.05, 1.03 + i * 0.012, kz + 0.32], [0.22, 0.01, 0.13], "#fff6d8", glow=1.0, rot=[0, i * 7 - 10, 0]))
        out.append(box([kx - 0.05, 1.08, kz + 0.32], [0.14, 0.006, 0.02], "#3b6cf6", glow=0.8, rot=[0, 11, 0]))
        out.append(ball([kx, 2.3, kz + 0.9], 0.05, "#fff0b8", glow=2.0))
    return out


def coupon(x, y, z, flat=False, s=1.0):
    """an international reply coupon: a cream slip with a blue border and a round postmark"""
    if flat:
        return [box([x, y, z], [0.5 * s, 0.008, 0.32 * s], "#fff6d8", glow=0.5), box([x, y + 0.005, z - 0.13 * s], [0.44 * s, 0.004, 0.02], "#3b6cf6"),
                box([x, y + 0.005, z + 0.13 * s], [0.44 * s, 0.004, 0.02], "#3b6cf6"), cyl([x + 0.13 * s, y + 0.006, z], [0.06 * s, 0.004], "#3b6cf6"),
                box([x - 0.08 * s, y + 0.005, z - 0.03], [0.2 * s, 0.004, 0.012], "#59657c"), box([x - 0.08 * s, y + 0.005, z + 0.03], [0.2 * s, 0.004, 0.012], "#59657c")]
    return [box([x, y, z], [1.0 * s, 0.64 * s, 0.03], "#fff6d8"), box([x, y + 0.27 * s, z + 0.02], [0.9 * s, 0.04 * s, 0.01], "#3b6cf6"), box([x, y - 0.27 * s, z + 0.02], [0.9 * s, 0.04 * s, 0.01], "#3b6cf6"),
            cyl([x + 0.27 * s, y, z + 0.02], [0.13 * s, 0.01], "#3b6cf6", rot=[90, 0, 0]), cyl([x + 0.27 * s, y, z + 0.026], [0.09 * s, 0.01], "#fff6d8", rot=[90, 0, 0]),
            box([x - 0.17 * s, y + 0.08 * s, z + 0.02], [0.42 * s, 0.03 * s, 0.01], "#59657c"), box([x - 0.17 * s, y - 0.02 * s, z + 0.02], [0.42 * s, 0.03 * s, 0.01], "#59657c"),
            box([x - 0.22 * s, y - 0.12 * s, z + 0.02], [0.32 * s, 0.03 * s, 0.01], "#59657c")]


OF_DAY, OF_CARD = office(), office(card=True)
OF_NIGHT, OF_61, OF_61D = office(night=True), office(night=True, coupons=True), office(coupons=True)

O_WIDE = ([1.5, 2.9, 6.6], [-0.4, 0.6, -0.2], 42)
O_GRAM = ([GX + 1.0, 1.6, 3.6], [GX + 0.05, 1.3, 0.1], 34)
O_GRAM_LOW = ([GX - 1.0, 1.0, 3.2], [GX, 1.35, 0.1], 36)
O_GRAM_TOP = ([GX + 0.5, 2.6, 2.3], [GX + 0.05, 1.2, 0.1], 38)
O_CARD = ([0.1, 1.9, 1.75], [0.02, 0.84, 0.25], 34)
O_CAB = ([1.2, 1.6, 4.3], [2.3, 1.4, -1.3], 36)
O_CAB_CU = ([2.1, 1.2, 0.9], [2.3, 0.72, -1.2], 32)
O_BACK = ([-0.9, 2.4, 6.4], [1.0, 1.0, -0.8], 40)

# ---------------------------------------------------------------- place 4: how it works (abroad, a ship, here)
def stamp(x, y, z, s=1.0):
    out = [box([x, y, z], [0.62 * s, 0.78 * s, 0.03], "#ffffff"), box([x, y, z + 0.02], [0.52 * s, 0.68 * s, 0.01], RED), box([x, y + 0.02 * s, z + 0.03], [0.3 * s, 0.36 * s, 0.01], "#f6d9c4"),
           box([x, y - 0.25 * s, z + 0.03], [0.4 * s, 0.07 * s, 0.01], "#ffffff")]
    for k in range(7):
        out.append(ball([x - 0.27 * s + k * 0.09 * s, y + 0.39 * s, z], 0.028 * s, "#3b6cf6"))
        out.append(ball([x - 0.27 * s + k * 0.09 * s, y - 0.39 * s, z], 0.028 * s, "#3b6cf6"))
    return out


def coins(x, z, n, y0):
    return [cyl([x, y0 + 0.03 + i * 0.055, z], [0.14, 0.05], GOLD if i % 2 == 0 else "#f2cc5c", glow=0.3) for i in range(n)]


def sea():
    out = [box([0, 0.0, -4], [80, 0.05, 80], "#2f6fd0")]
    for k in range(14):
        out.append(box([-6 + k * 1.0 + 0.3 * (k % 3), 0.03, 1.6 - (k % 4) * 1.3], [0.5, 0.012, 0.05], "#8fc0ff"))
    L, R = -2.3, 2.3
    # abroad: a small island, a pile of coupons, one coin
    out += [cyl([L, 0.1, 0], [1.5, 0.2], "#e8d7a8"), cone([L - 0.95, 1.0, -0.6], [0.5, 1.2], "#2f8f5a"), cyl([L - 0.95, 0.4, -0.6], [0.07, 0.6], WOOD_D)]
    out += coupon(L, 1.05, 0.0, s=1.0)
    out += [box([L, 0.45, 0.0], [0.08, 0.6, 0.04], WOOD_D)]
    for i in range(6):
        out.append(box([L + 0.75, 0.215 + i * 0.022, 0.45], [0.36, 0.02, 0.22], "#fff6d8", rot=[0, i * 9 - 20, 0]))
    out += coins(L - 0.55, 0.75, 1, 0.2)
    # here: a quay, a stamp, a taller pile of coins
    out += [box([R, 0.12, 0], [2.6, 0.24, 2.4], "#9aa0ad"), box([R + 0.9, 1.3, -0.8], [0.8, 2.2, 0.6], "#8a4b3a"), box([R + 0.9, 1.5, -0.49], [0.3, 0.4, 0.02], "#ffe9b0", glow=0.5)]
    out += stamp(R - 0.1, 1.1, 0.0, s=1.05)
    out += [box([R - 0.1, 0.45, 0.0], [0.08, 0.5, 0.04], WOOD_D)]
    out += coins(R - 0.85, 0.75, 5, 0.24)
    # the ship between
    out += [box([0, 0.14, 0.3], [1.3, 0.28, 0.42], "#1d2230"), box([0, 0.36, 0.3], [0.7, 0.18, 0.34], "#ffffff"), cyl([0.05, 0.62, 0.3], [0.08, 0.36], RED),
            ball([0.2, 0.95, 0.3], 0.1, "#d7dbe3"), ball([0.42, 1.15, 0.3], 0.14, "#d7dbe3"), ball([0.7, 1.38, 0.3], 0.18, "#d7dbe3"),
            cone([-0.78, 0.14, 0.3], [0.2, 0.3], "#1d2230", rot=[0, 0, 90])]
    for i in range(3):
        out.append(box([-0.25 + i * 0.25, 0.3, 0.52], [0.18, 0.012, 0.11], "#fff6d8", glow=0.4))
    return out


SEA = sea()
S_LEFT = ([-1.7, 1.5, 4.3], [-2.25, 0.85, 0.1], 36)
S_SHIP = ([0.1, 1.3, 4.0], [0.0, 0.6, 0.3], 36)
S_RIGHT = ([1.8, 1.5, 4.3], [2.2, 0.9, 0.1], 36)


def cam3(a, b, dur=40):
    return [dict(pos=a[0], look=a[1], fov=a[2], beat=-1), dict(pos=b[0], look=b[1], fov=b[2], beat=1, dur=dur)]


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, tags=None, sfx=None, stamp=None, long=False, transition="cut", backdrop="wall"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


def stt(anchor, beats, props, actions, cam_, actors, night=False, **kw):
    return sc(anchor, beats, props, actions, cam_, "night" if night else "day", "dark" if night else "light", actors, backdrop="sky", **kw)


def hl(anchor, beats, props, actions, cam_, actors=None, night=False, **kw):
    return sc(anchor, beats, props, actions, cam_, "night" if night else "teal", "dark" if night else "light", actors or [YOU, STO], **kw)


def of(anchor, beats, props, actions, cam_, night=False, **kw):
    return sc(anchor, beats, props, actions, cam_, "night" if night else "teal", "dark" if night else "light", [OFF_S, OFF], **kw)


URL = "massmoments.org/moment-details/ponzi-scheme-begins-to-unravel.html"

scenes = [
    # 1 In nineteen twenty, thirty thousand people            (the line down School Street)
    stt(W(0), [W(0), W(3), W(5)], ST_NOYOU, ["cam", "label:0", "cam"], cam(*T_WIDE, push=1.6, dur=90), [OFF_S, OFF],
        tags=[tag("30,000 PEOPLE", 76, tone="warm")]),
    # 2 gave a Boston man                                      (the door, the cashier's table)
    stt(W(6), [W(6), W(8), W(9)], ST_NOYOU, ["cam", "cam", "cam"], cam(*T_DOOR, push=0.6, dur=40), [OFF_S, OFF], sfx=[{"name": "cash", "beat": 0, "gain": 0.25}]),
    # 3 about fifteen million dollars                          (inside: money everywhere)
    of(W(10), [W(10), W(11), W(13)], OF_DAY, ["cam", "label:0", "cam"], cam(*O_WIDE, push=0.8, dur=60), transition="whip",
       tags=[tag("$15 MILLION", 88, tone="warm")]),
    # 4 for postal coupons.                                    (one coupon)
    of(W(14), [W(14), W(15), W(16)], OF_CARD, ["cam", "cam", "cam"], cam(*O_CARD, push=0.2, dur=45)),
    # 5 You're one of them.
    stt(W(17), [W(17), W(18), W(20)], ST_DAY, ["suit:think", "suit:look:-30", "suit:look:20"], cam(*T_YOU, push=0.4, dur=35), [Q_YOU_F, OFF], transition="whip"),
    # 6 You want yours back.                                   (home: you pick up the phone)
    hl(W(21), [W(21), W(22), W(24)], HALL, ["suit:phone", "stonks:look:-30", "suit:look:10"], cam(*H_TWO, push=0.4, dur=40), actors=[at(YOU, pose="relax"), at(STO, pose="relax")]),
    # 7 You are caller thirty thousand.                        (the voice: a gramophone in an empty office)
    of(W(25), [W(25), W(27), W(28)], OF_DAY, ["cam", "cam", "label:0"], cam(*O_GRAM, push=0.3, dur=50), transition="whip",
       tags=[tag("CALLER 30,000", 76)], sfx=[{"name": "ding", "gain": 0.3}]),
    # 8 For fifty percent profit in forty-five days,
    of(W(30), [W(30), W(31), W(35)], OF_DAY, ["cam", "label:0", "cam"], cam(*O_GRAM_LOW, push=0.3, dur=80),
       tags=[tag("50% IN 45 DAYS", 72, tone="good")]),
    # 9 press one.
    hl(W(37), [W(37), W(38)], HALL, ["cam", "cam"], cam(*H_TOP, push=0.15, dur=25), actors=[H(YOU), H(STO)]),
    # 10 [stonks] One!
    hl(W(39), [W(39), W(39, at="end", plus=0.1)], HALL1, ["stonks:click+stonks:talk:0.5", "suit:look:35"], cam(*H_TWO, push=0.3, dur=25),
       actors=[YOU, at(STO, pose="click")], sfx=[{"name": "ding", "beat": 0, "gain": 0.3, "offset": 0.15}]),
    # 11 Press two for how it works:
    hl(W(40), [W(40), W(41), W(43)], HALL2, ["suit:click", "cam", "suit:phone"], cam(*H_YOU, push=0.25, dur=40), actors=[at(YOU, pose="phone"), STO]),
    # 12 we buy coupons cheap abroad
    sc(W(46), [W(46), W(48), W(49)], SEA, ["cam", "cam", "cam"], cam(*S_LEFT, push=0.5, dur=50), "blue", "light", [OFF_S, OFF], backdrop="sky", transition="whip"),
    # 13 and swap them here for stamps worth more.
    sc(W(51), [W(51), W(54), W(57)], SEA, ["cam", "cam", "cam"], cam3(S_SHIP, S_RIGHT, dur=35), "blue", "light", [OFF_S, OFF], backdrop="sky",
       sfx=[{"name": "cash", "beat": 2, "gain": 0.22}]),
    # 14 To see the coupons, press three.
    hl(W(59), [W(59), W(62), W(64)], HALL, ["suit:think", "suit:look:-20", "suit:point"], cam(*H_WIDE, push=0.5, dur=50), actors=[at(YOU, pose="phone"), STO], transition="whip"),
    # 15 [suit] Three.   (+ pause: nothing happens)
    hl(W(65), [W(65), W(65, at="end", plus=0.3), W(65, at="end", plus=1.0)], HALL3, ["suit:click+suit:talk:0.5", "suit:phone+suit:look:-20", "stonks:look:-35"],
       cam(*H_TWO, push=0.35, dur=55), actors=[at(YOU, pose="click"), STO], sfx=[{"name": "crickets", "beat": 1, "gain": 0.3, "dur": 1.2}]),
    # 17 Option three is unavailable.                          (the coupon cabinet: empty)
    of(W(66), [W(66), W(69), W(69, at="end", plus=0.2)], OF_DAY, ["cam", "stamp", "cam"], cam(*O_CAB, push=0.6, dur=55), transition="whip",
       stamp={"text": "UNAVAILABLE", "x": 520, "y": 1290, "size": 88, "tone": "alert", "rot": -6}, sfx=[{"name": "buzzer", "beat": 1, "gain": 0.25, "offset": 0.55}]),
    # 18 Your money is important to us.
    of(W(70), [W(70), W(71), W(73)], OF_DAY, ["cam", "cam", "cam"], cam(*O_GRAM_TOP, push=0.2, dur=50)),
    # 19 It is currently paying caller number one.             (the front of the line)
    stt(W(76), [W(76), W(79), W(80)], ST_ONE, ["cam", "cam", "label:0"], cam(*T_ONE, push=0.5, dur=60), [OFF_S, OFF], transition="whip",
        tags=[tag("CALLER No. 1", 80, y=1400, tone="warm")], sfx=[{"name": "cash", "beat": 1, "gain": 0.3}]),
    # 20 [stonks] Again!
    hl(W(83), [W(83), W(83, at="end", plus=0.1)], HALL1, ["stonks:click+stonks:talk:0.5+suit:facepalm", "stonks:cheer"], cam(*H_TWO, push=0.3, dur=20),
       actors=[at(YOU, pose="phone"), at(STO, pose="click")], sfx=[{"name": "ding", "beat": 0, "gain": 0.3, "offset": 0.2}]),
    # 21 Please enjoy a free sandwich.
    hl(W(84), [W(84), W(87), W(88)], HALL_S1, ["cam", "cam", "cam"], cam(*H_SNACK, push=0.25, dur=50), actors=[H(YOU), H(STO)]),
    # 22 [stonks] Any mustard?
    hl(W(89), [W(89), W(90), W(90, at="end", plus=0.15)], HALL_S1, ["stonks:talk:0.8+stonks:look:35", "stonks:shrug", "suit:look:35"], cam(*H_STO_SN, push=0.2, dur=30),
       actors=[at(YOU, pose="facepalm"), at(STO, pose="think")]),
    # 23 This call may be recorded
    of(W(91), [W(91), W(93), W(95)], OF_DAY, ["cam", "cam", "cam"], cam(*O_GRAM, push=0.5, dur=50)),
    # 24 as evidence.   (+ pause)
    hl(W(96), [W(96), W(97), W(97, at="end", plus=0.4)], HALL_S, ["suit:panic", "shake", "suit:look:35"], cam(*H_YOU, push=0.3, dur=40), actors=[at(YOU, pose="phone"), STO],
       sfx=[{"name": "dun", "beat": 1, "gain": 0.3, "offset": 0.35}]),
    # 25 The call is invented.
    hl(W(98), [W(98), W(99), W(101)], HALL_S, ["suit:shrug", "stonks:shrug", "cam"], cam(*H_WIDE, push=0.5, dur=45), actors=[at(YOU, pose="relax"), at(STO, pose="relax")]),
    # 26 The offer and the sandwiches were real.               (School Street: the table by the line)
    stt(W(102), [W(102), W(106), W(108)], ST_TABLE, ["cam", "cam", "cam"], cam(*T_TABLE, push=0.6, dur=70), [OFF_S, OFF], transition="whip"),
    # 27 Charles Ponzi pleaded guilty to mail fraud.
    {"anchor": W(109), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(109), W(110), W(112), W(114)],
     "props": {"src": "massmoments-text.png", "url": URL, "chrome": "browser", "source": "Mass Moments (Mass Humanities), \"Ponzi Scheme Begins to Unravel\"",
               "cam": [{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.5, "y": 0.48, "zoom": 1.0}, {"x": 0.5, "y": 0.52, "zoom": 1.0}, {"x": 0.5, "y": 0.53, "zoom": 1.0}],
               "marks": [{"beat": 1, "kind": "underline", "x": 247, "y": 372, "w": 232, "h": 8},
                         {"beat": 2, "kind": "box", "x": 338, "y": 732, "w": 308, "h": 48}]}},
    # 28 His biographer says the audit found
    of(W(116), [W(116), W(118), W(120)], OF_61, ["cam", "cam", "cam"], cam(*O_CAB, push=0.8, dur=60), night=True, transition="whip"),
    # 29 sixty-one dollars of coupons.
    of(W(122), [W(122), W(122, at="end"), W(125)], OF_61, ["cam", "label:0", "cam"], cam(*O_CAB_CU, push=0.25, dur=60), night=True,
       tags=[tag("$61", 170, y=1330, tone="warm")], sfx=[{"name": "trombone", "beat": 1, "gain": 0.22, "offset": 0.3}]),
    # 30 If the profit isn't from the product,
    of(W(126), [W(126), W(128), W(132)], OF_61D, ["cam", "cam", "cam"], cam(*O_BACK, push=0.6, dur=60), transition="whip"),
    # 31 it's the next caller.
    stt(W(133), [W(133), W(135), W(136)], ST_NIGHT, ["cam", "cam", "cam"], cam(*T_BACK, push=0.9, dur=40), [OFF_S, OFF], night=True, transition="whip"),
    # 32 Please hold.   (held: you, still on the line)
    hl(W(137), [W(137), W(138), W(138, at="end", plus=0.6)], HALL_N, ["suit:phone", "label:0", "stonks:look:35"], cam(*H_TWO, push=0.7, dur=110), night=True,
       actors=[at(YOU, pose="phone"), at(STO, pose="relax")], tags=[tag("FIND THE PRODUCT", 62, y=1420, tone="warm")], long=True),
]

sb = {"slug": "please-hold", "format": "skit", "genre": "call-centre", "bit": "phone-menu", "topic_source": "plan",
      "theme": "light", "tail": 1.6, "captionScrim": True,
      "emphasis": ["thirty thousand people", "fifteen million dollars", "postal coupons.", "one of them.", "yours back.", "caller thirty thousand.",
                   "fifty percent profit", "forty-five days,", "press one.", "One!", "press two", "cheap abroad", "worth more.", "press three.", "Three.",
                   "unavailable.", "important to us.", "caller number one.", "Again!", "free sandwich.", "Any mustard?", "as evidence.",
                   "invented.", "were real.", "Charles Ponzi", "mail fraud.", "sixty-one dollars", "the product,", "next caller.", "Please hold."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1, ensure_ascii=False)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes), "solids")
