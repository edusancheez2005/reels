import json

EP = "episodes/2026-12-10-first-contact"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"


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


GOLD, GREEN, GREEN2 = "#e3b341", "#3f8f4e", "#cfe8c4"
HOLE = [1.6, 5.4, -13.0]


# ------------------------------------------------------------------ places
def black_hole(at=HOLE, s=1.0):
    x, y, z = at
    return [cyl([x, y, z], [3.4 * s, 0.05], "#ff9a3c", rot=[72, 0, 18], glow=1),       # accretion disk
            cyl([x, y, z + 0.05], [2.3 * s, 0.07], "#ffe2a0", rot=[72, 0, 18], glow=1),  # inner hot ring
            ball([x, y, z + 0.4], 1.45 * s, "#05030a")]                                  # the hole


def coins(n):
    """Gold coins falling out of the black hole towards the observatory."""
    spots = [[1.0, 3.6, -11.0], [2.4, 3.3, -10.6], [0.2, 4.1, -11.4]]
    out = []
    for p in spots[:n]:
        out += [cyl(p, [0.32, 0.06], GOLD, rot=[70, 0, 20], glow=0.6),
                cyl([p[0], p[1], p[2] + 0.04], [0.23, 0.07], "#f6d77a", rot=[70, 0, 20], glow=0.6)]
    return out


def observatory(n_coins=0, siren=False):
    out = [box([0, 0.0, -3], [30, 0.04, 30], "#3b2740"),                                 # dusk ground
           box([0, 0.03, 0.2], [5.0, 0.02, 3.6], "#55405a")]                              # concrete pad
    # radio telescope: pillar, mount, dish (an upside-down cone), feed arm
    out += [cyl([-2.7, 1.1, -3.6], [0.18, 2.2], "#d9dde2"), box([-2.7, 2.25, -3.6], [0.7, 0.3, 0.5], "#b8bec6"),
            cone([-2.7, 2.9, -3.5], 1.3, 0.5, "#c9d0d8", rot=[205, 0, 10]), cyl([-2.7, 3.12, -3.42], [1.05, 0.02], "#8b96a3", rot=[25, 0, -10]),
            cyl([-2.75, 3.4, -3.1], [0.03, 1.1], "#9aa3ad", rot=[-25, 0, 0]), ball([-2.8, 3.9, -2.85], 0.1, "#ff3a4c", glow=1)]
    # control console behind the scientist: a desk, two glowing screens (a waveform)
    out += [box([-0.35, 0.45, -1.35], [1.8, 0.9, 0.6], "#2c3440"),
            box([-0.75, 1.3, -1.55], [0.75, 0.5, 0.04], "#39e6ff", glow=0.8, rot=[-10, 0, 0]),
            box([0.1, 1.3, -1.55], [0.75, 0.5, 0.04], "#39e6ff", glow=0.8, rot=[-10, 0, 0])]
    for i in range(6):
        out.append(box([-1.05 + i * 0.12, 1.3 + (0.12 if i % 2 else -0.08), -1.52], [0.08, 0.04, 0.01], "#0d3b4a", glow=0.6, rot=[-10, 0, 0]))
    # a few lamps on the pad edge
    for x in (-2.2, 2.2):
        out += [cyl([x, 0.4, 1.8], [0.05, 0.8], "#2a2f36"), ball([x, 0.85, 1.8], 0.1, "#fff4c8", glow=1)]
    out += black_hole() + coins(n_coins)
    if siren:   # a red rotating-light on a pole next to Stonks
        out += [cyl([1.45, 0.55, -0.1], [0.06, 1.1], "#2a2f36"), cyl([1.45, 1.13, -0.1], [0.16, 0.06], "#222"),
                cone([1.45, 1.3, -0.1], 0.13, 0.24, "#ff2a3a", glow=1)]
    return out


def money_close(n=1):
    """Close-up props for 'each backed by a real dollar': a gold coin standing next to a green banknote."""
    return [box([0, 0.0, -3], [30, 0.04, 30], "#3b2740"),
            cyl([-0.2, 1.1, 0.0], [0.15, 0.05], GOLD, rot=[90, 0, 0], glow=0.5),
            cyl([-0.2, 1.1, 0.028], [0.11, 0.01], "#f6d77a", rot=[90, 0, 0], glow=0.6),
            box([0.2, 1.1, 0.0], [0.32, 0.15, 0.02], GREEN), box([0.2, 1.1, 0.012], [0.26, 0.1, 0.005], GREEN2),
            ball([0.2, 1.1, 0.02], 0.035, GREEN),
            box([0.0, 0.43, 0.0], [1.2, 0.86, 0.5], "#2c3440")]


def crate(x, y, z, w=0.42):
    return [box([x, y + 0.17, z], [w, 0.34, 0.45], GREEN), box([x, y + 0.17, z + 0.226], [w * 0.95, 0.07, 0.005], "#f2f2f2"),
            box([x, y + 0.34, z], [w + 0.02, 0.02, 0.47], "#2f6b3b")]


def warehouse(note=False):
    out = [box([0, 0.0, 0.5], [14, 0.04, 12], "#a9adb3"),                                # concrete floor
           box([0, 2.2, -3.2], [14, 4.4, 0.1], "#c9ccd1"),                                # back wall
           box([0, 0.025, 0.9], [10, 0.01, 0.1], "#e3c341")]                              # yellow floor line
    for i, x in enumerate((-2.7, -0.95, 0.95, 2.7)):
        for dx in (-0.72, 0.72):
            out.append(box([x + dx, 1.5, -2.4], [0.06, 3.0, 0.06], "#2f68b5"))           # uprights (blue racking)
        for sy in (0.12, 1.05, 1.98, 2.9):
            out.append(box([x, sy, -2.4], [1.5, 0.05, 0.62], "#e07b20"))                 # orange beams/shelves
            if sy < 2.8:
                for cx in (-0.45, 0.02, 0.48):
                    out += crate(x + cx, sy + 0.025, -2.4)
    for x in (-2.0, 0.0, 2.0):                                                           # strip lights
        out.append(box([x, 4.2, -0.5], [1.4, 0.06, 0.16], "#ffffff", glow=1))
    if note:   # a delivery note on the crate nearest the camera
        out += crate(0.25, 0.0, 0.25, w=0.5) + [box([0.25, 0.36, 0.25], [0.24, 0.01, 0.32], "#ffffff", glow=0.4, rot=[0, 12, 0])]
        for i in range(4):
            out.append(box([0.25, 0.37, 0.15 + i * 0.06], [0.16, 0.005, 0.015], "#556", rot=[0, 12, 0]))
    return out


def stall():
    out = [box([0, 0.0, -3], [30, 0.04, 30], "#3b2740"), box([0, 0.03, 0.2], [5.0, 0.02, 3.6], "#55405a")]
    out += [box([0.9, 0.45, -0.6], [1.6, 0.9, 0.55], "#8a6a43"), box([0.9, 0.92, -0.6], [1.64, 0.05, 0.6], "#6d5233"),
            box([0.9, 2.2, -0.75], [2.0, 0.1, 1.0], "#ff3a4c", rot=[12, 0, 0]),
            cyl([0.0, 1.1, -0.95], [0.04, 2.2], "#d9dde2"), cyl([1.8, 1.1, -0.95], [0.04, 2.2], "#d9dde2"),
            cyl([0.9, 1.85, -0.95], [0.025, 1.8], "#9aa3ad", rot=[0, 0, 90])]                   # the rail
    for i, x in enumerate((0.3, 0.75, 1.2, 1.6)):                                               # four T-shirts on the rail
        col = ["#111111", "#e9ecef", "#111111", "#3bc9ee"][i]
        out += [box([x, 1.55, -0.93], [0.36, 0.5, 0.02], col), box([x, 1.73, -0.93], [0.52, 0.14, 0.02], col),
                box([x, 1.55, -0.915], [0.2, 0.12, 0.005], "#3fb950" if col != "#e9ecef" else "#1f8a4c", glow=0.5)]
    for i in range(3):                                                                         # folded stack on the counter
        out.append(box([1.25, 0.98 + i * 0.05, -0.55], [0.4, 0.05, 0.3], "#111111" if i % 2 == 0 else "#3bc9ee"))
    return out + black_hole(s=0.8)


# ------------------------------------------------------------------ cast
SUIT = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.7, 0, -0.2], "yaw": 0.45, "pose": "relax"}
STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.7, 0, 0.3], "yaw": -0.5, "pose": "relax"}
SUIT_UP = dict(SUIT, yaw=-0.1)                       # turned to the sky
STO_ST = dict(STO, at=[0.7, 0, -0.05], yaw=-0.25)    # behind/at the stall
SUIT_W = dict(SUIT, at=[-0.9, 0, 0.2])
STO_W = dict(STO, at=[1.0, 0, 0.5])

WIDE = ([0.3, 1.6, 6.6], [0.0, 1.45, -0.8], 40)
SKY = ([0.2, 1.3, 5.2], [1.2, 3.4, -8.0], 44)                 # low, looking up at the sky
SUITF = ([-0.2, 1.58, 2.0], [-0.7, 1.52, -0.2], 30)
STOF = ([0.25, 1.45, 2.45], [0.7, 1.38, 0.3], 30)
STOW = ([0.1, 1.2, 3.9], [0.65, 1.0, 0.3], 32)
BOTH = ([-0.1, 1.4, 4.4], [-0.4, 1.3, -0.2], 36)
MONEY = ([0.0, 1.2, 3.4], [0.0, 1.1, 0.0], 34)
WH_WIDE = ([0.3, 1.7, 6.8], [0.0, 1.4, -1.2], 42)
NOTE = ([0.6, 1.0, 1.4], [0.25, 0.35, 0.25], 34)
STALL = ([0.2, 1.4, 4.8], [0.6, 1.3, -0.5], 36)

P, DY = "pink", "day"
DK, LT = "dark", "light"

OBS0 = observatory(0)
OBS1 = observatory(1)
OBS3 = observatory(3)
OBS_S = observatory(3, siren=True)
WH = warehouse()
WHN = warehouse(note=True)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="sky", tags=None, sfx=None, long=False,
       transition="cut", stamp=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


scenes = [
    # 1 In August, a black hole sent a crypto company   (dusk observatory, the black hole in the sky, the scientist looks up)
    sc(W(0), [W(0), W(3)], OBS0, ["label:0", "suit:look:-20"], cam(*WIDE, push=0.8, dur=80), P, LT, [SUIT_UP, H(STO)],
       tags=[tag("1 BILLION USDT", 70, y=1460, tone="warm")]),
    # 2 a billion crypto dollars.   (looking up: a gold coin falls out of the hole)
    sc(W(9), [W(9), W(11)], OBS1, ["cam", "cam"], cam(*SKY, push=0.6, dur=60), P, LT, [SUIT_UP, H(STO)],
       sfx=[{"name": "whoosh", "beat": 0, "gain": 0.3}]),
    # 3 Then twice more, in under an hour.   (three coins)
    sc(W(13), [W(13), W(16)], OBS3, ["cam", "suit:panic"], cam(*BOTH, push=0.4, dur=60), P, LT, [SUIT_UP, H(STO)],
       sfx=[{"name": "whoosh", "beat": 0, "gain": 0.25}, {"name": "whoosh", "beat": 1, "gain": 0.25}]),
    # 4 [suit] Contact.
    sc(W(20, plus=-0.12), [W(20, plus=-0.12), W(20, at="end", plus=0.15)], OBS3, ["suit:think+suit:talk:0.8", "suit:look:-15"],
       cam(*SUITF, push=0.1, dur=30), P, LT, [SUIT_UP, H(STO)], transition="whip",
       sfx=[{"name": "dun", "beat": 1, "offset": 0.1, "gain": 0.3}]),
    # 5 You run the observatory.   (wide: dish, console, Stonks arrives)
    sc(W(21), [W(21), W(24)], OBS3, ["suit:type", "stonks:in"], cam([2.6, 2.0, 7.4], [-0.6, 1.6, -1.6], 42, push=0.6, dur=60), P, LT,
       [SUIT, STO], transition="whip"),
    # 6 The black hole is real: an address where new crypto coins are minted.   (the hole, close)
    sc(W(25), [W(25), W(30), W(35)], OBS3, ["cam", "label:0", "cam"], cam([0.8, 2.6, 2.0], [1.5, 5.0, -12.0], 34, push=0.5, dur=110), P, LT,
       [SUIT, STO], tags=[tag("BLACK HOLE ADDRESS", 56, y=1460, tone="warm")], long=True),
    # 7 The coins are USDT: crypto dollars from Tether, which says each is backed by a real dollar.
    sc(W(38), [W(38), W(42), W(50)], money_close(), ["cam", "cam", "label:0"], cam(*MONEY, push=0.3, dur=120), P, LT,
       [H(SUIT), H(STO)], tags=[tag("1 USDT = $1", 80, y=1460, tone="good")], long=True, transition="whip"),
    # 8 [stonks] Is it for me?
    sc(W(55, plus=-0.12), [W(55, plus=-0.12), W(58, at="end", plus=0.2)], OBS3, ["stonks:beg+stonks:talk:1.0", "stonks:look:-30"],
       cam(*STOF, push=0.1, dur=30), P, LT, [SUIT, STO], transition="whip"),
    # 9 Your friend has already posted "money printer on". With a siren.
    sc(W(59), [W(59), W(63)], OBS_S, ["stonks:scroll", "stamp"], cam(*STOW, push=0.3, dur=60), P, LT, [SUIT, STO],
       stamp={"text": "MONEY PRINTER ON", "x": 540, "y": 1440, "size": 84, "tone": "accent", "rot": -5}),
    # 9b With a siren.   (the red light, close)
    sc(W(67), [W(67), W(69)], OBS_S, ["cam", "stonks:point"], cam([1.3, 1.35, 3.8], [0.95, 1.15, 0.1], 36, push=0.2, dur=40), P, LT, [SUIT, STO],
       sfx=[{"name": "buzzer", "beat": 1, "offset": 0.4, "gain": 0.25}]),
    # 10 You trace the money to Tether's own wallet, the Tether Treasury.   (a fluorescent warehouse of crates)
    sc(W(70), [W(70), W(78)], WH, ["cam", "label:0"], cam(*WH_WIDE, push=0.7, dur=80), DY, LT, [SUIT_W, STO_W],
       tags=[tag("TETHER TREASURY", 64, y=1460)], transition="whip", sfx=[{"name": "scratch", "beat": 0, "gain": 0.25}]),
    # 11 Tether's boss has called mints like this "authorized but not issued".   (receipt)
    {"anchor": W(81), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(81), W(85)],
     "props": {"src": "ibt-head.png", "url": "ibtimes.com/tether-made-similar-move-september-3721231", "chrome": "browser",
               "width": 900, "source": "IBTimes, 26 Dec 2023",
               "cam": [{"x": 0.5, "y": 0.4, "zoom": 1.0}, {"x": 0.5, "y": 0.35, "zoom": 1.12}],
               "marks": [{"beat": 1, "kind": "box", "x": 22, "y": 105, "w": 710, "h": 140}]}},
    {"anchor": W(88), "component": "Shot", "theme": "light", "transition": "cut", "beats": [W(88), W(89)],
     "props": {"src": "ibt-post.png", "url": "ibtimes.com/tether-made-similar-move-september-3721231", "chrome": "browser",
               "width": 900, "source": "IBTimes, 26 Dec 2023 (Paolo Ardoino on X)",
               "cam": [{"x": 0.5, "y": 0.45, "zoom": 1.0}, {"x": 0.5, "y": 0.4, "zoom": 1.12}],
               "marks": [{"beat": 0, "kind": "box", "x": 80, "y": 250, "w": 600, "h": 115}]}},
    # 12 Stock on a shelf, for customers' future orders.   (the crates, the scientist inspecting)
    sc(W(92), [W(92), W(96)], WH, ["suit:think", "cam"], cam([-0.1, 1.45, 2.8], [-1.4, 1.3, -2.4], 38, push=0.4, dur=60), DY, LT,
       [SUIT_W, STO_W], transition="whip"),
    # 13 [stonks] Rude.
    sc(W(100, plus=-0.12), [W(100, plus=-0.12), W(100, at="end", plus=0.2)], WH, ["stonks:shrug+stonks:talk:0.5", "stonks:look:-20"],
       cam([1.1, 1.45, 3.0], [1.0, 1.38, 0.5], 30, push=0.1, dur=30), DY, LT, [SUIT_W, STO_W]),
    # 14 Humanity's first message from the void is a delivery note.   (a delivery note on a crate)
    sc(W(101), [W(101), W(108)], WHN, ["cam", "cam"], cam(*NOTE, push=0.25, dur=90), DY, LT, [H(SUIT_W), H(STO_W)], long=True,
       sfx=[{"name": "ding", "beat": 1, "offset": 0.6, "gain": 0.25}]),
    # 15 [suit] Oh, fuck off.   (+ the pause)
    sc(W(111, plus=-0.12), [W(111, plus=-0.12), W(113, at="end", plus=0.15)], WH, ["suit:facepalm+suit:talk:1.2", "suit:slump"],
       cam([-0.4, 1.5, 3.3], [-0.9, 1.45, 0.2], 34, push=0.1, dur=40), DY, LT, [SUIT_W, STO_W], transition="whip",
       sfx=[{"name": "trombone", "beat": 1, "offset": 0.1, "gain": 0.3}]),
    # 16 On the record: three mints, August twenty twenty-six.   (the chain's own record)
    {"anchor": W(114), "component": "Quote", "theme": "light", "transition": "zoom", "beats": [W(114), W(117), W(119), W(121)],
     "props": {"source": "TRONSCAN · Tron tx 64ea9c58…2d557e",
               "text": "From: Black Hole Address(0). To: Tether. Amount: 1,000,000,000 USDT. 21 Aug 2026, 13:57 UTC.",
               "mark": "Black Hole Address(0)", "stamp": "×3 IN 58 MIN", "note": "The blockchain's own record", "stampTop": 760}},
    # 17 Your friend is selling "money printer on" T-shirts.   (Stonks's stall under the black hole)
    sc(W(122), [W(122), W(126)], stall(), ["stonks:proud", "label:0"], cam(*STALL, push=0.5, dur=70), P, LT, [H(SUIT), STO_ST],
       tags=[tag("MONEY PRINTER ON", 60, y=1460, tone="warm")], transition="whip",
       sfx=[{"name": "cash", "beat": 1, "offset": 1.2, "gain": 0.3}]),
    # 18 A mint is stock on a shelf. It's only money once someone pays for it.   (both in the warehouse; held)
    sc(W(130), [W(130), W(137)], WH, ["suit:slump+stonks:scroll", "label:0"], cam(*WH_WIDE, push=0.6, dur=130), DY, LT, [SUIT_W, STO_W],
       tags=[tag("MINT = STOCK", 80, y=1460, tone="good")], long=True, transition="whip"),
]

sb = {"slug": "first-contact", "format": "skit", "genre": "sci-fi", "bit": "anticlimax", "topic_source": "plan",
      "theme": "light", "tail": 1.2, "captionScrim": True,
      "emphasis": ["a black hole", "a billion crypto dollars.", "twice more,", "Contact.", "The black hole is real:",
                   "new crypto coins", "USDT:", "backed by a real dollar.", "Is it for me?", "money printer on",
                   "the Tether Treasury.", "authorized but not issued", "Stock on a shelf,", "Rude.", "a delivery note.",
                   "On the record:", "T-shirts.", "stock on a shelf.", "once someone pays for it."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
