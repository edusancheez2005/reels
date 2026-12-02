import json, math

EP = "episodes/2026-12-02-buffett"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"


def W(n, **kw):
    d = {"word": n}; d.update(kw); return d


def cam(pos, look, fov, push=0.25, dur=70):
    p2 = [pos[0] + (look[0] - pos[0]) * push / 4, pos[1], pos[2] - push]
    return [{"pos": pos, "look": look, "fov": fov, "beat": -1}, {"pos": p2, "look": look, "fov": fov, "beat": 0, "dur": dur}]


def tag(text, size=84, x=540, y=1440, tone=None, raw=False):
    while len(text) * (size * 0.66 + 4) + size > min(760, 2 * min(x - 120, 920 - x)):
        size -= 2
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


GOLD, RED, CREAM, INK = "#f2c230", "#e8262b", "#f4ecd8", "#15171d"
PAN, PAN2 = "#6a4a2c", "#4a321f"


def H(a): return dict(a, hidden=True)


def P(a, x=0.0, **kw):
    d = dict(a, at=[a["at"][0] + x, 0, a["at"][2]]); d.update(kw); return d


def desk(x, z, w=1.2, d=0.62, h=0.78):
    return [box([x, h, z], [w, 0.05, d], "#7a5230"), box([x - w / 2 + 0.05, h / 2, z], [0.08, h, d - 0.06], PAN2),
            box([x + w / 2 - 0.05, h / 2, z], [0.08, h, d - 0.06], PAN2), box([x, h * 0.55, z - d / 2 + 0.03], [w - 0.1, h * 0.6, 0.03], PAN2)]


def reports(x, y, z, n=5, yaw=0):
    cols = [CREAM, "#e8dfc8", "#f7f1e2"]
    out = [box([x, y + 0.012 + i * 0.024, z], [0.24, 0.022, 0.32], cols[i % 3], rot=[0, yaw + (i * 7) % 10 - 5, 0]) for i in range(n)]
    return out


def can(x, y, z, s=1.0):
    """a red soda can, white band: no brand marks"""
    return [cyl([x, y + 0.062 * s, z], [0.033 * s, 0.124 * s], RED), cyl([x, y + 0.07 * s, z], [0.0335 * s, 0.03 * s], "#f6f6f6"),
            cyl([x, y + 0.126 * s, z], [0.028 * s, 0.006 * s], "#c9ccd2")]


def apple(x, y, z, s=1.0):
    return [ball([x, y + 0.05 * s, z], 0.05 * s, "#c8202a"), cyl([x, y + 0.11 * s, z], [0.005 * s, 0.03 * s], "#4a321f"),
            box([x + 0.018 * s, y + 0.115 * s, z], [0.03 * s, 0.004 * s, 0.016 * s], "#3a9a3a", rot=[0, 0, 25])]


def lamp(x, y, z, on=True):
    return [cyl([x, y + 0.01, z], [0.07, 0.02], "#2b2f36"), cyl([x, y + 0.2, z], [0.012, 0.38], "#2b2f36"),
            cone([x, y + 0.42, z], [0.11, 0.14], "#1d5a3a"), ball([x, y + 0.37, z], 0.035, "#fff2c4", glow=1 if on else None)]


def chair(x, z, yaw=0):
    return [box([x, 0.46, z], [0.5, 0.08, 0.48], "#5a2f22", rot=[0, yaw, 0]), box([x, 0.85, z - 0.22], [0.5, 0.7, 0.08], "#5a2f22", rot=[0, yaw, 0]),
            cyl([x, 0.22, z], [0.04, 0.44], "#2b2f36"), cyl([x, 0.03, z], [0.26, 0.04], "#2b2f36")]


# ---------------------------------------------------------------- the office (x = 0): wood panels, a window, a desk of reports
def office(window="#ffe6b0"):
    out = [box([0, 0.02, 0.5], [12, 0.04, 9], "#5a4632"), box([0, 2.3, -2.5], [12, 4.6, 0.1], PAN)]
    for i in range(-3, 4):
        out.append(box([i * 1.5, 2.3, -2.44], [0.1, 4.6, 0.06], PAN2))
    out += [box([0, 0.95, -2.44], [12, 0.12, 0.06], PAN2), box([0, 3.3, -2.44], [12, 0.14, 0.06], PAN2)]
    # a window behind him, a picture frame, a bookshelf of annual reports
    out += [box([-1.55, 2.15, -2.42], [1.3, 1.6, 0.05], PAN2), box([-1.55, 2.15, -2.39], [1.15, 1.45, 0.02], window, glow=0.95),
            box([-1.55, 2.15, -2.37], [0.05, 1.45, 0.02], PAN2), box([-1.55, 2.15, -2.37], [1.15, 0.05, 0.02], PAN2)]
    out += [box([1.6, 2.2, -2.42], [0.8, 0.6, 0.04], GOLD), box([1.6, 2.2, -2.39], [0.68, 0.48, 0.02], "#2f4f6b")]
    out += [box([2.9, 1.1, -2.25], [1.2, 2.2, 0.35], PAN2)]
    for r in range(4):
        for k in range(8):
            out.append(box([2.42 + k * 0.13, 0.42 + r * 0.5, -2.1], [0.08, 0.36, 0.25], [CREAM, "#2f4f6b", "#7a2f2a", "#e8dfc8"][(k + r) % 4]))
    return out


DX, DZ, DH = 0.55, 0.3, 0.805
YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.35, 0, 0], "yaw": 0.3, "pose": "relax"}
STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [-9.0, 0, -0.25], "yaw": 0.25, "pose": "relax"}
NOBODY = [H(YOU), H(STO)]


def office_scene(window="#ffe6b0", extra=None, stack=5, on=True, chair_=False):
    out = office(window) + desk(DX, DZ) + reports(DX - 0.25, DH, DZ + 0.02, stack) + can(DX + 0.28, DH, DZ + 0.12) + lamp(DX + 0.42, DH, DZ - 0.15, on)
    if chair_: out += chair(-0.2, -0.05, 15)
    return out + (extra or [])


WIDE = ([0.0, 1.45, 4.0], [-0.12, 1.12, 0], 36)

# ---------------------------------------------------------------- 1942: three share certificates on a table (x = 12)
KX = 12.0
def cert(x, y, z, rot=0, lift=0.0, glow=0.7):
    return [box([x, y + 0.006 + lift, z], [0.3, 0.008, 0.21], "#c9a24a", rot=[0, rot, 0]),
            box([x, y + 0.012 + lift, z], [0.27, 0.006, 0.18], "#fbf5e3", glow=glow, rot=[0, rot, 0]),
            cyl([x + 0.08, y + 0.018 + lift, z + 0.05], [0.025, 0.004], "#b8892f", glow=0.6)]
KID = [box([KX, 0.02, 0.5], [9, 0.04, 7], "#8a6a4a"), box([KX, 2.3, -2.2], [9, 4.6, 0.1], "#cfd9c8"),
       box([KX, 0.9, -2.14], [9, 0.08, 0.04], "#a8b6a0"),
       box([KX, 0.7, 0.2], [1.1, 0.05, 0.7], "#7a5230"), box([KX - 0.48, 0.35, 0.2], [0.06, 0.7, 0.6], PAN2), box([KX + 0.48, 0.35, 0.2], [0.06, 0.7, 0.6], PAN2)]
KID += cert(KX - 0.3, 0.725, 0.2, -8) + cert(KX, 0.725, 0.26, 4) + cert(KX + 0.3, 0.725, 0.18, 10)
KID += [cyl([KX + 0.4, 0.73 + i * 0.012, -0.02], [0.05, 0.01], GOLD, glow=0.7) for i in range(5)]
KID += [box([KX - 1.6, 2.0, -2.12], [0.9, 1.2, 0.04], "#fff2c4", glow=0.9), box([KX - 1.6, 2.0, -2.1], [0.04, 1.2, 0.02], PAN2)]

# a company as a block of stone; three thin slices lift out of it (x = 12, z = -0.3, on the same table)
def company(lift=0.0):
    """a company as an office block; three thin slices cut off its end and pulled out (three shares)"""
    out = [box([KX + 1.7, 0.75, -0.3], [0.9, 1.5, 0.9], "#9aa7b8"), box([KX + 1.7, 1.52, -0.3], [0.95, 0.05, 0.95], "#6b7686")]
    for r in range(5):
        for k in range(3):
            out.append(box([KX + 1.45 + k * 0.25, 0.3 + r * 0.27, 0.156], [0.16, 0.14, 0.01], "#fff2c4", glow=0.8))
    for i in range(3):
        out.append(box([KX + 1.7 + 0.5 + (i + 1) * (0.1 + 0.12 * lift), 0.75, -0.3 + 0.08 * i * lift], [0.05, 1.5, 0.9], GOLD, glow=0.9))
    return out


# ---------------------------------------------------------------- 1965: the mill by the river (x = 24, sky backdrop)
MX = 24.0
MILL = [box([MX, 0.02, 0.5], [20, 0.04, 12], "#7c8a5a"), box([MX, 0.03, -1.4], [20, 0.02, 1.2], "#4f7fa8", glow=0.15)]
MILL += [box([MX, 1.6, -4.2], [8.5, 3.2, 2.2], "#8b3a2e"), box([MX, 3.3, -4.2], [8.7, 0.2, 2.4], "#4a2a22"),
         box([MX - 3.2, 2.2, -4.2], [1.6, 4.4, 2.3], "#7a3328"), box([MX - 3.2, 4.5, -4.2], [1.8, 0.2, 2.5], "#4a2a22"),
         cyl([MX + 3.4, 3.8, -5.0], [0.28, 3.6], "#6b2a22"), cyl([MX + 2.2, 3.4, -5.2], [0.22, 2.8], "#6b2a22")]
for r in range(3):
    for k in range(12):
        MILL.append(box([MX - 2.6 + k * 0.6, 0.6 + r * 0.95, -3.08], [0.32, 0.55, 0.02], "#f6d98a", glow=0.55))
for r in range(4):
    MILL.append(box([MX - 3.2, 0.7 + r * 0.95, -3.03], [0.4, 0.5, 0.02], "#f6d98a", glow=0.55))
MYOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [MX - 0.3, 0, 0.6], "yaw": 0.0, "pose": "relax"}

# ---------------------------------------------------------------- bitcoin on a plinth, dark room (x = 36)
BXX = 36.0
BTC = [box([BXX, 0.02, 0], [9, 0.04, 6], "#1b2333"), box([BXX, 2.3, -2.4], [10, 4.6, 0.1], "#141b28"),
       cyl([BXX, 0.45, 0.0], [0.45, 0.9], "#2a3346"), cyl([BXX, 0.92, 0.0], [0.5, 0.05], "#3a4560"),
       cyl([BXX, 1.3, 0.0], [0.32, 0.06], "#f7931a", rot=[90, 0, 0], glow=0.8), cyl([BXX, 1.3, 0.035], [0.25, 0.02], "#ffb04a", rot=[90, 0, 0], glow=1),
]


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, long=False, transition="cut"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors, "autoSfx": False}
    if tags: p["tags"] = tags
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


scenes = [
    # 1 Warren Buffett, the investor who turned a failing textile mill   (his office, morning light; the stand-in reading reports)
    sc(W(0), [W(0), W(3)], office_scene(), ["label:0+label:1", "suit:think"], cam(*WIDE, push=0.5, dur=80),
       "teal", "light", [P(YOU, yaw=0.35, pose="scroll"), H(STO)],
       tags=[tag("DIED AT 96", 90, y=1430, tone="warm"), tag("cartoon stand-in", 38, x=440, y=560, raw=True)]),
    # 2 into a trillion-dollar company,   (the mill, then the tag)
    sc(W(8), [W(8), W(12)], MILL, ["cam", "label:0"], cam([MX + 0.4, 1.4, 5.2], [MX, 1.8, -3.0], 44, push=0.6, dur=80),
       "day", "light", [H(MYOU), H(STO)], backdrop="sky", tags=[tag("$1 TRILLION", 88, y=1430, tone="warm")]),
    # 3 died yesterday at ninety-six.   (the office at dusk, chair empty, lamp on)
    sc(W(14), [W(14), W(17)], office_scene("#7a8fc0", chair_=True), ["cam", "label:0"], cam([0.9, 1.35, 3.4], [0.2, 1.0, 0], 34, push=0.3, dur=70),
       "blue", "dark", NOBODY, tags=[tag("1 DEC 2026", 72, y=1430)]),
    # 4 Berkshire Hathaway says he passed away peacefully.
    {"anchor": W(18), "component": "Quote", "theme": "light", "transition": "zoom", "beats": [W(20), W(22)],
     "props": {"source": "Berkshire Hathaway statement · 1 Dec 2026", "text": "…passed away peacefully today at the age of 96.", "mark": "peacefully", "note": "Exact words, via Business Wire"}},
    # 5 In 1942, aged eleven,   (three share certificates on a table)
    sc(W(25), [W(25), W(28)], KID, ["cam", "label:0"], cam([KX + 0.1, 2.05, 1.45], [KX, 0.72, 0.18], 38, push=0.2, dur=80),
       "day", "light", NOBODY, transition="whip", tags=[tag("1942 · AGE 11", 80, y=1430)]),
    # 6 he spent a hundred and fourteen dollars on three shares,
    {"anchor": W(30), "component": "BigNumber", "theme": "light", "transition": "cut", "moving": True, "beats": [W(32), W(35), W(38)],
     "props": {"value": 114.75, "decimals": 2, "prefix": "$", "from": 0, "chip": "11 MARCH 1942", "label": "three shares: his first stock", "tone": "accent"}},
    # 7 small slices of a company.
    sc(W(40), [W(40), W(41)], KID + company(0.35), ["cam", "label:0"],
       [{"pos": [KX + 2.3, 1.5, 4.6], "look": [KX + 1.95, 0.8, -0.3], "fov": 36, "beat": -1}, {"pos": [KX + 2.25, 1.5, 4.3], "look": [KX + 1.95, 0.8, -0.3], "fov": 36, "beat": 0, "dur": 50}],
       "day", "light", NOBODY, tags=[tag("3 SHARES", 80, y=1430, tone="warm")]),
    # 8 In 1965, he took control of Berkshire,   (the mill, the stand-in walks in)
    sc(W(45), [W(45), W(48), W(52)], MILL, ["label:0", "suit:in", "suit:think"], cam([MX + 0.5, 1.45, 6.2], [MX - 0.2, 1.4, -2.0], 40, push=0.5, dur=80),
       "day", "light", [MYOU, H(STO)], backdrop="sky", transition="whip", tags=[tag("1965", 96, y=1430)]),
    # 9 then a struggling textile company.
    sc(W(53), [W(53), W(55)], MILL, ["cam", "label:0"], cam([MX - 1.6, 1.0, 2.8], [MX + 0.2, 1.9, -3.5], 46, push=0.3, dur=60),
       "day", "light", [P(MYOU, yaw=-0.5), H(STO)], backdrop="sky", tags=[tag("TEXTILE MILL", 80, y=1430)]),
    # 10 He later called those mills probably his worst investment ever.
    sc(W(58), [W(58), W(64)], MILL, ["suit:shrug", "label:0"], cam([MX + 0.1, 1.45, 2.9], [MX - 0.3, 1.35, 0.5], 30, push=0.2, dur=60),
       "day", "light", [P(MYOU, yaw=0.15), H(STO)], backdrop="sky", tags=[tag("WORST INVESTMENT", 64, y=1430)]),
    # 11 Then he made Berkshire a buyer of businesses:   (back in the office: reports piling up)
    sc(W(68), [W(68), W(72)], office_scene(stack=12), ["suit:think", "suit:point"], cam([0.6, 1.45, 3.4], [0.1, 1.15, 0], 34, push=0.3, dur=70),
       "day", "light", [P(YOU, yaw=0.45), H(STO)], transition="whip"),
    # 12 Geico insurance, and big pieces of Coca-Cola and Apple.   (close on the desk: can, apple; tags name them)
    sc(W(76), [W(76), W(82), W(84)], office_scene(stack=12, extra=apple(DX + 0.12, DH, DZ + 0.18) + can(DX + 0.2, DH, DZ + 0.2, 1.0)),
       ["label:0", "label:1", "label:2"], cam([DX + 0.2, 1.3, DZ + 1.25], [DX + 0.1, 0.92, DZ], 34, push=0.15, dur=90),
       "day", "light", NOBODY, long=True,
       tags=[tag("GEICO", 70, x=320, y=600), tag("COCA-COLA", 70, x=560, y=760), tag("APPLE", 70, x=700, y=920)]),
    # 13 Over sixty years, its shares grew about twenty percent a year on average.
    sc(W(85), [W(85), W(92)], office_scene("#ffd59a", stack=30), ["suit:relax", "label:0"], cam([1.6, 1.6, 3.9], [0.2, 1.05, 0], 36, push=0.4, dur=110),
       "pink", "light", [P(YOU, yaw=0.6, pose="scroll"), H(STO)], long=True, tags=[tag("60 YEARS", 84, y=1430)]),
    # 14 America's five hundred biggest companies, taken together, averaged about ten percent.
    {"anchor": W(98), "component": "Growth", "theme": "light", "transition": "zoom", "moving": True, "long": True, "beats": [W(98), W(107)],
     "props": {"items": [{"label": "Berkshire", "value": 19.9, "display": "19.9%"},
                         {"label": "S&P 500", "value": 10.4, "display": "10.4%"}]}},
    # 15 Crypto fans remember one line.
    sc(W(109), [W(109), W(112), W(114)], BTC, ["cam", "cam", "label:0"], cam([BXX + 0.3, 1.4, 3.0], [BXX, 1.15, 0], 34, push=0.4, dur=60),
       "night", "dark", NOBODY, transition="whip", tags=[tag("BITCOIN", 80, y=1430, tone="warm")]),
    # 16 In 2018, he called bitcoin probably rat poison squared.
    {"anchor": W(117), "component": "Quote", "theme": "dark", "transition": "cut", "beats": [W(117), W(121)],
     "props": {"source": "Warren Buffett on bitcoin · Berkshire annual meeting, May 2018 (CNBC)", "text": "Probably rat poison squared.", "mark": "rat poison squared", "stamp": "2018", "note": "His words, as reported by CNBC and CoinDesk"}},
    # 17 He gave away about sixty-six billion dollars.
    {"anchor": W(124), "component": "BigNumber", "theme": "light", "transition": "zoom", "moving": True, "beats": [W(125), W(128), W(130)],
     "props": {"value": 66, "prefix": "$", "suffix": "B", "from": 0, "chip": "GIVEN AWAY SINCE 2006", "label": "in Berkshire stock, to charity", "tone": "good"}},
    # 18 The lesson is time. He kept his gains invested, so they earned gains of their own.   (the office, golden hour, chair empty)
    sc(W(131), [W(131), W(140)], office_scene("#ffc070", stack=30, chair_=True), ["cam", "cam"], cam([1.2, 1.4, 4.4], [0.1, 1.05, 0], 36, push=0.6, dur=130),
       "pink", "light", NOBODY, long=True),
    # 19 Shares that cost seven dollars in 1962 were worth over eight hundred thousand dollars each last year.
    sc(W(147), [W(147), W(150), W(153)], KID, ["cam", "label:0", "cam"], cam([KX - 0.1, 1.7, 1.2], [KX + 0.05, 0.72, 0.2], 36, push=0.15, dur=90),
       "day", "light", NOBODY, transition="whip", tags=[tag("$7 · 1962", 84, y=1430)]),
    {"anchor": W(155), "component": "BigNumber", "theme": "light", "transition": "zoom", "moving": True, "long": True, "beats": [W(155), W(161), W(163)],
     "props": {"value": 809350, "prefix": "$", "from": 7, "chip": "$7 A SHARE IN 1962", "label": "per share, May 2025", "tone": "good"}},
]

sb = {"slug": "buffett", "format": "character", "topic_source": "breaking", "theme": "light", "tail": 1.6,
      "emphasis": ["Warren Buffett,", "trillion-dollar company,", "ninety-six.", "peacefully.", "eleven,", "three shares,", "nineteen sixty-five,",
                   "struggling textile company.", "worst investment ever.", "buyer of businesses:", "Coca-Cola", "Apple.", "twenty percent",
                   "about ten percent.", "rat poison squared.", "sixty-six billion dollars.", "The lesson is time.", "gains of their own.",
                   "seven dollars", "eight hundred thousand dollars"],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
