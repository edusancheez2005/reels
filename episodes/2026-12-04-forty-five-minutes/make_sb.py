import json, math

EP = "episodes/2026-12-04-forty-five-minutes"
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


def H(a): return dict(a, hidden=True)
def at(a, **kw): return dict(a, **kw)


GREEN, RED, AMBER, OFF = "#3ddc84", "#ff3b3b", "#c98a2b", "#39404c"
RACK, RACK2, BEIGE, BEIGE2, INK = "#232831", "#2f3642", "#cdbf9c", "#a8997a", "#15171d"

# ---------------------------------------------------------------- the server room (x = 20): a wall of eight machines
SX = 20.0
COLS = [-0.93, -0.31, 0.31, 0.93]
ROWS = [0.62, 1.78]
WZ = -1.3          # centre of the racks
OLD = (3, 1)       # the eighth machine: top right


def rack(cx, cy, old, light):
    """One server: a dark cabinet with three drive slots and a status light; the old one is beige with one round eye."""
    f = WZ + 0.26
    if not old:
        out = [box([cx, cy, WZ], [0.56, 1.08, 0.5], RACK), box([cx, cy, f], [0.5, 1.0, 0.02], RACK2)]
        for k in range(3):
            out.append(box([cx, cy + 0.3 - k * 0.3, f + 0.012], [0.4, 0.2, 0.01], INK))
            out.append(box([cx - 0.12, cy + 0.3 - k * 0.3, f + 0.02], [0.1, 0.03, 0.01], "#4a5362"))
        col = {"green": GREEN, "red": RED, "off": OFF}[light]
        out.append(box([cx + 0.13, cy + 0.3, f + 0.022], [0.09, 0.07, 0.012], col, glow=1 if light != "off" else None))
        if light == "red":
            out.append(ball([cx, cy - 0.02, f + 0.03], 0.075, RED, glow=1))
        return out
    out = [box([cx, cy, WZ], [0.56, 1.08, 0.5], BEIGE), box([cx, cy, f], [0.5, 1.0, 0.02], BEIGE2)]
    for k in range(5):  # vents
        out.append(box([cx, cy - 0.2 - k * 0.055, f + 0.012], [0.36, 0.022, 0.01], "#6f6450"))
    out.append(box([cx, cy + 0.36, f + 0.012], [0.34, 0.09, 0.01], "#f3ecd8"))          # a paper label
    out.append(box([cx - 0.05, cy + 0.36, f + 0.02], [0.18, 0.02, 0.01], "#5a5140"))
    out.append(cyl([cx, cy + 0.08, f + 0.012], [0.12, 0.02], "#4a4335", rot=[90, 0, 0]))  # the eye socket
    col = {"asleep": AMBER, "red": RED}[light]
    out.append(ball([cx, cy + 0.08, f + 0.03], 0.085 if light == "red" else 0.06, col, glow=1 if light == "red" else 0.25))
    return out


def room(new="green", old="asleep", binned=False, wall="#bfe6e0", floor="#e8f3f1", lamps=True):
    out = [box([SX, 0.0, 0.8], [12, 0.04, 10], floor), box([SX, 2.6, WZ - 0.3], [12, 5.2, 0.1], wall)]
    out += [box([SX, 0.04, WZ], [2.7, 0.08, 0.6], "#59616e"), box([SX, 2.38, WZ], [2.7, 0.06, 0.56], "#59616e")]   # plinth and top rail
    for r, cy in enumerate(ROWS):
        for c, dx in enumerate(COLS):
            is_old = (c, r) == OLD
            if is_old and binned:
                out.append(box([SX + dx, cy, WZ - 0.1], [0.5, 1.0, 0.3], "#aebfc0"))   # the empty slot
                continue
            out += rack(SX + dx, cy, is_old, old if is_old else new)
    # cable tray and two ceiling lamps
    out += [box([SX, 2.75, WZ + 0.1], [3.0, 0.05, 0.2], "#8a94a3")]
    if lamps:
        out += [box([SX - 0.8, 3.3, 0.2], [0.9, 0.05, 0.25], "#ffffff", glow=0.8), box([SX + 0.8, 3.3, 0.2], [0.9, 0.05, 0.25], "#ffffff", glow=0.8)]
    else:   # the lights are out once the room goes dark (and white captions stay readable)
        out += [box([SX - 0.8, 3.3, 0.2], [0.9, 0.05, 0.25], "#2a2f38"), box([SX + 0.8, 3.3, 0.2], [0.9, 0.05, 0.25], "#2a2f38")]
    if binned:
        bx, bz = SX + 1.0, 0.75
        out += [box([bx, 0.4, bz], [0.8, 0.8, 0.8], "#3e6fb5"), box([bx, 0.82, bz], [0.88, 0.05, 0.88], "#2f5791"),
                box([bx, 0.95, bz], [0.5, 0.95, 0.42], BEIGE, rot=[0, 20, 24]),
                ball([bx - 0.02, 1.02, bz + 0.24], 0.07, RED, glow=1)]
    return out


ROOM_OFF = room(new="off")
ROOM_7 = room(new="green")
ROOM_GONE = room(new="off", old="red", lamps=False)
ROOM_ONE_D = room(new="green", old="red", lamps=False)
ROOM_ONE = room(new="green", old="red")
ROOM_ALL = room(new="red", old="red", lamps=False)
ROOM_BIN = room(new="green", binned=True)

V_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [SX - 0.75, 0, 0.55], "yaw": 0.35, "pose": "relax"}
V_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [SX - 0.05, 0, 0.35], "yaw": -0.2, "pose": "scroll"}
V = [V_YOU, V_STO]
ox, oy = SX + COLS[3], ROWS[1]

C_WALL = ([SX + 0.25, 1.5, 7.2], [SX, 1.25, -0.6], 40)
C_LOW = ([SX - 0.5, 0.7, 5.6], [SX + 0.2, 1.5, -0.8], 40)
C_OLD = ([SX + 0.45, 1.9, 3.0], [ox, oy + 0.02, WZ + 0.26], 24)
C_OLD2 = ([SX + 1.5, 1.5, 1.5], [ox - 0.1, oy, WZ + 0.26], 30)
C_TWO = ([SX - 0.2, 1.45, 4.3], [SX - 0.35, 1.3, 0.4], 30)
C_SUITV = ([SX - 0.6, 1.58, 3.1], [SX - 0.75, 1.5, 0.55], 26)

# ---------------------------------------------------------------- the office desk (origin): a bright morning
def office():
    out = [cyl([-1.1, 2.25, -1.42], [0.24, 0.03], "#ffffff", rot=[90, 0, 0]), cyl([-1.1, 2.25, -1.4], [0.21, 0.03], "#f4f4f4", rot=[90, 0, 0]),
           box([-1.1, 2.32, -1.37], [0.018, 0.15, 0.01], INK), box([-1.04, 2.25, -1.37], [0.11, 0.018, 0.01], INK),
           # a window with blinds
           box([1.15, 2.0, -1.42], [0.95, 1.2, 0.04], "#9fd8ff", glow=0.5)]
    for k in range(6):
        out.append(box([1.15, 1.5 + k * 0.2, -1.39], [0.95, 0.03, 0.02], "#ffffff"))
    # a plant
    out += [cyl([-1.55, 0.22, -0.9], [0.17, 0.44], "#b8683a"), ball([-1.55, 0.72, -0.9], 0.3, "#2f9d5a"), ball([-1.4, 0.95, -0.95], 0.2, "#38b56a")]
    return out


OFFICE = office()
SCREENS = {
    "ok": {"head": "TRADING", "big": "OK", "sub": "ALL SYSTEMS NORMAL", "tone": "good"},
    "inbox": {"head": "INBOX · 8:01 AM", "big": "97", "sub": "POWER PEG DISABLED", "tone": "alert"},
    "read": {"head": "INBOX", "big": "0", "sub": "ALL READ", "tone": "good"},
    "trading": {"head": "9:30 AM", "big": "TRADING", "sub": "CAN'T STOP", "tone": "alert"},
    "new": {"head": "INBOX", "big": "98", "sub": "1 NEW", "tone": "alert"},
}
D_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [0, 0, 0], "yaw": 0, "pose": "proud"}
D_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0, 0, -0.05], "yaw": 0, "pose": "relax"}
D_YOU_SIDE = at(D_YOU, at=[-0.62, 0, -0.3], yaw=0.25, pose="relax")

C_DESK = ([0.5, 1.5, 4.3], [0.0, 1.1, 0.2], 38)
C_SCREEN = ([0.12, 1.2, 3.9], [0, 1.02, 0.7], 24)
C_FACE = ([0.3, 1.55, 2.5], [0, 1.5, 0], 28)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, tags=None, sfx=None, stamp=None, long=False, transition="cut", desk=False, screen=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "desk" if desk else "studio", "mood": mood, "backdrop": "wall", "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if desk:
        p["screens"] = SCREENS
        p["screen"] = screen or "ok"
        p["screenTurn"] = PI
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


scenes = [
    # 1 Dead software just woke up on your server.   (a bright server room; one old machine opens a red eye)
    sc(W(0), [W(0), W(3), W(6)], ROOM_ONE, ["label:0", "cam", "stonks:look:-30"], cam(*C_WALL, push=1.2, dur=70), "teal", "light", V,
       tags=[tag("45 MINUTES", 88, y=1500, tone="warm")]),
    # 2 In forty-five minutes, it will lose you
    sc(W(8), [W(8), W(11), W(13)], ROOM_ONE, ["cam", "cam", "cam"], cam(*C_OLD, push=0.5, dur=75), "teal", "light", [H(V_YOU), H(V_STO)]),
    # 3 over four hundred and sixty million dollars.
    sc(W(15), [W(15), W(17), W(20)], ROOM_ONE, ["label:0", "suit:look:-25", "suit:proud"], cam(*C_LOW, push=0.5, dur=75), "teal", "light", V,
       tags=[tag("$460 MILLION", 76, y=1500, tone="alert")]),
    # 4 You run a big trading firm.
    sc(W(22), [W(22), W(25)], OFFICE, ["suit:proud", "suit:genius"], cam(*C_DESK, push=0.5, dur=50), "day", "light", [D_YOU, H(D_STO)], desk=True, screen="ok", transition="whip"),
    # 5 New code goes onto eight servers.
    sc(W(28), [W(28), W(32)], ROOM_OFF, ["stonks:point", "stonks:look:-30"], cam(*C_WALL, push=0.8, dur=60), "teal", "light",
       [H(V_YOU), at(V_STO, at=[SX - 0.95, 0, 0.9], yaw=0.9, pose="relax")], transition="whip"),
    # 6 A technician does seven.
    sc(W(34), [W(34), W(37)], ROOM_7, ["stonks:type", "label:0+stonks:cheer"], cam([SX - 0.9, 1.6, 5.4], [SX + 0.25, 1.3, -0.8], 40, push=0.5, dur=50), "teal", "light",
       [H(V_YOU), at(V_STO, at=[SX - 1.15, 0, 0.9], yaw=0.9, pose="type")], tags=[tag("7 OF 8", 96, y=1440, tone="good")]),
    # 7 Nobody checks.
    sc(W(38), [W(38), W(39, at="end", plus=0.1)], ROOM_7, ["stonks:wave", "stonks:out"], cam(*C_OLD2, push=0.3, dur=40), "teal", "light",
       [H(V_YOU), at(V_STO, at=[SX + 0.1, 0, 0.3], yaw=0.3, pose="relax")]),
    # 8 On the eighth sits old code: Power Peg.
    sc(W(40), [W(40), W(44), W(46)], ROOM_7, ["cam", "cam", "label:0"], cam(*C_OLD, push=0.45, dur=70), "teal", "light", [H(V_YOU), H(V_STO)],
       tags=[tag("POWER PEG", 88, y=1440, tone="warm")]),
    # 9 Unused for years. Never deleted.
    sc(W(48), [W(48), W(51)], ROOM_7, ["stonks:lean", "stonks:look:25"], cam([SX + 0.2, 1.55, 4.6], [SX + 0.55, 1.35, -0.6], 34, push=0.4, dur=60), "teal", "light",
       [H(V_YOU), at(V_STO, at=[SX + 0.2, 0, -0.55], yaw=0.2, pose="lean")]),
    # 10 Eight a.m. Ninety-seven emails arrive.
    sc(W(53), [W(53), W(56), W(58)], OFFICE, ["label:0", "screen:inbox", "stonks:look:10"], cam(*C_DESK, push=0.6, dur=70), "day", "light",
       [D_YOU_SIDE, at(D_STO, pose="scroll")], desk=True, screen="ok", transition="whip", tags=[tag("8:01 AM", 80, x=640, y=560)],
       sfx=[{"name": "ding", "beat": 1, "gain": 0.3}]),
    # 11 Each one says: Power Peg disabled.
    sc(W(59), [W(59), W(62)], OFFICE, ["cam", "cam"], cam(*C_SCREEN, push=0.35, dur=60), "day", "light", [H(D_YOU), H(D_STO)], desk=True, screen="inbox"),
    # 12 [stonks] Mark all read.
    sc(W(65), [W(65), W(67), W(67, at="end", plus=0.1)], OFFICE, ["stonks:click+stonks:talk:0.9", "screen:read", "stonks:proud"], cam([0.45, 1.45, 3.3], [0.0, 1.2, 0.2], 34, push=0.2, dur=30),
       "day", "light", [D_YOU_SIDE, at(D_STO, pose="click")], desk=True, screen="inbox", sfx=[{"name": "whoosh", "beat": 1, "gain": 0.3}]),
    # 13 Nine thirty. The market opens.
    sc(W(68), [W(68), W(70), W(72)], ROOM_ONE_D, ["label:0", "mood:doom", "shake"], cam(*C_WALL, push=1.0, dur=60), "teal", "dark", [H(V_YOU), H(V_STO)], transition="whip",
       tags=[tag("9:30 AM", 88, y=1440, tone="alert")], sfx=[{"name": "dun", "beat": 1, "gain": 0.3}]),
    # 14 Power Peg can't count what it has already traded,
    sc(W(73), [W(73), W(76), W(80)], OFFICE, ["screen:trading", "suit:panic", "stonks:look:-20"], cam(*C_DESK, push=0.5, dur=80), "doom", "dark",
       [at(D_YOU, pose="lean"), at(D_STO, at=[0.7, 0, -0.3], yaw=-0.25, pose="scroll")], desk=True, screen="ok"),
    # 15 so it never stops.
    sc(W(82), [W(82), W(84)], ROOM_ONE_D, ["label:0", "shake"], cam(*C_OLD, push=0.5, dur=40), "doom", "dark", [H(V_YOU), H(V_STO)],
       tags=[tag("4 MILLION TRADES", 56, y=1440, tone="alert")], sfx=[{"name": "tick", "beat": 0, "gain": 0.3, "dur": 1.3}]),
    # 16 [suit] Who's Power Peg?
    sc(W(86), [W(86), W(88, at="end", plus=0.1)], OFFICE, ["suit:shrug+suit:talk:1.1", "suit:look:-30"], cam(*C_FACE, push=0.15, dur=30), "doom", "dark",
       [at(D_YOU, pose="shrug"), at(D_STO, at=[0.7, 0, -0.3], yaw=-0.25, pose="scroll")], desk=True, screen="trading"),
    # 17 Your team blames the new code and removes it.
    sc(W(89), [W(89), W(91), W(96)], ROOM_ONE_D, ["stonks:point", "suit:point", "stonks:type"], cam(*C_LOW, push=0.5, dur=70), "doom", "dark",
       [at(V_YOU, pose="panic"), at(V_STO, at=[SX - 0.1, 0, 0.2], yaw=0.5, pose="relax")], transition="whip"),
    # 18 From the seven good servers.   (+pause: their lights go out)
    sc(W(98), [W(98), W(100), W(102, at="end", plus=0.5)], ROOM_GONE, ["cam", "cam", "stonks:proud"], cam(*C_WALL, push=0.9, dur=90), "doom", "dark",
       [H(V_YOU), at(V_STO, at=[SX - 1.2, 0, 0.9], yaw=0.9, pose="relax")], long=True),
    # 19 Power Peg was on those too.
    sc(W(103), [W(103), W(106)], ROOM_ALL, ["shake", "cam"], cam([SX - 1.3, 1.3, 2.6], [SX + 0.3, 1.3, -1.0], 40, push=0.4, dur=50), "doom", "dark", [H(V_YOU), H(V_STO)],
       sfx=[{"name": "slam", "beat": 0, "gain": 0.35}]),
    # 20 Now all eight are awake.
    sc(W(109), [W(109), W(111), W(113)], ROOM_ALL, ["suit:panic", "stonks:look:-40", "shake"], cam(*C_LOW, push=0.6, dur=60), "doom", "dark",
       [at(V_YOU, pose="slump"), at(V_STO, pose="relax")]),
    # 21 [suit] Put it back!
    sc(W(114), [W(114), W(116, at="end", plus=0.05)], ROOM_ALL, ["suit:beg+suit:talk:0.9", "suit:panic"], cam(*C_SUITV, push=0.2, dur=25), "doom", "dark",
       [at(V_YOU, yaw=0.1, pose="beg"), H(V_STO)]),
    # 22 This happened. Knight Capital, August twenty twelve.   (the regulator's own words)
    {"anchor": W(117), "component": "Quote", "theme": "light", "transition": "zoom", "beats": [W(117), W(119), W(121)],
     "props": {"source": "U.S. SEC · order of 16 Oct 2013", "text": "Ultimately, Knight lost over $460 million from these unwanted positions.",
               "mark": "over $460 million", "stamp": "1 AUG 2012", "note": "The regulator's exact words", "stampTop": 760}},
    # 23 Delete what you don't use.
    sc(W(124), [W(124), W(126), W(128)], ROOM_BIN, ["suit:point", "label:0", "stonks:look:-30"], cam([SX + 0.3, 1.5, 6.6], [SX + 0.2, 1.1, -0.2], 40, push=0.6, dur=70), "teal", "light",
       [at(V_YOU, at=[SX - 0.6, 0, 0.6], yaw=0.5, pose="relax"), at(V_STO, at=[SX + 0.1, 0, 0.4], yaw=0.3, pose="relax")], transition="whip",
       tags=[tag("DELETE OLD CODE", 60, y=1500, tone="good")]),
    # 24 It doesn't stay dead.   (the bin: its eye is still on)
    sc(W(129), [W(129), W(131), W(132, at="end", plus=0.3)], ROOM_BIN, ["cam", "cam", "cam"], cam([SX + 1.6, 1.7, 4.6], [SX + 1.0, 0.85, 0.8], 30, push=0.6, dur=60), "teal", "light",
       [H(V_YOU), H(V_STO)]),
    # 25 [stonks] Ninety-eight.
    sc(W(133, plus=-0.55), [W(133, plus=-0.55), W(133), W(133, at="end", plus=0.3)], OFFICE, ["screen:new", "stonks:scroll+stonks:talk:0.7", "stonks:shrug"],
       cam([0.3, 1.4, 3.6], [0.0, 1.15, 0.3], 34, push=0.4, dur=60), "day", "light", [H(D_YOU), at(D_STO, pose="relax")], desk=True, screen="read", transition="whip",
       long=True, sfx=[{"name": "ding", "beat": 0, "gain": 0.35}]),
]

sb = {"slug": "forty-five-minutes", "format": "skit", "genre": "horror", "bit": "mundane-monster", "topic_source": "plan",
      "theme": "light", "tail": 1.3,
      "emphasis": ["woke up", "forty-five minutes,", "four hundred and sixty million dollars.", "eight servers.", "seven.", "Nobody checks.", "Power Peg.",
                   "Never deleted.", "Ninety-seven emails", "Power Peg disabled.", "Mark all read.", "Nine thirty.", "never stops.", "Who's Power Peg?",
                   "seven good servers.", "all eight", "Put it back!", "Knight Capital,", "Delete", "stay dead.", "Ninety-eight."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes), "solids")
