import json, math, random
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"
PI = math.pi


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


def cone(at, size, color, glow=None, rot=None):
    d = {"shape": "cone", "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    if rot: d["rot"] = rot
    return d


def H(a): return dict(a, hidden=True)



EP = "episodes/2026-12-11-the-unboxing"
WOOD, DWOOD, INK, GOLD, CREAM, PLASTER = "#8a6a43", "#4a3524", "#15171d", "#f2b720", "#f6efdc", "#e9dcbd"
FLOOR, CRATE, CRATE_D, BURLAP, MACE, BRICK = "#7a5a3a", "#c2935a", "#8c6233", "#b59a6a", "#e2552b", "#a4553a"
LEDGERS = ["#7b2d26", "#3b4a2f", "#4a3524", "#2f3f5c", "#8a6a43", "#5c2f4a"]


# ---------------------------------------------------------------- the front room (x = 0): Amsterdam, 1602
def table():
    o = [box([0, 0.77, 0.6], [1.3, 0.06, 0.7], WOOD)]
    for dx in (-0.58, 0.58):
        for dz in (0.3, 0.9):
            o.append(box([dx, 0.37, dz], [0.07, 0.74, 0.07], DWOOD))
    return o


def crate(state):
    x, y, z = 0, 0.8, 0.62
    if state == "closed":
        return [box([x, y + 0.15, z], [0.5, 0.3, 0.36], CRATE), box([x, y + 0.31, z], [0.54, 0.035, 0.4], CRATE_D),
                box([x - 0.15, y + 0.15, z + 0.181], [0.05, 0.3, 0.01], CRATE_D), box([x + 0.15, y + 0.15, z + 0.181], [0.05, 0.3, 0.01], CRATE_D)]
    o = [box([x, y + 0.012, z], [0.5, 0.024, 0.36], "#2a1d10"),
         box([x, y + 0.15, z - 0.17], [0.5, 0.3, 0.02], CRATE), box([x, y + 0.15, z + 0.17], [0.5, 0.3, 0.02], CRATE),
         box([x - 0.24, y + 0.15, z], [0.02, 0.3, 0.36], CRATE_D), box([x + 0.24, y + 0.15, z], [0.02, 0.3, 0.36], CRATE_D),
         box([x - 0.47, y + 0.17, z + 0.02], [0.035, 0.4, 0.54], CRATE_D, rot=[0, 0, 18])]
    return o


def sack():
    x, y, z = 0, 0.8, 0.62
    o = [cyl([x, y + 0.17, z], [0.17, 0.34], BURLAP), ball([x, y + 0.34, z], 0.165, BURLAP), cyl([x, y + 0.5, z], [0.05, 0.1], "#8c7346"),
         ball([x, y + 0.56, z], 0.07, BURLAP)]
    random.seed(7)
    for i in range(16):
        o.append(ball([x + random.uniform(-0.5, 0.5), y + 0.03, z + random.uniform(0.08, 0.3)], random.uniform(0.022, 0.036), MACE))
    for i in range(5):
        o.append(ball([x + random.uniform(-0.1, 0.1), y + 0.5 + i * 0.012, z + 0.1 + random.uniform(0, 0.05)], 0.03, MACE))
    return o


def gable(x, w, h, col):
    o = [box([x, 1.45 + h / 2, -2.13], [w, h, 0.02], col)]
    for i in range(3):
        o.append(box([x, 1.45 + h + 0.05 + i * 0.1, -2.13], [w - (i + 1) * w / 4, 0.1, 0.02], col))
    return o


def stars(n):
    o = []
    for i in range(5):
        c = GOLD if i < n else "#4a4a55"
        x = -0.35 + i * 0.19
        g = 1 if i < n else None
        o += [box([x, 1.94, 0.3], [0.13, 0.13, 0.02], c, glow=g), box([x, 1.94, 0.3], [0.13, 0.13, 0.02], c, glow=g, rot=[0, 0, 45])]
    return o


def room(on_table="closed", nstars=0):
    o = [box([0, 0.0, 0.6], [10, 0.04, 9], FLOOR), box([0, 1.8, -2.2], [10, 3.6, 0.1], PLASTER), box([0, 0.5, -2.14], [10, 1.0, 0.04], DWOOD),
         box([0, 1.02, -2.12], [10, 0.06, 0.08], WOOD),
         box([-3.6, 1.8, 0.6], [0.1, 3.6, 6], "#dccfae"), box([3.6, 1.8, 0.6], [0.1, 3.6, 6], "#dccfae")]
    for i in range(-5, 6):
        o.append(box([i * 0.9, 0.022, 0.6], [0.02, 0.005, 9], "#5f452b"))
    # the window: sky, canal houses with stepped gables, leaded bars
    wx, wy = -0.75, 2.05
    o += [box([wx, wy, -2.14], [1.3, 1.5, 0.02], "#9fd3ee", glow=0.9)]
    o += gable(wx - 0.42, 0.36, 0.55, BRICK) + gable(wx - 0.03, 0.36, 0.8, "#6e4a3a") + gable(wx + 0.38, 0.38, 0.62, "#b7693f")
    for dx in (-0.65, -0.22, 0.22, 0.65):
        o.append(box([wx + dx, wy, -2.1], [0.05 if abs(dx) > 0.5 else 0.025, 1.6, 0.04], DWOOD))
    for dy in (-0.76, -0.25, 0.25, 0.76):
        o.append(box([wx, wy + dy, -2.1], [1.36, 0.05 if abs(dy) > 0.5 else 0.025, 0.04], DWOOD))
    # a shelf of ledgers on the right, a globe
    o += [box([1.55, 2.0, -2.0], [1.3, 0.05, 0.3], DWOOD), box([1.55, 2.5, -2.0], [1.3, 0.05, 0.3], DWOOD)]
    random.seed(3)
    for r, y0 in enumerate((2.03, 2.53)):
        bx = 1.0
        while bx < 2.1:
            w = random.choice([0.08, 0.1, 0.12]); h = random.uniform(0.28, 0.4)
            o.append(box([bx + w / 2, y0 + h / 2, -2.0], [w - 0.012, h, 0.24], random.choice(LEDGERS)))
            bx += w
    o += [cyl([-1.75, 0.45, -1.3], [0.05, 0.9], DWOOD), cyl([-1.75, 0.03, -1.3], [0.22, 0.06], DWOOD), ball([-1.75, 1.08, -1.3], 0.24, "#3f7f9e"),
          box([-1.75, 1.08, -1.3], [0.5, 0.03, 0.5], "#b08a3c", rot=[0, 0, 20])]
    # the bookkeeper's standing desk and THE book
    D = -0.36
    o += [box([1.05, 0.55 + D / 2, 0.2], [0.66, 1.1 + D, 0.42], DWOOD), box([1.05, 1.12 + D, 0.2], [0.76, 0.05, 0.5], WOOD),
          box([1.05, 1.21 + D, 0.2], [0.7, 0.1, 0.46], "#7b2d26", rot=[14, 0, 0]), box([1.05, 1.275 + D, 0.21], [0.64, 0.05, 0.42], CREAM, rot=[14, 0, 0]),
          box([1.05, 1.305 + D, 0.22], [0.012, 0.012, 0.42], "#b9ad8c", rot=[14, 0, 0])]
    for i in range(5):
        o.append(box([0.88, 1.33 + D - i * 0.017, 0.33 - i * 0.07], [0.22, 0.004, 0.012], INK, rot=[14, 0, 0]))
        o.append(box([1.22, 1.33 + D - i * 0.017, 0.33 - i * 0.07], [0.22, 0.004, 0.012], INK, rot=[14, 0, 0]))
    o += table()
    # a candle on the table
    o += [cyl([0.5, 0.86, 0.45], [0.05, 0.12], "#b08a3c"), cyl([0.5, 0.98, 0.45], [0.018, 0.14], CREAM), cone([0.5, 1.08, 0.45], [0.02, 0.06], "#ffb347", glow=1)]
    if on_table == "sack":
        o += sack()
    elif on_table:
        o += crate(on_table)
    if nstars:
        o += stars(nstars)
    return o


YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [0, 0, 0], "yaw": 0, "pose": "relax"}
STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [1.05, 0, -0.35], "yaw": -0.35, "pose": "relax"}
RA = [YOU, STO]
C_WIDE = ([0.75, 1.6, 6.9], [0.5, 1.2, 0], 36)
C_TWO = ([0.7, 1.5, 5.4], [0.5, 1.2, 0], 34)
C_FACE = ([0.3, 1.55, 3.2], [0, 1.42, 0], 30)
C_TABLE = ([0.25, 1.5, 3.6], [0, 1.12, 0.4], 32)
C_TOP = ([0.0, 2.75, 1.55], [0, 0.85, 0.6], 30)
C_SACK = ([0.3, 1.4, 2.9], [0, 1.08, 0.55], 30)
C_STAR = ([0.2, 1.45, 4.4], [0, 1.3, 0.1], 30)
C_STK = ([1.45, 1.4, 3.0], [1.05, 1.15, -0.2], 30)

# ---------------------------------------------------------------- the book, close (x = 30)
BX = 30.0


def book(gold=("L", 4), coins=False):
    o = [box([BX, 0.0, 0.6], [14, 0.04, 9], FLOOR), box([BX, 2.2, -1.4], [14, 4.4, 0.1], DWOOD),
         box([BX, 0.86, -0.5], [2.6, 0.1, 1.3], WOOD),
         box([BX, 1.52, -0.74], [1.46, 1.16, 0.06], "#7b2d26"), box([BX, 1.52, -0.7], [0.05, 1.12, 0.05], "#5a1f1a")]
    random.seed(11)
    for side, sx in (("L", -0.35), ("R", 0.35)):
        o.append(box([BX + sx, 1.52, -0.69], [0.66, 1.06, 0.03], CREAM))
        for i in range(10):
            y = 1.95 - i * 0.095
            w = random.uniform(0.26, 0.4)
            is_gold = gold and gold[0] == side and gold[1] == i
            if is_gold:
                o.append(box([BX + sx, y, -0.668], [0.6, 0.075, 0.012], GOLD, glow=1))
                o.append(box([BX + sx - 0.27 + 0.19, y, -0.66], [0.38, 0.022, 0.01], INK))
                o.append(box([BX + sx + 0.21, y, -0.66], [0.1, 0.022, 0.01], INK))
            else:
                o.append(box([BX + sx - 0.27 + w / 2, y, -0.668], [w, 0.016, 0.01], "#3a3226"))
                o.append(box([BX + sx + 0.21, y, -0.668], [0.1, 0.016, 0.01], "#3a3226"))
    # ink pot and quill
    o += [cyl([BX + 0.95, 0.97, -0.25], [0.06, 0.12], INK), cyl([BX + 0.95, 1.25, -0.27], [0.012, 0.6], CREAM, rot=[0, 0, -18]),
          box([BX + 1.06, 1.42, -0.27], [0.1, 0.3, 0.01], CREAM, rot=[0, 0, -18])]
    if coins:
        for i in range(5):
            o.append(cyl([BX - 0.85, 0.925 + i * 0.022, -0.2], [0.07, 0.02], GOLD))
        for i in range(3):
            o.append(cyl([BX - 0.68, 0.925 + i * 0.022, -0.12], [0.07, 0.02], GOLD))
    return o


K_HID = [H(dict(YOU, at=[BX + 12, 0, 0])), H(dict(STO, at=[BX + 13, 0, 0]))]
C_BOOK = ([BX + 0.05, 1.55, 4.0], [BX, 1.5, -0.7], 30)
C_BOOKL = ([BX - 0.3, 1.6, 2.6], [BX - 0.35, 1.57, -0.7], 30)
C_BOOKR = ([BX + 0.3, 1.6, 2.9], [BX + 0.35, 1.5, -0.7], 30)

# ---------------------------------------------------------------- the harbour (x = 60)
HX = 60.0
SEA, HULL, SAIL = "#2f79a8", "#6b4a2b", "#f3ead2"


def harbour(slice_=False):
    o = [box([HX, -0.03, -8], [60, 0.04, 22], SEA), box([HX, 0.0, 2.6], [8, 0.06, 5.0], WOOD)]
    for i in range(-4, 5):
        o.append(box([HX + i * 0.9, 0.032, 2.6], [0.03, 0.005, 5.0], DWOOD))
    for dx in (-1.6, 1.9):
        o.append(cyl([HX + dx, 0.35, 0.3], [0.09, 0.7], DWOOD))
    sx, sz = HX - 0.1, -3.6
    o += [box([sx, 0.42, sz], [2.5, 0.75, 0.8], HULL), box([sx, 0.83, sz], [2.56, 0.08, 0.86], "#3d2a18"),
          box([sx + 0.95, 1.15, sz], [0.7, 0.6, 0.8], "#7d5732"), box([sx + 0.95, 1.48, sz], [0.76, 0.07, 0.86], "#3d2a18"),
          box([sx - 1.42, 0.55, sz], [0.6, 0.6, 0.78], HULL, rot=[0, 0, 45]), cyl([sx - 1.95, 1.05, sz], [0.03, 1.0], "#3d2a18", rot=[0, 0, 62])]
    for mx, mh in ((-0.75, 2.7), (0.15, 3.2)):
        o.append(cyl([sx + mx, 0.8 + mh / 2, sz], [0.045, mh], "#3d2a18"))
        o.append(box([sx + mx, 1.75, sz + 0.06], [0.95, 0.85, 0.05], SAIL))
        o.append(box([sx + mx, 2.6, sz + 0.06], [0.72, 0.6, 0.05], SAIL))
        o.append(box([sx + mx, 2.2, sz + 0.05], [1.0, 0.04, 0.04], "#3d2a18"))
    fy = 4.05
    for i, c in enumerate(("#c8102e", "#ffffff", "#21468b")):
        o.append(box([sx + 0.4, fy - i * 0.09, sz], [0.42, 0.09, 0.02], c))
    for i in range(4):
        o.append(box([sx - 0.7 + i * 0.36, 0.5, sz + 0.41], [0.12, 0.12, 0.01], "#2a1d10"))
    if slice_:
        o.append(box([sx + 0.33, 0.42, sz + 0.02], [0.3, 0.78, 0.84], GOLD, glow=1))
    # clouds
    for cx, cy, cz in ((-3.0, 4.6, -12), (2.6, 5.4, -14)):
        o += [ball([HX + cx, cy, cz], 0.6, "#ffffff"), ball([HX + cx + 0.6, cy + 0.1, cz], 0.75, "#ffffff"), ball([HX + cx + 1.3, cy, cz], 0.55, "#ffffff")]
    return o


H_HID = [H(dict(YOU, at=[HX + 12, 0, 0])), H(dict(STO, at=[HX + 13, 0, 0]))]
H_YOU = dict(YOU, at=[HX - 0.45, 0, 1.4], yaw=0.5)
H_STO = dict(STO, at=[HX + 0.65, 0, 1.4], yaw=-0.5)
C_SHIP = ([HX + 0.4, 2.0, 10.2], [HX - 0.1, 1.75, -3.6], 34)
C_SHIPC = ([HX + 3.2, 1.7, 8.2], [HX - 0.1, 1.9, -3.6], 34)
C_PIER = ([HX + 0.5, 1.5, 7.2], [HX + 0.1, 1.15, 1.2], 34)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, stamp=None, long=False, transition="cut"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


def at(a, **kw): return dict(a, **kw)


M, T = "day", "light"
R_CLOSED, R_OPEN, R_SACK, R_NONE = room("closed"), room("open"), room("sack"), room(None)
RECEIPT = {"src": "receipt.png", "chrome": "browser", "width": 860, "url": "guinnessworldrecords.com/world-records/oldest-share-certificate", "source": "Guinness World Records"}

scenes = [
    # 1 A maid in sixteen oh two
    sc(W(0), [W(0), W(3)], R_CLOSED, ["label:0+suit:relax", "cam"], cam(*C_WIDE, push=0.9, dur=70), M, T, RA,
       tags=[tag("200 DAYS' PAY", 76, y=1440)]),
    # 2 spends two hundred days' pay on a share in a company.
    sc(W(7), [W(7), W(10), W(13)], R_CLOSED, ["suit:beg", "stonks:type", "suit:proud"], cam(*C_TWO, push=0.5, dur=80), M, T, RA,
       sfx=[{"name": "cash", "beat": 1, "offset": 0.0, "gain": 0.22}]),
    # 3 There's nothing to hold.
    sc(W(17), [W(17), W(18)], R_CLOSED, ["suit:relax", "suit:shrug"], cam(*C_FACE, push=0.25, dur=40), M, T, RA),
    # 4 That's you. Welcome to your unboxing.
    sc(W(21), [W(21), W(23), W(25)], R_CLOSED, ["suit:think", "suit:wave", "suit:proud"], cam(*C_TABLE, push=0.5, dur=80), M, T, RA,
       sfx=[{"name": "ding", "beat": 1, "offset": 0.0, "gain": 0.2}]),
    # 5 (pause) the crate, open and empty, from above
    sc(W(26, at="end", plus=0.05), [W(26, at="end", plus=0.05), W(26, at="end", plus=0.55)], R_OPEN, ["suit:lean", "cam"], cam(*C_TOP, push=0.3, dur=40), M, T,
       [at(YOU, pose="lean"), STO], sfx=[{"name": "crickets", "beat": 0, "offset": 0.1, "gain": 0.3, "dur": 0.9}]),
    # 6 [suit] It's empty.
    sc(W(27, plus=-0.12), [W(27, plus=-0.12), W(28, at="end", plus=0.1)], R_OPEN, ["suit:shrug+suit:talk:0.85", "suit:relax"],
       cam(*C_FACE, push=0.15, dur=30), M, T, RA),
    # 7 Correct. Nothing's missing.
    sc(W(29), [W(29), W(30)], R_OPEN, ["stonks:proud", "suit:lean"], cam(*C_WIDE, push=0.5, dur=60), M, T, RA),
    # 8 A share is a slice of a company and its profits.
    sc(W(32), [W(32), W(36), W(39), W(42)], harbour(True), ["cam", "cam", "cam", "cam"], cam(*C_SHIP, push=1.2, dur=100), "blue", T, H_HID,
       backdrop="sky", long=True, sfx=[{"name": "whoosh", "beat": 0, "offset": 0.0, "gain": 0.2}]),
    # 9 Yours is one line in its book.
    sc(W(43), [W(43), W(45), W(49)], book(("L", 4)), ["cam", "cam", "cam"], cam(*C_BOOK, push=0.9, dur=70), M, T, K_HID,
       sfx=[{"name": "ding", "beat": 1, "offset": 0.0, "gain": 0.2}]),
    # 10 The company: the Dutch East India Company.
    sc(W(50), [W(50), W(53), W(56)], harbour(False), ["cam", "label:0", "cam"], cam(*C_SHIPC, push=0.6, dur=80), "blue", T, H_HID,
       backdrop="sky", tags=[tag("EAST INDIA COMPANY", 54, y=1440)]),
    # 11 Anyone can buy in. Even a maid.
    sc(W(57), [W(57), W(61), W(63)], R_OPEN, ["stonks:wave", "suit:think", "suit:genius"], cam(*C_TWO, push=0.4, dur=70), M, T, RA),
    # 12 [suit] Refund?
    sc(W(64, plus=-0.1), [W(64, plus=-0.1), W(64, at="end", plus=0.1)], R_OPEN, ["suit:beg+suit:talk:0.7", "suit:beg"],
       cam(*C_FACE, push=0.15, dur=30), M, T, [at(YOU, pose="beg"), STO]),
    # 13 [stonks] Ten years.
    sc(W(65, plus=-0.12), [W(65, plus=-0.12), W(66, at="end", plus=0.08)], R_OPEN, ["stonks:point+stonks:talk:0.8", "stonks:relax"],
       cam(*C_STK, push=0.15, dur=30), M, T, [at(YOU, pose="beg"), STO]),
    # 14 After ten years: still no.
    sc(W(67), [W(67), W(70), W(71, at="end", plus=0.05)], R_OPEN, ["suit:relax", "stonks:shrug", "suit:facepalm"], cam(*C_WIDE, push=0.6, dur=60), M, T, RA,
       sfx=[{"name": "buzzer", "beat": 2, "offset": 0.0, "gain": 0.18}]),
    # 15 Your first payout comes in sixteen ten.
    sc(W(72), [W(72), W(74), W(77)], R_SACK, ["stonks:proud", "suit:cheer", "label:0"], cam(*C_TWO, push=0.4, dur=70), M, T, RA,
       tags=[tag("1610", 120, y=1440)]),
    # 16 It isn't money. It's mace. A spice.
    sc(W(79), [W(79), W(81), W(83), W(84)], R_SACK, ["suit:relax", "suit:think", "label:0", "suit:slump"], cam(*C_SACK, push=0.4, dur=90), M, T, RA,
       tags=[tag("MACE", 130, y=1440)], sfx=[{"name": "trombone", "beat": 3, "offset": 0.75, "gain": 0.22}]),
    # 17 (pause) [suit] One star.
    sc(W(85, at="end", plus=0.75), [W(85, at="end", plus=0.75), W(86, plus=-0.1), W(87, at="end", plus=0.1)], room("sack", 1),
       ["suit:slump", "suit:shrug+suit:talk:0.8", "suit:slump"], cam(*C_STAR, push=0.3, dur=50), M, T, [at(YOU, pose="slump"), H(at(STO, at=[12, 0, 0]))]),
    # 18 But you can sell your line
    sc(W(88), [W(88), W(91)], R_SACK, ["suit:think", "suit:genius"], cam(*C_TWO, push=0.3, dur=40), M, T, RA,
       sfx=[{"name": "ding", "beat": 1, "offset": 0.0, "gain": 0.2}]),
    # 19 in the book to anyone.
    sc(W(94), [W(94), W(96), W(98)], book(("R", 2), coins=True), ["cam", "cam", "cam"], cam(*C_BOOKR, push=0.4, dur=50), M, T, K_HID,
       sfx=[{"name": "cash", "beat": 2, "offset": 0.0, "gain": 0.2}]),
    # 20 People did, from the start. That's a stock market.
    sc(W(99), [W(99), W(101), W(104), W(106)], harbour(False), ["suit:point", "stonks:cheer", "suit:proud", "stonks:wave"], cam(*C_PIER, push=0.8, dur=100), "blue", T,
       [H_YOU, H_STO], backdrop="sky", long=True),
    # 21 [suit] Two stars.
    sc(W(108, plus=-0.1), [W(108, plus=-0.1), W(109, at="end", plus=0.1)], room("sack", 2), ["suit:shrug+suit:talk:0.8", "suit:proud"],
       cam(*C_STAR, push=0.3, dur=40), M, T, [YOU, H(at(STO, at=[12, 0, 0]))], sfx=[{"name": "rimshot", "beat": 1, "offset": 0.05, "gain": 0.28}]),
    # 22 The purchase is real: Neeltgen Cornelis,
    sc(W(110), [W(110), W(114), W(115)], book(("L", 4)), ["cam", "label:0", "cam"], cam(*C_BOOKL, push=0.4, dur=80), M, T, K_HID,
       tags=[tag("NEELTGEN CORNELIS", 56, y=1440)]),
    # 23 one hundred guilders, August sixteen oh two.
    sc(W(116), [W(116), W(119), W(122)], R_SACK, ["label:0+stonks:type", "suit:relax", "cam"], cam(*C_WIDE, push=0.7, dur=80), M, T, RA,
       tags=[tag("100 GUILDERS", 82, y=1440)]),
    # 24 Even the oldest share certificate on record is really a receipt.
    {"anchor": W(123), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(123), W(125), W(128), W(131), W(133)], "long": True,
     "props": dict(RECEIPT, cam=[{"x": 0.5, "y": 0.12, "zoom": 1.0}, {"x": 0.5, "y": 0.3, "zoom": 1.1}, {"x": 0.5, "y": 0.6, "zoom": 1.1}, {"x": 0.5, "y": 0.9, "zoom": 1.15}, {"x": 0.5, "y": 0.92, "zoom": 1.25}],
                   marks=[{"beat": 0, "kind": "box", "x": 28, "y": 78, "w": 340, "h": 44},
                          {"beat": 1, "kind": "underline", "x": 70, "y": 300, "w": 470, "h": 44},
                          {"beat": 3, "kind": "underline", "x": 70, "y": 1462, "w": 560, "h": 44}])},
    # 25 A share was never in the box.
    sc(W(134), [W(134), W(138), W(140)], R_OPEN, ["suit:lean", "cam", "suit:shrug"], cam(*C_TOP, push=0.3, dur=60), M, T, [at(YOU, pose="lean"), STO]),
    # 26 It's your name in the book.   (held last frame)
    sc(W(141), [W(141), W(145)], book(("L", 4)), ["label:0", "cam"], cam([BX + 0.05, 1.5, 4.3], [BX, 1.22, -0.7], 30, push=0.8, dur=110), M, T, K_HID,
       tags=[tag("NAME IN THE BOOK", 62, y=1440)], long=True),
]

sb = {"slug": "the-unboxing", "format": "skit", "genre": "unboxing", "bit": "one-star-review", "topic_source": "plan",
      "theme": "light", "tail": 1.5, "captionScrim": True,
      "emphasis": ["two hundred days' pay", "nothing to hold.", "unboxing.", "It's empty.", "Correct.", "a slice", "one line", "Dutch East India Company.",
                   "Anyone", "Refund?", "Ten years.", "still no.", "sixteen ten.", "isn't money.", "mace.", "One star.", "sell", "stock market.",
                   "Two stars.", "Neeltgen Cornelis,", "one hundred guilders,", "a receipt.", "never in the box.", "in the book."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
