import json, math, random

EP = "episodes/2026-12-05-the-vanishing"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"
PI = math.pi
random.seed(7)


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


def H(a): return dict(a, hidden=True)
def at(a, **kw): return dict(a, **kw)


GOLD, PAPER, INK, RED = "#e3b341", "#f2efe6", "#2a2d33", "#c8102e"

# ---------------------------------------------------------------- the detective's office at night (origin)
WALLZ = -1.8


def office(seal=False, coins=True, letter=True, key=True, drip=True):
    out = [box([0, 0.0, 0.6], [10, 0.04, 10], "#2b211b"),                     # floorboards
           box([0, 2.6, WALLZ], [10, 5.2, 0.1], "#33414f")]                      # back wall, blue-grey
    # window with blinds and rain (right)
    wx, wy = 1.45, 1.85
    out += [box([wx, wy, WALLZ + 0.06], [1.15, 1.45, 0.03], "#7fa6e0", glow=0.55),
            box([wx, wy + 0.76, WALLZ + 0.08], [1.25, 0.07, 0.06], "#1d242d"), box([wx, wy - 0.76, WALLZ + 0.08], [1.25, 0.07, 0.06], "#1d242d"),
            box([wx - 0.6, wy, WALLZ + 0.08], [0.06, 1.55, 0.06], "#1d242d"), box([wx + 0.6, wy, WALLZ + 0.08], [0.06, 1.55, 0.06], "#1d242d")]
    for k in range(7):
        out.append(box([wx, wy - 0.6 + k * 0.2, WALLZ + 0.1], [1.15, 0.055, 0.02], "#161c24"))
    for _ in range(26):
        x = wx + random.uniform(-0.52, 0.52); y = wy + random.uniform(-0.62, 0.62)
        out.append(box([x, y, WALLZ + 0.115], [0.01, random.uniform(0.08, 0.2), 0.005], "#e8f4ff", glow=0.9))
    # case board (cork) with pinned papers and red string, left of centre
    bx, by = -0.35, 1.85
    out += [box([bx, by, WALLZ + 0.07], [1.5, 1.05, 0.04], "#5b4330"), box([bx, by, WALLZ + 0.095], [1.4, 0.95, 0.01], "#a27b52")]
    # the centre sheet: a silhouette with no face
    out += [box([bx, by + 0.02, WALLZ + 0.105], [0.36, 0.46, 0.006], PAPER),
            ball([bx, by + 0.1, WALLZ + 0.11], 0.07, "#7a818c"),
            ball([bx, by - 0.12, WALLZ + 0.1], 0.12, "#7a818c"),
            box([bx, by - 0.215, WALLZ + 0.17], [0.36, 0.05, 0.12], "#a27b52"),
            ball([bx, by + 0.23, WALLZ + 0.12], 0.018, RED)]
    papers = [(-0.52, 0.28, 0.24, 0.3), (0.48, 0.25, 0.26, 0.22), (-0.5, -0.27, 0.26, 0.24), (0.47, -0.26, 0.28, 0.3)]
    for dx, dy, w, h in papers:
        out.append(box([bx + dx, by + dy, WALLZ + 0.105], [w, h, 0.006], PAPER))
        for j in range(3):   # typed lines
            out.append(box([bx + dx, by + dy + h / 2 - 0.07 - j * 0.05, WALLZ + 0.11], [w * 0.7, 0.012, 0.004], "#8a8f99"))
        out.append(ball([bx + dx, by + dy + h / 2 - 0.02, WALLZ + 0.12], 0.016, RED))
        # red string from this note to the centre sheet
        sx, sy = bx + dx * 0.5, by + dy * 0.5 + 0.05
        ang = math.degrees(math.atan2(dy - 0.18, dx))
        ln = math.hypot(dx, dy - 0.18)
        out.append(box([sx, sy + 0.05, WALLZ + 0.125], [ln * 0.9, 0.008, 0.004], RED, rot=[0, 0, ang]))
    # desk (left front), banker's lamp, papers
    dx0, dz0 = -1.0, -0.55
    out += [box([dx0, 0.39, dz0], [1.4, 0.78, 0.7], "#4a2f1f"), box([dx0, 0.8, dz0], [1.52, 0.05, 0.8], "#61402a"),
            cyl([dx0 - 0.5, 0.845, dz0 - 0.2], [0.09, 0.04], "#b08a3c"), box([dx0 - 0.5, 0.98, dz0 - 0.2], [0.025, 0.25, 0.025], "#b08a3c"),
            box([dx0 - 0.45, 1.13, dz0 - 0.15], [0.34, 0.09, 0.16], "#1f7a4d", glow=0.45),
            box([dx0 - 0.3, 0.826, dz0 + 0.02], [0.75, 0.004, 0.5], "#f6dc94", glow=0.25)]
    if coins:   # the coin stacks under the lamp
        for i, h in enumerate([0.16, 0.24, 0.12, 0.2, 0.28]):
            out.append(cyl([dx0 - 0.15 + i * 0.11, 0.825 + h / 2, dz0 - 0.12 + (i % 2) * 0.09], [0.045, h], GOLD, glow=0.25))
    if letter:  # a letter (the email, printed) and, later, its seal
        out += [box([dx0 + 0.42, 0.83, dz0 + 0.12], [0.3, 0.006, 0.36], PAPER, rot=[0, -12, 0])]
        for j in range(5):
            out.append(box([dx0 + 0.42 - 0.01 * j, 0.836, dz0 + 0.0 + j * 0.05], [0.2, 0.004, 0.012], "#7c818b", rot=[0, -12, 0]))
        if seal:
            out += [cyl([dx0 + 0.45, 0.845, dz0 + 0.24], [0.055, 0.025], RED, glow=0.6), cyl([dx0 + 0.45, 0.86, dz0 + 0.24], [0.035, 0.01], "#ff4d5e", glow=0.8)]
    if key:     # the gold key: a ring and a shaft with two teeth
        kx, kz = dx0 + 0.05, dz0 + 0.25
        out += [cyl([kx, 0.84, kz], [0.045, 0.02], GOLD, glow=0.5), cyl([kx, 0.845, kz], [0.022, 0.025], "#61402a"),
                box([kx + 0.13, 0.84, kz], [0.2, 0.02, 0.025], GOLD, glow=0.5),
                box([kx + 0.2, 0.84, kz + 0.03], [0.025, 0.02, 0.05], GOLD, glow=0.5), box([kx + 0.15, 0.84, kz + 0.025], [0.025, 0.02, 0.04], GOLD, glow=0.5)]
    if drip:    # a leak: a tin bucket on the desk and drops falling into it
        out += [cyl([dx0 + 0.55, 0.92, dz0 - 0.2], [0.1, 0.18], "#7b8794"), cyl([dx0 + 0.55, 1.01, dz0 - 0.2], [0.085, 0.01], "#a9c9e6", glow=0.4)]
        for y in [1.35, 1.75, 2.2, 2.7]:
            out.append(ball([dx0 + 0.55, y, dz0 - 0.2], 0.022, "#cfe9ff", glow=1))
        out.append(box([dx0 + 0.55, 3.3, dz0 - 0.2], [0.3, 0.02, 0.3], "#1f2830"))   # stain on the ceiling line
    # coat stand with a hat (right front)
    out += [cyl([2.1, 0.9, -0.9], [0.03, 1.8], "#2a1e17"), cyl([2.1, 0.03, -0.9], [0.22, 0.04], "#2a1e17"),
            cyl([2.1, 1.82, -0.9], [0.2, 0.02], "#3a3a40"), cyl([2.1, 1.89, -0.9], [0.12, 0.13], "#3a3a40"), cyl([2.1, 1.85, -0.9], [0.125, 0.03], "#7a2a2a")]
    return out


OFF = office()
OFF_SEAL = office(seal=True)

O_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [0.35, 0, -0.45], "yaw": -0.35, "pose": "think"}
O_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [1.25, 0, 0.35], "yaw": -0.7, "pose": "relax"}

C_OWIDE = ([0.4, 1.5, 4.8], [0.0, 1.35, -0.9], 40)
C_COINS = ([-0.55, 1.45, 1.05], [-1.05, 0.95, -0.6], 34)
C_SUITW = ([0.55, 1.45, 2.3], [0.3, 1.38, -0.45], 30)
C_WIN = ([1.1, 1.7, 1.2], [1.45, 1.85, -1.8], 32)
C_BUCKET = ([0.0, 1.35, 1.4], [-0.45, 1.25, -0.65], 46)
C_BOARD = ([-0.35, 1.88, 0.5], [-0.35, 1.85, -1.75], 30)
C_BOARDS = ([0.9, 1.6, 1.6], [-0.2, 1.65, -1.2], 36)
C_TWO = ([0.5, 1.4, 4.0], [0.75, 1.15, -0.1], 38)
C_LETTER = ([-0.45, 1.3, 0.35], [-0.6, 0.84, -0.4], 28)
C_SUITF = ([0.6, 1.58, 1.9], [0.35, 1.52, -0.45], 28)

# ---------------------------------------------------------------- the line-up room (x = 20): bright, harsh, three spots
LX = 20.0
SPOTS = [LX - 1.15, LX, LX + 1.15]


def lineup(man=True):
    out = [box([LX, 0.0, 0.6], [12, 0.04, 10], "#b9bec6"), box([LX, 2.6, -1.3], [12, 5.2, 0.1], "#e4e6ea")]
    for k, h in enumerate([0.9, 1.2, 1.5, 1.8, 2.1]):     # height lines
        out.append(box([LX, h, -1.24], [4.2, 0.018 if k % 2 else 0.03, 0.01], "#30343b"))
        out.append(box([LX - 2.0, h, -1.235], [0.18, 0.05, 0.01], "#30343b"))
    for i, sx in enumerate(SPOTS):   # a lit square on the floor and a number plate on the wall (1, 2, 3 bars)
        out.append(box([sx, 0.024, -0.45], [0.7, 0.006, 0.7], "#fff1b8", glow=0.25))
        out.append(box([sx, 2.45, -1.23], [0.36, 0.26, 0.01], "#15171c"))
        for j in range(i + 1):
            out.append(box([sx - 0.06 * i + 0.12 * j, 2.45, -1.22], [0.04, 0.16, 0.01], "#ffffff", glow=0.3))
        out.append(box([sx, 3.2, -0.45], [0.5, 0.05, 0.5], "#ffffff", glow=0.9))   # ceiling light
    # spot 1: a stool and a free lunch (paper bag + a drink)
    s1 = SPOTS[0]
    out += [cyl([s1, 0.25, -0.45], [0.2, 0.5], "#6b7380"), cyl([s1, 0.51, -0.45], [0.23, 0.03], "#4b525d"),
            box([s1 - 0.05, 0.65, -0.45], [0.18, 0.24, 0.12], "#c89a5c"), box([s1 - 0.05, 0.775, -0.45], [0.18, 0.02, 0.12], "#a77d45"),
            cyl([s1 + 0.12, 0.62, -0.4], [0.045, 0.2], "#d7263d"), cyl([s1 + 0.12, 0.725, -0.4], [0.048, 0.015], "#ffffff"),
            cyl([s1 + 0.14, 0.8, -0.4], [0.006, 0.16], "#ffffff", rot=[0, 0, 12])]
    # spot 1: a cardboard cut-out of a man with no face, behind the stool (the magazine's man; no likeness)
    if man:
        out += [box([s1, 0.86, -0.95], [0.46, 1.1, 0.03], "#8a8f98"), ball([s1, 1.56, -0.95], 0.14, "#8a8f98"),
                box([s1, 1.2, -0.92], [0.3, 0.02, 0.02], "#6d7280"), box([s1, 0.6, -1.08], [0.04, 1.1, 0.04], "#b08a5a", rot=[-14, 0, 0])]
    # a side table with a magazine propped on it (generic cover, no masthead text)
    mx, mz = LX - 2.05, 0.25
    out += [box([mx, 0.35, mz], [0.5, 0.7, 0.4], "#4b525d"),
            box([mx, 0.93, mz - 0.05], [0.34, 0.46, 0.02], "#f4f1ea", rot=[-14, 0, 0]),
            box([mx, 1.11, mz - 0.005], [0.34, 0.09, 0.025], "#d01f2e", rot=[-14, 0, 0]),
            ball([mx, 0.97, mz - 0.03], 0.055, "#6b717c"), ball([mx, 0.84, mz - 0.06], 0.085, "#6b717c"),
            box([mx, 0.75, mz + 0.0], [0.26, 0.025, 0.03], "#22252b", rot=[-14, 0, 0])]
    # spot 3: a lectern with a microphone (a man announcing it's him)
    s3 = SPOTS[2]
    out += [box([s3, 0.55, -0.25], [0.55, 1.1, 0.38], "#2d3240"), box([s3, 1.12, -0.28], [0.62, 0.05, 0.45], "#3e4556", rot=[-12, 0, 0]),
            cyl([s3 + 0.12, 1.28, -0.22], [0.008, 0.3], "#20232a", rot=[-20, 0, 0]), ball([s3 + 0.12, 1.43, -0.17], 0.035, "#20232a")]
    return out


LINE = lineup()
LINE_E = lineup(man=False)
C_MAG = ([LX - 1.7, 1.25, 2.3], [LX - 2.05, 0.8, 0.2], 30)
C_MAN = ([SPOTS[0] + 0.35, 1.3, 3.1], [SPOTS[0], 1.1, -0.7], 34)
L_STO2 = {"id": "stonks", "model": STK, "tall": 1.6, "at": [SPOTS[1], 0, -0.45], "yaw": 0, "pose": "relax"}
L_STO3 = {"id": "stonks", "model": STK, "tall": 1.6, "at": [SPOTS[2], 0, -0.72], "yaw": 0, "pose": "relax"}
L_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [LX + 2.2, 0, 1.2], "yaw": -1.2, "pose": "relax"}

C_LWIDE = ([LX, 1.45, 5.4], [LX, 1.25, -0.8], 42)
C_LUNCH = ([SPOTS[0] + 0.15, 1.0, 1.4], [SPOTS[0], 0.68, -0.45], 30)
C_STO2 = ([SPOTS[1] + 0.2, 1.4, 3.0], [SPOTS[1], 1.15, -0.45], 32)
C_POD = ([SPOTS[2] - 0.3, 1.35, 2.6], [SPOTS[2], 1.15, -0.4], 30)
C_STO2F = ([SPOTS[1] + 0.1, 1.45, 1.9], [SPOTS[1], 1.38, -0.45], 28)

# ---------------------------------------------------------------- the street at night (x = 40): lamp post and rain
TX = 40.0


def street():
    out = [box([TX, 0.0, 0.0], [14, 0.04, 14], "#1a1e25")]
    for x, w, h in [(-2.6, 1.6, 4.2), (-0.8, 1.7, 5.2), (1.2, 1.9, 3.8), (3.0, 1.4, 4.8)]:   # buildings across the road
        out.append(box([TX + x, h / 2, -4.0], [w, h, 1.2], "#252b36"))
        for r in range(2):
            for c in range(2):
                lit = (r + c + int(x)) % 3 == 0
                out.append(box([TX + x - 0.35 + c * 0.7, 1.0 + r * 1.1, -3.39], [0.34, 0.5, 0.02], "#ffcf7a" if lit else "#3a4353", glow=0.7 if lit else None))
    out += [box([TX, 0.06, -1.6], [14, 0.12, 0.5], "#30353f")]   # kerb
    lx = TX + 0.95
    out += [cyl([lx, 1.3, -0.9], [0.05, 2.6], "#2b2f37"), box([lx - 0.15, 2.6, -0.9], [0.4, 0.05, 0.08], "#2b2f37"),
            ball([lx - 0.3, 2.5, -0.9], 0.13, "#ffe1a0", glow=1), box([lx - 0.3, 0.025, -0.6], [1.2, 0.005, 1.2], "#5d5a4a", glow=0.2)]
    for x, z, w in [(-0.6, 0.6, 0.9), (0.4, 1.3, 0.6), (-1.4, -0.4, 0.7)]:   # puddles
        out.append(box([TX + x, 0.026, z], [w, 0.004, w * 0.5], "#4b6a9a", glow=0.25))
    for _ in range(70):   # rain
        out.append(box([TX + random.uniform(-2.0, 2.2), random.uniform(0.2, 3.4), random.uniform(-1.4, 2.0)], [0.008, random.uniform(0.15, 0.3), 0.008],
                       "#cfe4ff", glow=0.7))
    return out


STREET = street()
T_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [TX - 0.15, 0, -0.5], "yaw": 0.25, "pose": "think"}
T_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [TX + 0.6, 0, -0.35], "yaw": -0.35, "pose": "relax"}
C_TWIDE = ([TX + 0.3, 1.5, 4.6], [TX + 0.2, 1.3, -0.8], 40)
C_TCLOSE = ([TX + 0.3, 1.5, 3.6], [TX + 0.25, 1.3, -0.4], 32)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, tags=None, sfx=None, long=False, transition="cut", backdrop="wall"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


N = "night"
scenes = [
    # 1 Bitcoin's inventor vanished in twenty eleven,   (the office at night; the empty case board)
    sc(W(0), [W(0), W(2)], OFF, ["label:0", "cam"], cam(*C_OWIDE, push=1.0, dur=80), N, "dark", [O_YOU, H(O_STO)],
       tags=[tag("≈1M BTC", 96, y=1470, tone="warm")]),
    # 2 leaving about a million coins thought to be his.
    sc(W(6), [W(6), W(9)], OFF, ["cam", "cam"], cam(*C_COINS, push=0.35, dur=80), N, "dark", [H(O_YOU), H(O_STO)]),
    # 3 You're the detective.
    sc(W(15), [W(15), W(17)], OFF, ["suit:think", "suit:look:-20"], cam(*C_SUITW, push=0.3, dur=40), N, "dark", [O_YOU, H(O_STO)]),
    # 4 It's raining.
    sc(W(18), [W(18)], OFF, ["cam"], cam(*C_WIN, push=0.3, dur=30), N, "dark", [H(O_YOU), H(O_STO)]),
    # 5 Mostly on your desk.
    sc(W(20), [W(20), W(23)], OFF, ["cam", "cam"], cam(*C_BUCKET, push=0.3, dur=45), N, "dark", [H(O_YOU), H(O_STO)]),
    # 6 Satoshi Nakamoto. No face.
    sc(W(24), [W(24), W(26)], OFF, ["label:0", "cam"], cam(*C_BOARD, push=0.5, dur=75), N, "dark", [H(O_YOU), H(O_STO)],
       tags=[tag("SATOSHI NAKAMOTO", 60, y=1470)]),
    # 7 Just a name on a forum.
    sc(W(28), [W(28), W(31)], OFF, ["suit:point", "cam"], cam(*C_BOARDS, push=0.3, dur=50), N, "dark", [at(O_YOU, at=[0.3, 0, -0.95], yaw=-2.6, pose="relax"), H(O_STO)]),
    # 8 [stonks] It's me.
    sc(W(34), [W(34), W(35, at="end", plus=0.05)], OFF, ["stonks:in+stonks:wave+stonks:talk:0.7", "stonks:proud"], cam(*C_TWO, push=0.2, dur=30), N, "dark",
       [at(O_YOU, at=[0.3, 0, -0.95], yaw=-2.6, pose="think"), at(O_STO, hidden=True)]),
    # 9 You ignore him.
    sc(W(36), [W(36), W(37)], OFF, ["suit:look:0", "stonks:wave"], cam([0.9, 1.45, 2.8], [0.6, 1.3, -0.5], 34, push=0.25, dur=40), N, "dark",
       [at(O_YOU, at=[0.3, 0, -0.95], yaw=-2.6, pose="think"), at(O_STO, pose="wave")]),
    # 10 His last email says: I've moved on to other things.
    sc(W(39), [W(39), W(41), W(44)], OFF, ["cam", "label:0", "cam"], cam(*C_LETTER, push=0.35, dur=100), N, "dark", [H(O_YOU), H(O_STO)],
       tags=[tag("23 APR 2011", 80, y=1470)], transition="whip"),
    # 11 [suit] What things?
    sc(W(49), [W(49), W(50, at="end", plus=0.05)], OFF, ["suit:shrug+suit:talk:0.9", "suit:look:-15"], cam(*C_SUITF, push=0.15, dur=30), N, "dark",
       [at(O_YOU, pose="shrug"), H(O_STO)]),
    # 12 He never said.  (pause)
    sc(W(51), [W(51), W(53, at="end", plus=0.1)], OFF, ["cam", "cam"], cam(*C_BOARD, push=0.6, dur=60), N, "dark", [H(O_YOU), H(O_STO)],
       sfx=[{"name": "crickets", "beat": 1, "gain": 0.35, "dur": 1.0}]),
    # 13a Twenty fourteen.   (the empty line-up)
    sc(W(54), [W(54)], LINE_E, ["label:0"], cam(*C_LWIDE, push=0.6, dur=40), "day", "light", [H(L_YOU), H(L_STO2)],
       tags=[tag("2014", 110, y=1470)], transition="whip"),
    # 13b A magazine finds
    sc(W(56), [W(56), W(58)], LINE_E, ["cam", "cam"], cam(*C_MAG, push=0.3, dur=40), "day", "light", [H(L_YOU), H(L_STO2)]),
    # 13c a real man named Satoshi Nakamoto.   (a cut-out in spot 1: no face, no likeness)
    sc(W(59), [W(59), W(63)], LINE, ["cam", "label:0"], cam(*C_MAN, push=0.4, dur=75), "day", "light", [H(L_YOU), H(L_STO2)],
       tags=[tag("SATOSHI NAKAMOTO", 60, y=1470)], sfx=[{"name": "pop", "beat": 0, "gain": 0.3}]),
    # 14 He says he'd never heard of bitcoin. He'd like a free lunch.
    sc(W(65), [W(65), W(72)], LINE, ["cam", "cam"], cam(*C_LUNCH, push=0.4, dur=100), "day", "light", [H(L_YOU), H(L_STO2)]),
    # 15 [stonks] Me too.
    sc(W(77), [W(77), W(78, at="end", plus=0.05)], LINE, ["stonks:in+stonks:wave+stonks:talk:0.6", "stonks:relax"], cam(*C_STO2, push=0.2, dur=25), "day", "light",
       [H(L_YOU), H(L_STO2)]),
    # 16 Twenty sixteen. Another man says he's Satoshi.
    sc(W(79), [W(79), W(82)], LINE, ["label:0", "cam"], cam(*C_POD, push=0.4, dur=90), "day", "light", [H(L_YOU), H(L_STO3)],
       tags=[tag("2016", 110, y=1470)]),
    # 17 [stonks] Also me.
    sc(W(86), [W(86), W(87, at="end", plus=0.05)], LINE, ["stonks:in+stonks:point+stonks:talk:0.7", "stonks:proud"], cam(*C_POD, push=0.15, dur=25), "day", "light",
       [H(L_YOU), H(L_STO3)]),
    # 18a Twenty twenty-four: a London judge rules he isn't.   (the court's own declarations)
    {"anchor": W(88), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(88), W(91), W(94)],
     "props": {"src": "judgment-p7c.png", "url": "caselaw.nationalarchives.gov.uk/ewhc/ch/2024/1198", "chrome": "browser",
               "source": "High Court, London · COPA v Wright, 2024",
               "cam": [{"x": 0.5, "y": 0.45, "zoom": 1.0}, {"x": 0.5, "y": 0.55, "zoom": 1.04}, {"x": 0.5, "y": 0.62, "zoom": 1.08}],
               "marks": [{"beat": 2, "kind": "box", "x": 40, "y": 222, "w": 1090, "h": 262}]}},
    # 18b His proof? Forged.
    {"anchor": W(96), "component": "Shot", "theme": "light", "transition": "cut", "beats": [W(96), W(98)],
     "props": {"src": "judgment-p2n.png", "url": "caselaw.nationalarchives.gov.uk/ewhc/ch/2024/1198", "chrome": "browser",
               "source": "High Court, London · COPA v Wright, 2024",
               "cam": [{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.42, "y": 0.68, "zoom": 1.3}],
               "marks": [{"beat": 1, "kind": "box", "x": 130, "y": 546, "w": 600, "h": 66}]},
     "sfx": [{"name": "dun", "beat": 1, "offset": 0.55, "gain": 0.35}]},
    # 19 [stonks] Different me.   (alone in the line-up, on spot 2)
    sc(W(99, plus=-0.55), [W(99, plus=-0.55), W(99), W(100, at="end", plus=0.05)], LINE, ["cam", "stonks:talk:0.8", "stonks:proud"],
       cam(*C_STO2F, push=0.15, dur=40), "day", "light", [H(L_YOU), at(L_STO2, pose="relax")], transition="whip"),
    # 20 The real Satoshi could prove it tonight.   (back in the office: the coins and the key)
    sc(W(101), [W(101), W(105)], OFF, ["cam", "cam"], cam([-0.6, 1.4, 0.9], [-0.95, 0.86, -0.45], 32, push=0.4, dur=70), N, "dark", [H(O_YOU), H(O_STO)], transition="whip"),
    # 21 The secret code to his coins
    sc(W(108), [W(108), W(110)], OFF, ["cam", "cam"], cam([-0.75, 1.15, 0.45], [-0.9, 0.84, -0.35], 26, push=0.25, dur=60), N, "dark", [H(O_YOU), H(O_STO)]),
    # 22 can sign a message.   (the letter, sealed)
    sc(W(114), [W(114), W(115)], OFF_SEAL, ["cam", "cam"], cam(*C_LETTER, push=0.3, dur=40), N, "dark", [H(O_YOU), H(O_STO)],
       sfx=[{"name": "ding", "beat": 1, "offset": 0.3, "gain": 0.3}]),
    # 23 Nobody else can.   (Stonks tries the key; nothing)
    sc(W(118), [W(118), W(120)], OFF, ["stonks:think", "stonks:shrug"], cam([-0.15, 1.55, 2.9], [-0.55, 1.25, -0.4], 36, push=0.2, dur=40), N, "dark",
       [H(O_YOU), at(O_STO, at=[-0.45, 0, 0.15], yaw=-1.1, pose="think")]),
    # 24 Case still open. Still raining.   (the street)
    sc(W(121), [W(121), W(124)], STREET, ["suit:think", "cam"], cam(*C_TWIDE, push=0.6, dur=70), N, "dark", [T_YOU, T_STO], backdrop="sky", transition="whip"),
    # 25 Anyone can claim a name. Ask for proof, not a story.   (held last frame)
    sc(W(126), [W(126), W(131)], STREET, ["stonks:look:-30", "label:0"], cam(*C_TCLOSE, push=0.35, dur=140), N, "dark", [at(T_YOU, pose="relax"), T_STO],
       backdrop="sky", tags=[tag("ASK FOR PROOF", 72, y=1470, tone="good")], long=True),
]

sb = {"slug": "the-vanishing", "format": "skit", "genre": "noir", "bit": "false-confession", "topic_source": "plan",
      "theme": "dark", "tail": 0.9,
      "emphasis": ["vanished", "a million coins", "the detective.", "Mostly on your desk.", "No face.", "It's me.", "ignore him.",
                   "moved on to other things.", "What things?", "never said.", "free lunch.", "Me too.", "Also me.", "he isn't.", "Forged.",
                   "Different me.", "prove it tonight.", "sign a message.", "Nobody else can.", "Still raining.", "proof, not a story."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes if s["component"] == "Actor3D"), "solids")
