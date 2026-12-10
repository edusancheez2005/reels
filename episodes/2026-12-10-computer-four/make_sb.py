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



EP = "episodes/2026-12-10-computer-four"
WOOD, DWOOD, INK, BEIGE, GOLD, RED, GREEN, CREAM = "#8a6a43", "#4a3524", "#15171d", "#d8d2c0", "#f2b720", "#ff4d4d", "#35d07f", "#f6efdc"
WALL, WALL2, CARPET = "#232c4a", "#1c2440", "#3b4258"
BOOKS = ["#d8362f", "#f2b720", "#3f7fd0", "#4caf6a", "#f6efdc", "#9b59b6", "#e67e22", "#2fb7a3"]


def shelf(x, z=-1.95, seed=1):
    random.seed(seed)
    o = [box([x, 1.15, z], [1.5, 2.3, 0.36], DWOOD)]
    for r in range(4):
        y0 = 0.16 + r * 0.55
        o.append(box([x, y0 - 0.03, z + 0.05], [1.44, 0.05, 0.36], WOOD))
        bx = x - 0.66
        while bx < x + 0.6:
            w = random.choice([0.09, 0.11, 0.13, 0.15]); h = random.uniform(0.3, 0.42)
            o.append(box([bx + w / 2, y0 + h / 2, z + 0.12], [w - 0.012, h, 0.26], random.choice(BOOKS)))
            bx += w
    return o


def computer(x, on=True, col="#9fd0ff"):
    o = [box([x, 0.73, 0.66], [1.4, 0.06, 0.8], WOOD), box([x, 0.36, 1.03], [1.4, 0.72, 0.05], DWOOD),
         box([x - 0.67, 0.36, 0.66], [0.05, 0.72, 0.8], DWOOD), box([x + 0.67, 0.36, 0.66], [0.05, 0.72, 0.8], DWOOD),
         box([x, 0.8, 0.82], [0.3, 0.08, 0.3], "#c4bda8"), box([x, 1.04, 0.84], [0.5, 0.42, 0.44], BEIGE),
         box([x, 1.04, 1.065], [0.34, 0.24, 0.02], "#b9b29d"),
         box([x, 1.04, 0.615], [0.4, 0.31, 0.012], col if on else "#20242c", glow=0.9 if on else None),
         box([x, 0.775, 0.42], [0.44, 0.025, 0.15], BEIGE), box([x + 0.34, 0.775, 0.42], [0.06, 0.03, 0.1], BEIGE)]
    return o


def trolley(x, z):
    o = [box([x, 0.5, z], [0.7, 0.04, 0.42], "#9aa3ad"), box([x, 0.15, z], [0.7, 0.04, 0.42], "#9aa3ad")]
    for dx in (-0.33, 0.33):
        for dz in (-0.19, 0.19):
            o += [cyl([x + dx, 0.45, z + dz], [0.015, 0.9], "#9aa3ad"), ball([x + dx, 0.05, z + dz], 0.05, INK)]
    for i, c in enumerate(BOOKS[:6]):
        o.append(box([x - 0.26 + i * 0.105, 0.69, z], [0.09, 0.34 - (i % 3) * 0.03, 0.26], c))
    o += [box([x + 0.1, 0.2, z], [0.34, 0.06, 0.26], BOOKS[2]), box([x + 0.08, 0.26, z], [0.3, 0.05, 0.24], BOOKS[0])]
    return o


def library(police=False, user=True):
    o = [box([0, 0.0, 0.6], [10, 0.04, 9], CARPET), box([0, 1.8, -2.2], [10, 3.6, 0.1], WALL),
         box([-3.6, 1.8, 0.6], [0.1, 3.6, 6], WALL2), box([3.6, 1.8, 0.6], [0.1, 3.6, 6], WALL2)]
    o += shelf(-2.55, seed=1) + shelf(-0.95, seed=2) + shelf(2.6, seed=3)
    # the window between the shelves: the moon, or the police
    wx, wy = 0.85, 1.75
    if police:
        o += [box([wx - 0.3, wy, -2.14], [0.6, 1.1, 0.02], "#ff2d2d", glow=1), box([wx + 0.3, wy, -2.14], [0.6, 1.1, 0.02], "#2d6bff", glow=1)]
    else:
        o += [box([wx, wy, -2.14], [1.2, 1.1, 0.02], "#0e1630", glow=0.4), ball([wx + 0.3, wy + 0.25, -2.12], 0.13, "#fff6d8", glow=1)]
    o += [box([wx, wy, -2.11], [1.3, 0.06, 0.04], CREAM), box([wx, wy, -2.11], [0.06, 1.2, 0.04], CREAM),
          box([wx, wy + 0.58, -2.11], [1.3, 0.06, 0.04], CREAM), box([wx, wy - 0.58, -2.11], [1.3, 0.06, 0.04], CREAM),
          box([wx - 0.63, wy, -2.11], [0.06, 1.2, 0.04], CREAM), box([wx + 0.63, wy, -2.11], [0.06, 1.2, 0.04], CREAM)]
    # wall clock above the window, exit sign, hanging lamps
    o += [box([2.6, 2.75, -2.12], [0.6, 0.24, 0.04], "#2bd46b", glow=1)]
    o += computer(0, on=user) + computer(-1.6, on=False)
    o += trolley(1.8, -0.75)
    return o


LIB, LIB_P, LIB_E = library(), library(police=True), library(user=True)
L_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [0, 0, 0], "yaw": 0, "pose": "type"}
L_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [1.0, 0, -0.45], "yaw": -0.45, "pose": "relax"}
C_WIDE = ([0.9, 1.7, 7.4], [0.5, 1.2, -0.3], 36)
C_FACE = ([0.35, 1.55, 2.9], [0, 1.45, 0], 30)
C_TWO = ([0.6, 1.5, 5.6], [0.5, 1.25, -0.2], 34)
C_STK = ([1.3, 1.45, 2.4], [1.0, 1.3, -0.45], 30)
C_END = ([0.5, 1.5, 5.6], [0.45, 1.15, 0], 34)

# ---------------------------------------------------------------- the price board (x = 30)
BX = 30.0


def seg(p1, p2, color, z=-1.42, th=0.07):
    (x1, y1), (x2, y2) = p1, p2
    L = math.hypot(x2 - x1, y2 - y1)
    return box([BX + (x1 + x2) / 2, (y1 + y2) / 2, z], [L + th * 0.6, th, 0.03], color, glow=1, rot=[0, 0, math.degrees(math.atan2(y2 - y1, x2 - x1))])


def line(pts, color):
    return [seg(pts[i], pts[i + 1], color) for i in range(len(pts) - 1)]


def board(state):
    o = [box([BX, 0.0, 0.6], [14, 0.04, 9], "#1a1d27"), box([BX, 2.2, -2.2], [14, 4.4, 0.1], "#141826"),
         box([BX, 2.05, -1.5], [2.4, 3.3, 0.1], "#101a33"), box([BX, 2.05, -1.52], [2.56, 3.46, 0.08], "#5a6a94")]
    for gy in (0.9, 1.5, 2.1, 2.7, 3.3):
        o.append(box([BX, gy, -1.44], [2.3, 0.014, 0.01], "#2f3d66"))
    for gx in (-0.8, -0.4, 0, 0.4, 0.8):
        o.append(box([BX + gx, 2.05, -1.44], [0.014, 3.2, 0.01], "#2f3d66"))
    if state == "rise":
        o += line([(-1.05, 1.0), (-0.65, 1.5), (-0.3, 1.3), (0.15, 2.2), (0.5, 2.5), (1.05, 3.4)], GREEN)
    else:
        o += line([(-1.05, 3.0), (-0.6, 3.2), (-0.2, 3.1), (0.15, 3.3)], GREEN)
        if state != "flat":
            o += line([(0.15, 3.3), (0.45, 0.85)], RED)
        if state == "back":
            o += line([(0.45, 0.85), (0.75, 3.2), (1.05, 3.35)], GREEN)
    return o


B_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [BX - 0.7, 0, 1.6], "yaw": 0.3, "pose": "relax"}
B_HID = [H(dict(B_YOU, at=[BX + 12, 0, 0])), H(dict(L_STO, at=[BX + 13, 0, 0]))]
B_A = [B_YOU, H(dict(L_STO, at=[BX + 13, 0, 0]))]
C_BRD = ([BX + 0.2, 1.9, 6.3], [BX, 2.05, -1.5], 36)
C_BRDC = ([BX + 0.1, 2.0, 5.2], [BX, 2.1, -1.5], 36)
C_BRDY = ([BX - 0.1, 1.6, 5.6], [BX - 0.35, 1.6, 0.5], 34)

# ---------------------------------------------------------------- the press release (x = 60): a sheet of paper as big as a door
PX = 60.0


def release():
    o = [box([PX, 0.0, 0.6], [14, 0.04, 9], "#1a1d27"), box([PX, 2.2, -1.0], [14, 4.4, 0.1], "#141826"),
         box([PX, 1.5, -0.6], [1.7, 2.5, 0.04], "#ffffff", glow=0.35), box([PX, 2.58, -0.57], [1.7, 0.34, 0.02], "#1f3b8f"),
         box([PX - 0.4, 2.58, -0.55], [0.7, 0.09, 0.01], "#ffffff"),
         box([PX, 2.2, -0.57], [1.4, 0.12, 0.01], INK), box([PX - 0.22, 2.0, -0.57], [0.96, 0.12, 0.01], INK)]
    random.seed(4)
    for i in range(9):
        w = random.uniform(1.0, 1.42) if i not in (3, 8) else 0.7
        o.append(box([PX - 0.71 + w / 2, 1.72 - i * 0.16, -0.57], [w, 0.055, 0.01], "#8a93a6"))
    return o


REL = release()
P_HID = [H(dict(B_YOU, at=[PX + 12, 0, 0])), H(dict(L_STO, at=[PX + 13, 0, 0]))]
C_REL = ([PX + 0.15, 1.5, 5.6], [PX, 1.6, -0.6], 34)

# ---------------------------------------------------------------- the cell (x = 90)
JX = 90.0
STEEL = "#8d96a3"


def cell(books=True):
    o = [box([JX, 0.0, 0.6], [14, 0.04, 9], "#4a4e57"), box([JX, 1.8, -1.3], [5.0, 3.6, 0.1], "#6d7480"),
         box([JX - 2.5, 1.8, -0.2], [0.1, 3.6, 2.3], "#646b77"), box([JX + 2.5, 1.8, -0.2], [0.1, 3.6, 2.3], "#646b77"),
         box([JX - 1.3, 0.42, -0.85], [1.7, 0.12, 0.7], "#3f7fd0"), box([JX - 1.3, 0.18, -0.85], [1.7, 0.36, 0.66], "#59606b"),
         box([JX + 1.2, 2.45, -1.24], [0.8, 0.6, 0.02], "#bfe3f2", glow=0.8)]
    for i in range(4):
        o.append(cyl([JX + 0.9 + i * 0.2, 2.45, -1.2], [0.02, 0.6], INK))
    o += [box([JX, 2.9, 0.95], [5.0, 0.12, 0.12], STEEL), box([JX, 0.06, 0.95], [5.0, 0.12, 0.12], STEEL)]
    for i in range(15):
        o.append(cyl([JX - 2.38 + i * 0.34, 1.48, 0.95], [0.035, 2.85], STEEL))
    if books:
        o += trolley(JX + 1.25, 1.9)
    return o


CELL = cell()
J_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [JX - 0.17, 0, 0.1], "yaw": 0.0, "pose": "slump"}
J_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [JX + 0.6, 0, 2.1], "yaw": -1.0, "pose": "relax"}
C_CELL = ([JX - 0.17, 1.5, 5.6], [JX - 0.17, 1.3, 0.3], 34)
C_CELLC = ([JX - 0.17, 1.5, 4.3], [JX - 0.17, 1.35, 0.1], 30)
C_CELLS = ([JX + 0.35, 1.5, 6.6], [JX + 0.25, 1.2, 1.2], 32)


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


M = "blue"
LA = [L_YOU, L_STO]
RECEIPT = {"src": "receipt.png", "chrome": "browser", "width": 900, "url": "cbsnews.com/news/plea-bargain-for-emulex-hoaxster", "source": "CBS News"}

scenes = [
    # 1 In two thousand, a student's fake press release
    sc(W(0), [W(0), W(4), W(6)], LIB, ["label:0+suit:type", "cam", "suit:type"], cam([0.35, 1.55, 5.0], [0.3, 1.25, 0], 34, push=0.8, dur=100), M, "dark", LA,
       tags=[tag("$2.2 BILLION", 84, y=560, tone="alert")]),
    # 2 wiped two point two billion dollars off a company
    sc(W(8), [W(8), W(12), W(14)], board("crash"), ["cam", "shake", "cam"], cam(*C_BRD, push=1.0, dur=90), "doom", "dark", B_HID,
       sfx=[{"name": "trombone", "beat": 1, "offset": 0.0, "gain": 0.22}]),
    # 3 in sixteen minutes.
    sc(W(17), [W(17), W(18)], board("crash"), ["cam", "label:0"], cam(*C_BRDC, push=0.4, dur=40), "doom", "dark", B_HID,
       tags=[tag("16 MINUTES", 96, y=1440, tone="alert")], sfx=[{"name": "tick", "beat": 0, "offset": 0.0, "gain": 0.3, "dur": 1.3}]),
    # 4 You're the mastermind.
    sc(W(20), [W(20), W(22)], LIB, ["suit:think", "suit:genius"], cam(*C_FACE, push=0.3, dur=40), M, "dark", [at(L_YOU, pose="think"), L_STO]),
    # 5 Your lair: a computer at your community college.
    sc(W(23), [W(23), W(26), W(29)], LIB, ["suit:proud", "suit:point", "suit:type"], cam(*C_WIDE, push=0.8, dur=90), M, "dark", LA),
    # 6 [stonks] One hour max.
    sc(W(31, plus=-0.12), [W(31, plus=-0.12), W(33, at="end", plus=0.1)], LIB, ["stonks:point+stonks:talk:0.85", "stonks:relax"],
       cam(*C_STK, push=0.15, dur=30), M, "dark", LA),
    # 7 You've bet that shares in a tech company, Emulex, will fall.
    sc(W(34), [W(34), W(37), W(42), W(44)], board("rise"), ["suit:think", "suit:point", "label:0", "suit:genius"], cam([BX - 0.45, 1.7, 7.0], [BX - 0.4, 1.85, 0], 36, push=0.7, dur=110), "night", "dark", B_A,
       tags=[tag("EMULEX", 96, y=1440)], long=True),
    # 8 They're rising.
    sc(W(45), [W(45), W(46)], board("rise"), ["suit:relax", "suit:facepalm"], cam(*C_BRDY, push=0.3, dur=35), "night", "dark", B_A,
       sfx=[{"name": "buzzer", "beat": 1, "offset": 0.35, "gain": 0.2}]),
    # 9 So you write Emulex's next press release yourself.
    sc(W(47), [W(47), W(49), W(52)], LIB, ["suit:type", "suit:type", "cam"], cam(*C_FACE, push=0.35, dur=90), M, "dark", LA),
    # 10 It says the boss has quit and the profit was really a loss.
    sc(W(55), [W(55), W(58), W(63), W(67)], REL, ["cam", "cam", "cam", "stamp"], cam(*C_REL, push=0.5, dur=110), "night", "dark", P_HID,
       stamp={"text": "FAKE", "x": 540, "y": 1050, "size": 190, "tone": "alert", "rot": -8}, long=True),
    # 11 You email it to a press release service.
    sc(W(68), [W(68), W(69), W(73)], LIB, ["suit:type", "suit:click", "suit:proud"], cam(*C_TWO, push=0.3, dur=60), M, "dark", LA,
       sfx=[{"name": "whoosh", "beat": 1, "offset": 0.1, "gain": 0.3}]),
    # 12 Your old employer. You left last week.
    sc(W(76), [W(76), W(79), W(81)], LIB, ["suit:shrug", "suit:relax", "suit:proud"], cam(*C_FACE, push=0.3, dur=70), M, "dark", LA),
    # 13 [suit] Untraceable.  (pause)
    sc(W(83, plus=-0.12), [W(83, plus=-0.12), W(83, at="end", plus=0.25)], LIB, ["suit:genius+suit:talk:0.95", "stonks:look:-40"],
       cam(*C_WIDE, push=0.5, dur=50), M, "dark", LA, sfx=[{"name": "crickets", "beat": 1, "offset": 0.0, "gain": 0.3, "dur": 0.9}]),
    # 14 News services run it.
    sc(W(84), [W(84), W(86)], board("flat"), ["cam", "cam"], cam(*C_BRD, push=0.5, dur=40), "night", "dark", B_HID),
    # 15 The shares lose more than half their value.
    sc(W(88), [W(88), W(90), W(93)], board("crash"), ["cam", "shake", "label:0"], cam(*C_BRDC, push=0.4, dur=60), "doom", "dark", B_HID,
       tags=[tag("$103 → $43", 96, y=1440, tone="alert")], sfx=[{"name": "dun", "beat": 1, "offset": 0.0, "gain": 0.28}]),
    # 16 By evening, they're back.
    sc(W(96), [W(96), W(99)], board("back"), ["cam", "cam"], cam(*C_BRD, push=0.5, dur=40), "night", "dark", B_HID,
       sfx=[{"name": "ding", "beat": 1, "offset": 0.0, "gain": 0.22}]),
    # 17 You make nearly a quarter of a million dollars.
    sc(W(100), [W(100), W(104), W(107)], LIB, ["suit:relax", "label:0+suit:cheer", "suit:proud"], cam(*C_TWO, push=0.4, dur=80), M, "dark", LA,
       tags=[tag("$241,000", 100, y=560, tone="good")], sfx=[{"name": "cash", "beat": 1, "offset": 0.0, "gain": 0.25}]),
    # 18 [suit] Flawless.
    sc(W(109, plus=-0.1), [W(109, plus=-0.1), W(109, at="end", plus=0.1)], LIB, ["suit:genius+suit:talk:0.8", "suit:proud"],
       cam(*C_FACE, push=0.15, dur=30), M, "dark", [at(L_YOU, pose="proud"), L_STO]),
    # 19 The FBI traces the email.
    sc(W(110), [W(110), W(111), W(112)], LIB_P, ["suit:proud", "mood:doom+suit:panic", "shake"], cam(*C_WIDE, push=0.9, dur=70), M, "dark",
       [at(L_YOU, pose="proud"), L_STO], sfx=[{"name": "dun", "beat": 1, "offset": 0.0, "gain": 0.3}]),
    # 20 [stonks] Computer four.  (pause)
    sc(W(115, plus=-0.12), [W(115, plus=-0.12), W(116, at="end", plus=0.2)], LIB_P, ["stonks:away+stonks:talk:1.0", "suit:facepalm"],
       cam(*C_TWO, push=0.25, dur=50), "doom", "dark", [at(L_YOU, pose="panic"), at(L_STO, yaw=0.0)]),
    # 21 Within a week, you're arrested.
    sc(W(117), [W(117), W(121)], cell(False), ["suit:slump", "stamp+shake"], cam(*C_CELL, push=0.5, dur=60), M, "dark", [J_YOU, H(J_STO)],
       stamp={"text": "ARRESTED", "x": 540, "y": 1440, "size": 130, "tone": "alert", "rot": -5}, sfx=[{"name": "slam", "beat": 0, "offset": 0.0, "gain": 0.3}]),
    # 22 The real mastermind, Mark Jakob, got forty-four months for fraud.
    {"anchor": W(122), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(122), W(125), W(128)], "long": True,
     "props": dict(RECEIPT, cam=[{"x": 0.5, "y": 0.2, "zoom": 1.0}, {"x": 0.5, "y": 0.78, "zoom": 1.1}, {"x": 0.5, "y": 0.6, "zoom": 1.1}],
                   marks=[{"beat": 0, "kind": "box", "x": 34, "y": 66, "w": 580, "h": 122},
                          {"beat": 1, "kind": "underline", "x": 40, "y": 862, "w": 540, "h": 46},
                          {"beat": 2, "kind": "underline", "x": 440, "y": 656, "w": 300, "h": 46}])},
    # 23 He gave it all back, plus a fine.
    sc(W(132), [W(132), W(135), W(139)], CELL, ["label:0+suit:slump", "suit:shrug", "suit:slump"], cam(*C_CELLC, push=0.3, dur=60), M, "dark", [J_YOU, J_STO],
       tags=[tag("44 MONTHS", 96, y=1440)]),
    # 24 [stonks] Late fees.  (pause)
    sc(W(140, plus=-0.12), [W(140, plus=-0.12), W(141, at="end", plus=0.2)], CELL, ["stonks:point+stonks:talk:0.8", "suit:facepalm"],
       cam(*C_CELLS, push=0.3, dur=50), M, "dark", [J_YOU, J_STO], sfx=[{"name": "rimshot", "beat": 1, "offset": 0.05, "gain": 0.3}]),
    # 25 Before you act on news, ask who sent it.   (held last frame)
    sc(W(142), [W(142), W(147)], LIB_E, ["stonks:relax", "label:0+stonks:shrug"], cam(*C_END, push=0.7, dur=120), M, "dark",
       [H(at(L_YOU, at=[12, 0, 0])), at(L_STO, at=[0.95, 0, 0.1], yaw=-0.2)], tags=[tag("ASK WHO SENT IT", 60, y=560)], long=True),
]

sb = {"slug": "computer-four", "format": "skit", "genre": "thriller", "bit": "library-rules", "topic_source": "plan",
      "theme": "dark", "tail": 1.7, "captionScrim": True,
      "emphasis": ["fake press release", "two point two billion", "sixteen minutes.", "mastermind.", "community college.", "One hour max.",
                   "will fall.", "rising.", "yourself.", "boss has quit", "a loss.", "old employer.", "last week.", "Untraceable.",
                   "more than half", "they're back.", "quarter of a million", "Flawless.", "FBI", "Computer four.", "arrested.",
                   "Mark Jakob,", "forty-four months", "Late fees.", "who sent it."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
