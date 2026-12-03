import json, math, random

EP = "episodes/2026-12-03-the-salad-oil"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"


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


def H(a): return dict(a, hidden=True)


TANK, TANK2, RUST, STEEL, DARK = "#e4e7ea", "#c9ced4", "#a8552f", "#7d8791", "#2c3138"
GOLD, SEA, SEA2, CREAM, INK, RED = "#f2b720", "#1f77d8", "#2f93ea", "#f6efdc", "#15171d", "#d8232a"
TH, TR = 3.6, 1.3          # tank height, radius
TZ = -3.0                  # tank row z


def fish(x, y, z, s=1.0, flip=1):
    return [ball([x, y, z], 0.11 * s, "#ff8a2a", glow=0.9), cone([x - flip * 0.17 * s, y, z], [0.09 * s, 0.16 * s], "#ff8a2a", glow=0.9, rot=[0, 0, -90 * flip]),
            ball([x + flip * 0.06 * s, y + 0.03 * s, z + 0.09 * s], 0.022 * s, INK)]


def tank(x, z=TZ, h=TH, r=TR, lids=False, ladder=False, col=TANK):
    out = [cyl([x, h / 2, z], [r, h], col), cyl([x, h + 0.05, z], [r + 0.04, 0.1], TANK2), cyl([x, 0.9, z], [r + 0.012, 0.16], RUST), cyl([x, 0.08, z], [r + 0.1, 0.16], STEEL)]
    if ladder:
        lx, lz = x + 0.55, z + r * 0.9 + 0.06
        out += [box([lx - 0.16, h / 2 + 0.1, lz], [0.035, h + 0.3, 0.035], DARK), box([lx + 0.16, h / 2 + 0.1, lz], [0.035, h + 0.3, 0.035], DARK)]
        for i in range(11):
            out.append(box([lx, 0.3 + i * 0.32, lz], [0.32, 0.03, 0.03], DARK))
    if lids:
        # three welded lids (a red weld cross on each) and the one open hatch
        for (dx, dz) in [(-0.6, -0.35), (0.62, -0.4), (-0.5, 0.5)]:
            out += [cyl([x + dx, h + 0.13, z + dz], [0.24, 0.06], STEEL), box([x + dx, h + 0.17, z + dz], [0.4, 0.02, 0.06], RED, rot=[0, 45, 0]), box([x + dx, h + 0.17, z + dz], [0.4, 0.02, 0.06], RED, rot=[0, -45, 0])]
        hx, hz = x + 0.45, z + 0.45
        out += [cyl([hx, h + 0.12, hz], [0.27, 0.05], DARK), cyl([hx, h + 0.15, hz], [0.2, 0.02], GOLD, glow=0.9), cyl([hx + 0.33, h + 0.3, hz], [0.25, 0.05], STEEL, rot=[0, 0, 65])]
    return out


def pipes(x0, x1, z=TZ + TR + 0.35, oil=None):
    out = [cyl([(x0 + x1) / 2, 0.42, z], [0.09, abs(x1 - x0)], STEEL, rot=[0, 0, 90])]
    for px in (x0 + 0.5, (x0 + x1) / 2, x1 - 0.5):
        out.append(box([px, 0.2, z], [0.12, 0.4, 0.2], DARK))
    if oil:
        out.append(cyl([oil, 0.42, z], [0.1, 1.5], GOLD, rot=[0, 0, 90], glow=0.9))
    return out


def farm(x=0.0, ground="#bdb7a6", water=0.0, oilpipe=None, stream=False, fishes=False):
    out = [box([x, -0.02, 0], [60, 0.04, 40], ground)]
    for i, tx in enumerate((-3.25, 0.0, 3.25)):
        out += tank(x + tx, lids=(i == 1), ladder=(i == 1))
    for tx in (-6.5, 6.5):
        out += tank(x + tx)
    for tx in (-5.2, -1.7, 1.8, 5.3):
        out += tank(x + tx, z=-8.5, h=4.6, r=1.6, col=TANK2)
    out += pipes(x - 3.25, x + 3.25, oil=(x + oilpipe if oilpipe is not None else None))
    # valve + tap on the middle tank
    vx, vz = x - 0.55, TZ + TR + 0.08
    out += [cyl([vx, 0.62, vz + 0.12], [0.07, 0.3], RED, rot=[90, 0, 0]), cyl([vx, 0.62, vz + 0.3], [0.17, 0.03], RED, rot=[90, 0, 0]), cyl([vx, 0.62, vz + 0.31], [0.12, 0.034], DARK, rot=[90, 0, 0]),
            box([vx, 0.62, vz + 0.33], [0.3, 0.035, 0.02], RED), box([vx, 0.62, vz + 0.33], [0.035, 0.3, 0.02], RED),
            cyl([vx, 0.4, vz + 0.16], [0.05, 0.22], STEEL)]
    if stream:
        for i in range(16):
            t = i / 15
            out.append(ball([vx + 0.02 * math.sin(i * 2.1), 0.32 - 0.3 * t * t, vz + 0.16 + 0.55 * t], 0.05 + 0.03 * t, SEA2, glow=0.9))
    if water:
        out.append(cyl([x - 0.3, 0.02, 0.2], [water, 0.05], SEA, glow=0.75))
        out.append(cyl([x - 0.3, 0.03, 0.2], [water * 0.6, 0.05], SEA2, glow=0.75))
    if fishes:
        out += fish(x - 0.2, 0.12, TZ + TR + 1.35, 0.9) + fish(x + 0.9, 0.12, 1.9, 0.8, -1)
    return out


# ---------------------------------------------------------------- the tank farm by day (x = 0)
F_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.6, 0, 1.1], "yaw": 0.35, "pose": "proud"}
F_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.75, 0, 1.0], "yaw": -0.35, "pose": "scroll"}
FARM = farm(0)
TOP_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.25, TH + 0.1, TZ + 0.75], "yaw": 0.0, "pose": "relax"}
B_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.1, 0, TZ + TR + 1.5], "yaw": 0.0, "pose": "scroll"}

# ---------------------------------------------------------------- the tank, cut open (x = 20)
CX = 20.0


def cutaway(x, ground="#bdb7a6"):
    w, h, d = 2.2, 3.3, 1.3
    out = [box([x, -0.02, 0], [60, 0.04, 40], ground),
           box([x, h / 2, -d / 2 - 0.05], [w + 0.2, h + 0.1, 0.1], STEEL), box([x - w / 2 - 0.05, h / 2, 0], [0.1, h + 0.1, d], TANK2), box([x + w / 2 + 0.05, h / 2, 0], [0.1, h + 0.1, d], TANK2),
           box([x, 0.05, 0], [w + 0.2, 0.1, d], STEEL)]
    ww = w / 2 - 0.2
    for sx in (-1, 1):
        cx = x + sx * (0.2 + ww / 2)
        out += [box([cx, 0.1 + 1.35, 0], [ww, 2.7, d - 0.1], SEA, glow=0.7), box([cx, 2.87, 0], [ww, 0.16, d - 0.1], GOLD, glow=0.9),
                box([cx, h + 0.05, 0], [ww + 0.1, 0.1, d], TANK2)]
    out += [cyl([x, 0.1 + 1.55, 0.25], [0.15, 3.1], GOLD, glow=0.95), cyl([x, h + 0.12, 0.25], [0.24, 0.05], DARK), cyl([x + 0.36, h + 0.32, 0.25], [0.24, 0.05], STEEL, rot=[0, 0, 65])]
    for dx in (-0.66, 0.66):
        out += [cyl([x + dx, h + 0.13, 0.2], [0.22, 0.06], STEEL), box([x + dx, h + 0.17, 0.2], [0.38, 0.02, 0.06], RED, rot=[0, 45, 0]), box([x + dx, h + 0.17, 0.2], [0.38, 0.02, 0.06], RED, rot=[0, -45, 0])]
    out += fish(x - 0.6, 1.3, 0.62, 1.0) + fish(x + 0.62, 2.0, 0.62, 0.75, -1) + fish(x + 0.5, 0.7, 0.62, 0.6)
    for tx in (-4.6, 4.6):
        out += tank(x + tx, z=-6)
    return out


CUT = cutaway(CX)
E_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [CX - 1.5, 0, 1.0], "yaw": 0.8, "pose": "slump"}
E_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [CX + 1.5, 0, 1.0], "yaw": -0.8, "pose": "scroll"}

# ---------------------------------------------------------------- the bank (x = 40)
BX = 40.0
WOOD, DWOOD = "#8a5a2b", "#4a321f"


def receipt(x, y, z, s=1.0, signed=True):
    out = [box([x, y, z], [0.62 * s, 0.84 * s, 0.02], CREAM, glow=0.55), box([x, y + 0.31 * s, z + 0.012], [0.46 * s, 0.07 * s, 0.01], INK)]
    for i in range(4):
        out.append(box([x - 0.04 * s * (i % 2), y + (0.16 - i * 0.1) * s, z + 0.012], [0.44 * s - 0.08 * s * (i % 2), 0.025 * s, 0.01], "#8d8676"))
    if signed:
        out += [cyl([x + 0.17 * s, y - 0.27 * s, z + 0.014], [0.085 * s, 0.01], GOLD, rot=[90, 0, 0], glow=0.9), box([x - 0.12 * s, y - 0.28 * s, z + 0.012], [0.26 * s, 0.018 * s, 0.01], "#1d3fa8", rot=[0, 0, 8])]
    return out


def cash(x, y, z, n=5):
    return [box([x, y + 0.02 + i * 0.035, z], [0.3, 0.035, 0.15], "#5fae6b" if i % 2 else "#3f8f52", rot=[0, (i * 7) % 11 - 5, 0]) for i in range(n)]


BANK = [box([BX, -0.02, 0.5], [12, 0.04, 10], "#dff3ee"), box([BX, 2.4, -1.9], [12, 4.8, 0.1], "#2fb7a3"),
        box([BX + 0.75, 0.52, 0.3], [1.5, 1.04, 0.6], WOOD), box([BX + 0.75, 1.06, 0.3], [1.66, 0.06, 0.72], DWOOD),
        box([BX + 0.75, 1.75, -0.1], [1.5, 1.3, 0.04], "#bfe9e1"), box([BX + 0.75, 2.42, -0.1], [1.66, 0.08, 0.1], GOLD), box([BX + 0.75, 2.75, -1.84], [1.1, 0.28, 0.03], GOLD, glow=0.6)]
BANK += cash(BX + 0.3, 1.09, 0.42, 6) + cash(BX + 0.72, 1.09, 0.45, 8) + cash(BX + 1.12, 1.09, 0.4, 5)
for i in range(3):
    BANK += [cyl([BX - 2.2 + i * 0.0 - i * 1.1, 1.6, -1.8], [0.16, 3.2], "#f4f1ea")]
K_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [BX - 0.45, 0, 0.75], "yaw": 0.6, "pose": "beg"}
RCX = BX + 12
RECEIPT = [box([RCX, -0.02, 0.5], [12, 0.04, 10], "#dff3ee"), box([RCX, 2.4, -1.2], [12, 4.8, 0.1], "#2fb7a3")] + receipt(RCX, 1.35, 0, 1.5)

# ---------------------------------------------------------------- the inspector's office (x = 64)
OX = 64.0
OFFICE = [box([OX, -0.02, 0.5], [12, 0.04, 10], "#ffe6ee"), box([OX, 2.4, -1.7], [12, 4.8, 0.1], "#ff7aa8"),
          box([OX + 0.75, 0.74, 0.35], [1.3, 0.06, 0.7], DWOOD), box([OX + 0.2, 0.36, 0.35], [0.06, 0.72, 0.6], WOOD), box([OX + 1.3, 0.36, 0.35], [0.06, 0.72, 0.6], WOOD),
          # a black desk telephone
          box([OX + 1.0, 0.82, 0.38], [0.26, 0.1, 0.2], INK), cyl([OX + 1.0, 0.9, 0.38], [0.06, 0.02], "#e9e3da"),
          # the report, an in-tray, a framed certificate
          box([OX + 0.52, 0.775, 0.42], [0.3, 0.012, 0.4], CREAM, glow=0.5), box([OX + 0.52, 0.785, 0.52], [0.22, 0.004, 0.03], INK),
          box([OX - 0.9, 2.1, -1.64], [0.6, 0.46, 0.03], DWOOD), box([OX - 0.9, 2.1, -1.62], [0.5, 0.36, 0.03], CREAM, glow=0.5), cyl([OX - 0.75, 2.0, -1.6], [0.05, 0.01], GOLD, rot=[90, 0, 0], glow=0.9)]
O_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [OX + 0.05, 0, 0.75], "yaw": 0.35, "pose": "phone"}
PX = OX + 12
PAPER = [box([PX, -0.02, 0.5], [12, 0.04, 10], DWOOD), box([PX, 2.4, -1.2], [12, 4.8, 0.1], "#ff7aa8"), box([PX, 1.3, 0], [0.9, 1.2, 0.02], CREAM, glow=0.55),
         box([PX, 1.78, 0.012], [0.6, 0.07, 0.01], INK), box([PX + 0.3, 0.86, 0.014], [0.2, 0.02, 0.01], "#1d3fa8", rot=[0, 0, 10])]
for i in range(7):
    PAPER.append(box([PX - 0.03 * (i % 3), 1.6 - i * 0.1, 0.012], [0.7 - 0.06 * (i % 3), 0.025, 0.01], "#8d8676"))
# a small drawing of a leaking pipe on the report
PAPER += [cyl([PX - 0.1, 0.92, 0.02], [0.035, 0.42], STEEL, rot=[0, 0, 90]), ball([PX - 0.1, 0.84, 0.03], 0.03, SEA2, glow=0.9), ball([PX - 0.1, 0.77, 0.03], 0.022, SEA2, glow=0.9)]

# ---------------------------------------------------------------- the receipts (x = 88)
QX = 88.0
PILE = [box([QX, -0.02, 0.5], [12, 0.04, 10], "#dfe7ff"), box([QX, 2.6, -1.9], [12, 5.2, 0.1], "#3b6cf6")]
_r = random.Random(4)
for i in range(46):
    PILE.append(box([QX + 0.55 + _r.uniform(-0.03, 0.03), 0.03 + i * 0.058, 0.2 + _r.uniform(-0.03, 0.03)], [0.62, 0.05, 0.84], CREAM if i % 2 else "#e9dfc6", rot=[0, _r.uniform(-9, 9), 0]))
for i in range(5):
    PILE.append(box([QX - 0.9 + i * 0.5 + _r.uniform(-0.1, 0.1), 0.01, 1.4 + _r.uniform(-0.3, 0.3)], [0.4, 0.01, 0.55], CREAM, rot=[0, _r.uniform(-40, 40), 0]))
# two oil drums for scale: all the country's oil, and yours
for i, dx in enumerate((-1.25,)):
    PILE += [cyl([QX + dx, 0.45, -0.6], [0.3, 0.9], GOLD), cyl([QX + dx, 0.45, -0.6], [0.31, 0.06], DARK), cyl([QX + dx, 0.75, -0.6], [0.31, 0.06], DARK)]
Q_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [QX - 0.5, 0, 0.7], "yaw": 0.4, "pose": "proud"}

# ---------------------------------------------------------------- November 1963: the farm at night (x = 110)
NX = 110.0
NIGHT = farm(NX, ground="#3b3f47")
NIGHT_TAP = farm(NX, ground="#3b3f47", stream=True, water=0.9)
NIGHT_FLOOD = farm(NX, ground="#3b3f47", stream=True, water=6.5, fishes=True)
NIGHT_FLOOD_R = NIGHT_FLOOD + receipt(NX + 0.25, 0.07, 2.6, 0.8)
NIGHT_FLOOD_R[-9:] = [dict(p, rot=[-90, 20, 0]) if p["shape"] == "box" else dict(p, rot=[0, 0, 0]) for p in NIGHT_FLOOD_R[-9:]]
N_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [NX - 0.8, 0, 0.9], "yaw": 0.45, "pose": "slump"}
N_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [NX + 0.75, 0, 0.9], "yaw": -0.45, "pose": "scroll"}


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


BOTH = [F_YOU, F_STO]
NOBODY = [H(F_YOU), H(F_STO)]
SHOT = {"src": "time_head.png", "chrome": "browser", "width": 900, "url": "time.com/archive/6833300/crime-the-man-who-fooled-everybody", "source": "TIME, 4 June 1965"}
MX = 0.0   # middle tank x

scenes = [
    # 1 You've borrowed over a hundred and fifty million dollars
    sc(W(0), [W(0), W(2), W(7)], FARM, ["label:0+suit:proud", "stonks:look:-20", "suit:genius"], cam([0.4, 1.5, 7.6], [0.05, 1.75, -1.0], 40, push=0.8, dur=95),
       "day", "light", BOTH, backdrop="sky", tags=[tag("OVER $150M", 96, tone="warm")], long=True),
    # 2 against tanks of salad oil.   (up the side of the tanks)
    sc(W(9), [W(9), W(10), W(12)], FARM, ["cam", "cam", "cam"], cam([1.9, 0.5, 2.6], [0.0, 2.6, TZ], 50, push=0.5, dur=50),
       "day", "light", NOBODY, backdrop="sky"),
    # 3 They're full of sea water.   (the tank, cut open: water, a skin of oil, a fish)
    sc(W(14), [W(14), W(17), W(18)], CUT, ["cam", "label:0", "cam"], cam([CX + 0.2, 1.9, 10.2], [CX, 1.85, 0], 34, push=0.8, dur=45),
       "day", "light", [H(E_YOU), H(E_STO)], backdrop="sky", transition="whip", tags=[tag("SEA WATER", 90)], sfx=[{"name": "dun", "beat": 1, "gain": 0.22}]),
    # 4 New Jersey, the early sixties.
    sc(W(19), [W(19), W(21), W(23)], FARM, ["suit:wave", "stonks:in", "stonks:scroll"], cam([-4.2, 1.6, 6.4], [0.3, 1.5, -1.5], 42, push=0.5, dur=60),
       "day", "light", [F_YOU, H(F_STO)], backdrop="sky", transition="whip"),
    # 5 Banks lend because American Express
    sc(W(24), [W(24), W(25), W(27)], BANK, ["suit:beg", "suit:proud", "cam"], cam([BX + 0.15, 1.45, 6.2], [BX + 0.2, 1.25, 0.3], 34, push=0.4, dur=60),
       "teal", "light", [K_YOU, H(F_STO)], transition="whip", sfx=[{"name": "cash", "beat": 1, "gain": 0.22}]),
    # 6 inspects your oil and signs a receipt.
    sc(W(29), [W(29), W(33), W(35)], RECEIPT, ["cam", "cam", "stamp"], cam([RCX + 0.1, 1.4, 3.3], [RCX, 1.35, 0], 30, push=0.35, dur=70),
       "teal", "light", NOBODY, stamp={"text": "INSPECTED", "x": 540, "y": 1380, "size": 120, "tone": "good", "rot": -6}, long=True),
    # 7 Every tank lid is welded shut but one.   (the roof of the tank, from above)
    sc(W(36), [W(36), W(40), W(43)], FARM, ["cam", "cam", "cam"], cam([MX + 0.4, TH + 3.4, TZ + 3.3], [MX, TH, TZ + 0.1], 36, push=0.5, dur=60),
       "day", "light", NOBODY, backdrop="sky", transition="whip", sfx=[{"name": "slam", "beat": 1, "gain": 0.2}]),
    # 8 Under it: a pipe of real oil.
    sc(W(44), [W(44), W(47), W(49)], CUT, ["cam", "cam", "label:0"], cam([CX + 0.15, 2.9, 6.2], [CX, 2.45, 0], 34, push=0.6, dur=70),
       "day", "light", [H(E_YOU), H(E_STO)], backdrop="sky", tags=[tag("REAL OIL", 90, tone="warm")], long=True),
    # 9 The inspector waits below.
    sc(W(51), [W(51), W(53)], FARM, ["stonks:scroll", "stonks:look:-15"], cam([0.9, 1.3, 3.2], [0.1, 1.5, TZ + TR + 0.9], 40, push=0.3, dur=40),
       "day", "light", [H(TOP_YOU), B_STO], backdrop="sky", transition="whip"),
    # 10 [stonks] Bad knees.
    sc(W(55), [W(55), W(56, at="end", plus=0.1)], FARM, ["stonks:shrug+stonks:talk:0.8", "stonks:scroll"], cam([0.45, 1.42, 1.3], [0.1, 1.3, TZ + TR + 1.5], 30, push=0.15, dur=28),
       "day", "light", [H(TOP_YOU), B_STO], backdrop="sky"),
    # 11 Your man climbs up and shouts down a number.   (from the inspector's shoes, looking up)
    sc(W(57), [W(57), W(59), W(62)], FARM, ["suit:relax", "suit:wave", "suit:point"], cam([0.7, 0.9, 1.6], [-0.2, TH + 0.75, TZ + 0.8], 38, push=0.3, dur=70),
       "day", "light", [TOP_YOU, B_STO], backdrop="sky", long=True),
    # 12 [suit] Ninety percent!
    sc(W(66), [W(66), W(67, at="end", plus=0.1)], FARM, ["suit:cheer+suit:talk:1.2+label:0", "suit:proud"], cam([0.6, TH + 1.5, TZ + 5.0], [-0.25, TH + 1.25, TZ + 0.75], 30, push=0.3, dur=30),
       "day", "light", [TOP_YOU, H(B_STO)], backdrop="sky", tags=[tag("90% FULL", 96, y=1440)]),
    # 13 [stonks] Sounds full. (+pause: he ticks the box)
    sc(W(68), [W(68), W(69, at="end", plus=0.15), W(69, at="end", plus=0.7)], FARM, ["stonks:talk:0.9", "stonks:scroll", "stonks:proud"], cam([0.5, 1.4, 1.5], [0.1, 1.28, TZ + TR + 1.5], 30, push=0.2, dur=40),
       "day", "light", [H(TOP_YOU), B_STO], backdrop="sky", sfx=[{"name": "ding", "beat": 1, "offset": 0.15, "gain": 0.3}]),
    # 14 Then you pump the same oil to the next tank.
    sc(W(70), [W(70), W(72), W(75), W(78)], farm(0, oilpipe=-1.6), ["cam", "suit:lean", "cam", "suit:point"], cam([-0.9, 1.5, 3.6], [-1.65, 0.75, TZ + TR + 0.35], 46, push=0.4, dur=80),
       "day", "light", [at(F_YOU, at=[-2.75, 0, TZ + TR + 1.3], yaw=1.1, pose="lean"), H(F_STO)], backdrop="sky", transition="whip", long=True,
       sfx=[{"name": "whoosh", "beat": 1, "gain": 0.3}]),
    # 15 A caller tells American Express: it's water.
    sc(W(80), [W(80), W(82), W(85)], OFFICE, ["stonks:phone", "cam", "stonks:look:20"], cam([OX + 0.5, 1.35, 5.2], [OX + 0.35, 1.05, 0.4], 34, push=0.4, dur=70),
       "pink", "light", [H(F_YOU), O_STO], transition="whip", long=True),
    # 16 Their report blames broken steam pipes.
    sc(W(87), [W(87), W(90), W(92)], PAPER, ["cam", "label:0", "cam"], cam([PX + 0.08, 1.32, 3.2], [PX, 1.3, 0], 30, push=0.3, dur=60),
       "pink", "light", NOBODY, tags=[tag("“BROKEN STEAM PIPES”", 50, y=1430)]),
    # 17 [stonks] Pipes do that.
    sc(W(93), [W(93), W(95, at="end", plus=0.05)], OFFICE, ["stonks:shrug+stonks:talk:1.0", "stonks:relax"], cam([OX + 0.3, 1.42, 3.1], [OX + 0.12, 1.26, 0.75], 30, push=0.15, dur=28),
       "pink", "light", [H(F_YOU), at(O_STO, pose="relax")]),
    # 18 Your receipts cover twice the vegetable oil in America.
    sc(W(96), [W(96), W(99), W(101), W(104)], PILE, ["suit:proud", "label:0", "cam", "suit:genius"], cam([QX + 0.1, 1.5, 6.4], [QX - 0.05, 1.4, 0.2], 36, push=0.5, dur=100),
       "blue", "light", [Q_YOU, H(F_STO)], transition="whip", long=True, tags=[tag("2× AMERICA’S OIL", 60, tone="warm")]),
    # 19 November, nineteen sixty-three.
    sc(W(105), [W(105), W(106)], NIGHT, ["suit:think", "stonks:scroll"], cam([NX + 0.3, 1.5, 7.4], [NX, 1.7, -1.0], 40, push=0.5, dur=60),
       "night", "dark", [N_YOU, N_STO], backdrop="sky", transition="whip"),
    # 20 Prices drop, you go bust,
    sc(W(108), [W(108), W(109), W(112)], NIGHT, ["suit:panic", "cam", "suit:facepalm"], cam([NX - 0.5, 1.45, 3.9], [NX - 0.78, 1.3, 0.9], 30, push=0.25, dur=50),
       "night", "dark", [N_YOU, N_STO], backdrop="sky", sfx=[{"name": "trombone", "beat": 2, "gain": 0.2}]),
    # 21 and somebody opens a tank. (+pause)   (the red valve)
    sc(W(113), [W(113), W(115), W(117, at="end", plus=0.5)], NIGHT, ["cam", "cam", "cam"], cam([NX - 0.1, 0.95, TZ + TR + 3.3], [NX - 0.55, 0.75, TZ + TR + 0.1], 34, push=0.5, dur=100),
       "night", "dark", [H(N_YOU), H(N_STO)], backdrop="sky", long=True, sfx=[{"name": "tick", "beat": 2, "gain": 0.3, "dur": 0.7}]),
    # 22 Sea water.
    sc(W(118), [W(118), W(119)], NIGHT_TAP, ["cam", "cam"], cam([NX + 0.4, 0.9, TZ + TR + 3.1], [NX - 0.5, 0.4, TZ + TR + 0.4], 34, push=0.3, dur=30),
       "night", "dark", [H(N_YOU), H(N_STO)], backdrop="sky", sfx=[{"name": "whoosh", "beat": 0, "gain": 0.3}]),
    # 23 For twelve days.
    sc(W(120), [W(120), W(121), W(122, at="end", plus=0.1)], NIGHT_FLOOD, ["suit:slump", "label:0", "stonks:scroll"], cam([NX + 0.5, 2.3, 8.2], [NX - 0.2, 0.9, -0.5], 40, push=0.6, dur=50),
       "night", "dark", [N_YOU, N_STO], backdrop="sky", tags=[tag("12 DAYS", 100)]),
    # 24 True story. Tino De Angelis pleaded guilty to fraud.   (the receipt)
    {"anchor": W(123), "component": "Shot", "theme": "light", "transition": "zoom", "long": True, "beats": [W(123), W(125), W(128), W(131), W(131, at="end", plus=0.1)],
     "props": dict(SHOT, cam=[{"x": 0.5, "y": 0.3, "zoom": 1.0}, {"x": 0.5, "y": 0.4, "zoom": 1.0}, {"x": 0.5, "y": 0.6, "zoom": 1.0}, {"x": 0.5, "y": 0.62, "zoom": 1.0}, {"x": 0.5, "y": 0.64, "zoom": 1.0}],
                   marks=[{"beat": 2, "kind": "box", "x": 758, "y": 686, "w": 388, "h": 50}, {"beat": 2, "kind": "box", "x": 40, "y": 738, "w": 668, "h": 50}])},
    # 25 [stonks] Says ninety percent.
    sc(W(132), [W(132), W(134, at="end", plus=0.05)], NIGHT_FLOOD, ["stonks:point+stonks:talk:1.2", "suit:look:-40"], cam([NX + 0.85, 1.4, 3.6], [NX + 0.6, 1.24, 0.9], 32, push=0.2, dur=30),
       "night", "dark", [N_YOU, at(N_STO, pose="scroll")], backdrop="sky"),
    # 26 Never trust the receipt.   (it floats past)
    sc(W(135), [W(135), W(136), W(138)], NIGHT_FLOOD_R, ["cam", "cam", "cam"], cam([NX + 0.5, 1.5, 4.9], [NX + 0.25, 0.1, 2.6], 34, push=0.35, dur=45),
       "night", "dark", [H(N_YOU), H(N_STO)], backdrop="sky"),
    # 27 Open the tank.   (held: the tank cut open, the two of them looking in)
    sc(W(139), [W(139), W(141), W(141, at="end", plus=0.3)], CUT, ["label:0+suit:slump", "stonks:look:25", "cam"], cam([CX + 0.1, 1.7, 11.6], [CX, 1.95, 0], 34, push=-0.3, dur=120),
       "day", "light", [E_YOU, E_STO], backdrop="sky", transition="whip", long=True, tags=[tag("OPEN THE TANK", 72, y=640, tone="warm")]),
]

sb = {"slug": "the-salad-oil", "format": "skit", "genre": "con", "bit": "bad-expert", "topic_source": "plan",
      "theme": "light", "tail": 1.7,
      "emphasis": ["hundred and fifty million", "salad oil.", "sea water.", "New Jersey,", "American Express", "a receipt.", "welded shut", "real oil.",
                   "waits below.", "Bad knees.", "shouts down", "Ninety percent!", "Sounds full.", "same oil", "it's water.", "steam pipes.", "Pipes do that.",
                   "twice", "sixty-three.", "go bust,", "opens a tank.", "Sea water.", "twelve days.", "True story.", "pleaded guilty", "Says ninety percent.",
                   "Never trust", "Open the tank."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes), "solids")
