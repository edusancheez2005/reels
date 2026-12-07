import json, random

EP = "episodes/2026-12-07-double-it"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"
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


def cone(at, r, h, color, rot=None, glow=None):
    d = {"shape": "cone", "at": at, "size": [r, h], "color": color}
    if rot: d["rot"] = rot
    if glow: d["glow"] = glow
    return d


def H(a): return dict(a, hidden=True)
def at(a, **kw): return dict(a, **kw)


GOLD, PINK, CYAN, RED = "#e3b341", "#ff7eb6", "#39e6ff", "#ff3a4c"

# ---------------------------------------------------------------- the TV screen on the back wall
SZ = -2.62            # screen surface z
SX, SY, SW, SH = 0.0, 2.35, 3.2, 1.8


def qr(cx, cy, z, s):
    out = [box([cx, cy, z], [s, s, 0.01], "#ffffff", glow=0.9)]
    n = 7; c = s * 0.86 / n
    rnd = random.Random(3)
    for r in range(n):
        for k in range(n):
            corner = (r < 2 and k < 2) or (r < 2 and k > 4) or (r > 4 and k < 2)
            if corner or rnd.random() < 0.45:
                out.append(box([cx - s * 0.43 + (k + 0.5) * c, cy + s * 0.43 - (r + 0.5) * c, z + 0.008], [c * 0.96, c * 0.96, 0.006], "#111111"))
    return out


def head(cx, cy, z, fake=False, scale=1.0):
    col = CYAN if fake else "#9aa3b2"
    g = 0.9 if fake else 0.35
    out = [box([cx, cy - 0.52 * scale, z], [0.95 * scale, 0.42 * scale, 0.02], "#2b3446" if not fake else "#1a6b80", glow=0.3 if not fake else 0.6),  # shoulders / suit
           ball([cx, cy, z + 0.02], 0.3 * scale, col, glow=g),
           box([cx, cy - 0.3 * scale, z + 0.01], [0.16 * scale, 0.14 * scale, 0.02], col, glow=g)]                                    # neck
    if fake:   # glitch bars across the face
        for dy, w, c in [(0.12, 0.8, PINK), (-0.05, 0.6, "#ffffff"), (-0.18, 0.95, PINK), (0.24, 0.5, CYAN)]:
            out.append(box([cx + 0.06, cy + dy * scale, z + 0.33 * scale], [w * scale, 0.035 * scale, 0.01], c, glow=1))
    return out


def screen(kind):
    z = SZ + 0.04
    out = [box([SX, SY, SZ - 0.03], [SW + 0.2, SH + 0.2, 0.06], "#0c0f14")]               # frame
    if kind == "off":
        out.append(box([SX, SY, z - 0.01], [SW, SH, 0.01], "#11161d"))
        return out
    if kind == "static":
        out.append(box([SX, SY, z - 0.01], [SW, SH, 0.01], "#2a2d33", glow=0.4))
        rnd = random.Random(9)
        for _ in range(70):
            g = rnd.choice(["#d8d8d8", "#8a8a8a", "#ffffff", "#4a4a4a"])
            out.append(box([SX + rnd.uniform(-1.5, 1.5), SY + rnd.uniform(-0.82, 0.82), z], [rnd.uniform(0.05, 0.4), 0.03, 0.006], g, glow=0.8))
        out.append(box([SX, SY - 0.55, z + 0.01], [SW * 0.8, 0.16, 0.01], RED, glow=1))
        return out
    out.append(box([SX, SY, z - 0.01], [SW, SH, 0.01], "#14306b", glow=0.55))
    out += head(SX - 0.75, SY + 0.12, z, fake=(kind == "fake"))
    out += qr(SX + 0.85, SY + 0.05, z, 0.95)
    # LIVE badge, top left
    out += [box([SX - 1.22, SY + 0.72, z], [0.5, 0.18, 0.01], RED, glow=1), ball([SX - 1.38, SY + 0.72, z + 0.02], 0.035, "#ffffff", glow=1)]
    # "x2" bar under the QR: two gold coins
    out += [cyl([SX + 0.65, SY - 0.6, z + 0.02], [0.11, 0.03], GOLD, rot=[90, 0, 0], glow=0.8),
            cyl([SX + 1.05, SY - 0.6, z + 0.02], [0.11, 0.03], GOLD, rot=[90, 0, 0], glow=0.8)]
    if kind == "timer":
        out += [box([SX, SY + 0.97, z + 0.01], [SW * 0.95, 0.16, 0.01], "#3a1018"),
                box([SX - SW * 0.95 * 0.38, SY + 0.97, z + 0.015], [SW * 0.95 * 0.24, 0.16, 0.01], RED, glow=1),
                cyl([SX - 1.25, SY + 0.35, z + 0.02], [0.2, 0.02], "#ffffff", rot=[90, 0, 0], glow=0.9),
                box([SX - 1.25, SY + 0.42, z + 0.04], [0.025, 0.15, 0.01], RED, glow=1), box([SX - 1.2, SY + 0.35, z + 0.04], [0.1, 0.025, 0.01], "#222222")]
    return out


def stage(scr="live", coins=1, piggy=False, ice=False, robot=True, bonus=False):
    out = [box([0, 0.0, 0.5], [14, 0.04, 10], "#163640"),                      # floor
           box([0, 2.8, -2.8], [14, 5.6, 0.1], "#1f5260"),                      # back wall
           cyl([0, 0.03, 0.0], [2.7, 0.05], "#e9d9a8", glow=0.12),               # stage disc
           cyl([0, 0.06, 0.0], [2.2, 0.03], "#f4ead0", glow=0.15)]
    # wall stripes behind the screen
    for i, x in enumerate([-3.4, -2.6, 2.6, 3.4]):
        out.append(box([x, 2.6, -2.72], [0.3, 4.8, 0.04], PINK if i % 2 == 0 else "#ffd25e", glow=0.5))
    out += screen(scr)
    # marquee bulbs round the screen
    bw, bh = SW + 0.45, SH + 0.45
    n = 14
    for i in range(n + 1):
        x = -bw / 2 + bw * i / n
        out += [ball([x, SY + bh / 2, SZ + 0.05], 0.045, "#ffe9a8", glow=1), ball([x, SY - bh / 2, SZ + 0.05], 0.045, "#ffe9a8", glow=1)]
    for i in range(1, 8):
        y = SY - bh / 2 + bh * i / 8
        out += [ball([-bw / 2, y, SZ + 0.05], 0.045, "#ffe9a8", glow=1), ball([bw / 2, y, SZ + 0.05], 0.045, "#ffe9a8", glow=1)]
    # contestant podium (Stonks, right)
    px, pz = 0.55, 0.3
    out += [box([px, 0.47, pz], [0.66, 0.94, 0.42], "#f2f2f5"), box([px, 0.97, pz], [0.76, 0.06, 0.55], PINK),
            box([px, 0.5, pz + 0.215], [0.6, 0.22, 0.01], PINK if not bonus else "#ffd25e", glow=0.9),
            cyl([px + 0.3, 1.03, pz + 0.12], [0.07, 0.05], RED, glow=0.6)]                     # buzzer
    if coins:
        for i, h in enumerate([0.16, 0.24, 0.12, 0.2]):
            out.append(cyl([px - 0.3 + i * 0.09, 1.0 + h / 2, pz + 0.02], [0.04, h], GOLD, glow=0.35))
    if piggy:
        gx, gy, gz = px + 0.08, 1.12, pz + 0.04
        out += [ball([gx, gy, gz], 0.12, "#ff9cc4"), ball([gx + 0.11, gy + 0.03, gz], 0.075, "#ff9cc4"),
                cyl([gx + 0.18, gy + 0.03, gz], [0.035, 0.04], "#f07aa8", rot=[0, 0, 90]),
                cone([gx + 0.1, gy + 0.12, gz + 0.03], 0.025, 0.06, "#f07aa8"), cone([gx + 0.1, gy + 0.12, gz - 0.03], 0.025, 0.06, "#f07aa8"),
                box([gx - 0.02, gy + 0.115, gz], [0.06, 0.008, 0.02], "#5a2a3a")]
        for dx in (-0.06, 0.07):
            for dz in (-0.05, 0.05):
                out.append(cyl([gx + dx, 1.03, gz + dz], [0.02, 0.06], "#f07aa8"))
    if ice:
        out += [box([px - 0.1, 1.15, pz + 0.02], [0.62, 0.32, 0.3], "#bfefff", glow=0.55),
                box([px - 0.1, 1.315, pz + 0.02], [0.64, 0.02, 0.32], "#ffffff", glow=0.9),
                box([px - 0.41, 1.15, pz + 0.175], [0.02, 0.32, 0.02], "#ffffff", glow=0.9)]
    # quizmaster podium (the robot, left)
    if robot:
        qx, qz = -0.55, 0.3
        out += [box([qx, 0.47, qz], [0.66, 0.94, 0.42], "#e8f4f8"), box([qx, 0.97, qz], [0.76, 0.06, 0.55], CYAN),
                box([qx, 0.5, qz + 0.215], [0.6, 0.22, 0.01], CYAN, glow=0.9),
                box([qx - 0.12, 1.06, qz + 0.05], [0.22, 0.12, 0.01], "#ffffff", rot=[-60, 0, 0])]      # question cards
    # spotlights hanging over the stage
    for x in (-2.2, 2.2):
        out += [cyl([x, 4.6, 0.4], [0.03, 0.8], "#222222"), cone([x, 4.1, 0.4], 0.22, 0.35, "#333a44", rot=[180, 0, 0]),
                ball([x, 3.95, 0.4], 0.1, "#fff4c8", glow=1)]
    return out


S_LIVE = stage("live")
S_FAKE = stage("fake")
S_COINS2 = stage("live", piggy=True)
S_ICE = stage("live", piggy=True, ice=True, bonus=True)
S_TIMER = stage("timer", piggy=True, ice=True, bonus=True)
S_STATIC = stage("static", piggy=True, ice=True, bonus=True)
S_HOME = stage("off", piggy=True)

STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.55, 0, -0.12], "yaw": -0.25, "pose": "relax"}
SUIT = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.55, 0, -0.12], "yaw": 0.3, "pose": "relax"}
SUIT_OFF = dict(SUIT, hidden=True)

C_WIDE = ([0.2, 1.9, 6.4], [0.05, 1.75, -1.0], 44)
C_SCREEN = ([0.0, 2.6, 4.0], [0.0, 2.35, SZ], 52)
C_FACE = ([-0.45, 2.4, 1.3], [-0.5, 2.35, SZ], 46)
C_QR = ([0.85, 2.35, -0.35], [0.85, 2.3, SZ], 50)
C_POD = ([0.55, 1.6, 2.5], [0.48, 1.1, 0.3], 44)
C_STOW = ([0.62, 1.45, 2.9], [0.55, 1.3, -0.12], 30)
C_STOF = ([0.45, 1.5, 1.9], [0.55, 1.42, -0.12], 30)
C_SUITF = ([-0.4, 1.6, 2.2], [-0.55, 1.52, -0.12], 30)
C_TWO = ([0.0, 1.45, 5.0], [0.0, 1.25, 0.0], 36)
C_TWO_R = ([1.3, 1.5, 4.6], [-0.05, 1.3, -0.1], 36)
C_BACK = ([1.4, 1.8, 1.6], [-0.2, 2.2, SZ], 48)       # from beside Stonks to the screen


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, tags=None, sfx=None, long=False, transition="cut", stamp=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": "wall", "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


T, P = "teal", "pink"
L = "light"
scenes = [
    # 1 A fake livestream promised to double people's crypto.   (the studio, the screen live, Stonks at the podium)
    sc(W(0), [W(0), W(5)], S_LIVE, ["label:0", "stonks:scroll"], cam(*C_WIDE, push=1.1, dur=90), T, L, [STO, SUIT_OFF],
       tags=[tag("$4.7M", 110, y=1470, tone="warm")]),
    # 2 One crypto app blocked four point seven million dollars of it.   (the coins on the podium, iced over)
    sc(W(8), [W(8), W(11), W(12)], S_ICE, ["cam", "cam", "label:0"], cam(*C_POD, push=0.3, dur=60), T, L, [at(STO, pose="scroll"), SUIT_OFF],
       tags=[tag("$4.7M BLOCKED", 72, y=1470, tone="warm")],
       sfx=[{"name": "whoosh", "beat": 1, "gain": 0.3}]),
    # 3 Welcome to Double It.
    sc(W(19), [W(19), W(21)], S_LIVE, ["stonks:wave", "cam"], cam(*C_STOW, push=0.4, dur=50), T, L, [STO, SUIT_OFF], transition="whip",
       sfx=[{"name": "ding", "beat": 1, "offset": 0.5, "gain": 0.35}]),
    # 4 Tonight's host: a famous tech boss.   (the face on the screen)
    sc(W(23), [W(23), W(26)], S_LIVE, ["cam", "cam"], cam(*C_FACE, push=0.35, dur=60), T, L, [STO, SUIT_OFF]),
    # 5 Well, a computer-made copy of his face.   (it glitches)
    sc(W(29), [W(29), W(31)], S_FAKE, ["cam", "cam"], cam(*C_FACE, push=0.6, dur=50), T, L, [STO, SUIT_OFF],
       sfx=[{"name": "scratch", "beat": 1, "gain": 0.25}]),
    # 6a The rules: scan the QR code,
    sc(W(36), [W(36), W(38)], S_LIVE, ["stonks:scroll", "cam"], cam(*C_SCREEN, push=0.4, dur=40), T, L, [STO, SUIT_OFF], transition="whip"),
    # 6b send crypto, get double back.
    sc(W(42), [W(42), W(44)], S_LIVE, ["cam", "label:0"], cam(*C_QR, push=0.3, dur=40), T, L, [STO, SUIT_OFF],
       tags=[tag("SEND 1, GET 2", 70, y=1470, tone="warm")]),
    # 7 Half a million watching.   (over Stonks's shoulder to the screen)
    sc(W(47), [W(47), W(49)], S_LIVE, ["stonks:scroll", "label:0"], cam(*C_BACK, push=0.3, dur=50), T, L, [STO, SUIT_OFF],
       tags=[tag("500K WATCHING", 70, y=1470)]),
    # 8 Our contestant types in his savings.
    sc(W(51), [W(51), W(53)], S_LIVE, ["stonks:relax", "stonks:type"], cam(*C_STOW, push=0.25, dur=50), T, L, [STO, SUIT_OFF],
       sfx=[{"name": "cash", "beat": 1, "offset": 0.4, "gain": 0.3}]),
    # 9 [stonks] And Mum's.   (a piggy bank appears; pause)
    sc(W(57, plus=-0.15), [W(57, plus=-0.15), W(58, at="end", plus=0.2)], S_COINS2, ["stonks:proud+stonks:talk:0.8", "cam"], cam(*C_POD, push=0.25, dur=40), T, L,
       [at(STO, pose="proud"), SUIT_OFF]),
    # 10 Bonus round!   (lights go pink)
    sc(W(59), [W(59), W(60)], S_COINS2, ["mood:pink", "stonks:panic"], cam(*C_WIDE, push=0.6, dur=40), T, L, [STO, SUIT_OFF], transition="whip",
       sfx=[{"name": "ding", "beat": 1, "gain": 0.4}]),
    # 11 His app freezes the money.
    sc(W(61), [W(61), W(65)], S_ICE, ["cam", "stamp"], cam(*C_POD, push=0.3, dur=50), P, L, [at(STO, pose="panic"), SUIT_OFF],
       stamp={"text": "FROZEN", "x": 540, "y": 1300, "size": 150, "tone": "accent", "rot": -7}),
    # 12 Its robot has three questions.   (the quizmaster walks in)
    sc(W(66), [W(66), W(67), W(69)], S_ICE, ["suit:in", "suit:relax", "cam"], cam(*C_TWO, push=0.35, dur=50), P, L, [STO, SUIT_OFF]),
    # 13 Why would a billionaire need your crypto?
    sc(W(71), [W(71), W(74)], S_ICE, ["suit:think", "suit:point"], cam(*C_SUITF, push=0.15, dur=60), P, L, [STO, SUIT], transition="whip"),
    # 14 [stonks] Generosity.
    sc(W(78, plus=-0.15), [W(78, plus=-0.15), W(78, at="end", plus=0.15)], S_ICE, ["stonks:proud+stonks:talk:0.8", "stonks:proud"], cam(*C_STOF, push=0.1, dur=30), P, L,
       [STO, SUIT], sfx=[{"name": "buzzer", "beat": 1, "gain": 0.3}]),
    # 15 Why does the offer end tonight?   (the clock on the screen)
    sc(W(79), [W(79), W(83)], S_TIMER, ["suit:point", "cam"], cam(*C_BACK, push=0.3, dur=50), P, L, [STO, SUIT],
       sfx=[{"name": "tick", "beat": 1, "gain": 0.25, "dur": 0.9}]),
    # 16 [stonks] Exclusivity.
    sc(W(85, plus=-0.15), [W(85, plus=-0.15), W(85, at="end", plus=0.15)], S_TIMER, ["stonks:genius+stonks:talk:0.9", "stonks:genius"], cam([0.35, 1.48, 1.95], [0.8, 1.4, -0.12], 30, push=0.1, dur=30), P, L,
       [STO, SUIT], sfx=[{"name": "buzzer", "beat": 1, "gain": 0.3}]),
    # 17 Once it's sent, who can undo it?   (pause)
    sc(W(86), [W(86), W(89)], S_TIMER, ["suit:shrug", "cam"], cam(*C_TWO_R, push=0.3, dur=60), P, L, [STO, SUIT], transition="whip"),
    # 18 [stonks] The host?   (he turns to the screen)
    sc(W(93, plus=-0.15), [W(93, plus=-0.15), W(94, at="end", plus=0.1)], S_TIMER, ["stonks:shrug+stonks:talk:0.8", "stonks:look:-40"], cam(*C_STOW, push=0.12, dur=30), P, L,
       [STO, SUIT]),
    # 19 The host is software. No refunds.   (the face dissolves into static)
    sc(W(95), [W(95), W(98), W(99)], S_STATIC, ["cam", "cam", "cam"], cam(*C_SCREEN, push=0.5, dur=60), P, L, [STO, SUIT],
       sfx=[{"name": "trombone", "beat": 2, "offset": 0.6, "gain": 0.35}]),
    # 20a It happened on YouTube in November twenty twenty-six.
    {"anchor": W(101), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(101), W(104), W(106)],
     "props": {"src": "ce-b2.png", "url": "coinedition.com", "chrome": "browser", "width": 980, "source": "Coin Edition, 19 Nov 2026",
               "cam": [{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.5, "y": 0.5, "zoom": 1.02}, {"x": 0.5, "y": 0.5, "zoom": 1.04}]}},
    # 20b Coinbase's AI held back
    {"anchor": W(109), "component": "Shot", "theme": "light", "transition": "cut", "beats": [W(109), W(111)],
     "props": {"src": "ce-b3.png", "url": "coinedition.com", "chrome": "browser", "width": 980, "source": "Coin Edition, 19 Nov 2026",
               "cam": [{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.5, "y": 0.5, "zoom": 1.04}]}},
    # 20c four point seven million dollars.
    {"anchor": W(113), "component": "Shot", "theme": "light", "transition": "cut", "beats": [W(113), W(116)],
     "props": {"src": "ce-b1.png", "url": "coinedition.com", "chrome": "browser", "width": 980, "source": "Coin Edition, 19 Nov 2026",
               "cam": [{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.5, "y": 0.5, "zoom": 1.04}],
               "marks": [{"beat": 1, "kind": "box", "x": 455, "y": 6, "w": 92, "h": 46}, {"beat": 1, "kind": "box", "x": 25, "y": 50, "w": 125, "h": 46}]}},
    # 21 Our contestant goes home with tonight's prize: his savings.   (the ice is gone, the studio closes)
    sc(W(118), [W(118), W(123)], S_HOME, ["stonks:relax", "stonks:proud"], cam([0.0, 1.35, 4.0], [0.0, 1.2, 0.0], 36, push=0.4, dur=60), T, L, [STO, SUIT], transition="whip",
       sfx=[{"name": "ding", "beat": 1, "offset": 0.6, "gain": 0.3}]),
    # 22 And Mum's.   (the piggy bank, safe)
    sc(W(127), [W(127), W(128)], S_HOME, ["cam", "cam"], cam(*C_POD, push=0.3, dur=40), T, L, [at(STO, pose="proud"), SUIT]),
    # 23 Nobody doubles your crypto. Never send money to get money.   (held last frame: the screen dark, the podium)
    sc(W(129), [W(129), W(133)], S_HOME, ["cam", "label:0"], cam(*C_WIDE, push=0.5, dur=120), T, L, [at(STO, pose="relax"), H(SUIT)],
       tags=[tag("NOBODY DOUBLES IT", 58, y=1470, tone="good")], long=True),
]

sb = {"slug": "double-it", "format": "skit", "genre": "game-show", "bit": "red-flags-as-perks", "topic_source": "plan",
      "theme": "light", "tail": 1.6, "captionScrim": True,
      "emphasis": ["double", "four point seven million dollars", "Double It.", "computer-made copy", "QR code", "double back.",
                   "Half a million", "his savings.", "Mum's.", "Bonus round!", "freezes the money.", "three questions.",
                   "Generosity.", "Exclusivity.", "undo it?", "software.", "No refunds.", "Coinbase's AI", "Nobody doubles",
                   "Never send money"],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes if s["component"] == "Actor3D"), "solids")
