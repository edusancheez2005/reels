import json, math, random

EP = "episodes/2026-12-06-the-screenshot"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"
random.seed(11)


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


def ball(at, r, color, glow=None):
    d = {"shape": "ball", "at": at, "size": [r], "color": color}
    if glow: d["glow"] = glow
    return d


def cone(at, r, h, color, rot=None):
    d = {"shape": "cone", "at": at, "size": [r, h], "color": color}
    if rot: d["rot"] = rot
    return d


def H(a): return dict(a, hidden=True)
def at(a, **kw): return dict(a, **kw)


GOLD, PAPER, INK = "#e3b341", "#f4f1e8", "#2a2d33"
FOOD = ["#e08a2e", "#c8552b", "#7fae3f", "#e8c15a", "#b5643a", "#f0a35e", "#9c3f2a", "#d9b48a"]


def food_tile(cx, cy, z, w, h, k):
    """A photo of lunch: a plate (pale disc) on a coloured table, with food on it."""
    base = FOOD[k % len(FOOD)]
    out = [box([cx, cy, z], [w, h, 0.012], base, glow=0.55)]
    out.append(cyl([cx, cy, z + 0.012], [min(w, h) * 0.34, 0.01], "#f6f1e6", rot=[90, 0, 0], glow=0.5))
    out.append(cyl([cx, cy, z + 0.02], [min(w, h) * 0.2, 0.01], FOOD[(k + 3) % len(FOOD)], rot=[90, 0, 0], glow=0.6))
    return out


def sunset_tile(cx, cy, z, w, h):
    return [box([cx, cy + h * 0.25, z], [w, h * 0.5, 0.012], "#ff7a45", glow=0.8),
            box([cx, cy - h * 0.25, z], [w, h * 0.5, 0.012], "#6a3fa0", glow=0.7),
            cyl([cx, cy, z + 0.012], [min(w, h) * 0.18, 0.01], "#ffd36b", rot=[90, 0, 0], glow=1)]


def words_tile(cx, cy, z, w, h, hot=False):
    """The screenshot: a white page with twelve words in a 3 x 4 grid."""
    out = [box([cx, cy, z], [w, h, 0.012], "#ffffff", glow=0.9 if hot else 0.6)]
    for r in range(4):
        for c in range(3):
            out.append(box([cx - w * 0.3 + c * w * 0.3, cy + h * 0.3 - r * h * 0.2, z + 0.012], [w * 0.22, h * 0.07, 0.006], INK))
    if hot:
        out += [box([cx, cy + h / 2 + 0.02, z + 0.01], [w + 0.08, 0.03, 0.02], "#ff3048", glow=1),
                box([cx, cy - h / 2 - 0.02, z + 0.01], [w + 0.08, 0.03, 0.02], "#ff3048", glow=1),
                box([cx - w / 2 - 0.02, cy, z + 0.01], [0.03, h + 0.08, 0.02], "#ff3048", glow=1),
                box([cx + w / 2 + 0.02, cy, z + 0.01], [0.03, h + 0.08, 0.02], "#ff3048", glow=1)]
    return out


# ---------------------------------------------------------------- the villain's lair (x = 0): a wall of everyone's photos
WALLZ = -2.2
COLS, ROWS, TW, TH, GX, GY = 6, 4, 0.5, 0.38, 0.58, 0.46
WORDS_RC, SUNSET_RC, LUNCH1_RC, LUNCH2_RC = (1, 4), (2, 1), (0, 0), (3, 2)


def tile_xy(r, c):
    return (-(COLS - 1) * GX / 2 + c * GX, 2.62 - r * GY)


def lair(hot=False, scan=False):
    out = [box([0, 0.0, 0.6], [12, 0.04, 10], "#1b1416"),                   # floor
           box([0, 2.6, WALLZ], [12, 5.2, 0.1], "#2a1a1e")]                   # back wall
    # the big screen frame
    out += [box([0, 1.93, WALLZ + 0.06], [COLS * GX + 0.25, ROWS * GY + 0.25, 0.04], "#0d0a0c")]
    for r in range(ROWS):
        for c in range(COLS):
            x, y = tile_xy(r, c)
            z = WALLZ + 0.09
            if (r, c) == WORDS_RC:
                out += words_tile(x, y, z, TW, TH, hot=hot)
            elif (r, c) == SUNSET_RC:
                out += sunset_tile(x, y, z, TW, TH)
            else:
                out += food_tile(x, y, z, TW, TH, r * COLS + c)
    if scan:   # the reading line sweeping the wall
        out.append(box([0, 2.2, WALLZ + 0.14], [COLS * GX + 0.3, 0.035, 0.01], "#ff2a3a", glow=1))
    # console under the screen, with red buttons
    out += [box([0, 0.48, -1.75], [2.6, 0.96, 0.55], "#241c20"), box([0, 0.98, -1.65], [2.7, 0.06, 0.7], "#3a2c31", rot=[12, 0, 0])]
    for i in range(7):
        out.append(cyl([-1.0 + i * 0.33, 1.03, -1.55], [0.045, 0.03], "#ff3048" if i % 2 else "#ffb03a", glow=1))
    # the villain's high-backed chair (left)
    out += [box([-1.25, 0.24, -0.15], [0.85, 0.48, 0.75], "#5b1622"), box([-1.25, 1.0, -0.48], [0.85, 1.6, 0.18], "#6d1a29"),
            box([-1.25, 1.84, -0.48], [0.95, 0.12, 0.22], GOLD), box([-1.7, 0.55, -0.15], [0.12, 0.25, 0.75], "#5b1622"),
            box([-0.8, 0.55, -0.15], [0.12, 0.25, 0.75], "#5b1622")]
    # the cat on a pedestal (right): white, green eyes
    cx, cz = 1.55, 0.05
    out += [cyl([cx, 0.45, cz], [0.24, 0.9], "#3a2c31"), cyl([cx, 0.92, cz], [0.28, 0.04], GOLD),
            ball([cx, 1.08, cz], 0.17, "#e9e6ee"), ball([cx, 1.02, cz + 0.08], 0.14, "#e9e6ee"),
            ball([cx, 1.3, cz + 0.1], 0.115, "#e9e6ee"),
            cone([cx - 0.065, 1.41, cz + 0.09], 0.04, 0.1, "#e9e6ee"), cone([cx + 0.065, 1.41, cz + 0.09], 0.04, 0.1, "#e9e6ee"),
            ball([cx - 0.04, 1.32, cz + 0.205], 0.018, "#47ff8a", glow=1), ball([cx + 0.04, 1.32, cz + 0.205], 0.018, "#47ff8a", glow=1),
            ball([cx, 1.28, cz + 0.22], 0.012, "#ff8fa8"),
            cyl([cx + 0.2, 1.05, cz - 0.05], [0.025, 0.32], "#e9e6ee", rot=[0, 0, -35])]
    # two red wall lamps
    out += [box([-2.6, 2.4, WALLZ + 0.1], [0.18, 0.5, 0.1], "#ff3048", glow=0.9), box([2.6, 2.4, WALLZ + 0.1], [0.18, 0.5, 0.1], "#ff3048", glow=0.9)]
    return out


LAIR, LAIR_SCAN, LAIR_HOT = lair(), lair(scan=True), lair(hot=True, scan=True)
L_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.75, 0, -0.35], "yaw": -0.25, "pose": "relax"}
L_STO_BACK = at(L_STO, yaw=3.0)                     # facing the wall, back to us
L_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-3.0, 0, 0], "yaw": 0, "pose": "relax", "hidden": True}

C_LWIDE = ([0.3, 1.7, 5.6], [0.0, 1.6, -1.2], 44)
C_WALL = ([0.2, 2.0, 2.6], [0.0, 1.95, -2.2], 46)
C_CAT = ([0.9, 1.45, 2.9], [1.15, 1.2, -0.1], 38)
C_STOF = ([0.55, 1.45, 2.2], [0.72, 1.4, -0.35], 28)
C_CONSOLE = ([-0.4, 1.5, 1.6], [0.2, 1.4, -1.4], 40)


def tcam(r, c, dist=0.95, fov=32):
    x, y = tile_xy(r, c)
    return ([x + 0.05, y + 0.02, WALLZ + dist], [x, y, WALLZ], fov)


# ---------------------------------------------------------------- your flat (x = 20): sofa, noodles, a phone the size of a wardrobe
FX = 20.0
PX, PY, PZ = FX + 1.15, 1.2, -1.35       # giant phone centre
PW, PH = 1.1, 2.15


def phone_screen(kind):
    z = PZ + 0.07
    out = [box([PX, PY, PZ], [PW, PH, 0.12], "#111317"), box([PX, PY + PH / 2 - 0.08, PZ + 0.065], [0.22, 0.04, 0.01], "#000000")]
    sw, sh = PW - 0.1, PH - 0.22
    if kind == "roll":
        out.append(box([PX, PY, z - 0.004], [sw, sh, 0.005], "#0b0b0e"))
        cols, rows = 3, 5
        tw, th = sw / cols - 0.03, sh / rows - 0.03
        for r in range(rows):
            for c in range(cols):
                x = PX - sw / 2 + (c + 0.5) * sw / cols
                y = PY + sh / 2 - (r + 0.5) * sh / rows
                if (r, c) == (3, 1):
                    out += words_tile(x, y, z, tw, th)
                else:
                    out += food_tile(x, y, z, tw, th, r * 3 + c + 1)
    elif kind == "allow":
        out.append(box([PX, PY, z - 0.004], [sw, sh, 0.005], "#2b3a55", glow=0.5))
        out += [box([PX, PY + 0.05, z], [0.86, 0.8, 0.01], "#f2f4f8", glow=0.6),
                box([PX, PY + 0.32, z + 0.01], [0.6, 0.05, 0.005], INK), box([PX, PY + 0.22, z + 0.01], [0.45, 0.04, 0.005], "#8a8f99"),
                box([PX, PY - 0.02, z + 0.01], [0.66, 0.16, 0.01], "#22c55e", glow=1),
                box([PX, PY - 0.22, z + 0.01], [0.66, 0.12, 0.01], "#c9ccd3")]
    elif kind == "email":
        out.append(box([PX, PY, z - 0.004], [sw, sh, 0.005], "#eef2f7", glow=0.5))
        out += [box([PX, PY + 0.05, z], [0.8, 0.52, 0.01], "#ffffff", glow=0.4),
                box([PX - 0.2, PY + 0.17, z + 0.01], [0.48, 0.03, 0.005], "#4a6fa5", rot=[0, 0, -31]),
                box([PX + 0.2, PY + 0.17, z + 0.01], [0.48, 0.03, 0.005], "#4a6fa5", rot=[0, 0, 31]),
                box([PX, PY - 0.42, z + 0.01], [0.5, 0.14, 0.01], "#3b82f6", glow=0.9)]   # send button
        out += words_tile(PX + 0.25, PY - 0.1, z + 0.015, 0.22, 0.16)   # the screenshot, attached
    return out


def flat(screen="roll", coins=True, written=False, pen=True):
    out = [box([FX, 0.0, 0.6], [12, 0.04, 10], "#6b4f3a"),                     # wooden floor
           box([FX, 2.6, -2.0], [12, 5.2, 0.1], "#41557a"),                      # blue wall
           box([FX - 0.2, 0.03, 0.4], [2.6, 0.02, 1.8], "#c9b79a")]              # rug
    # window with city lights (left of centre)
    wx = FX - 0.55
    out += [box([wx, 1.85, -1.94], [1.2, 1.1, 0.03], "#16223a", glow=0.4)]
    for _ in range(14):
        out.append(box([wx + random.uniform(-0.5, 0.5), random.uniform(1.4, 2.3), -1.92], [0.06, 0.08, 0.01], "#ffd27a", glow=1))
    out += [box([wx, 2.42, -1.9], [1.3, 0.06, 0.06], "#e8e2d6"), box([wx, 1.28, -1.9], [1.3, 0.06, 0.06], "#e8e2d6")]
    # sofa (far left)
    sx = FX - 2.1
    out += [box([sx, 0.24, -0.9], [1.9, 0.48, 0.85], "#b7473f"), box([sx, 0.72, -1.25], [1.9, 0.6, 0.2], "#a63f38"),
            box([sx - 0.95, 0.42, -0.9], [0.18, 0.5, 0.85], "#a63f38"), box([sx + 0.95, 0.42, -0.9], [0.18, 0.5, 0.85], "#a63f38")]
    # floor lamp
    out += [cyl([FX - 1.0, 0.8, -1.5], [0.025, 1.6], "#222222"), cone([FX - 1.0, 1.68, -1.5], 0.2, 0.26, "#ffe1a0"), ball([FX - 1.0, 1.6, -1.5], 0.08, "#fff1c4", glow=1)]
    # the giant phone, standing against the wall like a wardrobe
    out += phone_screen(screen)
    # coffee table (right front) with the noodles, the paper, the wallet
    tx, tz = FX + 0.7, 0.45
    out += [box([tx, 0.4, tz], [0.95, 0.05, 0.6], "#3b2a20"), box([tx - 0.4, 0.19, tz - 0.22], [0.05, 0.38, 0.05], "#3b2a20"),
            box([tx + 0.4, 0.19, tz - 0.22], [0.05, 0.38, 0.05], "#3b2a20"), box([tx - 0.4, 0.19, tz + 0.22], [0.05, 0.38, 0.05], "#3b2a20"),
            box([tx + 0.4, 0.19, tz + 0.22], [0.05, 0.38, 0.05], "#3b2a20")]
    # takeaway noodle box (white, red band) with chopsticks
    out += [box([tx - 0.3, 0.52, tz - 0.12], [0.16, 0.18, 0.14], "#f7f7f2"), box([tx - 0.3, 0.55, tz - 0.12], [0.165, 0.04, 0.145], "#d2232a"),
            box([tx - 0.27, 0.68, tz - 0.12], [0.012, 0.25, 0.012], "#d9b26a", rot=[0, 0, 12]), box([tx - 0.33, 0.68, tz - 0.12], [0.012, 0.25, 0.012], "#d9b26a", rot=[0, 0, 4])]
    # the sheet of paper (blank, or with twelve words written on it) and a pen
    px, pz = tx + 0.15, tz + 0.08
    out.append(box([px, 0.428, pz], [0.32, 0.004, 0.42], PAPER, glow=0.15))
    if written:
        for r in range(4):
            for c in range(3):
                out.append(box([px - 0.1 + c * 0.1, 0.432, pz - 0.13 + r * 0.085], [0.075, 0.003, 0.022], "#1f3a8a"))
    if pen:
        out += [cyl([px + 0.22, 0.44, pz + 0.02], [0.012, 0.22], "#1f3a8a", rot=[90, 0, 70])]
    # wallet (brown) with coin stacks next to it, or empty and open
    wx2, wz2 = tx + 0.3, tz - 0.17
    if coins:
        out.append(box([wx2, 0.445, wz2], [0.2, 0.035, 0.13], "#6b3f22"))
        for i, h in enumerate([0.08, 0.12, 0.06]):
            out.append(cyl([wx2 - 0.13 + i * 0.07, 0.425 + h / 2, wz2 + 0.09], [0.03, h], GOLD, glow=0.3))
    else:
        out += [box([wx2 - 0.05, 0.432, wz2], [0.2, 0.008, 0.13], "#6b3f22"), box([wx2 + 0.15, 0.432, wz2], [0.2, 0.008, 0.13], "#5a341c")]
    return out


F_ROLL = flat("roll", pen=True)
F_ALLOW = flat("allow")
F_EMPTY = flat("roll", coins=False)
F_EMAIL = flat("email", coins=False)
F_PAPER = flat("roll", coins=False, written=True)

F_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [FX - 0.25, 0, -0.35], "yaw": 0.35, "pose": "scroll"}
F_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [FX - 3.0, 0, 0], "yaw": 0, "pose": "relax", "hidden": True}

C_FWIDE = ([FX + 0.4, 1.55, 5.0], [FX + 0.1, 1.15, -0.8], 42)
C_SUITF = ([FX + 0.15, 1.58, 1.95], [FX - 0.2, 1.5, -0.35], 28)
C_PHONE = ([FX + 0.95, 1.3, 1.35], [PX, PY, PZ], 44)
C_PHONEC = ([PX - 0.35, 1.4, PZ + 2.6], [PX - 0.25, 1.15, PZ], 42)
C_TABLE = ([FX + 1.15, 1.1, 1.55], [FX + 1.0, 0.45, 0.28], 40)
C_NOOD = ([FX + 0.3, 0.95, 1.25], [FX + 0.42, 0.55, 0.33], 38)
C_TABLEW = ([FX + 0.35, 1.3, 2.0], [FX + 0.8, 0.45, 0.5], 40)
C_PAPER = ([FX + 0.75, 1.25, 1.55], [FX + 0.85, 0.43, 0.5], 36)
C_TWO = ([FX + 0.9, 1.45, 3.0], [FX + 0.45, 1.05, -0.5], 40)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, tags=None, sfx=None, long=False, transition="cut", backdrop="wall", stamp=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


D, B = "doom", "blue"
wx, wy = tile_xy(*WORDS_RC)
scenes = [
    # 1a A food delivery app is reading your photos,   (the lair, the wall of photos, his back to us)
    sc(W(0), [W(0), W(5)], LAIR_HOT, ["label:0", "cam"], cam(*C_LWIDE, push=0.9, dur=80), D, "dark", [L_STO_BACK, L_YOU],
       tags=[tag("12 WORDS", 96, y=1470, tone="warm")]),
    # 1b hunting for the twelve words that unlock your crypto.   (in on the screenshot)
    sc(W(8), [W(8), W(11)], LAIR_HOT, ["cam", "cam"],
       [{"pos": C_WALL[0], "look": C_WALL[1], "fov": C_WALL[2], "beat": -1},
        {"pos": [wx + 0.15, wy + 0.05, WALLZ + 1.25], "look": [wx, wy, WALLZ], "fov": 34, "beat": 1, "dur": 60}],
       D, "dark", [L_STO_BACK, L_YOU]),
    # 2 Your crypto app said: write them on paper.   (your flat, the blank sheet and the pen)
    sc(W(17), [W(17), W(21)], F_ROLL, ["suit:scroll", "cam"], cam(*C_TABLEW, push=0.35, dur=70), B, "light", [F_YOU, F_STO], transition="whip"),
    # 3 [suit] Screenshot.
    sc(W(25, plus=-0.2), [W(25, plus=-0.2), W(25, at="end", plus=0.1)], F_ROLL, ["suit:scroll+suit:talk:0.8", "suit:proud"], cam(*C_SUITF, push=0.12, dur=30), B, "light",
       [F_YOU, F_STO], sfx=[{"name": "pop", "beat": 1, "gain": 0.4}]),
    # 4a Now they live in your camera roll,   (the phone the size of a wardrobe)
    sc(W(26), [W(26), W(29)], F_ROLL, ["cam", "cam"], cam(*C_FWIDE, push=0.6, dur=50), B, "light", [at(F_YOU, pose="relax"), F_STO]),
    # 4b next to four thousand lunches.
    sc(W(33), [W(33), W(36)], F_ROLL, ["cam", "cam"],
       [{"pos": C_PHONE[0], "look": C_PHONE[1], "fov": C_PHONE[2], "beat": -1},
        {"pos": [PX + 0.02, PY - 0.35, PZ + 1.05], "look": [PX, PY - 0.33, PZ], "fov": 30, "beat": 1, "dur": 40}],
       B, "light", [at(F_YOU, pose="relax"), F_STO]),
    # 5 The villain is called SparkCat.   (back to the lair: he turns round, the cat)
    sc(W(38), [W(38), W(42)], LAIR, ["stonks:look:0", "label:0"], cam(*C_CAT, push=0.3, dur=60), D, "dark", [L_STO, L_YOU],
       tags=[tag("SPARKCAT", 90, y=1470, tone="alert")], sfx=[{"name": "dun", "beat": 1, "offset": 0.55, "gain": 0.4}], transition="whip"),
    # 6 He never breaks in. He just asks.
    sc(W(43), [W(43), W(47)], LAIR, ["stonks:relax", "stonks:beg"], cam([0.2, 1.5, 3.6], [0.7, 1.15, -0.3], 36, push=0.3, dur=60), D, "dark", [L_STO, L_YOU]),
    # 7 [stonks] Photos, please?
    sc(W(50), [W(50), W(51, at="end", plus=0.05)], LAIR, ["stonks:beg+stonks:talk:0.9", "stonks:relax"], cam(*C_STOF, push=0.12, dur=30), D, "dark", [L_STO, L_YOU]),
    # 8 You're asking support about missing noodles.
    sc(W(52), [W(52), W(56)], F_ROLL, ["suit:scroll", "cam"], cam(*C_NOOD, push=0.25, dur=50), B, "light", [F_YOU, F_STO], transition="whip"),
    # 9 You tap Allow.  (pause)
    sc(W(58), [W(58), W(60), W(60, at="end", plus=0.15)], F_ALLOW, ["suit:point", "cam", "label:0"], cam(*C_PHONEC, push=0.2, dur=40), B, "light", [F_YOU, F_STO],
       tags=[tag("ALLOW", 90, y=1470, tone="good")], sfx=[{"name": "ding", "beat": 2, "gain": 0.4}]),
    # 10 He reads every picture.   (the red line sweeps the wall)
    sc(W(61), [W(61), W(63)], LAIR_SCAN, ["stonks:point", "cam"], cam(*C_CONSOLE, push=0.35, dur=50), D, "dark", [at(L_STO, yaw=2.6), L_YOU], transition="whip"),
    # 11 Lunch. Lunch. Sunset. Twelve words.  (tile by tile)
    sc(W(65), [W(65), W(66), W(67), W(68)], LAIR_HOT, ["cam", "cam", "cam", "cam"],
       [dict(zip(["pos", "look", "fov"], tcam(*LUNCH1_RC)), beat=-1),
        dict(zip(["pos", "look", "fov"], tcam(*LUNCH2_RC)), beat=1, dur=10),
        dict(zip(["pos", "look", "fov"], tcam(*SUNSET_RC)), beat=2, dur=10),
        dict(zip(["pos", "look", "fov"], tcam(*WORDS_RC, dist=1.6, fov=34)), beat=3, dur=10)],
       D, "dark", [L_STO_BACK, L_YOU], sfx=[{"name": "whoosh", "beat": 3, "gain": 0.35}]),
    # 12 [stonks] Thank you.
    sc(W(70), [W(70), W(71, at="end", plus=0.05)], LAIR_HOT, ["stonks:proud+stonks:talk:0.7", "stonks:relax"], cam([0.85, 1.5, 1.75], [0.72, 1.42, -0.35], 30, push=0.1, dur=30), D, "dark",
       [L_STO, L_YOU]),
    # 13 He sends that photo to his bosses.
    sc(W(72), [W(72), W(75)], LAIR_HOT, ["stonks:type", "stamp"], cam(*C_LWIDE, push=0.5, dur=60), D, "dark", [at(L_STO, yaw=3.0, at=[0.3, 0, -1.1]), L_YOU],
       stamp={"text": "SENT", "x": 540, "y": 1450, "size": 150, "tone": "alert", "rot": -8}),
    # 14a Those words can empty   (the wallet on the table, full)
    sc(W(79), [W(79)], F_ROLL, ["cam"], cam(*C_TABLE, push=0.2, dur=40), B, "light", [F_YOU, F_STO], transition="whip"),
    # 14b your wallet.  (pause)  (empty)
    sc(W(83), [W(83), W(84, at="end", plus=0.2)], F_EMPTY, ["cam", "cam"], cam(*C_TABLE, push=0.35, dur=40), B, "light", [F_YOU, F_STO],
       sfx=[{"name": "trombone", "beat": 1, "gain": 0.35}], transition="cut"),
    # 15a In February twenty twenty-five, security firm Kaspersky
    {"anchor": W(85), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(85), W(88), W(91)],
     "props": {"src": "pr-a.png", "url": "kaspersky.com/about/press-releases/kaspersky-discovers-new-crypto-stealing-trojan-in-appstore-and-google-play",
               "chrome": "browser", "source": "Kaspersky press release, 5 Feb 2025",
               "cam": [{"x": 0.5, "y": 0.3, "zoom": 1.0}, {"x": 0.5, "y": 0.3, "zoom": 1.05}, {"x": 0.5, "y": 0.25, "zoom": 1.08}],
               "marks": [{"beat": 1, "kind": "box", "x": 250, "y": 203, "w": 340, "h": 62},
                         {"beat": 2, "kind": "box", "x": 30, "y": 2, "w": 780, "h": 190}]}},
    # 15b reported SparkCat hiding in App Store and Google Play apps.   (the lair: he and the cat, very pleased)
    sc(W(92), [W(92), W(94), W(99)], LAIR_HOT, ["stonks:scroll", "cam", "stonks:proud"], cam([1.9, 1.5, 2.8], [1.0, 1.25, -0.1], 38, push=0.4, dur=90), D, "dark",
       [L_STO, L_YOU], transition="whip"),
    # 15c Over two hundred and forty thousand downloads on Google Play.
    {"anchor": W(102), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(102), W(106), W(108)],
     "props": {"src": "pr-b.png", "url": "kaspersky.com/about/press-releases/kaspersky-discovers-new-crypto-stealing-trojan-in-appstore-and-google-play",
               "chrome": "browser", "source": "Kaspersky press release, 5 Feb 2025",
               "cam": [{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.5, "y": 0.6, "zoom": 1.0}, {"x": 0.5, "y": 0.65, "zoom": 1.0}],
               "marks": [{"beat": 2, "kind": "box", "x": 38, "y": 330, "w": 752, "h": 45},
                         {"beat": 2, "kind": "box", "x": 38, "y": 377, "w": 228, "h": 42}]}},
    # 16 One app delivered food.
    {"anchor": W(112), "component": "Shot", "theme": "light", "transition": "cut", "beats": [W(112), W(114)],
     "props": {"src": "pr-c.png", "url": "kaspersky.com/about/press-releases/kaspersky-discovers-new-crypto-stealing-trojan-in-appstore-and-google-play",
               "chrome": "browser", "source": "Kaspersky press release, 5 Feb 2025",
               "cam": [{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.5, "y": 0.4, "zoom": 1.1}],
               "marks": [{"beat": 1, "kind": "box", "x": 245, "y": 26, "w": 452, "h": 48}]}},
    # 17 You delete the screenshot.
    sc(W(116), [W(116), W(119)], F_EMPTY, ["suit:scroll", "suit:proud"], cam(*C_TWO, push=0.3, dur=50), B, "light", [at(F_YOU, pose="scroll"), F_STO], transition="whip"),
    # 18 After emailing it to yourself.
    sc(W(120), [W(120), W(124)], F_EMAIL, ["cam", "cam"], cam([FX + 0.5, 1.4, 2.8], [PX - 0.2, 1.15, PZ], 40, push=0.35, dur=50), B, "light", [at(F_YOU, pose="relax"), F_STO],
       sfx=[{"name": "whoosh", "beat": 1, "offset": 0.4, "gain": 0.3}]),
    # 19 [suit] Organised.  (pause)
    sc(W(125, plus=-0.15), [W(125, plus=-0.15), W(125, at="end", plus=0.1)], F_EMAIL, ["suit:proud+suit:talk:0.8", "suit:proud"], cam(*C_SUITF, push=0.15, dur=40), B, "light",
       [at(F_YOU, pose="proud"), F_STO], sfx=[{"name": "crickets", "beat": 1, "gain": 0.3, "dur": 0.9}]),
    # 20 Write the words on paper. Delete every photo of them.   (held last frame: the written sheet)
    sc(W(126), [W(126), W(131)], F_PAPER, ["cam", "label:0"], cam(*C_PAPER, push=0.25, dur=120), B, "light", [H(F_YOU), F_STO],
       tags=[tag("PAPER ONLY", 76, y=1470, tone="good")], long=True),
]

sb = {"slug": "the-screenshot", "format": "skit", "genre": "spy-thriller", "bit": "polite-villain", "topic_source": "plan",
      "theme": "dark", "tail": 1.6, "captionScrim": True,
      "emphasis": ["twelve words", "write them on paper.", "Screenshot.", "four thousand lunches.", "SparkCat.", "just asks.",
                   "Photos, please?", "missing noodles.", "tap Allow.", "every picture.", "Twelve words.", "Thank you.",
                   "his bosses.", "empty your wallet.", "Kaspersky", "two hundred and forty thousand", "delivered food.",
                   "emailing it to yourself.", "Organised.", "on paper.", "every photo"],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes if s["component"] == "Actor3D"), "solids")
