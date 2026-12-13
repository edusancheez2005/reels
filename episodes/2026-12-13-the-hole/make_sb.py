import json, math
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"
EP = "episodes/2026-12-13-the-hole"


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


def cone(at, size, color, glow=None):
    d = {"shape": "cone", "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    return d


def H(a): return dict(a, hidden=True)
def at(a, **kw): return dict(a, **kw)


SAND, SAND_D, DIRT, BLACK = "#c9703a", "#a8552a", "#8a4a26", "#070504"
GOLD, RED, STEEL, NICKEL = "#d6aa3c", "#b3182a", "#7d8791", "#cfe8dc"
HZ = -0.7   # the hole's z


def hole(x=0.0, z=HZ, r=0.5):
    """a black disc in the sand with a ring of dug-out earth round it"""
    o = [cyl([x, 0.085, z], [r, 0.02], BLACK), cyl([x, 0.075, z], [r + 0.09, 0.02], "#3a1d10")]
    for k in range(14):
        a = k * 2 * math.pi / 14
        rr = r + 0.16 + (0.04 if k % 2 else 0)
        o.append(ball([x + rr * math.cos(a), 0.0, z + rr * math.sin(a)], 0.11 + (0.025 if k % 3 == 0 else 0), SAND_D if k % 2 else DIRT))
    return o


def rig(x=0.0, z=HZ, drill=True):
    """a drilling derrick over the hole: four legs, cross braces, a crown block and the drill pipe"""
    o = []
    for sx in (-1, 1):
        for sz in (-1, 1):
            o.append(box([x + sx * 0.42, 1.5, z + sz * 0.42], [0.06, 3.1, 0.06], STEEL, rot=[sz * 8, 0, -sx * 8]))
    for y, w in ((0.8, 1.15), (1.6, 0.85), (2.4, 0.55)):
        o += [box([x, y, z + w / 2], [w, 0.04, 0.04], STEEL), box([x, y, z - w / 2], [w, 0.04, 0.04], STEEL),
              box([x - w / 2, y, z], [0.04, 0.04, w], STEEL), box([x + w / 2, y, z], [0.04, 0.04, w], STEEL)]
    o += [box([x, 3.05, z], [0.5, 0.16, 0.5], "#394149"), cyl([x, 3.2, z], [0.12, 0.14], "#e0b33a")]
    if drill:
        o += [cyl([x, 1.55, z], [0.035, 3.0], "#c9ced4"), cyl([x, 0.35, z], [0.07, 0.3], "#394149")]
    return o


def rope(x=0.0, z=HZ, fallen=False):
    """gold posts and a red velvet rope in front of the hole, and a red carpet up to it"""
    o = [box([x, 0.07, z + 1.75], [0.8, 0.02, 1.9], RED)]
    xs = (-0.85, 0.85)
    if fallen:
        o += [cyl([x - 0.8, 0.04, z + 0.95], [0.03, 0.9], GOLD, rot=[0, 30, 90]), ball([x - 1.2, 0.05, z + 0.72], 0.05, GOLD),
              cyl([x + 0.85, 0.45, z + 0.8], [0.03, 0.9], GOLD), ball([x + 0.85, 0.93, z + 0.8], 0.05, GOLD),
              cyl([x + 0.3, 0.03, z + 1.0], [0.02, 1.1], RED, rot=[0, -20, 90])]
        return o
    for px in xs:
        o += [cyl([x + px, 0.45, z + 0.8], [0.03, 0.9], GOLD), ball([x + px, 0.93, z + 0.8], 0.05, GOLD), cyl([x + px, 0.02, z + 0.8], [0.11, 0.03], GOLD)]
    o.append(cyl([x, 0.8, z + 0.8], [0.022, 1.7], RED, rot=[0, 0, 90]))
    return o


def lights(x=0.0, z=HZ):
    o = []
    for sx in (-1, 1):
        o += [cyl([x + sx * 1.05, 0.9, z - 0.7], [0.02, 1.8], "#22262b"), box([x + sx * 1.05, 1.85, z - 0.7], [0.26, 0.2, 0.2], "#22262b"),
              ball([x + sx * 0.99, 1.83, z - 0.6], 0.085, "#fff1c2", glow=1)]
    return o


def desert(stage="famous"):
    o = [box([0, 0.02, 0], [60, 0.08, 60], SAND)]
    # distant mesas and scrub
    o += [box([-4.5, 0.55, -9], [3.4, 1.1, 1.2], SAND_D), box([4.8, 0.4, -10], [4.2, 0.8, 1.2], SAND_D), box([0.8, 0.3, -12], [2.5, 0.6, 1], "#b5602f")]
    for bx, bz in ((-1.9, -2.6), (2.1, -3.2), (-2.6, -4.6), (1.4, -5.2)):
        o += [ball([bx, 0.1, bz], 0.2, "#7c8a4a"), ball([bx + 0.18, 0.08, bz + 0.05], 0.14, "#93a05a")]
    o += hole()
    if stage == "find":          # 1969: the rig is drilling; a pale chunk of nickel ore by the rim
        o += rig()
        o += [ball([0.72, 0.09, HZ + 0.62], 0.1, NICKEL, glow=0.55), ball([0.86, 0.07, HZ + 0.52], 0.07, NICKEL, glow=0.55), ball([0.62, 0.06, HZ + 0.72], 0.055, "#9fb8ad", glow=0.4)]
    elif stage == "famous":      # the star: velvet rope, red carpet, two lamps
        o += rope() + lights()
    elif stage == "mic":         # ... and a microphone held out over it
        o += rope() + lights()
        o += [cyl([0.78, 0.36, HZ + 0.62], [0.016, 0.72], "#22262b"), cyl([0.78, 0.02, HZ + 0.62], [0.13, 0.03], "#22262b"),
              cyl([0.5, 0.66, HZ + 0.4], [0.014, 0.75], "#22262b", rot=[0, 38, 80]), ball([0.2, 0.6, HZ + 0.17], 0.075, "#3b4047"),
              box([0.3, 0.62, HZ + 0.25], [0.1, 0.1, 0.1], "#3bc9ee", glow=0.5)]
    elif stage == "empty":       # the peak: rope and lamps, and an empty ore cart on rails
        o += rope() + lights()
        o += cart(1.0, HZ + 1.5, load=0)
    elif stage == "mine":        # 1974: a headframe, a cart with a few grey rocks
        o += rig(drill=False)
        o += [box([-1.2, 0.5, HZ - 0.9], [1.0, 1.0, 0.8], "#8c5a36"), box([-1.2, 1.08, HZ - 0.9], [1.12, 0.16, 0.92], "#5c3a22")]
        o += cart(0.95, HZ + 1.5, load=3)
    elif stage == "after":       # night: the rope is down, a tumbleweed
        o += rope(fallen=True)
        o += [ball([1.3, 0.2, HZ + 1.3], 0.2, "#8a6a3a"), ball([1.36, 0.24, HZ + 1.34], 0.13, "#a5834a")]
    return o


def cart(x, z, load=0):
    o = [box([x, 0.08, z], [1.5, 0.04, 0.05], "#4a4f55"), box([x, 0.08, z + 0.34], [1.5, 0.04, 0.05], "#4a4f55"),
         box([x, 0.36, z + 0.17], [0.62, 0.36, 0.44], "#5a6068"), box([x, 0.53, z + 0.17], [0.54, 0.04, 0.36], "#16181b"),
         cyl([x - 0.2, 0.11, z + 0.4], [0.1, 0.04], "#22262b", rot=[90, 0, 0]), cyl([x + 0.2, 0.11, z + 0.4], [0.1, 0.04], "#22262b", rot=[90, 0, 0])]
    for i in range(load):
        o.append(ball([x - 0.14 + i * 0.14, 0.57, z + 0.17 + (0.05 if i % 2 else -0.04)], 0.07, "#8f999f"))
    return o


SUIT = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.68, 0, 0.55], "yaw": 0.45, "pose": "relax"}
STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.7, 0, 0.45], "yaw": -0.5, "pose": "phone"}
D_HID = [H(at(SUIT, at=[14, 0, 0])), H(at(STO, at=[15, 0, 0]))]
C_DWIDE = ([0.0, 2.1, 8.2], [0.0, 1.0, -0.6], 36)
C_HOLE = ([0.0, 2.3, 2.6], [0.0, 0.0, HZ], 34)
C_HOLE_LOW = ([0.5, 0.95, 2.3], [0.05, 0.3, HZ], 34)
C_RIG = ([0.6, 1.7, 6.4], [0.0, 1.45, HZ], 36)
C_STK = ([0.6, 1.4, 3.1], [0.7, 1.3, 0.45], 30)

# ---------------------------------------------------------------- the interview chair, x = 40 (the talking head)
IX = 40.0


def interview(poster_big=False):
    o = [box([IX, 0.02, 0], [10, 0.08, 10], "#20242b"), box([IX, 1.9, -1.9], [10, 3.8, 0.1], "#2b3340"),
         box([IX - 3, 1.9, 0], [0.1, 3.8, 8], "#1c2028"), box([IX + 3, 1.9, 0], [0.1, 3.8, 8], "#1c2028")]
    # softbox on a stand, a plant, a stool
    o += [cyl([IX - 1.25, 0.95, -1.2], [0.02, 1.9], "#111"), box([IX - 1.25, 2.0, -1.2], [0.6, 0.8, 0.12], "#fff3d6", glow=1, rot=[0, 25, 0])]
    o += [cyl([IX + 1.35, 0.2, -1.35], [0.17, 0.4], "#7a4a2a"), cone([IX + 1.35, 0.85, -1.35], [0.3, 0.95], "#3f7a4a"), cone([IX + 1.28, 0.7, -1.3], [0.22, 0.6], "#57965d")]
    # the poster of the hole, framed, on the wall behind him
    px, py, s = IX + 0.6, 1.72, (1.25 if poster_big else 1.0)
    o += [box([px, py, -1.84], [0.82 * s, 1.1 * s, 0.04], "#1a1410"), box([px, py, -1.815], [0.72 * s, 1.0 * s, 0.01], "#e8b06a"),
          box([px, py - 0.3 * s, -1.808], [0.72 * s, 0.4 * s, 0.01], SAND), cyl([px, py - 0.22 * s, -1.8], [0.2 * s, 0.01], BLACK, rot=[90, 0, 0]),
          ball([px + 0.2 * s, py + 0.3 * s, -1.81], 0.05 * s, "#fff1c2", glow=0.9), box([px, py - 0.44 * s, -1.8], [0.4 * s, 0.035 * s, 0.01], RED)]
    return o


I_SUIT = at(SUIT, at=[IX - 0.22, 0, 0], yaw=0.2)
I_A = [I_SUIT, H(at(STO, at=[IX + 12, 0, 0]))]
C_HEAD = ([IX + 0.12, 1.46, 4.1], [IX + 0.12, 1.36, 0], 30)
C_POST = ([IX + 0.2, 1.5, 4.0], [IX + 0.2, 1.5, -1.0], 32)

# ---------------------------------------------------------------- the exchange's price board, x = 80
BX = 80.0


def board(bars=8, crowd=False):
    o = [box([BX, 0.02, 0], [10, 0.08, 10], "#3b2a1c"), box([BX, 1.9, -2.0], [10, 3.8, 0.1], "#54402c"),
         box([BX - 3, 1.9, 0], [0.1, 3.8, 8], "#3e2e20"), box([BX + 3, 1.9, 0], [0.1, 3.8, 8], "#3e2e20")]
    o += [box([BX, 1.75, -1.93], [2.3, 2.5, 0.06], "#6b4a2a"), box([BX, 1.75, -1.9], [2.14, 2.34, 0.02], "#16261e")]
    # chalk grid
    for i in range(5):
        o.append(box([BX, 0.75 + i * 0.5, -1.885], [2.1, 0.008, 0.005], "#3f5a4c"))
    hs = [0.03, 0.05, 0.1, 0.2, 0.42, 0.85, 1.5, 2.15][:bars]
    for i, h in enumerate(hs):
        o.append(box([BX - 0.84 + i * 0.24, 0.62 + h / 2, -1.87], [0.15, h, 0.03], "#39d98a", glow=0.75))
    # the exchange bell and a caller's stand
    o += [cyl([BX + 1.45, 2.75, -1.7], [0.14, 0.16], GOLD), ball([BX + 1.45, 2.62, -1.7], 0.04, "#8a6a1a")]
    if crowd:   # clerks, typists, even a schoolboy: a queue of little figures in front of the board
        people = [(-0.95, 0.95, "#4a6fa5"), (-0.62, 0.9, "#b05a7a"), (-0.3, 0.98, "#5a8a5a"), (0.02, 0.88, "#c08a3a"), (0.34, 0.95, "#7a5aa5"), (0.66, 0.9, "#3a8a9a"), (0.98, 0.52, "#b3182a")]
        for k, (dx, h, c) in enumerate(people):
            z = -0.5 + (0.12 if k % 2 else 0)
            dx *= 0.86
            o += [cyl([BX + dx, h / 2, z], [0.12, h], c), ball([BX + dx, h + 0.11, z], 0.115, "#e8c39e")]
            if k == 6:   # the schoolboy's cap
                o += [cyl([BX + dx, h + 0.215, z], [0.105, 0.05], "#22304a"), box([BX + dx, h + 0.2, z + 0.11], [0.12, 0.02, 0.1], "#22304a")]
            else:
                o.append(box([BX + dx + 0.1, h * 0.72, z + 0.12], [0.1, 0.07, 0.01], "#fff7e0"))   # an order slip
    return o


B_HID = [H(at(SUIT, at=[BX + 12, 0, 0])), H(at(STO, at=[BX + 13, 0, 0]))]
C_BOARD = ([BX, 1.7, 4.6], [BX, 1.7, -1.9], 34)
C_CROWD = ([BX, 1.7, 6.4], [BX, 1.25, -0.6], 34)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, long=False, transition="cut", stamp=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


RECEIPT = {"src": "receipt.png", "chrome": "browser", "width": 900, "url": "rba.gov.au/publications/confs/2003/simon.html", "source": "Reserve Bank of Australia"}
DAY = dict(mood="day", theme="light", backdrop="sky")

scenes = [
    # 1 Tonight: the rise and fall of a
    sc(W(0), [W(0), W(2), W(4)], desert("famous"), ["label:0+suit:cheer", "cam", "suit:wave"], cam(*C_DWIDE, push=1.2, dur=70), actors=[at(SUIT, pose="cheer"), STO],
       tags=[tag("80¢ → $280", 100, y=1430)], mood="pink", theme="light", backdrop="sky"),
    # 2 hole in the Australian desert
    sc(W(7), [W(7), W(10)], desert("famous"), ["cam", "cam"], cam(*C_HOLE, push=0.5, dur=55), actors=D_HID, tags=[tag("80¢ → $280", 100, y=1430)], mood="pink", theme="light", backdrop="sky"),
    # 3 that took one share from eighty cents to two hundred and eighty dollars.
    sc(W(12), [W(12), W(15), W(17)], board(3), ["cam", "cam", "cam"], cam(*C_BOARD, push=0.3, dur=60), "teal", "dark", B_HID, transition="whip"),
    sc(W(20), [W(20), W(23)], board(8), ["cam", "cam"], cam(*C_BOARD, push=0.7, dur=50), "teal", "dark", B_HID, sfx=[{"name": "cash", "beat": 1, "offset": 0.3, "gain": 0.2}]),
    # 4 You're its biggest fan.
    sc(W(25), [W(25), W(27)], interview(), ["label:0+suit:wave", "suit:proud"], cam(*C_HEAD, push=0.2, dur=40), "blue", "dark", [at(I_SUIT, pose="wave"), I_A[1]],
       tags=[tag("SUPERFAN", 84, y=1470)]),
    # 5 Nineteen sixty-nine. A company, Poseidon, drills it and finds nickel.
    sc(W(29), [W(29), W(31), W(33)], desert("find"), ["label:0", "cam", "cam"], cam(*C_RIG, push=0.6, dur=90), actors=D_HID, tags=[tag("POSEIDON, 1969", 70, y=1490)], long=True, **DAY),
    sc(W(34), [W(34), W(37), W(38)], desert("find"), ["cam", "cam", "cam"], cam([1.5, 0.8, 1.9], [0.55, 0.1, HZ + 0.5], 34, push=0.35, dur=60), actors=D_HID,
       sfx=[{"name": "ding", "beat": 2, "offset": 0.0, "gain": 0.3}], **DAY),
    # 6 The world is short of nickel.
    sc(W(39), [W(39), W(42)], desert("find"), ["cam", "cam"], cam([1.3, 0.75, 1.9], [0.72, 0.08, HZ + 0.6], 30, push=0.3, dur=50), actors=D_HID, **DAY),
    # 7 Clerks, typists, even schoolboys rush to buy shares.
    sc(W(45), [W(45), W(47), W(49)], board(5, crowd=True), ["cam", "cam", "cam"], cam(*C_CROWD, push=0.5, dur=90), "teal", "dark", B_HID, long=True,
       sfx=[{"name": "cash", "beat": 2, "offset": 0.5, "gain": 0.2}]),
    # 8 So do you.
    sc(W(53), [W(53), W(55)], board(5, crowd=True), ["suit:cheer", "cam"], cam([BX + 1.3, 1.4, 3.9], [BX + 1.5, 1.2, 0.3], 32, push=0.2, dur=30), "teal", "dark",
       [at(SUIT, at=[BX + 1.55, 0, 0.3], yaw=-0.2, pose="cheer"), B_HID[1]]),
    # 9 You liked it before it was famous.
    sc(W(56), [W(56), W(59), W(62)], interview(), ["suit:genius+suit:talk:1.4", "cam", "suit:proud"], cam(*C_HEAD, push=0.3, dur=45), "blue", "dark", [at(I_SUIT, pose="genius"), I_A[1]]),
    # 10 The critics.
    sc(W(63), [W(63), W(64)], desert("famous"), ["stonks:scroll", "cam"], cam(*C_STK, push=0.2, dur=30), actors=[at(STO, pose="scroll"), H(at(SUIT, at=[14, 0, 0]))], **DAY),
    # 11 The Times: all the company has to offer in support of this is a hole in the ground.
    {"anchor": W(65), "component": "Quote", "theme": "light", "transition": "rise", "beats": [W(65), W(78)], "long": True, "moving": True,
     "props": {"source": "The Times, London", "text": "“In sober fact, all the company has to offer in support of this is a hole in the ground.”",
               "mark": "a hole in the ground", "note": "As quoted by Time magazine, 24 Oct 1969"}},
    # 12 We asked the hole to respond.
    sc(W(83), [W(83), W(86)], desert("mic"), ["cam", "cam"], cam([0.2, 1.7, 4.6], [0.0, 0.5, HZ], 36, push=0.8, dur=50), actors=D_HID, **DAY),
    # 13 (pause) the hole, a microphone, crickets
    sc(W(88, at="end", plus=0.1), [W(88, at="end", plus=0.1), W(88, at="end", plus=0.9)], desert("mic"), ["cam", "cam"], cam(*C_HOLE_LOW, push=0.25, dur=60), actors=D_HID,
       sfx=[{"name": "crickets", "beat": 0, "offset": 0.1, "gain": 0.3, "dur": 1.6}], **DAY),
    # 14 [stonks] No comment.
    sc(W(89, plus=-0.12), [W(89, plus=-0.12), W(90, at="end", plus=0.05)], desert("mic"), ["label:0+stonks:away+stonks:talk:0.8", "cam"], cam([0.75, 1.4, 3.4], [0.75, 1.3, 0.45], 32, push=0.15, dur=25),
       actors=[at(STO, at=[0.75, 0, 0.45], yaw=0.0, pose="away"), H(at(SUIT, at=[14, 0, 0]))], tags=[tag("HOLE'S PUBLICIST", 62, y=1490)], **DAY),
    # 15 [suit] Haters.
    sc(W(91, plus=-0.12), [W(91, plus=-0.12), W(91, at="end", plus=0.1)], interview(), ["suit:shrug+suit:talk:0.6", "cam"], cam(*C_HEAD, push=0.15, dur=25), "blue", "dark", [at(I_SUIT, pose="shrug"), I_A[1]]),
    # 16 February nineteen seventy: two hundred and eighty dollars.
    sc(W(92), [W(92), W(95), W(98)], board(8), ["cam", "label:0", "cam"], cam(*C_BOARD, push=0.6, dur=90), "teal", "dark", B_HID, tags=[tag("FEB 1970: $280", 70, y=1490)], long=True),
    # 17 Nickel sold: none.
    sc(W(100), [W(100), W(102)], desert("empty"), ["cam", "label:0"], cam([1.3, 1.7, 4.9], [1.0, 0.45, HZ + 1.0], 34, push=0.4, dur=40), actors=D_HID, tags=[tag("NICKEL SOLD: 0", 70, y=1490)],
       sfx=[{"name": "trombone", "beat": 1, "offset": 0.25, "gain": 0.28}], **DAY),
    # 18 The mine opens in seventy-four,
    sc(W(103), [W(103), W(105), W(107)], desert("mine"), ["cam", "cam", "label:0"], cam(*C_RIG, push=0.6, dur=70), actors=D_HID, tags=[tag("1974", 110, y=1490)], **DAY),
    # poorer than that first hole suggested.
    sc(W(108), [W(108), W(111), W(113)], desert("mine"), ["cam", "cam", "cam"], cam([1.5, 1.5, 4.6], [0.95, 0.4, HZ + 1.6], 32, push=0.4, dur=70), actors=D_HID, **DAY),
    # 19 Two years on, the shares leave the stock exchange.
    {"anchor": W(114), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(114), W(116), W(119), W(121)], "long": True,
     "props": dict(RECEIPT, cam=[{"x": 0.5, "y": 0.4, "zoom": 1.0}, {"x": 0.5, "y": 0.42, "zoom": 1.01}, {"x": 0.5, "y": 0.44, "zoom": 1.02}, {"x": 0.5, "y": 0.45, "zoom": 1.03}],
                   marks=[{"beat": 1, "kind": "box", "x": 372, "y": 293, "w": 572, "h": 68}, {"beat": 1, "kind": "box", "x": 52, "y": 378, "w": 372, "h": 68},
                          {"beat": 2, "kind": "box", "x": 412, "y": 545, "w": 566, "h": 68}])},
    # 20 [stonks] Going indie.
    sc(W(123, plus=-0.12), [W(123, plus=-0.12), W(124, at="end", plus=0.05)], desert("after"), ["stonks:phone+stonks:talk:0.9", "cam"], cam([0.8, 1.4, 3.3], [0.95, 1.3, 0.45], 32, push=0.15, dur=25),
       mood="night", theme="dark", backdrop="sky", actors=[at(STO, pose="phone", yaw=-0.2), H(at(SUIT, at=[14, 0, 0]))]),
    # 21 You kept the poster.
    sc(W(125), [W(125), W(127)], interview(True), ["suit:look:-40", "cam"], cam(*C_POST, push=0.5, dur=35), "blue", "dark", [at(I_SUIT, at=[IX - 0.12, 0, -0.5], yaw=1.9, pose="proud"), I_A[1]]),
    # 22 A hole can be famous before anyone knows what's in it.  (held last frame, no label)
    sc(W(129), [W(129), W(133), W(137)], desert("after"), ["cam", "cam", "cam"], cam([0.0, 1.9, 6.4], [0.0, 0.4, HZ], 36, push=1.4, dur=150),
       mood="night", theme="dark", backdrop="sky", actors=D_HID, long=True),
]

sb = {"slug": "the-hole", "format": "skit", "genre": "mockumentary", "bit": "celebrity-profile", "topic_source": "plan",
      "theme": "dark", "tail": 1.5, "captionScrim": True,
      "emphasis": ["rise and fall", "hole", "eighty cents", "eighty dollars.", "biggest fan.", "Poseidon,", "finds nickel.", "short of nickel.",
                   "even schoolboys", "So do you.", "before it was famous.", "The critics.", "hole in the ground.", "respond.", "No comment.", "Haters.",
                   "Nickel sold: none.", "seventy-four,", "poorer", "leave the stock exchange.", "Going indie.", "kept the poster.", "famous"],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
