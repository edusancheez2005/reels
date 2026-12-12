import json, math, random
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"
EP = "episodes/2026-12-12-the-ex"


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


RACK, RACK_D, LED_ON, LED_OFF, FAN = "#2b2f36", "#1c1f24", "#39ff88", "#20242a", "#0f1114"
ORANGE, ORANGE_D = "#f7931a", "#c46d0a"


def rack(x, z, lit):
    """A mining rack: a dark cabinet with rows of machines; green LEDs and fans on the front."""
    o = [box([x, 0.95, z], [1.0, 1.9, 0.6], RACK), box([x, 1.92, z], [1.04, 0.05, 0.64], RACK_D)]
    for r in range(5):
        y = 0.28 + r * 0.34
        o.append(box([x, y, z + 0.302], [0.92, 0.26, 0.01], "#3a3f48"))
        for k in (-0.3, 0.0, 0.3):
            o.append(cyl([x + k, y, z + 0.31], [0.09, 0.012], FAN, rot=[90, 0, 0]))
        o.append(box([x + 0.4, y + 0.08, z + 0.312], [0.05, 0.03, 0.01], LED_ON if lit else LED_OFF, glow=1 if lit else None))
        o.append(box([x - 0.12, y - 0.1, z + 0.312], [0.5, 0.02, 0.01], LED_ON if lit else LED_OFF, glow=0.8 if lit else None))
    if lit:
        o.append(box([x, 1.97, z + 0.2], [0.98, 0.05, 0.12], LED_ON, glow=1))
    return o


# ---------------------------------------------------------------- the Sichuan mining farm by the dam (x = 0), at night
def farm(lit="all", van=False):
    o = [box([0, 0.0, -2], [16, 0.04, 14], "#3b3f45")]
    for i in range(-7, 8):
        o.append(box([i * 1.0, 0.022, -2], [0.02, 0.005, 14], "#2e3237"))
    # the dam and its spillway far behind, mountains behind that
    o += [box([0, 2.6, -15], [18, 5.2, 1.0], "#5d646c"), box([0, 5.25, -15], [18, 0.15, 1.2], "#4a5057")]
    for wx in (-3.0, 0.0, 3.0):
        o.append(box([wx, 2.3, -14.45], [1.4, 4.6, 0.05], "#bfe8ff", glow=0.9))
    o += [box([0, 0.03, -12.5], [18, 0.02, 3.5], "#2f6f8f", glow=0.3)]
    for mx, mh, mr in ((-9, 9, 6), (-2, 11, 7), (6, 10, 6.5), (12, 8, 5)):
        o.append(cone([mx, mh / 2, -24], [mr, mh], "#1b2230"))
    # pylons with a power line
    for px in (-5.5, 5.5):
        o += [box([px, 2.5, -7], [0.12, 5.0, 0.12], "#6b7078"), box([px, 4.7, -7], [1.6, 0.08, 0.08], "#6b7078")]
    o.append(box([0, 4.65, -7], [11, 0.02, 0.02], "#888c92"))
    # two rows of racks behind the actors
    random.seed(4)
    n = 0
    for z in (-1.7, -3.1):
        for x in (-3.3, -2.2, -1.1, 0.0, 1.1, 2.2, 3.3):
            if lit == "all":
                on = True
            elif lit == "fifth":
                on = n % 5 == 2
            else:
                on = False
            o += rack(x, z, on)
            n += 1
    # a warehouse roof frame over the racks
    for x in (-3.9, 3.9):
        for z in (-0.9, -3.9):
            o.append(box([x, 1.6, z], [0.12, 3.2, 0.12], "#4a4f57"))
    # a lamp
    o += [box([-3.0, 3.1, -0.9], [0.5, 0.05, 0.2], "#ffe9a8", glow=1 if lit != "off" else None)]
    if van:
        o += small_van(1.75, 0.9)
    return o


def small_van(x, z):
    o = [box([x, 0.62, z], [1.25, 0.86, 0.72], "#f2f2ee"), box([x + 0.85, 0.48, z], [0.45, 0.58, 0.72], "#f2f2ee"),
         box([x + 1.075, 0.6, z], [0.01, 0.26, 0.62], "#7fb7d9", glow=0.3), box([x - 0.05, 0.62, z + 0.362], [0.9, 0.18, 0.01], ORANGE),
         box([x + 1.08, 0.28, z], [0.02, 0.12, 0.7], "#999999")]
    for wx in (x - 0.4, x + 0.8):
        for wz in (z - 0.36, z + 0.36):
            o.append(cyl([wx, 0.17, wz], [0.17, 0.1], "#141414", rot=[90, 0, 0]))
    return o


YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.35, 0, 0.6], "yaw": 0.25, "pose": "relax"}
STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.95, 0, 0.75], "yaw": -0.45, "pose": "relax"}
F_STO_HID = H(at(STO, at=[12, 0, 0]))
F_SOLO = [YOU, F_STO_HID]
F_TWO = [YOU, STO]

C_F_WIDE = ([1.0, 1.7, 6.6], [0.2, 1.3, -1.0], 36)
C_F_FULL = ([0.2, 1.2, 4.6], [-0.3, 0.95, 0.4], 30)
C_F_FACE = ([0.0, 1.55, 2.95], [-0.35, 1.5, 0.6], 28)
C_F_RACK = ([-1.9, 1.3, 1.2], [-0.4, 1.0, -1.7], 34)
C_F_LOW = ([0.4, 0.55, 3.6], [-0.2, 1.45, -1.5], 40)
C_F_VAN = ([1.6, 1.3, 4.2], [1.4, 0.85, 0.7], 34)
C_F_STK = ([1.3, 1.45, 3.0], [0.95, 1.4, 0.7], 28)

# ---------------------------------------------------------------- Texas (x = 60), bright day in the desert
TX = 60.0
SAND, CACT = "#d9b37c", "#3f7d3a"


def cactus(x, z, h):
    o = [cyl([x, h / 2, z], [0.16, h], CACT), ball([x, h, z], 0.16, CACT)]
    o += [cyl([x + 0.3, h * 0.55, z], [0.1, 0.35], CACT, rot=[0, 0, 90]), cyl([x + 0.45, h * 0.7, z], [0.1, 0.4], CACT), ball([x + 0.45, h * 0.9, z], 0.1, CACT)]
    o += [cyl([x - 0.25, h * 0.45, z], [0.09, 0.3], CACT, rot=[0, 0, 90]), cyl([x - 0.38, h * 0.58, z], [0.09, 0.32], CACT), ball([x - 0.38, h * 0.74, z], 0.09, CACT)]
    return o


def clock(cx, cy, cz, minutes, r=0.62):
    """A big clock on a post. minutes = elapsed minutes since 12:00."""
    o = [cyl([cx, cy / 2, cz - 0.05], [0.07, cy], "#5a4632"),
         cyl([cx, cy, cz - 0.04], [r + 0.07, 0.06], "#2a2a2a", rot=[90, 0, 0]), cyl([cx, cy, cz], [r, 0.06], "#fbf8ef", rot=[90, 0, 0])]
    for i in range(12):
        a = math.radians(i * 30)
        L = 0.14 if i % 3 == 0 else 0.08
        o.append(box([cx + math.sin(a) * (r - 0.1), cy + math.cos(a) * (r - 0.1), cz + 0.035], [0.03, L, 0.01], "#222222", rot=[0, 0, -i * 30]))
    am = math.radians(minutes / 60 * 360)
    ah = math.radians(minutes / 720 * 360)
    lm, lh = r * 0.82, r * 0.52
    o.append(box([cx + math.sin(am) * lm / 2, cy + math.cos(am) * lm / 2, cz + 0.05], [0.045, lm, 0.012], "#c0262e", rot=[0, 0, -math.degrees(am)]))
    o.append(box([cx + math.sin(ah) * lh / 2, cy + math.cos(ah) * lh / 2, cz + 0.055], [0.06, lh, 0.012], "#222222", rot=[0, 0, -math.degrees(ah)]))
    o.append(cyl([cx, cy, cz + 0.06], [0.05, 0.02], "#222222", rot=[90, 0, 0]))
    return o


def tower(x, z, n, s=0.3, glow=False):
    o = []
    for i in range(n):
        o.append(box([x, s / 2 + i * s, z], [s * 0.96, s * 0.96, s * 0.96], ORANGE if i % 2 == 0 else ORANGE_D, glow=0.35 if glow else None))
    return o


def texas(minutes=10, puzzle=10, clock_on=True):
    o = [box([TX, 0.0, -4], [40, 0.04, 24], SAND)]
    random.seed(9)
    for i in range(40):
        o.append(ball([TX + random.uniform(-9, 9), 0.02, random.uniform(-14, 2)], random.uniform(0.04, 0.12), "#b89462"))
    # mesas on the horizon
    for mx, w, h in ((-10, 6, 2.4), (-3, 4, 1.6), (7, 7, 2.8), (14, 5, 2.0)):
        o.append(box([TX + mx, h / 2, -26], [w, h, 3], "#b5683c"))
        o.append(box([TX + mx, h + 0.1, -26], [w + 0.3, 0.2, 3.2], "#9b5531"))
    o += cactus(TX - 3.2, -3.5, 1.7) + cactus(TX + 3.6, -5.5, 2.1) + cactus(TX - 5.5, -8, 1.9)
    # a row of racks in the sun, under a simple shade roof, a power line
    for x in (-2.6, -1.5, -0.4, 0.7, 1.8):
        o += rack(TX + x, -4.2, True)
    o.append(box([TX - 0.4, 2.4, -4.2], [6.0, 0.08, 1.4], "#9aa3ad"))
    for x in (-3.3, 2.5):
        o.append(box([TX + x, 1.2, -4.2], [0.08, 2.4, 0.08], "#9aa3ad"))
    if clock_on:
        o += clock(TX + 1.55, 2.35, -1.2, minutes)
    if puzzle:
        o += tower(TX - 1.75, -1.0, puzzle)
    return o


T_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [TX - 0.45, 0, 0.9], "yaw": 0.35, "pose": "relax"}
T_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [TX + 0.6, 0, 1.0], "yaw": -0.45, "pose": "relax"}
T_HID = [H(at(T_YOU, at=[TX + 15, 0, 0])), H(at(T_STO, at=[TX + 16, 0, 0]))]

C_T_WIDE = ([TX + 0.7, 1.75, 7.4], [TX + 0.1, 1.35, -1.0], 38)
C_T_TWO = ([TX + 0.25, 1.45, 4.3], [TX + 0.05, 1.3, 0.8], 32)
C_T_SUIT = ([TX - 0.1, 1.55, 3.0], [TX - 0.45, 1.5, 0.9], 28)
C_T_STO = ([TX + 0.85, 1.42, 2.9], [TX + 0.6, 1.36, 1.0], 28)
C_T_CLOCK = ([TX + 1.45, 2.3, 1.8], [TX + 1.55, 2.3, -1.2], 30)
C_T_TOWER = ([TX - 1.2, 1.5, 3.6], [TX - 1.65, 1.45, -1.0], 36)
C_T_BACK = ([TX - 0.3, 1.6, 4.0], [TX + 0.9, 1.9, -1.2], 34)   # over the suit's shoulder at the clock


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="sky", tags=None, sfx=None, stamp=None, long=False, transition="cut"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


N, D, DT, LT = "night", "day", "dark", "light"
F_ON, F_OFF, F_FIFTH, F_VAN = farm("all"), farm("off"), farm("fifth"), farm("off", van=True)
RECEIPT = {"src": "receipt.png", "chrome": "browser", "width": 1000, "url": "theblock.co", "source": "The Block, 3 July 2021"}

scenes = [
    # 1 In twenty twenty-one, China dumped its bitcoin miners,
    sc(W(0), [W(0), W(4)], F_ON, ["label:0+suit:proud", "suit:panic"], cam([0.5, 1.7, 6.6], [-0.2, 1.3, -1.0], 36, push=0.9, dur=90), "blue", DT, F_SOLO,
       tags=[tag("38% WENT DARK", 72, y=1440)]),
    # 2 and over a third of all mining switched off in a month.
    sc(W(8), [W(8), W(15)], F_OFF, ["suit:panic", "suit:slump"], cam(*C_F_RACK, push=0.6, dur=80), N, DT, [at(YOU, pose="panic"), F_STO_HID]),
    # 3 Yours included: a warehouse of computers in Sichuan,
    sc(W(20), [W(20), W(23), W(27)], F_ON, ["suit:point", "cam", "suit:proud"], cam(*C_F_LOW, push=0.7, dur=90), N, DT, F_SOLO),
    # 4 solving the puzzle that adds bitcoin payments.
    sc(W(28), [W(28), W(32)], F_ON, ["suit:type", "suit:genius"], cam(*C_F_FULL, push=0.5, dur=70), N, DT, F_SOLO),
    # 5 May: Beijing vows a crackdown.
    sc(W(35), [W(35), W(37), W(39)], F_ON, ["suit:scroll", "suit:scroll", "suit:panic"], cam(*C_F_FACE, push=0.3, dur=60), "doom", DT, F_SOLO,
       sfx=[{"name": "dun", "beat": 2, "offset": 0.45, "gain": 0.22}]),
    # 6 [suit] What did I do?
    sc(W(40, plus=-0.1), [W(40, plus=-0.1), W(43, at="end", plus=0.08)], F_ON, ["suit:beg+suit:talk:0.95", "suit:beg"],
       cam([0.1, 1.5, 2.6], [-0.35, 1.45, 0.6], 30, push=0.15, dur=30), "doom", DT, [at(YOU, pose="beg"), F_STO_HID]),
    # 7 It's not you. It's "financial risks".
    sc(W(44), [W(44), W(47)], F_ON, ["suit:beg", "suit:slump"], cam(*C_F_FULL, push=0.4, dur=70), "doom", DT, [at(YOU, pose="beg"), F_STO_HID]),
    # 8 June: Sichuan cuts your power.
    sc(W(50), [W(50), W(51)], F_ON, ["suit:relax", "suit:think"], cam(*C_F_WIDE, push=0.5, dur=50), N, DT, F_SOLO),
    # 9 ... power. (lights out)
    sc(W(52), [W(52), W(54, at="end", plus=0.05)], F_OFF, ["suit:panic", "suit:slump"], cam(*C_F_LOW, push=0.2, dur=20), N, DT,
       [at(YOU, pose="panic"), F_STO_HID], sfx=[{"name": "slam", "beat": 1, "offset": 0.0, "gain": 0.25}]),
    # 10 [stonks] I brought a van.
    sc(W(55, plus=-0.12), [W(55, plus=-0.12), W(58, at="end", plus=0.05)], F_VAN, ["stonks:in+stonks:proud+stonks:talk:0.95", "stonks:point"],
       cam([1.0, 1.3, 5.4], [0.95, 0.95, 1.2], 38, push=0.3, dur=40), N, DT, [at(YOU, pose="slump"), at(STO, at=[0.55, 0, 1.75], yaw=0.35)]),
    # 11 You need a plane, train and boat.
    sc(W(59), [W(59), W(62), W(65, at="end", plus=0.05)], F_VAN, ["suit:facepalm", "stonks:shrug", "stonks:relax"],
       cam([0.9, 1.9, 7.6], [0.4, 1.1, -1.0], 38, push=0.5, dur=70), N, DT, [at(YOU, pose="facepalm"), at(STO, at=[0.55, 0, 1.75], yaw=0.35)],
       sfx=[{"name": "trombone", "beat": 2, "offset": 0.0, "gain": 0.2}]),
    # 12 By August, America mines the most bitcoin.
    sc(W(66), [W(66), W(68), W(71)], texas(puzzle=0, clock_on=False), ["cam", "label:0", "cam"], cam(*C_T_WIDE, push=1.0, dur=90), D, LT,
       [T_YOU, H(at(T_STO, at=[TX + 16, 0, 0]))], tags=[tag("US #1", 110, y=1440)]),
    # 13 [suit] I'm seeing Texas.
    sc(W(73, plus=-0.1), [W(73, plus=-0.1), W(75, at="end", plus=0.08)], texas(puzzle=0, clock_on=False), ["suit:phone+suit:talk:1.0", "suit:proud"],
       cam(*C_T_SUIT, push=0.15, dur=30), D, LT, [at(T_YOU, pose="phone"), H(at(T_STO, at=[TX + 16, 0, 0]))]),
    # 14 [stonks] Already?
    sc(W(76, plus=-0.1), [W(76, plus=-0.1), W(76, at="end", plus=0.1)], texas(puzzle=0, clock_on=False), ["stonks:in+stonks:think+stonks:talk:0.7", "stonks:shrug"],
       cam(*C_T_STO, push=0.15, dur=30), D, LT, [at(T_YOU, pose="proud"), T_STO]),
    # 15 Bitcoin wants a new batch of payments every ten minutes.
    sc(W(77), [W(77), W(83), W(85)], texas(minutes=10, puzzle=0), ["cam", "cam", "label:0"], cam(*C_T_CLOCK, push=0.6, dur=90), D, LT, T_HID,
       tags=[tag("10 MIN", 110, y=1440)], sfx=[{"name": "ding", "beat": 2, "offset": 0.6, "gain": 0.18}]),
    # 16 Without you, one took over two hours.
    sc(W(87), [W(87), W(91)], texas(minutes=129, puzzle=0), ["suit:relax", "label:0"], cam(*C_T_BACK, push=0.5, dur=70), D, LT,
       [T_YOU, H(at(T_STO, at=[TX + 16, 0, 0]))], tags=[tag("2+ HOURS", 96, y=1440)]),
    # 17 So its puzzle gets
    sc(W(94), [W(94), W(96)], texas(minutes=129, puzzle=10), ["cam", "cam"], cam(*C_T_TOWER, push=0.4, dur=40), D, LT, T_HID),
    # 18 twenty-eight percent easier.
    sc(W(98), [W(98), W(100)], texas(minutes=129, puzzle=7), ["label:0", "cam"], cam(*C_T_TOWER, push=0.2, dur=40), D, LT, T_HID,
       tags=[tag("-28%", 130, y=1440)], sfx=[{"name": "whoosh", "beat": 0, "offset": -0.1, "gain": 0.18}]),
    # 19 Biggest drop ever.
    sc(W(101), [W(101), W(102)], texas(minutes=10, puzzle=7), ["stonks:proud", "stamp"], cam(*C_T_WIDE, push=0.4, dur=50), D, LT,
       [at(T_YOU, pose="think"), T_STO], stamp={"text": "RECORD", "x": 540, "y": 1450, "size": 150, "tone": "alert", "rot": -6}),
    # 20 (pause) It never loved you. It loves ten minutes.
    sc(W(103, at="end", plus=0.1), [W(103, at="end", plus=0.1), W(104), W(108)], texas(minutes=10, puzzle=7),
       ["suit:look:30", "suit:think", "cam"], cam([TX + 0.9, 1.75, 4.6], [TX + 1.1, 1.8, -0.2], 38, push=0.35, dur=90), D, LT, [at(T_YOU, at=[TX + 0.7, 0, 0.7], yaw=-0.1), H(at(T_STO, at=[TX + 16, 0, 0]))],
       sfx=[{"name": "crickets", "beat": 0, "offset": 0.1, "gain": 0.25, "dur": 1.0}]),
    # 21 By September, Cambridge estimates a fifth is back in China.
    sc(W(112), [W(112), W(115), W(117)], F_FIFTH, ["cam", "cam", "label:0"], cam([0.6, 3.4, 7.8], [0.0, 1.0, -2.4], 44, push=0.8, dur=100), N, DT, [H(at(YOU, at=[12, 0, 0])), F_STO_HID],
       tags=[tag("1 IN 5", 110, y=1440)]),
    # 22 [stonks] Never left.
    sc(W(122, plus=-0.15), [W(122, plus=-0.15), W(123, at="end", plus=0.05)], F_FIFTH, ["stonks:in+stonks:wave+stonks:talk:0.85", "stonks:relax"],
       cam([0.5, 1.45, 1.9], [0.0, 1.35, -1.0], 30, push=0.15, dur=30), N, DT,
       [H(at(YOU, at=[12, 0, 0])), at(STO, at=[0.0, 0, -1.05], yaw=0.0)]),
    # 23 All real: China, twenty twenty-one.
    {"anchor": W(124), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(124), W(126), W(128)],
     "props": dict(RECEIPT, cam=[{"x": 0.5, "y": 0.12, "zoom": 1.0}, {"x": 0.5, "y": 0.2, "zoom": 1.1}, {"x": 0.5, "y": 0.84, "zoom": 1.0}],
                   marks=[{"beat": 0, "kind": "box", "x": 20, "y": 90, "w": 700, "h": 320},
                          {"beat": 2, "kind": "underline", "x": 30, "y": 1615, "w": 610, "h": 44}])},
    # 24 Miners come and go. Bitcoin adjusts its puzzle and carries on.  (held last frame)
    sc(W(129), [W(129), W(133), W(136)], texas(minutes=10, puzzle=7), ["suit:relax+stonks:relax", "label:0", "cam"], cam(*C_T_WIDE, push=0.8, dur=120), D, LT,
       [T_YOU, T_STO], tags=[tag("IT ADJUSTS", 84, y=1440)], long=True),
]

sb = {"slug": "the-ex", "format": "skit", "genre": "breakup", "bit": "breakup-cliches", "topic_source": "plan",
      "theme": "dark", "tail": 1.5, "captionScrim": True,
      "emphasis": ["dumped", "over a third", "switched off", "Yours included:", "Sichuan,", "the puzzle", "crackdown.", "What did I do?",
                   "It's not you.", "\"financial risks\".", "cuts your power.", "I brought a van.", "plane, train and boat.", "America",
                   "I'm seeing Texas.", "Already?", "ten minutes.", "two hours.", "twenty-eight percent", "Biggest drop ever.",
                   "never loved you.", "a fifth", "Never left.", "carries on."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
