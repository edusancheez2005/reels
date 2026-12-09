import json, math, random
EP = "episodes/2026-12-04-ten-guesses"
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


EP = "episodes/2026-12-09-this-little-piggy"
CREAM, WOOD, INK, GOLD, RED, PINK, STONE = "#f6efdc", "#8a6a43", "#15171d", "#f2b720", "#d8362f", "#f29bb0", "#d3d6da"
GROUND = "#7fbf8f"


def trolley(x, z, full=True):
    o = [box([x, 0.62, z], [0.55, 0.42, 0.8], "#9aa3ad"), box([x, 0.62, z], [0.5, 0.36, 0.75], "#c9d0d8"),
         cyl([x, 1.0, z - 0.48], [0.025, 0.6], INK, rot=[0, 0, 90]), box([x - 0.26, 0.9, z - 0.44], [0.03, 0.3, 0.03], "#9aa3ad"),
         box([x + 0.26, 0.9, z - 0.44], [0.03, 0.3, 0.03], "#9aa3ad")]
    for dx in (-0.22, 0.22):
        for dz in (-0.32, 0.32):
            o += [box([x + dx, 0.28, z + dz], [0.03, 0.3, 0.03], "#9aa3ad"), ball([x + dx, 0.08, z + dz], 0.08, INK)]
    if full:
        random.seed(7)
        for i in range(11):
            o.append(box([x + random.uniform(-0.06, 0.06), 0.86 + i * 0.05, z + random.uniform(-0.08, 0.08)], [0.46, 0.035, 0.62], CREAM,
                         rot=[0, random.uniform(-14, 14), 0]))
        o.append(cyl([x, 1.42, z + 0.05], [0.09, 0.012], GOLD))
    return o


# ---------------------------------------------------------------- the bedroom (x = 0): Stonks tucked up, a storybook, a toy pig
def bedroom(lamp=True):
    W1, W2 = "#3d4a86", "#333e73"
    o = [box([0, 0.0, 0.6], [7, 0.04, 7], "#5b4636"), box([0, 1.7, -1.0], [7, 3.4, 0.1], W1),
         box([-2.6, 1.7, 0.6], [0.1, 3.4, 4], W2), box([2.6, 1.7, 0.6], [0.1, 3.4, 4], W2)]
    o += [box([-1.45, 2.0, -0.94], [1.0, 1.0, 0.02], "#16214d", glow=0.5), ball([-1.25, 2.2, -0.92], 0.11, "#fff6d8", glow=1),
          box([-1.45, 2.0, -0.92], [1.08, 0.05, 0.03], CREAM), box([-1.45, 2.0, -0.92], [0.05, 1.08, 0.03], CREAM),
          box([-1.45, 2.52, -0.92], [1.08, 0.05, 0.03], CREAM), box([-1.45, 1.48, -0.92], [1.08, 0.05, 0.03], CREAM)]
    for sx, sy in ((0.9, 2.45), (1.5, 2.1), (0.3, 2.6), (1.9, 2.6)):
        o.append(ball([sx, sy, -0.94], 0.045, GOLD, glow=0.8))                     # paper stars on the wall
    # the bed: headboard, pillow, mattress, duvet with a folded top
    o += [box([0, 0.75, -0.62], [1.7, 1.5, 0.1], WOOD), box([0, 0.98, -0.48], [1.1, 0.5, 0.16], "#ffffff"),
          box([0, 0.25, 0.75], [1.6, 0.5, 2.6], "#e9e4d8"), box([0, 0.56, 0.95], [1.66, 0.16, 2.2], "#3f7fd0"),
          box([0, 0.66, 0.05], [1.66, 0.08, 0.4], "#ffffff")]
    # the storybook, open on the duvet, and a toy pig
    o += [box([0.0, 0.69, 0.85], [0.78, 0.03, 0.5], RED), box([-0.19, 0.72, 0.85], [0.36, 0.03, 0.46], CREAM, rot=[0, 0, 6]),
          box([0.19, 0.72, 0.85], [0.36, 0.03, 0.46], CREAM, rot=[0, 0, -6])]
    px, pz = -0.52, 0.5
    o += [ball([px, 0.8, pz], 0.16, PINK), ball([px + 0.02, 0.9, pz + 0.14], 0.1, PINK), cyl([px + 0.03, 0.89, pz + 0.24], [0.045, 0.05], "#e07a94", rot=[90, 0, 0]),
          cone([px - 0.04, 1.0, pz + 0.12], [0.03, 0.07], "#e07a94"), cone([px + 0.08, 1.0, pz + 0.12], [0.03, 0.07], "#e07a94")]
    # bedside table and lamp
    o += [box([1.3, 0.35, -0.45], [0.55, 0.7, 0.5], WOOD), cyl([1.3, 0.9, -0.45], [0.03, 0.4], INK),
          cone([1.3, 1.2, -0.45], [0.2, 0.26], "#ffd27a" if lamp else "#6b6250", glow=0.9 if lamp else None)]
    return o


BED = bedroom()
B_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0, -0.42, -0.12], "yaw": 0.0, "pose": "relax"}
B_SUIT = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [5, 0, 0], "yaw": 0, "pose": "relax"}
C_BED = ([0.5, 1.55, 4.3], [0.0, 0.95, 0.0], 36)
C_BEDF = ([0.25, 1.25, 2.6], [0.0, 1.0, -0.1], 30)

# ---------------------------------------------------------------- the shop (x = 30)
SX = 30.0


def ground(x):
    return [box([x, -0.02, -10], [120, 0.04, 80], GROUND)]


def shop(pig=True):
    o = ground(SX) + [box([SX, 1.5, -2.2], [4.6, 3.0, 1.2], CREAM), box([SX, 3.06, -2.2], [4.8, 0.14, 1.4], "#b9a988"),
                      box([SX, 2.3, -1.3], [4.8, 0.1, 0.9], RED, rot=[14, 0, 0]),
                      box([SX - 1.25, 1.0, -1.58], [0.9, 2.0, 0.05], "#3b2a1c"), ball([SX - 0.95, 1.0, -1.54], 0.04, GOLD),
                      box([SX + 0.75, 1.3, -1.58], [2.0, 1.1, 0.05], "#bfe3f2", glow=0.25),
                      box([SX + 0.75, 0.72, -1.56], [2.1, 0.07, 0.1], "#b9a988")]
    cols = ["#e34b4b", "#f2b720", "#3f7fd0", "#4caf6a", "#e34b4b", "#f2b720", "#3f7fd0"]
    for i, c in enumerate(cols):                                                    # tins in the window
        o.append(cyl([SX - 0.05 + i * 0.27, 0.9, -1.52], [0.09, 0.24], c))
        o.append(cyl([SX + 0.08 + i * 0.25, 1.3, -1.52], [0.08, 0.2], cols[(i + 2) % 7]))
    if pig:                                                                         # the pig on the roof
        y = 3.13
        o += [ball([SX, y + 0.62, -2.1], 0.52, PINK), ball([SX + 0.6, y + 0.82, -1.95], 0.33, PINK),
              cyl([SX + 0.93, y + 0.78, -1.95], [0.13, 0.12], "#e07a94", rot=[0, 0, 90]),
              cone([SX + 0.5, y + 1.18, -1.95], [0.09, 0.2], "#e07a94"), cone([SX + 0.72, y + 1.18, -1.95], [0.09, 0.2], "#e07a94"),
              ball([SX + 0.72, y + 0.92, -1.66], 0.04, INK),
              cyl([SX - 0.25, y + 0.14, -1.9], [0.08, 0.3], PINK), cyl([SX + 0.25, y + 0.14, -1.9], [0.08, 0.3], PINK),
              cyl([SX - 0.55, y + 0.8, -2.1], [0.03, 0.2], "#e07a94", rot=[0, 0, 60])]
    else:                                                                           # the sign taken down: bare brackets, door boarded
        o += [box([SX - 0.3, 3.3, -2.1], [0.06, 0.35, 0.06], INK), box([SX + 0.3, 3.3, -2.1], [0.06, 0.35, 0.06], INK),
              box([SX - 1.25, 1.2, -1.5], [1.2, 0.16, 0.05], WOOD, rot=[0, 0, 18]), box([SX - 1.25, 0.9, -1.5], [1.2, 0.16, 0.05], WOOD, rot=[0, 0, -14])]
    return o


S_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [SX - 0.25, 0, 0.4], "yaw": 0.15, "pose": "proud"}
S_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [SX + 9, 0, 0], "yaw": 0, "pose": "relax"}
C_SHOP = ([SX + 1.0, 1.7, 8.2], [SX + 0.15, 1.95, -1.5], 36)
C_SHOPC = ([SX + 0.6, 1.9, 6.0], [SX + 0.2, 2.5, -1.8], 34)

# ---------------------------------------------------------------- the stock exchange (x = 60)
EX = 60.0


def exchange(closed=False):
    o = ground(EX) + [box([EX, 2.3, -3.2], [6.4, 4.2, 1.6], STONE), box([EX, 0.1, -1.9], [7.0, 0.2, 1.6], "#bfc3c8"),
                      box([EX, 0.3, -2.1], [6.7, 0.2, 1.2], "#c7cbd0"),
                      box([EX, 4.15, -2.2], [6.6, 0.5, 0.9], "#e3e5e8"),
                      box([EX, 4.4, -2.75], [2.6, 2.6, 0.5], "#e3e5e8", rot=[0, 0, 45]),
                      box([EX, 1.55, -2.38], [1.3, 2.3, 0.06], "#2a2f38")]
    for cx in (-2.9, -1.75, -0.85, 0.85, 1.75, 2.9):
        o += [cyl([EX + cx, 2.15, -2.05], [0.2, 3.5], "#f1f2f4"), box([EX + cx, 0.47, -2.05], [0.52, 0.14, 0.52], "#e3e5e8"),
              box([EX + cx, 3.86, -2.05], [0.52, 0.12, 0.52], "#e3e5e8")]
    if closed:
        o += [box([EX, 1.7, -1.72], [2.9, 0.5, 0.08], RED, glow=0.5), box([EX, 1.7, -1.67], [2.6, 0.1, 0.02], "#ffffff"),
              cyl([EX - 1.5, 0.95, -1.72], [0.05, 1.5], INK), cyl([EX + 1.5, 0.95, -1.72], [0.05, 1.5], INK)]
    return o


X_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [EX - 0.5, 0, 0.6], "yaw": 0.2, "pose": "relax"}
X_STO = dict(S_STO, at=[EX + 9, 0, 0])
C_EX = ([EX + 1.0, 1.7, 9.4], [EX + 0.1, 2.3, -2.0], 36)
C_EXM = ([EX + 0.3, 1.5, 5.8], [EX - 0.3, 1.25, 0.2], 30)
C_EXD = ([EX + 0.3, 1.6, 6.2], [EX, 1.9, -2.0], 30)
C_YOU = ([EX - 0.1, 1.5, 3.3], [EX - 0.45, 1.35, 0.6], 28)

# ---------------------------------------------------------------- the traders' table (x = 90): three top hats at dinner
TX = 90.0


def hat(x, y, z):
    return [cyl([x, y, z], [0.3, 0.03], INK), cyl([x, y + 0.2, z], [0.19, 0.38], INK), cyl([x, y + 0.06, z], [0.195, 0.07], RED)]


def table(state):
    o = [box([TX, -0.02, 0], [30, 0.04, 30], "#6b2f2f"), box([TX, 1.9, -1.7], [9, 3.8, 0.1], "#274536"),
         box([TX, 0.42, 0], [2.9, 0.84, 1.1], "#ffffff"), box([TX, 0.86, 0], [3.0, 0.04, 1.2], "#ffffff")]
    for cx in (-0.95, 0.0, 0.95):
        o += [box([TX + cx, 0.8, -0.85], [0.6, 1.6, 0.08], WOOD), box([TX + cx, 1.28, -0.74], [0.34, 0.4, 0.03], "#ffffff"),
              box([TX + cx, 1.52, -0.73], [0.2, 0.07, 0.03], INK)]
        o += hat(TX + cx, 1.62, -0.85)
        o += [cyl([TX + cx, 0.89, 0.22], [0.2, 0.02], "#e9edf2")]
        if state in ("roast", "borrowed"):
            o.append(cyl([TX + cx, 0.92, 0.22], [0.11, 0.04], "#8a4a2b"))
        if state == "found":
            for i in range(3):
                o.append(box([TX + cx, 0.915 + i * 0.03, 0.22], [0.26, 0.022, 0.19], CREAM, rot=[0, 12 * i - 10, 0]))
    o += [cyl([TX, 0.9, -0.2], [0.42, 0.04], "#c9d0d8")]
    if state in ("roast", "borrowed"):
        o += [ball([TX - 0.08, 1.1, -0.2], 0.24, "#8a4a2b"), ball([TX + 0.14, 1.08, -0.2], 0.21, "#7a3f24"),
              cyl([TX + 0.42, 1.08, -0.2], [0.035, 0.22], "#ffffff", rot=[0, 0, 75]), ball([TX + 0.54, 1.11, -0.2], 0.05, "#ffffff")]
    else:
        o += [cyl([TX, 0.95, -0.2], [0.03, 0.3], "#ffffff", rot=[0, 30, 90]), ball([TX + 0.16, 0.95, -0.11], 0.045, "#ffffff"),
              ball([TX - 0.16, 0.95, -0.29], 0.045, "#ffffff")]
    if state == "borrowed":
        for i in range(7):
            o.append(box([TX + 0.02 * (i % 2), 0.9 + i * 0.035, 0.42], [0.42, 0.028, 0.16], CREAM, rot=[0, 6 * i - 18, 0]))
    o += [cyl([TX - 1.3, 1.02, -0.3], [0.03, 0.3], GOLD), ball([TX - 1.3, 1.22, -0.3], 0.05, "#ffd27a", glow=1),
          cyl([TX + 1.3, 1.02, -0.3], [0.03, 0.3], GOLD), ball([TX + 1.3, 1.22, -0.3], 0.05, "#ffd27a", glow=1)]
    return o


T_A = [dict(S_YOU, at=[TX + 12, 0, 0], hidden=True), dict(S_STO, at=[TX + 13, 0, 0], hidden=True)]
C_TAB = ([TX + 0.5, 1.8, 5.2], [TX, 1.25, -0.3], 34)
C_TABL = ([TX - 1.5, 1.7, 4.4], [TX + 0.1, 1.25, -0.2], 34)
C_TABC = ([TX + 0.2, 1.7, 4.0], [TX, 1.25, -0.2], 32)

# ---------------------------------------------------------------- the pink mansion (x = 120) and the road home (x = 150)
MX, RX = 120.0, 150.0
ROSE = "#f08fa6"


def mansion(x=MX, z=-4.0, s=1.0):
    def B(at, size, c): return box([x + at[0] * s, at[1] * s, z + at[2] * s], [size[0] * s, size[1] * s, size[2] * s], c)
    o = [B([0, 1.7, 0], [4.2, 3.4, 2.0], ROSE), B([-2.9, 1.3, 0.2], [1.8, 2.6, 1.6], "#f4a3b6"), B([2.9, 1.3, 0.2], [1.8, 2.6, 1.6], "#f4a3b6"),
         B([0, 3.5, 0], [4.5, 0.25, 2.3], "#c9647d"), B([-2.9, 2.7, 0.2], [2.0, 0.2, 1.8], "#c9647d"), B([2.9, 2.7, 0.2], [2.0, 0.2, 1.8], "#c9647d"),
         B([0, 1.1, 1.03], [0.9, 2.0, 0.06], "#5a2a35"), B([0, 0.08, 1.5], [2.2, 0.16, 1.0], "#e9d6da")]
    for cx in (-0.9, 0.9):
        o.append(cyl([x + cx * s, 1.6 * s, z + 1.6 * s], [0.13 * s, 3.2 * s], "#ffffff"))
    o.append(B([0, 3.25, 1.6], [2.4, 0.25, 0.5], "#ffffff"))
    for wx in (-1.45, 1.45, -2.9, 2.9):
        o.append(B([wx, 1.9, 1.03], [0.6, 0.9, 0.05], "#fff1b8"))
    return o


MAN = ground(MX) + mansion() + [cyl([MX + 2.3, 0.75, 0.9], [0.04, 1.5], WOOD), box([MX + 2.3, 1.45, 0.9], [1.0, 0.55, 0.05], "#ffffff")]
M_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [MX - 0.6, 0, 1.6], "yaw": 0.25, "pose": "slump"}
C_MAN = ([MX + 0.8, 1.6, 9.0], [MX + 0.1, 1.7, -2.5], 36)

ROAD = ground(RX) + [box([RX, 0.0, -28], [2.6, 0.03, 64], "#6f6a66")] + [box([RX, 0.02, 1.5 - i * 2.4], [0.12, 0.02, 1.0], "#ffffff") for i in range(14)] \
    + mansion(RX + 3.2, -30.0, 0.8) + [cyl([RX - 2.0, 1.0, -1.5], [0.05, 2.0], WOOD), box([RX - 1.7, 1.8, -1.5], [0.9, 0.3, 0.05], CREAM)]
R_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [RX + 0.1, 0, 0.8], "yaw": 0.0, "pose": "panic"}
C_ROAD = ([RX + 0.5, 1.3, 5.6], [RX + 0.1, 1.05, 0], 30)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="sky", tags=None, sfx=None, stamp=None, long=False, transition="cut"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


def at(a, **kw): return dict(a, **kw)


TL, PK, BL = "teal", "pink", "blue"
SHOP, SHOP0, EXO, EXC = shop(True), shop(False), exchange(False), exchange(True)
TROL_S = trolley(SX + 0.95, 0.75)
TROL_X = trolley(EX + 0.55, 0.9)
SA, XA = [S_YOU, H(S_STO)], [X_YOU, H(X_STO)]
BA = [H(B_SUIT), B_STO]
RECEIPT = {"src": "receipt.png", "chrome": "browser", "width": 900, "url": "tennesseeencyclopedia.net/entries/clarence-saunders/",
           "source": "Tennessee Encyclopedia"}

scenes = [
    # 1 In nineteen twenty-three, a grocer bought nearly every share of his own company
    sc(W(0), [W(0), W(5), W(8)], SHOP + TROL_S, ["label:0+suit:proud", "cam", "suit:point"], cam(*C_SHOP, push=1.2, dur=140), TL, "light", SA,
       tags=[tag("1923", 120, y=560)], long=True),
    # 2 to beat Wall Street. It ruined him.
    sc(W(13), [W(13), W(17)], EXO + TROL_X, ["suit:point", "suit:slump"], cam(*C_EX, push=0.8, dur=70), TL, "light", XA),
    # 3 [stonks] Piggies!  This little piggy went to market.
    sc(W(20, plus=-0.12), [W(20, plus=-0.12), W(21), W(24)], BED, ["stonks:cheer+stonks:talk:0.7", "stonks:relax", "cam"],
       cam(*C_BED, push=0.6, dur=80), BL, "dark", BA, backdrop="wall", sfx=[{"name": "ding", "beat": 0, "offset": 0.0, "gain": 0.2}]),
    # 4 Your grocery chain, Piggly Wiggly,
    sc(W(27), [W(27), W(30)], SHOP, ["suit:proud", "label:0+suit:wave"], cam(*C_SHOPC, push=0.5, dur=60), TL, "light", SA,
       tags=[tag("PIGGLY WIGGLY", 72, y=1440)]),
    # 5 joins the stock market.
    sc(W(32), [W(32), W(34)], EXO, ["suit:wave", "suit:proud"], cam(*C_EXM, push=0.3, dur=50), TL, "light", XA, transition="whip"),
    # 6 This little piggy had roast beef.
    sc(W(36), [W(36), W(40)], table("roast"), ["cam", "shake"], cam(*C_TAB, push=0.8, dur=60), "doom", "dark", T_A, backdrop="wall"),
    # 7 Traders sell borrowed Piggly shares, betting they'll buy them back cheaper.
    sc(W(42), [W(42), W(44), W(47)], table("borrowed"), ["cam", "label:0", "cam"], cam(*C_TABL, push=0.7, dur=130), "doom", "dark", T_A,
       backdrop="wall", tags=[tag("BORROWED SHARES", 60, y=1440, tone="warm")], long=True),
    # 8 You borrow about ten million dollars and buy nearly every share.
    sc(W(53), [W(53), W(56), W(60)], EXO + TROL_X, ["suit:think", "label:0+suit:genius", "suit:cheer"], cam(*C_EX, push=1.4, dur=120), TL, "light",
       XA, tags=[tag("$10 MILLION", 84, y=560, tone="good")], long=True, sfx=[{"name": "cash", "beat": 2, "offset": 0.1, "gain": 0.25}]),
    # 9 They owe shares back. Only you have any.
    sc(W(64), [W(64), W(68)], EXO + TROL_X, ["suit:proud", "suit:point"], cam(*C_YOU, push=0.25, dur=80), TL, "light", XA),
    # 10 Those piggies had none.
    sc(W(72), [W(72), W(75)], table("none"), ["cam", "shake"], cam(*C_TABC, push=0.35, dur=40), "doom", "dark", T_A, backdrop="wall"),
    # 11 [suit] Oink.  (pause)
    sc(W(76, plus=-0.1), [W(76, plus=-0.1), W(76, at="end", plus=0.15)], EXO + TROL_X, ["suit:proud+suit:talk:0.5", "suit:cheer"],
       cam(*C_YOU, push=0.15, dur=40), TL, "light", XA, sfx=[{"name": "rimshot", "beat": 1, "offset": 0.1, "gain": 0.3}]),
    # 12 The stock exchange halts trading,
    sc(W(77), [W(77), W(80)], EXC, ["suit:think", "stamp+suit:panic"], cam(*C_EXD, push=0.5, dur=60), TL, "light",
       [at(X_YOU, at=[EX - 1.9, 0, 1.2], yaw=0.5), H(X_STO)], stamp={"text": "HALTED", "x": 540, "y": 1440, "size": 150, "tone": "alert", "rot": -6}),
    # 13 and gives the traders five days, not one,
    sc(W(82), [W(82), W(86), W(88)], table("none"), ["cam", "label:0", "cam"], cam(*C_TAB, push=0.6, dur=80), "doom", "dark", T_A,
       backdrop="wall", tags=[tag("5 DAYS, NOT 1", 72, y=1440, tone="warm")]),
    # 14 to find the last few. They do.
    sc(W(90), [W(90), W(95)], table("found"), ["cam", "shake"], cam(*C_TABC, push=0.3, dur=70), "doom", "dark", T_A, backdrop="wall",
       sfx=[{"name": "ding", "beat": 1, "offset": 0.0, "gain": 0.25}]),
    # 15 The ten million was a loan.
    sc(W(97), [W(97), W(100)], EXC + TROL_X, ["suit:think", "suit:facepalm"], cam(*C_YOU, push=0.2, dur=50), TL, "light", XA),
    # 16 There goes Piggly Wiggly.
    sc(W(103), [W(103), W(105)], SHOP0, ["cam", "shake"], cam(*C_SHOPC, push=0.4, dur=45), PK, "light", [H(S_YOU), H(S_STO)]),
    # 17 And your pink mansion.
    sc(W(107), [W(107), W(109)], MAN, ["suit:slump", "cam"], cam(*C_MAN, push=1.0, dur=40), PK, "light", [M_YOU, H(dict(S_STO, at=[MX + 9, 0, 0]))]),
    # 18 And this little piggy went "oh shit, oh shit, oh shit" all the way home.
    sc(W(111), [W(111), W(116), W(118), W(120), W(122)], ROAD, ["suit:slump", "suit:panic", "shake", "shake", "suit:facepalm"],
       cam(*C_ROAD, push=-1.2, dur=130), PK, "light", [R_YOU, H(dict(S_STO, at=[RX + 9, 0, 0]))], long=True),
    # 19 [stonks] Language.  (pause)
    sc(W(126, plus=-0.12), [W(126, plus=-0.12), W(126, at="end", plus=0.2)], BED, ["stonks:point+stonks:talk:0.8", "stonks:relax"],
       cam(*C_BEDF, push=0.2, dur=40), BL, "dark", BA, backdrop="wall", sfx=[{"name": "scratch", "beat": 0, "offset": -0.05, "gain": 0.25}]),
    # 20 True story: Clarence Saunders, of Memphis.
    {"anchor": W(127), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(127), W(129), W(131)],
     "props": dict(RECEIPT, cam=[{"x": 0.5, "y": 0.3, "zoom": 1.0}, {"x": 0.5, "y": 0.22, "zoom": 1.15}, {"x": 0.5, "y": 0.25, "zoom": 1.2}],
                   marks=[{"beat": 1, "kind": "underline", "x": 60, "y": 70, "w": 592, "h": 44}, {"beat": 2, "kind": "underline", "x": 60, "y": 118, "w": 178, "h": 44}])},
    # 21 His next shops: "Clarence Saunders, Sole Owner of My Name".
    {"anchor": W(133), "component": "Shot", "theme": "light", "transition": "cut", "beats": [W(133), W(136), W(138), W(140), W(142, at="end", plus=0.25)], "long": True,
     "props": dict(RECEIPT, cam=[{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.5, "y": 0.55, "zoom": 1.04}, {"x": 0.5, "y": 0.58, "zoom": 1.07}, {"x": 0.5, "y": 0.6, "zoom": 1.1}, {"x": 0.5, "y": 0.6, "zoom": 1.12}],
                   marks=[{"beat": 1, "kind": "box", "x": 338, "y": 308, "w": 292, "h": 46},
                          {"beat": 2, "kind": "box", "x": 56, "y": 356, "w": 466, "h": 46}])},
    # 22 You can buy the shares.
    sc(W(143), [W(143), W(145)], EXC + TROL_X, ["suit:relax", "suit:point"], cam(*C_EXM, push=0.3, dur=45), TL, "light", XA, transition="whip"),
    # 23 You can't buy the rules.   (held last frame)
    sc(W(148), [W(148), W(151)], EXC + TROL_X, ["suit:shrug", "label:0"], cam(*C_EX, push=0.9, dur=110), TL, "light", XA,
       tags=[tag("NOT FOR SALE", 80, y=560, tone="alert")], long=True),
]

sb = {"slug": "this-little-piggy", "format": "skit", "genre": "bedtime-story", "bit": "nursery-rhyme", "topic_source": "plan",
      "theme": "light", "tail": 1.7, "captionScrim": True,
      "emphasis": ["nearly every share", "beat Wall Street.", "ruined him.", "Piggies!", "went to market.", "Piggly Wiggly,", "stock market.",
                   "roast beef.", "borrowed", "cheaper.", "ten million dollars", "Only you", "had none.", "Oink.", "halts trading,",
                   "five days, not one,", "They do.", "a loan.", "pink mansion.", "all the way home.", "Language.", "Memphis.", "Sole Owner", "My Name\".", "can't buy the rules."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
