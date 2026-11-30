import json

EP = "episodes/2026-11-30-the-trial"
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


def plane(at, size, color, glow=None, rot=None):
    d = {"shape": "plane", "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    if rot: d["rot"] = rot
    return d


WOOD, DARK, PANEL, GOLD = "#a0703f", "#5a3a22", "#7a5236", "#e2b93a"
GREEN = ["#5fae6a", "#6fbe7a", "#4f9e5c"]


def bills(x, z, n, y0=0.0, spread=0.5, seed=0):
    """a heap of banknotes: n flat green slabs scattered and stacked"""
    out = []
    for i in range(n):
        a = (i * 2.399 + seed) % 6.283
        r = spread * ((i % 7) / 7) ** 0.5
        h = y0 + 0.012 + 0.018 * (i // 7)
        out.append(box([x + r * __import__('math').cos(a), h, z + r * __import__('math').sin(a)], [0.3, 0.012, 0.14], GREEN[i % 3], rot=[0, (i * 37) % 180, 0]))
    return out


def heap(x, z, h, r, color="#5fae6a"):
    """a big mound of cash: stacked shrinking slabs"""
    out, k = [], 0
    layers = int(h / 0.1)
    for j in range(layers):
        rr = r * (1 - j / (layers + 1))
        out.append(box([x, 0.05 + j * 0.1, z], [rr * 2, 0.1, rr * 1.6], GREEN[j % 3], rot=[0, j * 23, 0]))
    out += bills(x + r * 0.9, z + 0.3, 10, 0.0, 0.4, 1)
    return out


# ---------------------------------------------------------------- the courtroom (two halves, so it can split)
def court_half(side, dx=0.0, dz=0.0, crack=False):
    """side -1 = the left half (you, the lawyers' table, the gallery); +1 = the right half (the judge's bench, the dock)"""
    out = []
    cx = side * 1.75 + dx
    out.append(box([cx, 0.03, dz], [3.5, 0.06, 6.0], WOOD))                     # floor
    for i in range(5):                                                         # floorboards
        out.append(box([cx, 0.062, dz - 2.4 + i * 1.2], [3.5, 0.004, 0.03], DARK))
    out.append(box([cx, 2.0, -2.65 + dz], [3.5, 4.0, 0.12], PANEL))           # back wall
    for i in range(3):                                                         # wall panels
        out.append(box([cx - 1.15 + i * 1.15, 1.6, -2.58 + dz], [0.95, 2.2, 0.03], "#8a6040"))
    out.append(box([cx, 3.45, -2.57 + dz], [3.5, 0.12, 0.05], DARK))
    if side < 0:
        # the lawyers' table, papers, a water jug
        out += [box([-0.9 + dx, 0.38, 0.35 + dz], [1.25, 0.76, 0.6], DARK), box([-0.9 + dx, 0.77, 0.35 + dz], [1.35, 0.04, 0.7], "#6b4a2f"),
                box([-1.2 + dx, 0.8, 0.45 + dz], [0.3, 0.01, 0.22], "#f4f1ea", rot=[0, 12, 0]), box([-0.85 + dx, 0.8, 0.5 + dz], [0.3, 0.01, 0.22], "#f4f1ea", rot=[0, -8, 0]),
                cyl([-0.4 + dx, 0.88, 0.45 + dz], [0.06, 0.18], "#bfe3f2")]
        # the gallery: two pews
        for j, z in enumerate((-1.45, -2.05)):
            out += [box([-1.9 + dx, 0.24, z + dz], [2.2, 0.08, 0.42], "#6b4a2f"), box([-1.9 + dx, 0.55, z - 0.19 + dz], [2.2, 0.55, 0.06], "#6b4a2f"),
                    box([-2.95 + dx, 0.12, z + dz], [0.06, 0.24, 0.4], DARK), box([-0.85 + dx, 0.12, z + dz], [0.06, 0.24, 0.4], DARK)]
        out.append(box([-0.12 + dx, 0.45, -1.0 + dz], [0.08, 0.9, 0.08], DARK))  # rail post
        out.append(box([-1.8 + dx, 0.88, -1.0 + dz], [3.3, 0.06, 0.08], DARK))   # the bar
    else:
        # the judge's bench, raised platform, the seal, the gavel
        bx = 0.8 + dx
        out += [box([bx, 0.28, -2.1 + dz], [1.2, 0.56, 0.8], DARK),
                box([bx, 0.68, -1.5 + dz], [1.5, 1.36, 0.6], DARK), box([bx, 1.38, -1.47 + dz], [1.6, 0.07, 0.8], "#3e2817"),
                box([bx, 0.75, -1.19 + dz], [1.2, 1.0, 0.02], "#6b4a2f"),
                cyl([bx, 3.0, -2.57 + dz], [0.3, 0.05], GOLD, rot=[90, 0, 0], glow=0.8), cyl([bx, 3.0, -2.54 + dz], [0.21, 0.03], "#c99a28", rot=[90, 0, 0]),
                cyl([bx + 0.45, 1.46, -1.32 + dz], [0.06, 0.2], "#3e2817", rot=[0, 0, 90]), cyl([bx + 0.45, 1.44, -1.2 + dz], [0.018, 0.28], "#8a6844", rot=[80, 0, 0]),
                cyl([bx + 0.45, 1.425, -1.32 + dz], [0.09, 0.03], "#3e2817")]
        # the dock, and the defendant: a laptop
        out += dock(1.45 + dx, 0.55 + dz)
    if crack:
        out += [box([0, 0.065, 0], [0.1, 0.02, 6.1], "#111111"), box([0, 2.0, -2.58], [0.07, 4.0, 0.16], "#111111")]
    return out


def dock(x, z, screen="#5fd0ff"):
    return [box([x, 0.5, z], [0.95, 1.0, 0.6], "#6b4a2f"), box([x, 1.02, z], [1.05, 0.05, 0.7], "#3e2817"),
            box([x, 1.055, z + 0.08], [0.42, 0.02, 0.28], "#2b2f36"),
            box([x, 1.2, z - 0.06], [0.42, 0.28, 0.015], "#2b2f36", rot=[-14, 0, 0]),
            plane([x, 1.2, z - 0.05], [0.37, 0.23], screen, glow=1, rot=[-14, 0, 0])]


ENVELOPE = [box([1.12, 1.06, 0.72], [0.3, 0.012, 0.2], "#f4f1ea", rot=[0, 18, 0]), ball([1.12, 1.07, 0.73], 0.03, "#b3261e")]

SUITAT = [-0.85, 0, -0.25]
YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": SUITAT, "yaw": 0.5, "pose": "relax"}
JUDGE = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.8, 0.56, -2.05], "yaw": 0.0, "pose": "relax"}


def H(a): return dict(a, hidden=True)


def MV(a, dx, dz=0.0, **kw):
    d = dict(a, at=[a["at"][0] + dx, a["at"][1], a["at"][2] + dz]); d.update(kw); return d


COURT = court_half(-1) + court_half(1)
CRACKED = court_half(-1) + court_half(1) + [box([0.05 * (1 if i % 2 else -1), 0.066, -2.5 + i * 1.0], [0.1, 0.02, 1.05], "#111111", rot=[0, 14 * (1 if i % 2 else -1), 0]) for i in range(6)] + [box([0.06 * (1 if i % 2 else -1), 0.35 + i * 0.7, -2.57], [0.07, 0.75, 0.16], "#111111", rot=[0, 0, 16 * (1 if i % 2 else -1)]) for i in range(6)]

# ---------------------------------------------------------------- the cash machine that pays first and checks after
AX = 12.0


def atm(pile, screen="#5fd0ff"):
    out = [box([AX, 0.03, 0], [9, 0.06, 6], "#2c3442"),
           box([AX, 1.6, -2.4], [9, 3.2, 0.1], "#3a4456"),
           box([AX, 0.95, -0.55], [1.0, 1.9, 0.6], "#b9c2cc"), box([AX, 1.92, -0.5], [1.06, 0.06, 0.66], "#8d96a1"),
           box([AX, 2.12, -0.3], [1.0, 0.26, 0.06], "#2ea84f", glow=0.9),
           box([AX, 1.42, -0.24], [0.62, 0.42, 0.02], "#2b2f36"), plane([AX, 1.42, -0.225], [0.54, 0.34], screen, glow=1),
           box([AX, 1.08, -0.13], [0.46, 0.05, 0.26], "#5d6670", rot=[25, 0, 0]),
           box([AX, 0.86, -0.245], [0.52, 0.06, 0.03], "#111111")]
    for i in range(3):
        for j in range(3):
            out.append(box([AX - 0.12 + j * 0.12, 1.1 + 0.02 * i, -0.08 + i * 0.06], [0.08, 0.015, 0.04], "#e6ebf0", rot=[25, 0, 0]))
    # notes flying out of the slot
    for i in range(pile["fly"]):
        out.append(box([AX - 0.15 + 0.1 * (i % 4), 0.82 - 0.12 * i, -0.1 + 0.12 * i], [0.28, 0.01, 0.13], GREEN[i % 3], rot=[30 + 15 * i, 20 * i, 10 * i]))
    if pile["h"] > 0:
        out += heap(AX + 0.05, 0.55, pile["h"], pile["r"])
    else:
        out += bills(AX, 0.4, 9, 0.0, 0.35)
    return out


ATM1 = atm({"fly": 2, "h": 0, "r": 0})
ATM2 = atm({"fly": 4, "h": 0.5, "r": 0.45})
ATM3 = atm({"fly": 6, "h": 1.3, "r": 0.85}, screen="#4fe08a")

# ---------------------------------------------------------------- the evidence table: the fund, a third of it gone
EX = 24.0


def gem(x, y, z, col="#8c9eff"):
    return [cone([x, y + 0.42, z], [0.2, 0.26], col, rot=[180, 0, 0], glow=0.55) if False else cone([x, y + 0.42, z], [0.2, 0.22], col),
            cone([x, y + 0.155, z], [0.2, 0.31], "#6f84f0", rot=[180, 0, 0])]


EVID = [box([EX, 0.03, 0], [9, 0.06, 6], WOOD), box([EX, 2.0, -2.5], [9, 4.0, 0.12], PANEL),
        box([EX, 0.4, -0.35], [1.7, 0.8, 0.75], DARK), box([EX, 0.81, -0.35], [1.8, 0.04, 0.85], "#3e2817")]
EVID += gem(EX - 0.5, 0.83, -0.35) + gem(EX, 0.83, -0.35)
EVID += [box([EX + 0.5, 0.835, -0.35], [0.34, 0.006, 0.34], "#d83a3a"), box([EX + 0.5, 0.836, -0.35], [0.3, 0.007, 0.3], "#3e2817"),   # the empty spot
         box([EX + 0.5, 0.85, -0.05], [0.16, 0.01, 0.1], "#f6d34a", rot=[0, 15, 0])]                                                 # evidence tag
EYOU = dict(YOU, at=[EX - 1.15, 0, -0.1], yaw=0.6)

# ---------------------------------------------------------------- the money on ice
IX = 36.0
ICE = [box([IX, 0.03, 0], [9, 0.06, 6], "#e9f6fb"), box([IX, 2.0, -2.5], [9, 4.0, 0.12], "#9fd6e6"),
       box([IX, 0.5, -0.3], [1.3, 1.0, 1.0], "#cdeefa"), box([IX, 1.01, -0.3], [1.34, 0.03, 1.04], "#e9f9ff"),
       box([IX - 0.1, 0.62, 0.21], [0.62, 0.32, 0.01], "#5fae6a"), box([IX + 0.12, 0.42, 0.215], [0.5, 0.22, 0.01], "#4f9e5c"),
       box([IX - 0.05, 1.05, -0.3], [0.32, 0.1, 0.16], "#6fbe7a", rot=[0, 20, 8])]
for i in range(6):
    ICE.append(cone([IX - 0.55 + i * 0.22, 0.9, 0.21], [0.04, 0.16], "#e9f9ff", rot=[180, 0, 0]))
ICE += [ball([IX + 1.5, 0.6, -1.2], 0.35, "#ffffff"), ball([IX + 1.5, 1.05, -1.2], 0.24, "#ffffff"), ball([IX + 1.5, 1.38, -1.2], 0.16, "#ffffff"),
        cone([IX + 1.5, 1.37, -1.02], [0.04, 0.16], "#f08a24", rot=[90, 0, 0])]   # a snowman keeping watch
IYOU = dict(YOU, at=[IX - 0.95, 0, 0.1], yaw=0.7)

# ---------------------------------------------------------------- the split: the right half drifts off into the night
def drift(dx, dz, coins=False):
    out = court_half(-1) + court_half(1, dx=dx, dz=dz)
    if coins:
        out += heap(1.45 + dx - 0.7, 1.0 + dz, 0.5, 0.35)
    return out


DR1 = drift(1.6, -0.6)
DR2 = drift(3.0, -1.2)
DR3 = drift(6.0, -3.0, coins=True)
LEFT_ONLY = court_half(-1)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="sky", tags=None, sfx=None, stamp=None, long=False,
       transition="cut", autosfx=True):
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    if not autosfx: s["autoSfx"] = False
    return s


BOTH = [YOU, JUDGE]
WIDE = ([0.4, 2.0, 7.2], [0.4, 1.2, -0.8], 46)
JUDGE_CU = ([0.78, 1.95, 0.8], [0.8, 1.85, -2.05], 28)
SUIT_CU = ([-0.45, 1.55, 1.9], [-0.85, 1.45, -0.25], 30)
DOCK_CU = ([1.6, 1.38, 2.0], [1.6, 1.12, 0.55], 34)
HOOK = tag("$60 MILLION", 88, y=1450, tone="warm")

scenes = [
    # 1 You're suing a computer program. It let a stranger take sixty million dollars.
    sc(W(0), [W(0), W(3), W(9)], COURT, ["label:0", "suit:point", "cam"], cam(*WIDE, push=0.7, dur=130), "teal", "light", BOTH,
       tags=[HOOK], long=True),
    # 2 The defendant: The DAO, an investment fund run by code on Ethereum.
    sc(W(13), [W(13), W(15), W(20)], COURT, ["cam", "label:0", "suit:point"], cam(*DOCK_CU, push=-0.9, dur=150), "teal", "light", BOTH,
       tags=[tag("THE DAO", 90, y=600)], long=True, transition="whip", sfx=[{"name": "dun", "beat": 1, "gain": 0.22}]),
    # 3 [stonks] Guilty.
    sc(W(25), [W(25)], COURT, ["stonks:point+stonks:talk:0.6"], cam(*JUDGE_CU, push=0.1, dur=25), "teal", "light", BOTH,
       sfx=[{"name": "slam", "beat": 0, "offset": 0.35, "gain": 0.3}]),
    # 4 We haven't started.
    sc(W(26), [W(26), W(28)], COURT, ["suit:look:25", "suit:shrug"], cam(*SUIT_CU, push=0.15, dur=30), "teal", "light", BOTH),
    # 5 A letter arrives, supposedly from the attacker.
    sc(W(29), [W(29), W(32)], COURT + ENVELOPE, ["cam", "cam"], cam([1.2, 1.65, 2.5], [1.3, 1.1, 0.65], 34, push=0.45, dur=60), "teal", "light", BOTH,
       sfx=[{"name": "whoosh", "beat": 0, "gain": 0.2}]),
]
# 6 His defence: the code said yes. (the letter's own words)
scenes.append({"anchor": W(36), "component": "Quote", "theme": "light", "transition": "zoom",
               "beats": [W(36), W(39)],
               "props": {"source": "Open letter claiming to be from the attacker, 18 June 2016 (via Fortune)",
                         "text": "I have made use of this feature and have rightfully claimed 3,641,694 ether.",
                         "mark": "rightfully claimed", "note": "His exact words. The signature was never verified."}})
scenes += [
    # 7 [stonks] Fair. (+pause) the prosecutor's face
    sc(W(42), [W(42), W(42, at="end", plus=0.35)], COURT, ["stonks:shrug+stonks:talk:0.5", "suit:facepalm"],
       cam([-0.15, 1.8, 4.9], [-0.15, 1.6, -1.0], 42, push=0.2, dur=50), "teal", "light", BOTH),
    # 8 How? When anyone cashed out, the code paid first and noted it after.
    sc(W(43), [W(43), W(49), W(53)], ATM1, ["cam", "cam", "cam"], cam([AX + 0.7, 1.45, 3.4], [AX, 1.1, -0.3], 34, push=0.5, dur=110), "blue", "dark",
       [H(YOU), H(JUDGE)], backdrop="wall", transition="whip", long=True, sfx=[{"name": "cash", "beat": 1, "gain": 0.22}]),
    # 9 So he asked again before the code noted it. And again. It kept saying yes.
    sc(W(56), [W(56), W(58), W(65), W(67)], ATM2, ["cam", "cam", "cam", "cam"], cam([AX + 1.2, 1.7, 4.4], [AX, 0.9, -0.1], 36, push=0.6, dur=140), "blue", "dark",
       [H(YOU), H(JUDGE)], backdrop="wall", long=True,
       sfx=[{"name": "cash", "beat": 1, "offset": 0.2, "gain": 0.22}, {"name": "cash", "beat": 2, "offset": 0.2, "gain": 0.26}]),
    # 10 A third of the fund.
    sc(W(71), [W(71), W(72)], EVID, ["suit:point", "label:0"], cam([EX - 0.45, 1.7, 4.6], [EX - 0.45, 1.0, -0.3], 38, push=0.3, dur=50), "day", "light",
       [EYOU, H(JUDGE)], backdrop="wall", transition="whip", tags=[tag("A THIRD GONE", 72, y=1450, tone="alert")]),
    # 11 The money froze for twenty-eight days.
    sc(W(76), [W(76), W(80)], ICE, ["suit:think", "label:0"], cam([IX - 0.45, 1.5, 4.6], [IX - 0.45, 0.9, -0.3], 38, push=0.4, dur=70), "blue", "light",
       [IYOU, H(JUDGE)], backdrop="wall", tags=[tag("28 DAYS", 96, y=1450)]),
]
# 12 Most of Ethereum changed the software and gave the money back: the Ethereum Foundation's own post
scenes.append({"anchor": W(82), "component": "Shot", "theme": "light", "transition": "zoom", "long": True,
               "beats": [W(82), W(85), W(89), W(93)],
               "props": {"src": "fork.png", "chrome": "browser", "width": 980, "url": "blog.ethereum.org/2016/07/20/hard-fork-completed",
                         "source": "Ethereum Foundation blog, 20 July 2016",
                         "cam": [{"x": 0.5, "y": 0.2, "zoom": 1.15}, {"x": 0.5, "y": 0.6, "zoom": 1.6}, {"x": 0.55, "y": 0.61, "zoom": 1.9}, {"x": 0.62, "y": 0.62, "zoom": 2.1}],
                         "marks": [{"beat": 2, "kind": "underline", "x": 896, "y": 1688, "w": 650, "h": 44}]}})
scenes += [
    # 13 The rest refused. Code is law.
    sc(W(96), [W(96), W(97), W(99)], COURT, ["cam", "stonks:think+suit:look:30", "stamp"], cam([0.4, 1.9, 6.4], [0.4, 1.3, -1.0], 44, push=0.3, dur=70),
       "teal", "light", BOTH, stamp={"text": "CODE IS LAW", "x": 540, "y": 1450, "size": 96, "tone": "alert", "rot": -5}),
]
# 14 Ethereum splits in two: the same post's own diagram of the chain splitting
scenes.append({"anchor": W(102), "component": "Shot", "theme": "light", "transition": "cut",
               "beats": [W(102), W(103)],
               "props": {"src": "fork.png", "chrome": "browser", "width": 980, "url": "blog.ethereum.org/2016/07/20/hard-fork-completed",
                         "source": "Ethereum Foundation blog, 20 July 2016",
                         "cam": [{"x": 0.5, "y": 0.78, "zoom": 1.7}, {"x": 0.52, "y": 0.83, "zoom": 2.3}],
                         "marks": [{"beat": 1, "kind": "box", "x": 960, "y": 2100, "w": 430, "h": 480}]}})
scenes += [
    # 15 So does your courtroom. (crack + shake)
    sc(W(106), [W(106), W(108)], CRACKED, ["cam", "shake+suit:panic"], cam([0.3, 2.2, 7.2], [0.3, 1.2, -1.0], 46, push=0.4, dur=40),
       "teal", "light", BOTH, sfx=[{"name": "dun", "beat": 1, "gain": 0.25}]),
    # 16 (pause) Your judge, who said guilty, floats off with the defendant.
    sc(W(109, at="end", plus=0.35), [W(109, at="end", plus=0.35), W(113), W(115)], DR1,
       ["suit:look:40+stonks:relax", "cam", "stonks:wave"], cam([0.8, 2.4, 7.4], [0.8, 1.2, -1.0], 46, push=-1.4, dur=150),
       "night", "dark", [YOU, MV(JUDGE, 1.6, -0.6)], long=True, sfx=[{"name": "whoosh", "beat": 0, "gain": 0.22}]),
    # 17 [stonks] Adjourned!
    sc(W(120), [W(120)], DR2, ["stonks:wave+stonks:talk:0.7"], cam([3.78, 1.95, 0.8 - 1.2], [3.8, 1.85, -2.05 - 1.2], 28, push=0.1, dur=25),
       "night", "dark", [YOU, MV(JUDGE, 3.0, -1.2)], sfx=[{"name": "slam", "beat": 0, "offset": 0.55, "gain": 0.3}]),
    # 18 The code-is-law half is Ethereum Classic.
    sc(W(121), [W(121), W(125)], DR3, ["suit:look:35", "label:0"], cam([5.2, 2.8, 5.5], [5.6, 1.0, -3.2], 55, push=0.3, dur=90),
       "night", "dark", [YOU, MV(JUDGE, 6.0, -3.0, pose="wave")], long=True,
       tags=[tag("ETHEREUM CLASSIC", 58, y=600)]),
    # 19 There, the attacker kept the coins.
    sc(W(127), [W(127), W(130)], DR3, ["cam", "cam"], cam([7.0, 1.45, 1.3], [7.1, 0.85, -2.2], 38, push=0.3, dur=60),
       "night", "dark", [YOU, MV(JUDGE, 6.0, -3.0, pose="relax")]),
    # 20 It happened on June seventeenth, 2016.
    sc(W(133), [W(133), W(136)], DR3, ["suit:slump", "label:0"], cam([-0.5, 1.6, 2.6], [-0.85, 1.25, -0.25], 30, push=0.2, dur=60),
       "night", "dark", [YOU, H(JUDGE)], tags=[tag("17 JUN 2016", 80, y=1450)]),
    # 21 Before trusting code with your money, ask who fixes it when it breaks. (held)
    sc(W(139), [W(139), W(145)], DR3, ["suit:think+suit:look:-10", "label:0"], cam([-0.6, 1.7, 4.3], [-0.75, 1.15, -0.4], 34, push=0.6, dur=170),
       "night", "dark", [dict(YOU, yaw=0.15), H(JUDGE)], long=True,
       tags=[tag("ASK: WHO FIXES IT?", 52, y=1450, tone="warm")]),
]

sb = {"slug": "the-trial", "format": "skit", "genre": "courtroom", "bit": "literal", "topic_source": "plan",
      "theme": "light", "tail": 1.7,
      "emphasis": ["suing a computer program.", "sixty million dollars.", "The DAO,", "run by code", "Guilty.", "haven't started.",
                   "supposedly", "the code said yes.", "Fair.", "paid first", "noted it after.", "again.", "kept saying yes.",
                   "A third", "froze", "twenty-eight days.", "gave the money back", "refused.", "Code is law.", "splits in two.",
                   "your courtroom.", "floats off", "Adjourned!", "Ethereum Classic.", "kept the coins.", "June seventeenth, 2016.",
                   "who fixes it"],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
