import json

EP = "episodes/2026-12-08-the-convoy"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"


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


def cone(at, r, h, color, rot=None, glow=None):
    d = {"shape": "cone", "at": at, "size": [r, h], "color": color}
    if rot: d["rot"] = rot
    if glow: d["glow"] = glow
    return d


def H(a): return dict(a, hidden=True)
def at(a, **kw): return dict(a, **kw)


GOLD, RED, CASH, CASH2 = "#e3b341", "#ff3a4c", "#3f8f4e", "#cfe8c4"
TRUCK, TRUCK2 = "#4a5560", "#5d6b58"


# ------------------------------------------------------------------ objects
def truck(x, z, color=TRUCK, yaw=0, lights=True):
    """An armoured van facing +x: a cargo box, a cab with a dark windscreen, four wheels, a gold stripe."""
    # yaw only 0 or 180 supported (mirror)
    s = 1 if yaw == 0 else -1
    out = [box([x, 0.95, z], [2.3, 1.5, 1.3], color),                                   # cargo box
           box([x, 1.15, z + 0.66], [2.1, 0.08, 0.01], GOLD),                           # stripe (near side)
           box([x + s * 1.55, 0.8, z], [0.85, 1.2, 1.25], color),                         # cab
           box([x + s * 1.98, 1.05, z], [0.02, 0.45, 1.05], "#10161c", glow=0.2),         # windscreen
           box([x + s * 1.6, 1.1, z + 0.63], [0.5, 0.36, 0.01], "#10161c"),               # side window
           box([x - s * 1.16, 0.95, z], [0.02, 1.2, 0.9], "#2d343b"),                    # rear doors
           box([x, 0.27, z], [3.3, 0.14, 1.2], "#1d2228")]                               # chassis
    for wx in (x - s * 0.7, x + s * 1.45):
        for wz in (z - 0.62, z + 0.62):
            out.append(cyl([wx, 0.3, wz], [0.3, 0.2], "#121417", rot=[90, 0, 0]))
            out.append(cyl([wx, 0.3, wz + (0.06 if wz > z else -0.06)], [0.14, 0.1], "#9aa3ad", rot=[90, 0, 0]))
    if lights:
        out += [ball([x + s * 1.99, 0.62, z - 0.45], 0.09, "#fff2c0", glow=1), ball([x + s * 1.99, 0.62, z + 0.45], 0.09, "#fff2c0", glow=1)]
    return out


def pallet(x, z, h=0.8):
    """A wooden pallet with a shrink-wrapped block of banknotes on it (paper bands every 20 cm)."""
    out = [box([x, 0.07, z], [1.0, 0.14, 1.0], "#8a6a43"),
           box([x, 0.14 + h / 2, z], [0.94, h, 0.94], CASH)]
    y = 0.24
    while y < 0.14 + h - 0.05:
        out.append(box([x, y, z], [0.96, 0.05, 0.96], CASH2))
        y += 0.2
    out.append(box([x, 0.14 + h + 0.005, z], [0.7, 0.01, 0.7], "#6fb37a"))               # top sheet, lighter
    return out


def lamp(x, z, h=4.2):
    return [cyl([x, h / 2, z], [0.06, h], "#2a2f36"), box([x + 0.35, h, z], [0.8, 0.08, 0.12], "#2a2f36"),
            cone([x + 0.65, h - 0.12, z], 0.22, 0.25, "#3a4048", rot=[180, 0, 0]), ball([x + 0.65, h - 0.25, z], 0.12, "#fff4c8", glow=1),
            cone([x + 0.65, 0.02, z], 1.3, 0.02, "#e8d9a0", glow=0.12)]


def yard(pallets=6, coin=False):
    out = [box([0, 0.0, -1], [30, 0.04, 26], "#1c2026"),                                   # asphalt
           box([0, 0.025, 1.2], [12, 0.01, 0.12], "#d7c46a"), box([0, 0.025, -2.3], [12, 0.01, 0.12], "#d7c46a"),   # bay lines
           box([0, 1.6, -8.5], [30, 3.2, 0.3], "#2c3440"),                                 # warehouse wall
           box([-2.5, 1.3, -8.3], [3.0, 2.6, 0.05], "#3b4552"), box([2.5, 1.3, -8.3], [3.0, 2.6, 0.05], "#3b4552")]  # roller doors
    for i in range(10):
        out.append(box([-2.5, 0.2 + i * 0.25, -8.27], [3.0, 0.03, 0.02], "#2a313b"))
        out.append(box([2.5, 0.2 + i * 0.25, -8.27], [3.0, 0.03, 0.02], "#2a313b"))
    out += truck(-2.6, -4.2) + truck(2.2, -4.6, TRUCK2) + truck(-1.0, -6.4, TRUCK)
    spots = [(0.75, -0.6), (1.85, -0.6), (0.75, -1.7), (1.85, -1.7), (2.95, -0.6), (2.95, -1.7), (0.75, -2.8), (1.85, -2.8)]
    for (px, pz) in spots[:pallets]:
        out += pallet(px, pz)
    out += lamp(-4.2, -1.5) + lamp(4.6, -2.5)
    for bx in (-1.8, -0.6):                                                              # yellow bollards
        out += [cyl([bx, 0.45, 1.8], [0.09, 0.9], "#e3b341"), cyl([bx, 0.92, 1.8], [0.095, 0.05], "#222")]
    if coin:
        out += [cyl([0.75, 0.98, -0.6], [0.06, 0.012], GOLD, glow=0.5)]                  # one small coin on top of a pallet
    return out


# --- the briefing room: a projector screen on the back wall, a map table, chairs
SZ = -2.62
SX, SY, SW, SH = 0.0, 2.35, 3.4, 1.9


def slide(kind):
    z = SZ + 0.04
    out = [box([SX, SY, SZ - 0.03], [SW + 0.16, SH + 0.16, 0.05], "#d9dde2")]           # screen frame
    if kind == "abort":
        out.append(box([SX, SY, z - 0.01], [SW, SH, 0.01], "#7a0f18", glow=0.7))
        for i in range(-3, 4):                                                          # hazard stripes
            out.append(box([SX + i * 0.5, SY + 0.82, z], [0.2, 0.18, 0.01], "#ffcf3a", glow=0.8, rot=[0, 0, 30]))
            out.append(box([SX + i * 0.5, SY - 0.82, z], [0.2, 0.18, 0.01], "#ffcf3a", glow=0.8, rot=[0, 0, 30]))
        return out
    # a map: pale land, a river, roads
    out.append(box([SX, SY, z - 0.01], [SW, SH, 0.01], "#e8ecd9", glow=0.55))
    out += [box([SX - 0.4, SY + 0.1, z], [0.1, SH, 0.005], "#8cc6e8", glow=0.5, rot=[0, 0, 25]),      # river
            box([SX, SY - 0.25, z + 0.002], [SW * 0.95, 0.05, 0.005], "#ffffff", glow=0.6),          # road
            box([SX + 0.6, SY + 0.1, z + 0.002], [0.05, SH * 0.9, 0.005], "#ffffff", glow=0.6),
            box([SX - 1.35, SY - 0.25, z + 0.004], [0.22, 0.22, 0.01], "#3a6ea5", glow=0.6),       # A: the bank
            box([SX + 1.4, SY + 0.6, z + 0.004], [0.22, 0.22, 0.01], RED, glow=0.6)]                # B: the destination
    # the route, dashed
    for i in range(9):
        out.append(box([SX - 1.2 + i * 0.22, SY - 0.25 + (0.0 if i < 8 else 0), z + 0.006], [0.12, 0.03, 0.005], RED, glow=0.8))
    for i in range(4):
        out.append(box([SX + 0.6, SY - 0.05 + i * 0.2, z + 0.006], [0.03, 0.12, 0.005], RED, glow=0.8))
    if kind in ("trucks", "decoys", "phone"):
        for i in range(6):                                                             # six truck tokens on the route
            out.append(box([SX - 1.1 + i * 0.27, SY - 0.12, z + 0.01], [0.18, 0.1, 0.01], "#2b3440", glow=0.4))
    if kind in ("decoys", "phone"):
        out += [box([SX - 0.9, SY + 0.55, z + 0.01], [0.18, 0.1, 0.01], "#e07b20", glow=0.7),       # decoy, off on its own road
                box([SX - 0.3, SY + 0.75, z + 0.01], [0.18, 0.1, 0.01], "#c84fd8", glow=0.7),       # decoy for the decoy
                box([SX - 0.6, SY + 0.65, z + 0.006], [0.9, 0.03, 0.005], "#e07b20", glow=0.6, rot=[0, 0, 20])]
    return out


def room(kind="map", block=0, parcels=False):
    out = [box([0, 0.0, 0.5], [14, 0.04, 10], "#2a2f38"),                                # carpet
           box([0, 2.8, -2.8], [14, 5.6, 0.1], "#39424f"),                                # back wall
           box([0, 0.06, -2.72], [14, 0.12, 0.05], "#20252d")]                            # skirting
    out += slide(kind)
    # flags/stripes either side of the screen, a clock
    for x in (-2.6, 2.6):
        out.append(box([x, 2.4, -2.72], [0.6, 2.6, 0.04], "#2f3a4a"))
        out.append(box([x, 2.4, -2.7], [0.5, 0.06, 0.02], GOLD))
    out += [cyl([2.6, 4.1, -2.72], [0.25, 0.04], "#f2f2f2", rot=[90, 0, 0]), box([2.6, 4.15, -2.68], [0.02, 0.18, 0.01], "#111"),
            box([2.65, 4.1, -2.68], [0.12, 0.02, 0.01], "#111")]
    # projector on a little table at the back of the room (behind the camera usually)
    if block:
        # a block: a wireframe cube on the floor, filling with parcels (payments)
        cx, cy, cz, s = 0.35, 0.8, -1.2, 1.5
        e = 0.04
        for dx in (-s / 2, s / 2):
            for dz in (-s / 2, s / 2):
                out.append(box([cx + dx, cy, cz + dz], [e, s, e], "#39e6ff", glow=0.9))
        for dy in (-s / 2, s / 2):
            for dz in (-s / 2, s / 2):
                out.append(box([cx, cy + dy, cz + dz], [s, e, e], "#39e6ff", glow=0.9))
            for dx in (-s / 2, s / 2):
                out.append(box([cx + dx, cy + dy, cz], [e, e, s], "#39e6ff", glow=0.9))
        cols = ["#f2c14e", "#e86a5f", "#7fc8a9", "#a48be0", "#f29e4c", "#6fb1e8"]
        n = 0
        g = 0.34
        for ly in range(4):
            for ix in range(4):
                for iz in range(4):
                    if n >= block:
                        break
                    out.append(box([cx - s / 2 + 0.2 + ix * g + 0.01, cy - s / 2 + 0.17 + ly * g, cz - s / 2 + 0.2 + iz * g],
                                   [0.3, 0.3, 0.3], cols[(ix + iz * 2 + ly) % len(cols)]))
                    n += 1
    if parcels:
        # two identical parcels in front of the block: one $2 payment, one $2.2B payment
        for px, col in ((-0.22, "#7fc8a9"), (0.2, GOLD)):
            out += [box([px, 0.62, 0.8], [0.36, 0.36, 0.36], col), box([px, 0.62, 0.8], [0.37, 0.06, 0.37], "#ffffff"),
                    cyl([px, 0.22, 0.8], [0.19, 0.44], "#d9dde2")]                       # a plinth each
    return out


def petrol():
    out = [box([0, 0.0, -1], [30, 0.04, 26], "#1b1f24"),                                   # forecourt
           box([0, 3.0, -1.6], [6.0, 0.35, 3.0], "#f4f4f4", glow=0.3),                     # canopy
           box([0, 2.8, -1.6], [5.6, 0.05, 2.6], "#fff7d6", glow=1),                        # canopy lights
           box([-2.4, 1.5, -1.6], [0.25, 3.0, 0.25], "#d9dde2"), box([2.4, 1.5, -1.6], [0.25, 3.0, 0.25], "#d9dde2"),
           box([0, 3.0, -0.08], [6.0, 0.3, 0.02], "#1f8a4c", glow=0.6),                     # green fascia
           box([-1.5, 0.75, -0.2], [0.45, 1.5, 0.6], "#e9ecef"), box([-1.26, 1.15, -0.2], [0.01, 0.3, 0.4], "#3bc9ee", glow=0.9),   # pump + screen
           box([-1.26, 0.4, -0.2], [0.01, 0.2, 0.45], "#1f8a4c", glow=0.5),
           cyl([-1.0, 0.9, 0.0], [0.03, 0.7], "#111", rot=[40, 0, 0]),                   # hose
           box([-1.5, 0.08, -0.2], [0.8, 0.16, 1.4], "#9aa3ad")]                               # island
    out += truck(0.9, -0.2, "#e07b20")                                                    # the orange decoy-for-the-decoy van...
    # a road sign at the edge
    out += [cyl([-3.6, 1.1, 0.6], [0.05, 2.2], "#9aa3ad"), box([-3.6, 2.1, 0.62], [1.4, 0.6, 0.04], "#1f5fa8", glow=0.35),
            box([-3.6, 2.1, 0.645], [1.3, 0.5, 0.01], "#2368b6", glow=0.4)]
    return out


# ------------------------------------------------------------------ cast
SUIT_Y = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.15, 0, 0.9], "yaw": 0.35, "pose": "relax"}
STO_Y = {"id": "stonks", "model": STK, "tall": 1.6, "at": [1.2, 0, 1.0], "yaw": -0.5, "pose": "relax"}
SUIT = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.7, 0, -0.2], "yaw": 0.45, "pose": "relax"}
STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.7, 0, 0.3], "yaw": -0.5, "pose": "relax"}

# cameras
Y_WIDE = ([1.2, 1.8, 7.6], [0.3, 1.1, -1.2], 44)
Y_COIN = ([1.15, 1.35, 0.55], [0.75, 0.98, -0.6], 30)
Y_SUIT = ([0.5, 1.5, 3.6], [0.05, 1.3, 0.4], 32)
R_WIDE = ([0.3, 1.6, 6.6], [0.0, 1.45, -0.8], 40)
R_SCREEN = ([0.0, 2.35, 4.4], [0.0, 2.35, SZ], 46)
R_SUITF = ([-0.2, 1.58, 2.0], [-0.7, 1.52, -0.2], 30)
R_STOF = ([0.25, 1.45, 2.45], [0.7, 1.38, 0.3], 30)
R_STOW = ([0.1, 1.2, 3.9], [0.65, 1.0, 0.3], 32)
R_OVER = ([0.2, 1.4, 3.0], [0.55, 1.6, -1.5], 40)            # Stonks on his phone, the slideshow behind him
R_BLOCK = ([0.6, 1.5, 4.2], [0.25, 0.9, -1.0], 36)
R_PARC = ([0.03, 1.05, 4.0], [0.03, 0.8, 0.8], 30)

M_MAP = room("map")
M_TRUCKS = room("trucks")
M_DECOYS = room("decoys")
M_ABORT = room("abort")
M_BLOCK1 = room("abort", block=20)
M_BLOCK2 = room("abort", block=56)
M_PARC = room("abort", block=56, parcels=True)
M_END = room("decoys", block=0)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, long=False, transition="cut", stamp=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


N, B, D = "night", "blue", "doom"
DK = "dark"
YARD6 = yard(8)
YARDC = yard(8, coin=True)

scenes = [
    # 1 On Sunday, someone moved two point two billion dollars of bitcoin   (night yard: trucks, pallets of cash, the commander)
    sc(W(0), [W(0), W(3)], YARD6, ["label:0", "suit:look:-25"], cam(*Y_WIDE, push=1.0, dur=70), N, DK, [SUIT_Y, H(STO_Y)], backdrop="sky",
       tags=[tag("$2.2 BILLION", 82, y=1460, tone="warm")]),
    # 1b ...billion dollars of bitcoin   (closer: the pallets of cash, the commander beside them)
    sc(W(6), [W(6), W(8)], YARD6, ["suit:think", "cam"], cam([2.6, 1.5, 3.4], [0.9, 0.9, -1.2], 38, push=0.5, dur=60), N, DK, [SUIT_Y, H(STO_Y)], backdrop="sky"),
    # 2 and paid a five-cent fee.   (a single coin on top of the cash)
    sc(W(11), [W(11), W(14)], YARDC, ["cam", "label:0"], cam(*Y_COIN, push=0.25, dur=50), N, DK, [SUIT_Y, H(STO_Y)], backdrop="sky",
       tags=[tag("FEE: 5¢", 110, y=1460, tone="good")], sfx=[{"name": "ding", "beat": 1, "offset": 0.7, "gain": 0.3}]),
    # 3 You'd like to move the same amount. In cash.
    sc(W(16), [W(16), W(23)], YARD6, ["suit:think", "suit:look:-30"], cam(*Y_SUIT, push=0.35, dur=60), N, DK, [SUIT_Y, H(STO_Y)], backdrop="sky",
       transition="whip"),
    # 4 [suit] Synchronise watches.   (the briefing room)
    sc(W(25, plus=-0.15), [W(25, plus=-0.15), W(26)], M_MAP, ["suit:point+suit:talk:1.6", "cam"], cam(*R_SUITF, push=0.15, dur=50), B, DK,
       [SUIT, STO], transition="whip", sfx=[{"name": "tick", "beat": 1, "offset": 0.4, "gain": 0.3, "dur": 0.8}]),
    # 5 That's twenty-two tonnes of hundred-dollar notes.   (the cash, from above)
    sc(W(27), [W(27), W(29)], YARD6, ["cam", "label:0"], cam([2.3, 4.2, 2.6], [1.85, 0.6, -1.7], 40, push=0.5, dur=70), N, DK, [H(SUIT_Y), H(STO_Y)],
       backdrop="sky", tags=[tag("22 TONNES", 96, y=1460)]),
    # 6 So: six armoured trucks,   (the slideshow: six truck tokens on the route)
    sc(W(33), [W(33), W(34)], M_TRUCKS, ["cam", "cam"], cam(*R_SCREEN, push=0.4, dur=50), B, DK, [SUIT, STO], transition="whip"),
    # 7 a decoy truck, and a decoy for the decoy.   (two more tokens wander off; the commander points at each)
    sc(W(37), [W(37), W(41)], M_DECOYS, ["suit:point", "suit:proud"], cam(*R_WIDE, push=0.5, dur=60), B, DK, [SUIT, STO],
       sfx=[{"name": "dun", "beat": 1, "offset": 0.9, "gain": 0.3}]),
    # 8 Your intern raises his hand.
    sc(W(46), [W(46), W(48)], M_DECOYS, ["stonks:relax", "stonks:wave"], cam(*R_STOW, push=0.3, dur=50), B, DK, [SUIT, STO], transition="whip"),
    # 9 [stonks] Sent it.
    sc(W(51, plus=-0.15), [W(51, plus=-0.15), W(52, at="end", plus=0.1)], M_DECOYS, ["stonks:scroll+stonks:talk:0.7", "stonks:proud"],
       cam(*R_STOF, push=0.1, dur=30), B, DK, [SUIT, STO], sfx=[{"name": "whoosh", "beat": 1, "gain": 0.3}]),
    # 10 In bitcoin. From his phone. During your slideshow.   (over his shoulder to the slides)
    sc(W(53), [W(53), W(55), W(58)], M_DECOYS, ["stonks:scroll", "cam", "cam"], cam(*R_OVER, push=0.3, dur=70), B, DK, [SUIT, STO]),
    # 11 [suit] Fee?
    sc(W(61, plus=-0.12), [W(61, plus=-0.12), W(61, at="end", plus=0.1)], M_DECOYS, ["suit:think+suit:talk:0.6", "suit:look:20"],
       cam(*R_SUITF, push=0.1, dur=30), B, DK, [SUIT, STO], transition="whip"),
    # 12 Five cents.   (the intern shrugs; pause)
    sc(W(62), [W(62), W(63, at="end", plus=0.2)], M_DECOYS, ["stonks:shrug", "stamp"], cam(*R_STOW, push=0.2, dur=40), B, DK, [SUIT, STO],
       stamp={"text": "5¢", "x": 540, "y": 1430, "size": 200, "tone": "good", "rot": -6}),
    # 13 [suit] Abort. Fucking abort.   (the screen turns red)
    sc(W(64, plus=-0.12), [W(64, plus=-0.12), W(65)], M_ABORT, ["suit:facepalm+suit:talk:1.8", "mood:doom+stamp"], cam(*R_SUITF, push=0.2, dur=40), B, DK,
       [SUIT, STO], stamp={"text": "ABORT", "x": 540, "y": 1440, "size": 150, "tone": "accent", "rot": -7},
       sfx=[{"name": "scratch", "beat": 0, "gain": 0.3}]),
    # 14 Bitcoin doesn't charge for the amount. It charges for space.   (a block on the floor: room for payments)
    sc(W(67), [W(67), W(73)], M_BLOCK1, ["suit:relax", "suit:point"], cam(*R_BLOCK, push=0.4, dur=60), B, DK, [SUIT, H(STO)], transition="whip"),
    # 15 About every ten minutes, payments are packed into a batch, called a block, with limited room.
    sc(W(77), [W(77), W(86), W(91)], M_BLOCK2, ["cam", "label:0", "cam"], cam([1.5, 2.3, 3.6], [0.35, 0.8, -1.2], 34, push=0.4, dur=90), B, DK,
       [SUIT, H(STO)], tags=[tag("A BLOCK", 90, y=1460)], long=True,
       sfx=[{"name": "slam", "beat": 2, "offset": 0.3, "gain": 0.25}]),
    # 16 Two dollars or two billion can take the same room.   (two identical parcels)
    sc(W(93), [W(93), W(96)], M_PARC, ["label:0", "label:1"], cam(*R_PARC, push=0.25, dur=60), B, DK, [H(SUIT), H(STO)],
       tags=[tag("$2", 80, x=255, y=1250), tag("$2.2B", 72, x=740, y=1250, tone="warm")]),
    # 17 This was a real transfer,   (the explorer: 47,581 BTC in, out)
    {"anchor": W(103), "component": "Shot", "theme": "dark", "transition": "zoom", "beats": [W(103), W(107)],
     "props": {"src": "tx-io.png", "url": "mempool.space/tx/0744b6fd35f09ce9f5c883522de5a531ec35f5d1bcadf64559c5896b19cd8003",
               "chrome": "browser", "width": 960, "source": "mempool.space, block 979,022",
               "cam": [{"x": 0.6, "y": 0.6, "zoom": 1.3}, {"x": 0.72, "y": 0.75, "zoom": 1.7}],
               "marks": [{"beat": 1, "kind": "box", "x": 650, "y": 300, "w": 380, "h": 170}]}},
    # 18 on December sixth.   (timestamp and the 111-sat fee)
    {"anchor": W(108), "component": "Shot", "theme": "dark", "transition": "cut", "beats": [W(108), W(110)],
     "props": {"src": "tx-fee.png", "url": "mempool.space/tx/0744b6fd35f09ce9f5c883522de5a531ec35f5d1bcadf64559c5896b19cd8003",
               "chrome": "browser", "width": 960, "source": "mempool.space, block 979,022",
               "cam": [{"x": 0.62, "y": 0.27, "zoom": 1.6}, {"x": 0.72, "y": 0.72, "zoom": 1.7}],
               "marks": [{"beat": 0, "kind": "box", "x": 640, "y": 230, "w": 380, "h": 110}, {"beat": 1, "kind": "box", "x": 840, "y": 680, "w": 180, "h": 140}]}},
    # 19 The decoy for the decoy just stopped for petrol in Swindon. Eighty quid.
    sc(W(111), [W(111), W(117), W(122)], petrol(), ["cam", "cam", "label:0"], cam([4.2, 2.0, 8.6], [0.2, 1.5, -1.2], 40, push=0.6, dur=90), N, DK,
       [H(SUIT), H(STO)], backdrop="sky", transition="whip", tags=[tag("£80", 110, y=1460, tone="warm")], long=True,
       sfx=[{"name": "cash", "beat": 2, "offset": 0.5, "gain": 0.3}]),
    # 20 If an app takes a percentage to send bitcoin, that's the app's cut. Check the fee before you send.   (held last frame)
    sc(W(124), [W(124), W(137)], M_END, ["stonks:scroll+suit:slump", "label:0"], cam(*R_WIDE, push=0.5, dur=150), B, DK, [SUIT, STO],
       transition="whip", tags=[tag("CHECK THE FEE", 74, y=1460, tone="good")], long=True),
]

sb = {"slug": "the-convoy", "format": "skit", "genre": "mission-briefing", "bit": "overkill", "topic_source": "plan",
      "theme": "dark", "tail": 1.8, "captionScrim": True,
      "emphasis": ["two point two billion dollars", "five-cent fee.", "In cash.", "Synchronise watches.", "twenty-two tonnes",
                   "six armoured trucks,", "decoy for the decoy.", "Sent it.", "During your slideshow.", "Fee?", "Five cents.",
                   "Abort.", "doesn't charge for the amount.", "charges for space.", "a block,", "the same room.",
                   "real transfer,", "Swindon.", "Eighty quid.", "Check the fee"],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
