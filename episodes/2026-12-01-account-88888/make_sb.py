import json, math

EP = "episodes/2026-12-01-account-88888"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"


def W(n, **kw):
    d = {"word": n}; d.update(kw); return d


def cam(pos, look, fov, push=0.25, dur=70):
    p2 = [pos[0] + (look[0] - pos[0]) * push / 4, pos[1], pos[2] - push]
    return [{"pos": pos, "look": look, "fov": fov, "beat": -1}, {"pos": p2, "look": look, "fov": fov, "beat": 0, "dur": dur}]


def tag(text, size=84, x=540, y=1440, tone=None, raw=False):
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


WOOD, DWOOD = "#7a5230", "#4a321f"
GOLD, RED, CREAM = "#f2c230", "#ff3b30", "#f4ecd8"
INK = "#15171d"


def hat(x, y, z, s=1.0, losses=0, coin=False):
    """a magician's top hat, opening upwards: black crown, red band, brim on top; `losses` red blocks poke out"""
    out = [cyl([x, y + 0.16 * s, z], [0.17 * s, 0.32 * s], "#1c1e26"),
           cyl([x, y + 0.255 * s, z], [0.176 * s, 0.06 * s], "#c21f2f"),
           cyl([x, y + 0.33 * s, z], [0.29 * s, 0.022 * s], "#262933"),
           cyl([x, y + 0.343 * s, z], [0.155 * s, 0.008 * s], "#07080b")]
    spots = [(-0.05, 0.02, 20), (0.06, -0.03, -25), (0.0, 0.07, 45), (-0.08, -0.06, 10), (0.09, 0.05, 60), (0.02, -0.09, -40), (-0.03, 0.0, 75)]
    for i in range(losses):
        dx, dz, r = spots[i % len(spots)]
        h = 0.36 + 0.07 * (i // len(spots)) + 0.035 * (i % 3)
        out.append(box([x + dx * s, y + h * s, z + dz * s], [0.085 * s, 0.085 * s, 0.085 * s], RED, glow=1, rot=[r, r * 2, 20 - r]))
    if coin:
        out.append(cyl([x, y + 0.43 * s, z + 0.02 * s], [0.085 * s, 0.014 * s], GOLD, rot=[90, 0, 0], glow=0.95))
        out.append(cyl([x, y + 0.43 * s, z + 0.03 * s], [0.062 * s, 0.014 * s], "#ffe27a", rot=[90, 0, 0], glow=1))
    return out


def wand(x, y, z, yaw=25):
    return [cyl([x, y + 0.012, z], [0.011, 0.34], "#111111", rot=[0, yaw, 90]),
            cyl([x + 0.16 * math.cos(math.radians(yaw)), y + 0.012, z - 0.16 * math.sin(math.radians(yaw))], [0.013, 0.05], "#ffffff", rot=[0, yaw, 90], glow=0.9)]


def bank(x, y, z, s=1.0):
    """a little classical bank: steps, six columns, a pediment"""
    out = [box([x, y + 0.02 * s, z], [0.5 * s, 0.04 * s, 0.34 * s], "#cfc8b8"), box([x, y + 0.05 * s, z], [0.44 * s, 0.03 * s, 0.3 * s], "#ded7c6"),
           box([x, y + 0.2 * s, z - 0.03 * s], [0.36 * s, 0.28 * s, 0.2 * s], "#b9b2a2"),
           box([x, y + 0.14 * s, z + 0.075 * s], [0.07 * s, 0.15 * s, 0.01 * s], "#3a2a1c"),
           box([x, y + 0.355 * s, z], [0.44 * s, 0.035 * s, 0.3 * s], "#ded7c6"),
           box([x, y + 0.4 * s, z], [0.3 * s, 0.05 * s, 0.3 * s], "#ded7c6"), box([x, y + 0.44 * s, z], [0.15 * s, 0.04 * s, 0.3 * s], "#ded7c6")]
    for i in range(6):
        out.append(cyl([x + (-0.18 + i * 0.072) * s, y + 0.2 * s, z + 0.12 * s], [0.017 * s, 0.28 * s], CREAM))
    return out


def coin(x, y, z, s=1.0):
    return [cyl([x, y + 0.075 * s, z], [0.075 * s, 0.014 * s], GOLD, rot=[90, 0, 0], glow=0.95), cyl([x, y + 0.075 * s, z + 0.008 * s], [0.055 * s, 0.014 * s], "#ffe27a", rot=[90, 0, 0], glow=1)]


def monitor(x, y, z, tone="up", w=0.5):
    """a trading screen: bars going up (green) or down (red)"""
    col = "#3ddc84" if tone == "up" else RED
    out = [box([x, y + 0.02, z], [0.2, 0.03, 0.14], INK), cyl([x, y + 0.1, z], [0.018, 0.16], INK),
           box([x, y + 0.33, z], [w, w * 0.62, 0.03], INK), box([x, y + 0.33, z + 0.017], [w - 0.04, w * 0.62 - 0.04, 0.004], "#0b1a2b", glow=0.9)]
    n = 7
    for i in range(n):
        k = i if tone == "up" else n - 1 - i
        h = (0.04 + 0.028 * k + (0.012 if i % 2 else 0)) * (w / 0.5)
        out.append(box([x - w / 2 + 0.06 + i * (w - 0.12) / (n - 1), y + 0.33 - w * 0.25 + h / 2, z + 0.021], [0.03 * w / 0.5, h, 0.004], col, glow=1))
    return out


def desk(x, z, w=1.0, d=0.6, h=0.78):
    return [box([x, h, z], [w, 0.05, d], "#c9c2b4"), box([x - w / 2 + 0.04, h / 2, z], [0.05, h, d - 0.06], "#5b6270"), box([x + w / 2 - 0.04, h / 2, z], [0.05, h, d - 0.06], "#5b6270"),
            box([x, h * 0.55, z - d / 2 + 0.03], [w - 0.1, h * 0.6, 0.03], "#6b7280")]


def skyline(x):
    """Singapore at night through the office glass: towers with lit floors, a moon"""
    out = []
    spec = [(-7.5, 7.5, 2.2, "#16223c"), (-5.0, 10.5, 1.9, "#1a2a4a"), (-2.8, 6.5, 2.0, "#14203a"), (-0.6, 12.0, 1.7, "#1d2f52"), (1.6, 8.5, 2.1, "#16223c"),
            (4.0, 11.0, 1.8, "#1a2a4a"), (6.4, 7.0, 2.3, "#14203a"), (8.6, 9.5, 1.8, "#1d2f52")]
    for i, (dx, h, w, c) in enumerate(spec):
        z = -13 - (i % 3) * 1.5
        out.append(box([x + dx, h / 2 - 2, z], [w, h, w], c))
        for f in range(int(h / 1.1)):
            if (f + i) % 4 == 3: continue
            out.append(box([x + dx + ((f * 7 + i) % 3 - 1) * 0.12, f * 1.1 - 1.2, z + w / 2 + 0.02], [w * (0.5 + 0.12 * ((f + i) % 3)), 0.22, 0.02], "#ffd98a" if (f + i) % 5 else "#8fd3ff", glow=0.9))
    out.append(ball([x + 3.3, 9.5, -22], 1.0, "#fdf6d8", glow=1))
    return out


def office(x, sky=True, carpet="#27324a"):
    """a trading office high above the city: carpet, glass wall with mullions, a ceiling strip light"""
    out = [box([x, 0.02, 0.5], [12, 0.04, 9], carpet), box([x, 0.35, -2.6], [12, 0.7, 0.12], "#3b4458"), box([x, 3.9, -2.6], [12, 0.25, 0.14], "#3b4458")]
    for i in range(-3, 4):
        out.append(box([x + i * 1.7, 2.1, -2.6], [0.07, 3.5, 0.08], "#4b556b"))
    out += [box([x - 1.2, 3.75, -0.6], [1.4, 0.05, 0.16], "#eaf2ff", glow=1), box([x + 1.6, 3.75, -1.2], [1.4, 0.05, 0.16], "#eaf2ff", glow=1)]
    if sky: out += skyline(x)
    return out


def peg(x, z, shirt="#3d5a80", h=1.0, hat_="none", skin="#e2b48c", y=0.0):
    out = [cyl([x, y + h / 2, z], [0.17, h], shirt), ball([x, y + h + 0.15, z], 0.16, skin), cyl([x, y + h * 0.88, z], [0.185, 0.06], "#f4f1ea")]
    if hat_ == "bowler":
        out += [cyl([x, y + h + 0.27, z], [0.25, 0.025], INK), ball([x, y + h + 0.3, z], 0.15, INK)]
    if hat_ == "glasses":
        out += [cyl([x - 0.065, y + h + 0.17, z + 0.15], [0.05, 0.012], "#dff1ff", rot=[90, 0, 0], glow=0.9), cyl([x + 0.065, y + h + 0.17, z + 0.15], [0.05, 0.012], "#dff1ff", rot=[90, 0, 0], glow=0.9),
                box([x, y + h + 0.17, z + 0.152], [0.04, 0.012, 0.01], INK), ball([x, y + h + 0.2, z - 0.03], 0.165, "#9aa0aa")]
    return out


def clipboard(x, y, z, yaw=0):
    out = [box([x, y, z], [0.24, 0.32, 0.02], "#8a5a2b", rot=[-15, yaw, 0]), box([x, y - 0.005, z + 0.013], [0.2, 0.26, 0.006], "#fbf7ea", glow=0.75, rot=[-15, yaw, 0]),
           box([x, y + 0.15, z + 0.005], [0.09, 0.03, 0.03], "#9fa6b2", rot=[-15, yaw, 0])]
    for i in range(4):
        out.append(box([x - 0.01, y + 0.08 - i * 0.055, z + 0.02 + i * 0.013], [0.15, 0.012, 0.004], "#3a3a44", rot=[-15, yaw, 0]))
    return out


def ledgers(x, y, z):
    cols = ["#7a2f2a", "#2f4f6b", "#3f5f3a", "#8a6a2f"]
    out = [box([x, y + 0.035 + i * 0.062, z], [0.3 - i * 0.012, 0.058, 0.22], cols[i % 4], rot=[0, (i * 13) % 20 - 10, 0]) for i in range(5)]
    out += [box([x + 0.33, y + 0.012, z + 0.08], [0.24, 0.02, 0.32], "#fbf7ea", glow=0.6, rot=[0, -12, 0])]
    for i in range(5):
        out.append(box([x + 0.33, y + 0.025, z - 0.02 + i * 0.05], [0.17, 0.004, 0.012], "#3a3a44", rot=[0, -12, 0]))
    return out


def H(a): return dict(a, hidden=True)


def P(a, x=0.0, **kw):
    d = dict(a, at=[a["at"][0] + x, 0, a["at"][2]]); d.update(kw); return d


# ---------------------------------------------------------------- the office in Singapore (x = 0)
YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.4, 0, 0], "yaw": 0.3, "pose": "relax"}
STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [-1.05, 0, -0.25], "yaw": 0.25, "pose": "relax"}
NOBODY = [H(YOU), H(STO)]
DX, DZ, DH = 0.5, 0.3, 0.805        # the desk; things on it stand at y = DH
OFF = office(0)
DESK = desk(DX, DZ) + monitor(DX - 0.2, DH, DZ - 0.17, "up", 0.42) + wand(DX + 0.05, DH, DZ + 0.2)
HX, HZ = DX - 0.24, DZ + 0.02


def scene_office(losses=0, coin_=False, bank_=False, mon="up", extra=None):
    out = OFF + desk(DX, DZ) + monitor(DX + 0.24, DH, DZ - 0.17, mon, 0.42) + hat(HX, DH, HZ, 1.0, losses, coin_)
    out += bank(DX + 0.22, DH, DZ + 0.13, 0.6) if bank_ else wand(DX + 0.2, DH, DZ + 0.2)
    return out + (extra or [])


# ---------------------------------------------------------------- a colleague's desk (x = 12)
CX = 12.0
COLLEAGUE = office(CX) + desk(CX + 0.1, 0.3, 1.1) + monitor(CX + 0.1, DH, 0.2, "down", 0.6) + peg(CX - 0.72, 0.45, "#5a7fb8", 1.05) + \
            [box([CX + 0.45, DH + 0.01, 0.48], [0.2, 0.02, 0.14], "#22252b"), cyl([CX - 0.3, DH + 0.06, 0.45], [0.04, 0.1], "#f4f1ea")]

# ---------------------------------------------------------------- two jobs: the bets desk and the books desk (x = 24)
TX = 24.0
BETSX, BOOKSX = TX - 0.62, TX + 0.62
TWO = office(TX) + desk(BETSX, 0.55, 0.8, 0.5, 0.9) + monitor(BETSX, 0.925, 0.5, "up", 0.5) + desk(BOOKSX, 0.55, 0.8, 0.5, 0.9) + ledgers(BOOKSX - 0.17, 0.925, 0.52) + \
      [box([TX, 1.2, 0.2], [0.04, 2.4, 1.4], "#4b556b")]
TYOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [BETSX, 0, 0], "yaw": 0.0, "pose": "type"}
TYOU2 = {"id": "suit2", "model": BIZ, "tall": 1.75, "at": [BOOKSX, 0, 0], "yaw": 0.0, "pose": "relax"}
INSP = peg(TX + 0.15, 1.55, "#6b7280", 0.95, "glasses") + clipboard(TX + 0.15, 0.78, 1.74)
TSTO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [TX - 0.75, 0, 1.5], "yaw": 0.5, "pose": "relax"}

# ---------------------------------------------------------------- head office, London (x = 36)
LX = 36.0
PAN, PAN2 = "#5a3a22", "#3d2616"
LONDON = [box([LX, 0.02, 0.5], [12, 0.04, 9], "#3a4a3a"), box([LX, 2.3, -2.5], [12, 4.6, 0.1], PAN)]
for i in range(-3, 4):
    LONDON.append(box([LX + i * 1.5, 2.3, -2.44], [0.1, 4.6, 0.06], PAN2))
LONDON += [box([LX, 3.3, -2.44], [12, 0.14, 0.06], PAN2), box([LX, 0.95, -2.44], [12, 0.12, 0.06], PAN2)]
# a window with a clock tower in daylight
LONDON += [box([LX - 1.0, 2.2, -2.42], [1.25, 1.7, 0.05], PAN2), box([LX - 1.0, 2.2, -2.39], [1.1, 1.55, 0.02], "#bfe0ff", glow=0.95),
           box([LX - 1.0, 1.95, -2.37], [0.24, 1.05, 0.02], "#8a7a5a", glow=0.7), box([LX - 1.0, 2.36, -2.36], [0.2, 0.2, 0.02], "#fff7dc", glow=1), cone([LX - 1.0, 2.62, -2.37], [0.14, 0.3], "#5b5348"),
           box([LX - 1.0, 2.2, -2.35], [0.05, 1.55, 0.02], PAN2), box([LX - 1.0, 2.2, -2.35], [1.1, 0.05, 0.02], PAN2)]
# portraits
for px in (0.8, 2.0):
    LONDON += [box([LX + px, 2.3, -2.42], [0.8, 1.0, 0.05], GOLD), box([LX + px, 2.3, -2.39], [0.66, 0.86, 0.02], "#2a3540"), ball([LX + px, 2.42, -2.36], 0.13, "#d7b08c"), box([LX + px, 2.07, -2.36], [0.36, 0.3, 0.02], INK)]
# the boardroom table, piles of gold, three men in bowler hats, a chute to Singapore
LONDON += [box([LX + 0.1, 0.8, 0.3], [2.3, 0.08, 0.95], "#6b3f22"), box([LX - 0.8, 0.4, 0.3], [0.12, 0.8, 0.8], PAN2), box([LX + 1.0, 0.4, 0.3], [0.12, 0.8, 0.8], PAN2)]
for i, (gx, n) in enumerate([(-0.75, 5), (-0.5, 7), (-0.25, 4), (0.05, 6), (0.3, 3)]):
    for k in range(n):
        LONDON.append(cyl([LX + gx, 0.855 + k * 0.03, 0.35 + (i % 2) * 0.16], [0.085, 0.026], GOLD if k % 2 else "#ffd95a", glow=0.85))
LONDON += peg(LX - 0.75, -0.45, "#22252b", 1.1, "bowler") + peg(LX + 0.0, -0.5, "#2f3440", 1.12, "bowler") + peg(LX + 0.75, -0.45, "#22252b", 1.08, "bowler")
# the chute: a brass pipe from the table up and out, coins on their way
LONDON += [cyl([LX + 1.05, 1.5, 0.3], [0.13, 1.4], "#b8892f", rot=[0, 0, -28]), cyl([LX + 0.72, 0.9, 0.3], [0.2, 0.08], "#8a6520"),
           cyl([LX + 0.86, 1.25, 0.46], [0.07, 0.02], GOLD, rot=[90, 0, 0], glow=1), cyl([LX + 1.12, 1.75, 0.46], [0.07, 0.02], GOLD, rot=[90, 0, 0], glow=1), cyl([LX + 1.36, 2.2, 0.46], [0.07, 0.02], GOLD, rot=[90, 0, 0], glow=1)]

# ---------------------------------------------------------------- February 1995: the hat has grown (x = 48)
BX = 48.0
BIGHAT = office(BX) + hat(BX + 0.55, 0, -0.2, 3.6, 21) + desk(BX - 1.3, -0.9) + monitor(BX - 1.3, DH, -1.0, "down", 0.5)
BYOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [BX - 0.62, 0, 0.75], "yaw": 0.45, "pose": "slump"}

# ---------------------------------------------------------------- a cell (x = 60)
JX = 60.0
CELL = [box([JX, 0.02, 0], [8, 0.04, 6], "#5a5f68"), box([JX, 2.3, -1.6], [8, 4.6, 0.1], "#6b717c"),
        box([JX - 0.5, 0.42, -1.0], [1.9, 0.12, 0.8], "#3d4250"), box([JX - 0.5, 0.52, -1.0], [1.84, 0.1, 0.74], "#cfd6e0"), box([JX - 1.25, 0.6, -1.0], [0.36, 0.1, 0.5], "#f4f1ea"),
        box([JX - 1.4, 0.2, -1.0], [0.08, 0.4, 0.7], "#3d4250"), box([JX + 0.4, 0.2, -1.0], [0.08, 0.4, 0.7], "#3d4250"),
        box([JX + 0.9, 2.6, -1.54], [0.8, 0.6, 0.04], "#bfe0ff", glow=1)]
for i in range(4):
    CELL.append(cyl([JX + 0.6 + i * 0.2, 2.6, -1.5], [0.02, 0.6], "#2a2d35"))
for i in range(15):
    CELL.append(cyl([JX - 1.75 + i * 0.25, 1.9, 1.1], [0.022, 3.8], "#22252b"))
CELL += [box([JX, 0.9, 1.1], [3.6, 0.07, 0.07], "#22252b"), box([JX, 2.9, 1.1], [3.6, 0.07, 0.07], "#22252b")] + hat(JX + 0.05, 0.57, -1.0, 0.9)

# ---------------------------------------------------------------- the bank on a plinth: sold (x = 72)
SX = 72.0
SOLD = [box([SX, 0.02, 0], [9, 0.04, 6], "#2b3a55"), box([SX, 2.3, -2.4], [10, 4.6, 0.1], "#22304a"), cyl([SX, 0.35, 0.2], [0.75, 0.7], "#e9e4d6"), cyl([SX, 0.72, 0.2], [0.82, 0.05], GOLD)] + \
       bank(SX, 0.745, 0.2, 2.6) + coin(SX, 1.96, 0.2, 1.7)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="sky", tags=None, sfx=None, stamp=None, long=False, transition="cut"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


SHOT = {"src": "hansard.png", "chrome": "browser", "width": 900, "url": "api.parliament.uk/historic-hansard/commons/1995/jul/18/barings",
        "source": "Hansard, House of Commons, 18 July 1995: the Chancellor on the Barings report"}
WIDE = ([0.1, 1.5, 5.0], [0.0, 1.08, 0], 36)

scenes = [
    # 1 Tonight's trick: you turn   (the office at night, the hat on the desk, the suit presenting it)
    sc(W(0), [W(0), W(2), W(3)], scene_office(bank_=True), ["label:0+suit:wave", "suit:point", "suit:proud"], cam(*WIDE, push=0.5, dur=60),
       "night", "dark", [YOU, H(STO)], tags=[tag("SOLD FOR £1", 76, tone="warm")]),
    # 2 Britain's oldest merchant bank into one pound.   (the little bank beside the hat; then the coin in it)
    sc(W(4), [W(4), W(7), W(9)], scene_office(bank_=True, coin_=True), ["cam", "cam", "cam"],
       [{"pos": [DX + 0.25, 1.25, DZ + 1.5], "look": [DX + 0.2, 0.98, DZ], "fov": 30, "beat": -1}, {"pos": [DX + 0.2, 1.25, DZ + 1.35], "look": [DX + 0.18, 0.98, DZ], "fov": 30, "beat": 0, "dur": 60},
        {"pos": [HX + 0.05, 1.4, DZ + 1.75], "look": [HX, 1.1, HZ], "fov": 30, "beat": 2, "dur": 14}],
       "night", "dark", NOBODY, sfx=[{"name": "cash", "beat": 2, "gain": 0.22}]),
    # 3 You're Barings' trader in Singapore.
    sc(W(11), [W(11), W(13), W(15)], scene_office(), ["suit:type", "suit:proud", "label:0"], cam([-1.7, 1.7, 5.2], [0.3, 2.2, -3.0], 44, push=0.5, dur=55),
       "night", "dark", [P(YOU, yaw=0.9), H(STO)], transition="whip", tags=[tag("SINGAPORE", 80)]),
    # 4 First, a colleague's bad trade.
    sc(W(16), [W(16), W(18), W(20)], COLLEAGUE, ["cam", "cam", "mood:doom"], cam([CX - 0.3, 1.5, 5.0], [CX - 0.4, 1.05, 0.2], 36, push=0.4, dur=60),
       "night", "dark", NOBODY, sfx=[{"name": "trombone", "beat": 2, "offset": 0.1, "gain": 0.2}]),
    # 5 You make it vanish.   (one red block over the hat, and a wave of the hand)
    sc(W(21), [W(21), W(24)], scene_office(extra=[box([HX, DH + 0.62, HZ], [0.1, 0.1, 0.1], RED, glow=1, rot=[20, 30, 15])]), ["suit:point", "suit:wave"],
       cam([0.0, 1.35, 3.6], [-0.05, 1.2, 0.1], 32, push=0.3, dur=40), "night", "dark", [P(YOU, yaw=0.75), H(STO)]),
    # 6 [suit] Ta-da.
    sc(W(25), [W(25), W(25, at="end", plus=0.15)], scene_office(), ["suit:cheer+suit:talk:0.7", "suit:proud"], cam([-0.15, 1.42, 3.1], [-0.22, 1.28, 0], 30, push=0.15, dur=25),
       "night", "dark", [YOU, H(STO)], sfx=[{"name": "ding", "beat": 0, "offset": 0.1, "gain": 0.22}]),
    # 7 Into your hat: the account for fixing errors. Number: five eights.
    sc(W(26), [W(26), W(30), W(34), W(35)], scene_office(losses=1), ["cam", "cam", "label:0", "cam"], cam([HX + 0.3, 1.5, HZ + 2.0], [HX, 1.02, HZ], 30, push=0.35, dur=110),
       "night", "dark", NOBODY, long=True, tags=[tag("ACCOUNT 88888", 68, tone="warm")]),
    # 8 Magician's secret: nothing disappears.   (looking down into the hat: it is all still there)
    sc(W(37), [W(37), W(39), W(40)], scene_office(losses=5), ["cam", "cam", "cam"], cam([HX + 0.05, 2.5, HZ + 1.25], [HX, 1.1, HZ], 30, push=0.3, dur=75),
       "night", "dark", NOBODY, sfx=[{"name": "dun", "beat": 1, "gain": 0.2}]),
    # 9 So you bet bigger to win it back. You lose bigger.
    sc(W(41), [W(41), W(44), W(49), W(51)], scene_office(losses=7, mon="down"), ["suit:type", "suit:lean", "mood:doom+suit:facepalm", "cam"], cam([1.5, 1.5, 4.4], [0.0, 1.1, 0.1], 36, push=0.5, dur=95),
       "night", "dark", [P(YOU, yaw=0.9), H(STO)], long=True, sfx=[{"name": "trombone", "beat": 2, "offset": 0.25, "gain": 0.2}]),
    # 10 Who checks the hat?
    sc(W(52), [W(52), W(55)], scene_office(losses=7, mon="down"), ["cam", "cam"], cam([HX - 0.45, 0.95, HZ + 1.9], [HX, 1.1, HZ], 34, push=0.25, dur=35),
       "night", "dark", NOBODY),
    # 11 At Barings, the man making the bets also keeps the books.
    sc(W(56), [W(56), W(60), W(64)], TWO, ["suit:type", "label:0", "label:1"], cam([TX + 0.15, 1.7, 6.6], [TX, 1.05, 0], 36, push=0.5, dur=100),
       "blue", "dark", [TYOU, H(TYOU2), H(TSTO)], backdrop="wall", transition="whip", long=True,
       tags=[tag("BETS", 64, x=310, y=1440), tag("BOOKS", 64, x=745, y=1440)]),
    # 12 You.   (the same man pops up at the other desk)
    sc(W(67), [W(67), W(67, at="end", plus=0.15)], TWO, ["suit2:in", "suit2:wave+suit:wave"], cam([TX + 0.5, 1.5, 4.6], [TX + 0.1, 1.2, 0], 34, push=0.2, dur=25),
       "blue", "dark", [TYOU, H(TYOU2), H(TSTO)], backdrop="wall"),
    # 13 An inspector says: two jobs, two people.
    sc(W(68), [W(68), W(71), W(73)], TWO + INSP, ["cam", "suit:look:20", "suit2:look:-20"], cam([TX + 1.5, 1.75, 5.6], [TX + 0.05, 1.0, 0.6], 38, push=0.4, dur=80),
       "blue", "dark", [TYOU, dict(TYOU2, pose="scroll"), H(TSTO)], backdrop="wall", long=True),
    # 14 [stonks] He's right.
    sc(W(75), [W(75), W(76, at="end")], TWO + INSP, ["stonks:point+stonks:talk:0.7", "stonks:proud"], cam([TX - 0.3, 1.4, 4.3], [TX - 0.5, 1.2, 1.5], 30, push=0.15, dur=25),
       "blue", "dark", [TYOU, dict(TYOU2, pose="scroll"), TSTO], backdrop="wall"),
    # 15 For once, so is your friend. Nobody listens. (+pause)
    sc(W(77), [W(77), W(80), W(83), W(84, at="end", plus=0.3)], TWO + INSP, ["stonks:proud", "stonks:think", "stonks:shrug+suit:type", "stonks:look:-30"],
       cam([TX - 1.6, 1.8, 6.0], [TX - 0.1, 1.0, 0.5], 38, push=0.5, dur=110), "blue", "dark", [TYOU, dict(TYOU2, pose="scroll"), TSTO], backdrop="wall", long=True,
       sfx=[{"name": "crickets", "beat": 3, "gain": 0.3, "dur": 0.9}]),
    # 16 Head office keeps wiring you money.
    sc(W(85), [W(85), W(87), W(89)], LONDON, ["cam", "cam", "cam"], cam([LX + 0.3, 1.9, 5.9], [LX + 0.15, 1.35, 0], 38, push=0.5, dur=60),
       "day", "light", NOBODY, backdrop="wall", transition="whip", sfx=[{"name": "cash", "beat": 1, "gain": 0.22}, {"name": "cash", "beat": 2, "offset": 0.3, "gain": 0.18}]),
    # 17 February 1995.   (the hat now fills the office)
    sc(W(91), [W(91), W(92), W(92, at="end", plus=0.5)], BIGHAT, ["suit:slump", "suit:look:-35", "suit:panic"], cam([BX - 0.2, 1.3, 6.9], [BX + 0.2, 1.25, 0], 40, push=0.6, dur=75),
       "doom", "dark", [BYOU, H(STO)], transition="whip", sfx=[{"name": "dun", "beat": 0, "offset": 0.2, "gain": 0.24}]),
    # 18 The hat holds losses of 827 million pounds. More than the bank has.   (the receipt)
    {"anchor": W(93), "component": "Shot", "theme": "light", "transition": "zoom", "long": True, "beats": [W(93), W(96), W(98), W(101), W(104), W(107)],
     "props": dict(SHOT, cam=[{"x": 0.5, "y": 0.45, "zoom": 1.0}, {"x": 0.5, "y": 0.55, "zoom": 1.0}, {"x": 0.5, "y": 0.62, "zoom": 1.0}, {"x": 0.5, "y": 0.66, "zoom": 1.0}, {"x": 0.5, "y": 0.68, "zoom": 1.0}, {"x": 0.5, "y": 0.7, "zoom": 1.0}],
                  marks=[{"beat": 2, "kind": "box", "x": 594, "y": 721, "w": 97, "h": 52}, {"beat": 2, "kind": "box", "x": 26, "y": 778, "w": 130, "h": 52}])},
    # 19 [suit] Shit. Bigger hat?
    sc(W(109), [W(109), W(110), W(111, at="end", plus=0.1)], BIGHAT, ["suit:facepalm+suit:talk:0.5", "suit:shrug+suit:talk:0.9", "suit:look:-30"], cam([BX - 0.15, 1.5, 4.9], [BX - 0.2, 1.3, 0.4], 32, push=0.2, dur=40),
       "doom", "dark", [BYOU, H(STO)], sfx=[{"name": "rimshot", "beat": 2, "offset": 0.05, "gain": 0.22}]),
    # 20 You leave a note: I'm sorry.
    sc(W(112), [W(112), W(115), W(116)], OFF + desk(DX, DZ) + monitor(DX - 0.22, DH, DZ - 0.17, "down", 0.42) +
       [box([DX + 0.08, DH + 0.006, DZ + 0.12], [0.36, 0.01, 0.26], "#fff8e0", glow=0.95, rot=[0, 8, 0])] +
       [cyl([DX + 0.36, DH + 0.012, DZ + 0.2], [0.008, 0.16], "#2a5db0", rot=[0, 40, 90])],
       ["cam", "cam", "label:0"], cam([DX + 0.15, 1.95, DZ + 1.9], [DX + 0.05, 0.85, DZ + 0.05], 30, push=0.3, dur=60),
       "night", "dark", NOBODY, transition="whip", tags=[tag("“I’m sorry”", 80, y=1380, raw=True)]),
    # 21 Final trick: you disappear. (+pause)   (he drops through the floor; the wand is left)
    sc(W(118), [W(118), W(120), W(121), W(121, at="end", plus=0.5)], scene_office(losses=7, mon="down"), ["suit:wave", "suit:proud", "suit:out", "cam"], cam([-0.3, 1.3, 5.0], [-0.1, 1.0, 0], 34, push=0.4, dur=90),
       "night", "dark", [YOU, H(STO)], long=True, sfx=[{"name": "whoosh", "beat": 2, "gain": 0.3}]),
    # 22 The real trader, Nick Leeson,   (his name in the record)
    {"anchor": W(122), "component": "Shot", "theme": "light", "transition": "cut", "beats": [W(122), W(125)],
     "props": dict(SHOT, cam=[{"x": 0.5, "y": 0.42, "zoom": 1.0}, {"x": 0.5, "y": 0.38, "zoom": 1.0}], marks=[{"beat": 1, "kind": "box", "x": 77, "y": 265, "w": 221, "h": 52}])},
    # 23 got six and a half years.
    sc(W(127), [W(127), W(128), W(131)], CELL, ["cam", "label:0", "cam"], cam([JX + 0.2, 1.5, 6.4], [JX - 0.2, 1.1, -1.0], 40, push=0.5, dur=60),
       "blue", "dark", NOBODY, backdrop="wall", sfx=[{"name": "slam", "beat": 0, "gain": 0.3}], tags=[tag("6½ YEARS", 84)]),
    # 24 Barings: sold. One pound.
    sc(W(133), [W(133), W(134), W(135), W(136)], SOLD, ["cam", "stamp", "shake", "cam"], cam([SX + 0.5, 1.9, 6.6], [SX + 0.2, 1.25, 0.2], 36, push=0.5, dur=80),
       "night", "dark", NOBODY, backdrop="wall", transition="whip", stamp={"text": "SOLD", "x": 540, "y": 1400, "size": 150, "tone": "alert", "rot": -6},
       sfx=[{"name": "cash", "beat": 2, "offset": 0.1, "gain": 0.2}]),
    # 25 [stonks] I did say.
    sc(W(137), [W(137), W(139, at="end")], scene_office(coin_=True), ["stonks:shrug+stonks:talk:0.8", "stonks:proud"], cam([-0.3, 1.36, 3.2], [-0.38, 1.2, 0], 30, push=0.15, dur=25),
       "night", "dark", [H(YOU), P(STO, 0.0, at=[-0.4, 0, 0])], transition="whip"),
    # 26 Whoever makes the bets doesn't get to count them.   (the first shot again: the hat, one coin in it)
    sc(W(140), [W(140), W(144), W(148, at="end", plus=0.2)], scene_office(coin_=True), ["stonks:think", "label:0", "stonks:look:25"], cam([WIDE[0][0], WIDE[0][1], WIDE[0][2] - 0.5], WIDE[1], WIDE[2], push=-0.3, dur=150),
       "night", "dark", [H(YOU), P(STO, 0.0, at=[-0.4, 0, 0])], long=True, tags=[tag("2 JOBS · 2 PEOPLE", 56, x=520, y=640, tone="warm")]),
]

sb = {"slug": "account-88888", "format": "skit", "genre": "magic-show", "bit": "role-swap", "topic_source": "plan",
      "theme": "dark", "tail": 1.7,
      "emphasis": ["Tonight's trick:", "oldest merchant bank", "one pound.", "Singapore.", "bad trade.", "vanish.", "Ta-da.", "your hat:", "five eights.",
                   "nothing disappears.", "bet bigger", "lose bigger.", "checks the hat?", "keeps the books.", "You.", "two jobs, two people.", "He's right.",
                   "Nobody listens.", "wiring you money.", "million pounds.", "Bigger hat?", "I'm sorry.", "you disappear.",
                   "Nick Leeson,", "six and a half years.", "sold.", "I did say.", "doesn't get to count them."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
