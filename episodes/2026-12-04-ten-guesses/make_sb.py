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
def at(a, **kw): return dict(a, **kw)


CONC, CONC2, FLOOR, YEL, INK, RED, GOLD, CREAM, SAND = "#4a4c52", "#3b3d42", "#2a2b2f", "#f2c230", "#15171d", "#ff3b3b", "#f2b720", "#f6efdc", "#b89a66"

# ---------------------------------------------------------------- the defusal room (x = 0: the desk set is fixed at the origin)


def drive_prop(lit=8, x=0.45, z=0.93, s=1.0):
    """The IronKey on the desk: a dark stick with ten lights along its face, `lit` of them red."""
    y = 0.745 + 0.022 * s
    out = [box([x, y, z], [0.34 * s, 0.04 * s, 0.1 * s], "#2b2f38"), box([x - 0.19 * s, y, z], [0.05 * s, 0.025 * s, 0.07 * s], "#9aa3b2")]
    for i in range(10):
        lx = x - 0.13 * s + i * 0.029 * s
        out.append(box([lx, y + 0.005, z + 0.051 * s], [0.016 * s, 0.016 * s, 0.006], RED if i < lit else "#3a4150", glow=1 if i < lit else None))
    return out


def room(lit=8, beacon=True):
    out = [box([0, 0.0, 0.4], [6, 0.04, 6], FLOOR),
           box([0, 1.6, -1.35], [6, 3.2, 0.1], CONC),
           box([-2.2, 1.6, 0.4], [0.1, 3.2, 3.6], CONC2), box([2.2, 1.6, 0.4], [0.1, 3.2, 3.6], CONC2)]
    # wall seams
    for i in range(-2, 3):
        out.append(box([i * 0.9, 1.6, -1.29], [0.02, 3.2, 0.02], CONC2))
    # hazard tape on the floor in front of the desk
    for i in range(14):
        out.append(box([-1.95 + i * 0.3, 0.025, 1.45], [0.15, 0.01, 0.12], YEL if i % 2 == 0 else INK, rot=[0, 35, 0]))
    # sandbags stacked against both side walls
    for side in (-1, 1):
        for r in range(3):
            for k in range(3 - r):
                out.append(cyl([side * (1.55 + 0.02 * r), 0.13 + r * 0.22, -0.8 + k * 0.62 + r * 0.31], [0.13, 0.58], SAND, rot=[90, 0, 0]))
    # a warning sign on the back wall: yellow triangle-ish plate with a black bar
    out += [box([-1.05, 1.9, -1.29], [0.55, 0.55, 0.02], YEL, rot=[0, 0, 45]), box([-1.05, 1.95, -1.27], [0.06, 0.26, 0.01], INK), box([-1.05, 1.75, -1.27], [0.06, 0.06, 0.01], INK)]
    # red beacon on the wall, right
    if beacon:
        out += [cyl([1.25, 2.25, -1.22], [0.09, 0.08], "#22252c", rot=[90, 0, 0]), ball([1.25, 2.25, -1.12], 0.085, RED, glow=1),
                box([1.25, 2.25, -1.28], [0.26, 0.26, 0.02], "#22252c")]
    # a bomb-squad helmet on the desk corner
    out += [ball([-0.62, 0.8, 0.95], 0.13, "#3c5a3a"), box([-0.62, 0.8, 1.06], [0.2, 0.07, 0.02], "#9fd8ff", glow=0.4)]
    out += drive_prop(lit)
    return out


SCREENS = {
    "locked": {"head": "IRONKEY", "big": "2 LEFT", "sub": "8 OF 10 GUESSES USED", "tone": "alert"},
    "offer": {"head": "INCOMING CALL", "big": "CRACK IT?", "sub": "A RECOVERY FIRM", "tone": "warm"},
}

R_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.3, 0, -0.18], "yaw": 0.08, "pose": "think"}
R_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.42, 0, -0.32], "yaw": -0.12, "pose": "relax"}
R = [R_YOU, R_STO]
ROOM = room(8)

C_WIDE = ([0.35, 1.45, 4.6], [0.05, 1.05, 0.0], 40)
C_FACES = ([0.12, 1.5, 3.45], [0.06, 1.32, 0.0], 36)
C_SUIT = ([-0.4, 1.55, 2.6], [-0.3, 1.5, -0.18], 30)
C_STO = ([0.55, 1.5, 2.6], [0.42, 1.4, -0.3], 30)
C_DRIVE = ([0.5, 1.3, 2.9], [0.43, 0.8, 0.93], 20)

# ---------------------------------------------------------------- 2011: the animation studio (x = 20)
SX = 20.0


def studio(paper=True, coins=True):
    out = [box([SX, 0.0, 0.5], [12, 0.04, 10], "#fff4e2"), box([SX, 2.4, -1.8], [12, 4.8, 0.1], "#ffd27a")]
    # a big drawing board with a cartoon on it: a smiling coin
    out += [box([SX - 0.95, 1.45, -1.2], [1.3, 1.0, 0.05], "#ffffff", glow=0.35), box([SX - 0.95, 0.5, -1.15], [0.06, 1.0, 0.06], "#6b4a2b"),
            cyl([SX - 0.95, 1.5, -1.16], [0.3, 0.02], GOLD, rot=[90, 0, 0], glow=0.7), ball([SX - 1.05, 1.56, -1.14], 0.03, INK), ball([SX - 0.85, 1.56, -1.14], 0.03, INK),
            box([SX - 0.95, 1.4, -1.14], [0.18, 0.025, 0.01], INK)]
    # film camera on a tripod
    out += [box([SX + 1.45, 1.35, 0.2], [0.34, 0.24, 0.5], "#2b2f38"), cyl([SX + 1.45, 1.35, 0.5], [0.08, 0.18], "#11141b", rot=[90, 0, 0]),
            cyl([SX + 1.45, 1.6, 0.05], [0.14, 0.04], "#2b2f38", rot=[0, 0, 90]), cyl([SX + 1.45, 1.6, 0.35], [0.14, 0.04], "#2b2f38", rot=[0, 0, 90])]
    for dx, dz in ((-0.18, 0.1), (0.18, 0.1), (0.0, 0.42)):
        out.append(cyl([SX + 1.45 + dx * 0.6, 0.6, 0.2 + (dz - 0.2) * 0.6], [0.02, 1.25], "#6b6f78", rot=[(dz - 0.2) * 40, 0, -dx * 40]))
    # a small table with the coin pile and the note
    out += [box([SX + 0.3, 0.72, 0.55], [1.0, 0.05, 0.6], "#c9955c"), box([SX - 0.15, 0.36, 0.55], [0.05, 0.72, 0.5], "#6b4a2b"), box([SX + 0.75, 0.36, 0.55], [0.05, 0.72, 0.5], "#6b4a2b")]
    if coins:
        rnd = random.Random(7)
        for i in range(22):
            out.append(cyl([SX + 0.55 + rnd.uniform(-0.12, 0.12), 0.76 + (i // 6) * 0.02, 0.55 + rnd.uniform(-0.12, 0.12)], [0.045, 0.012], GOLD, glow=0.5))
    if paper:
        out += [box([SX + 0.05, 0.752, 0.62], [0.2, 0.004, 0.26], CREAM, glow=0.6), box([SX + 0.05, 0.756, 0.58], [0.14, 0.004, 0.02], "#1d3fa8")]
    return out


S_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [SX - 0.25, 0, 0.0], "yaw": 0.25, "pose": "proud"}
S_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [SX + 1.0, 0, -0.3], "yaw": -0.4, "pose": "relax"}
STUDIO, STUDIO_NOPAPER = studio(True), studio(False)

# ---------------------------------------------------------------- the step: two copies, two places (x = 40)
PX = 40.0


def two_places():
    out = [box([PX, 0.0, 0.5], [12, 0.04, 10], "#e6fbf6"), box([PX, 2.4, -1.8], [12, 4.8, 0.1], "#36c2ae")]
    # left: a small home safe, a note on top
    out += [box([PX - 0.95, 0.35, -0.2], [0.6, 0.7, 0.55], "#5b6270"), box([PX - 0.95, 0.38, 0.08], [0.48, 0.56, 0.02], "#6d7585"),
            cyl([PX - 0.95, 0.42, 0.1], [0.07, 0.03], "#c8ced8", rot=[90, 0, 0]), box([PX - 0.95, 0.705, -0.2], [0.24, 0.006, 0.3], CREAM, glow=0.7)]
    # right: a drawer cabinet, the top drawer open with a note in it
    out += [box([PX + 1.0, 0.45, -0.2], [0.6, 0.9, 0.55], "#c9955c"), box([PX + 1.0, 0.3, 0.08], [0.54, 0.26, 0.02], "#b07f4c"),
            box([PX + 1.0, 0.72, 0.18], [0.54, 0.2, 0.3], "#b07f4c"), box([PX + 1.0, 0.83, 0.18], [0.24, 0.006, 0.3], CREAM, glow=0.7)]
    return out


P_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [PX - 0.35, 0, 0.35], "yaw": 0.25, "pose": "relax"}
P_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [PX + 0.45, 0, 0.35], "yaw": -0.25, "pose": "relax"}
PLACES = two_places()


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, stamp=None, long=False, transition="cut",
       desk=False, screen=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "desk" if desk else "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if desk:
        p["screens"] = SCREENS
        p["screen"] = screen or "locked"
        p["screenTurn"] = PI
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


def drive(anchor, beats, actions, camv, tags=None, transition="cut", **props):
    p = {"used": 8, "red": True, "usedLit": True, "actions": actions, "cam": camv}
    p.update(props)
    if tags: p["tags"] = tags
    return {"anchor": anchor, "component": "Drive3D", "theme": "dark", "transition": transition, "moving": True, "props": p, "beats": beats}


FACE = [{"beat": -1, "pos": [0, 0.25, 10.6], "look": [0, -0.08, 0], "fov": 30}, {"beat": 0, "pos": [0.1, 0.2, 9.6], "look": [0, -0.08, 0], "fov": 30, "dur": 60}]
BOARD = [{"beat": -1, "pos": [0, 3.4, 12.0], "look": [0, 0.3, 0], "fov": 30}, {"beat": 1, "pos": [0.3, 3.0, 10.8], "look": [0, 0.25, 0], "fov": 30, "dur": 40}]

CT = {"src": "ct2021.png", "chrome": "browser", "width": 900, "url": "cointelegraph.com/news/programmer-has-2-password-guesses-left-to-avoid-losing-266m-in-bitcoin",
      "source": "Cointelegraph, 14 Jan 2021"}

scenes = [
    # 1 You have two guesses left to unlock a USB drive   (the defusal room, red light)
    sc(W(0), [W(0), W(2), W(6)], ROOM, ["label:0+suit:think", "stonks:look:-20", "cam"], cam(*C_WIDE, push=0.6, dur=80),
       "doom", "dark", R, desk=True, tags=[tag("7,002 BTC", 96, y=560, tone="warm")]),
    # 2 holding the keys to seven thousand bitcoin.   (the drive on the desk, eight red lights)
    sc(W(9), [W(9), W(12), W(14)], ROOM, ["cam", "cam", "cam"], cam([0.5, 1.12, 2.9], [0.43, 0.84, 0.93], 20, push=0.35, dur=80), "doom", "dark", [R_YOU, H(R_STO)], desk=True),
    # 3 [suit] Nobody breathe.
    sc(W(17), [W(17), W(18, at="end", plus=0.1)], ROOM, ["suit:panic+suit:talk:0.9", "suit:think"], cam(*C_SUIT, push=0.15, dur=30), "doom", "dark", R, desk=True),
    # 4 It's an IronKey.
    drive(W(19), [W(19), W(21)], ["cam", "label:0"], FACE, transition="whip", used=0, usedLit=False, red=False,
          tags=[tag("IRONKEY", 84, x=540, y=600, tone="accent")]),
    # 5 Ten wrong passwords and it wipes itself.   (opened: the chip that holds the key)
    drive(W(22), [W(22), W(24), W(27)], ["open", "cam", "wipe"], BOARD, used=8, opened=True),
    # 6 The coins stay locked for good. Even the maker can't get in.
    {"anchor": W(29), "component": "Vault3D", "theme": "dark", "transition": "zoom", "moving": True, "beats": [W(29), W(32), W(35), W(38)],
     "props": {"plate": "7,002 BTC", "actions": ["lock", "cam", "try", "cam"],
               "cam": [{"beat": -1, "pos": [0.9, 1.2, 9.4], "look": [0.2, -0.45, 0], "fov": 38}, {"beat": 1, "pos": [0.5, 0.8, 7.8], "look": [0.1, -0.5, 0], "fov": 38, "dur": 80}]}},
    # 7 Eight wrong guesses. Eight red lights.
    drive(W(41), [W(41), W(44)], ["cam", "label:0"], FACE, transition="whip", tags=[tag("8 OF 10 USED", 72, x=540, y=600, tone="alert")]),
    # 8 [stonks] Try password.
    sc(W(47), [W(47), W(48, at="end", plus=0.05)], ROOM, ["stonks:point+stonks:talk:0.9", "stonks:relax"], cam(*C_STO, push=0.15, dur=30), "doom", "dark", R, desk=True),
    # 9 No.  (+pause)
    sc(W(49), [W(49), W(49, at="end", plus=0.25)], ROOM, ["stamp+suit:look:30", "stonks:shrug"], cam(*C_FACES, push=0.15, dur=30), "doom", "dark", R, desk=True,
       stamp={"text": "NO.", "x": 540, "y": 600, "size": 170, "tone": "alert", "rot": -6}),
    # 10 Twenty eleven. A fan pays you seven thousand and two bitcoin for a cartoon.   (2011, the animation studio)
    sc(W(50), [W(50), W(53), W(56), W(63)], STUDIO, ["label:0+suit:proud", "suit:cheer", "cam", "suit:genius"], cam([SX - 0.1, 1.45, 5.4], [SX - 0.3, 1.15, -0.2], 40, push=0.5, dur=110),
       "day", "light", [S_YOU, H(S_STO)], transition="whip", long=True, tags=[tag("2011", 96, y=560)],
       sfx=[{"name": "whoosh", "beat": 0, "gain": 0.25}, {"name": "cash", "beat": 3, "offset": 0.45, "gain": 0.22}]),
    # 11 You write the password on a piece of paper.   (+pause)
    sc(W(64), [W(64), W(67), W(72, at="end", plus=0.2)], STUDIO, ["suit:look:-20", "cam", "suit:proud"], cam([SX + 0.65, 1.72, 2.8], [SX - 0.05, 1.15, 0.35], 38, push=0.15, dur=70),
       "day", "light", [at(S_YOU, at=[SX - 0.2, 0, 0.05], pose="think"), H(S_STO)], long=True),
    # 12 You lose the piece of paper.   (the table, no paper)
    sc(W(73), [W(73), W(75), W(78, at="end", plus=0.1)], STUDIO_NOPAPER, ["cam", "suit:look:-30", "suit:shrug"], cam([SX + 0.65, 1.72, 2.8], [SX - 0.05, 1.15, 0.35], 38, push=0.15, dur=60),
       "day", "light", [at(S_YOU, at=[SX - 0.2, 0, 0.05], pose="think"), H(S_STO)], sfx=[{"name": "crickets", "beat": 2, "gain": 0.25, "dur": 0.7}]),
    # 13 [stonks] Birthday?
    sc(W(79), [W(79), W(79, at="end", plus=0.1)], ROOM, ["stonks:think+stonks:talk:0.8", "stonks:relax"], cam(*C_STO, push=0.15, dur=30), "doom", "dark", R, desk=True, transition="whip"),
    # 14 Please stop helping.
    sc(W(80), [W(80), W(82)], ROOM, ["suit:look:35", "suit:facepalm"], cam(*C_FACES, push=0.2, dur=40), "doom", "dark", R, desk=True),
    # 15 Twenty twenty-three. A recovery firm offers to crack it.
    sc(W(83), [W(83), W(85), W(89)], ROOM, ["suit:phone", "screen:offer", "cam"], cam(*C_WIDE, push=0.4, dur=80), "doom", "dark", [at(R_YOU, pose="phone"), R_STO], desk=True,
       transition="whip", screen="locked", tags=[tag("2023", 96, y=560)]),
    # 16 No thanks. You've got people.
    sc(W(92), [W(92), W(94)], ROOM, ["suit:phone", "suit:proud+suit:look:30"], cam(*C_SUIT, push=0.2, dur=50), "doom", "dark", [at(R_YOU, pose="phone"), R_STO], desk=True, screen="offer"),
    # 17 [stonks] Hi.
    sc(W(97), [W(97), W(97, at="end", plus=0.2)], ROOM, ["stonks:wave+stonks:talk:0.5", "stonks:relax"], cam([0.9, 1.3, 2.9], [0.42, 1.35, -0.3], 34, push=0.15, dur=30), "doom", "dark", R, desk=True, screen="offer"),
    # 18 Put. The fucking. Keyboard. Down.   (he's reaching for it)
    sc(W(98), [W(98), W(100), W(102), W(102, at="end", plus=0.6)], ROOM, ["stonks:type", "shake", "suit:panic", "stonks:relax"], cam([1.9, 1.75, 1.5], [0.0, 1.05, 0.15], 44, push=0.2, dur=60),
       "doom", "dark", [R_YOU, at(R_STO, at=[0.25, 0, 0.05])], desk=True, sfx=[{"name": "scratch", "beat": 0, "gain": 0.25}], long=True),
    # 19 [stonks] Caps lock?  (+pause)
    sc(W(103), [W(103), W(104, at="end", plus=0.1)], ROOM, ["stonks:think+stonks:talk:0.8", "stonks:relax"], cam([0.3, 1.55, 2.0], [0.42, 1.48, -0.3], 26, push=0.1, dur=40), "doom", "dark", R, desk=True,
       sfx=[{"name": "crickets", "beat": 1, "offset": 0.1, "gain": 0.22, "dur": 0.6}]),
    # 20 Real case: in January twenty twenty-one, programmer Stefan Thomas had two guesses left.
    {"anchor": W(105), "component": "Shot", "theme": "light", "transition": "zoom", "long": True, "beats": [W(105), W(108), W(110), W(112), W(115)],
     "props": dict(CT, cam=[{"x": 0.29, "y": 0.27, "zoom": 1.6}, {"x": 0.29, "y": 0.28, "zoom": 1.7}, {"x": 0.29, "y": 0.29, "zoom": 1.75}, {"x": 0.33, "y": 0.82, "zoom": 1.5}, {"x": 0.33, "y": 0.83, "zoom": 1.55}],
                   marks=[{"beat": 0, "kind": "box", "x": 30, "y": 650, "w": 1230, "h": 290}, {"beat": 3, "kind": "box", "x": 30, "y": 2250, "w": 1420, "h": 88}])},
    # 21 Nobody has reported it open since. Two lights left.
    sc(W(118), [W(118), W(121), W(124)], ROOM, ["suit:think", "stonks:look:-20", "cam"], cam([-0.7, 2.15, 4.3], [0.1, 0.95, 0.3], 40, push=0.5, dur=90),
       "doom", "dark", R, desk=True, transition="whip"),
    # 22 Write your password down twice. Keep the copies in two places.   (held last frame)
    sc(W(127), [W(127), W(132), W(134), W(137)], PLACES, ["suit:point", "label:0", "suit:relax", "stonks:look:-20"], cam([PX + 0.05, 1.45, 6.4], [PX, 0.85, 0.0], 40, push=0.4, dur=150),
       "teal", "light", [P_YOU, P_STO], transition="whip", long=True, tags=[tag("2 COPIES, 2 PLACES", 52, x=540, y=560, tone="good")]),
]

sb = {"slug": "ten-guesses", "format": "skit", "genre": "bomb-disposal", "bit": "narrator-loses-it", "topic_source": "plan",
      "theme": "dark", "tail": 1.7,
      "emphasis": ["two guesses left", "seven thousand bitcoin.", "Nobody breathe.", "IronKey.", "wipes itself.", "locked for good.", "maker",
                   "Eight red lights.", "Try password.", "No.", "Twenty eleven.", "a cartoon.", "piece of paper.", "lose", "Birthday?",
                   "stop helping.", "Twenty twenty-three.", "You've got people.", "Hi.", "Keyboard.", "Caps lock?", "Real case:", "Stefan Thomas",
                   "Two lights left.", "twice.", "two places."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes), "solids")
