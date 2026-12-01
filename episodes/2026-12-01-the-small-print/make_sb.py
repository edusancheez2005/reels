import json, math

EP = "episodes/2026-12-01-the-small-print"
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


def P(shape, at, size, color, glow=None, rot=None):
    d = {"shape": shape, "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    if rot: d["rot"] = rot
    return d


def box(at, size, color, glow=None, rot=None): return P("box", at, size, color, glow, rot)
def cyl(at, size, color, glow=None, rot=None): return P("cyl", at, size, color, glow, rot)
def ball(at, r, color, glow=None): return P("ball", at, [r], color, glow)
def cone(at, size, color, glow=None, rot=None): return P("cone", at, size, color, glow, rot)
def plane(at, size, color, glow=None, rot=None): return P("plane", at, size, color, glow, rot)


SILVER, DARKG, GOLD = "#b9c2cc", "#2b2f36", "#f2c230"


def miner(x, y, z, hot=False, scale=1.0):
    """a home bitcoin miner: a silver box, two big fans on the front, a green status light"""
    s = scale
    out = [box([x, y + 0.11 * s, z], [0.44 * s, 0.22 * s, 0.32 * s], SILVER),
           box([x, y + 0.225 * s, z], [0.46 * s, 0.012 * s, 0.34 * s], "#8d96a1")]
    for dx in (-0.11, 0.11):
        out += [cyl([x + dx * s, y + 0.11 * s, z + 0.165 * s], [0.085 * s, 0.012 * s], "#1d2127", rot=[90, 0, 0]),
                cyl([x + dx * s, y + 0.11 * s, z + 0.172 * s], [0.03 * s, 0.01 * s], "#59616b", rot=[90, 0, 0])]
    out.append(ball([x + 0.19 * s, y + 0.19 * s, z + 0.165 * s], 0.012 * s, "#4fe08a", glow=1))
    if hot:  # heat shimmer: three glowing orange cones rising off the top
        out.append(box([x, y + 0.233 * s, z], [0.4 * s, 0.006 * s, 0.3 * s], "#ff6a2a", glow=1))
        for i, (dx, dy) in enumerate(((-0.12, 0.32), (0.05, 0.42), (0.14, 0.3), (-0.04, 0.52), (0.1, 0.6))):
            out.append(ball([x + dx * s, y + dy * s, z + 0.02 * i], 0.022 * s, "#ff9a4d", glow=0.9))
    return out


# ---------------------------------------------------------------- the infomercial studio (pink, light)
def studio(n_boxes=1, hot=False, meter=False, night=False):
    out = [box([0, 0.02, 0], [8, 0.04, 6], "#f3d9e6"),                                  # glossy floor
           box([0.55, 0.42, 0.35], [1.25, 0.8, 0.6], "#ffffff"), box([0.55, 0.83, 0.35], [1.35, 0.04, 0.7], "#e94f8a"),   # the demo table
           box([0.55, 0.42, 0.66], [1.0, 0.5, 0.01], "#e94f8a"),
           # the sign behind: a glowing yellow starburst panel in a red frame
           box([0.2, 2.35, -2.3], [3.2, 1.3, 0.06], "#d8264a"), plane([0.2, 2.35, -2.26], [3.0, 1.1], "#ffd23f", glow=0.9),
           cone([1.75, 2.9, -2.2], [0.35, 0.12], "#ffd23f", glow=1, rot=[90, 0, 0]),
           # studio lights on stands
           cyl([-2.2, 0.9, -0.6], [0.03, 1.8], "#333840"), ball([-2.2, 1.85, -0.6], 0.16, "#fff6d8", glow=1),
           cyl([2.9, 0.9, -0.8], [0.03, 1.8], "#333840"), ball([2.9, 1.85, -0.8], 0.16, "#fff6d8", glow=1),
           # a price-tag card leaning by the box
           box([1.0, 0.95, 0.5], [0.22, 0.2, 0.01], "#ffd23f", rot=[-15, -20, 0])]
    if night:
        out[4] = plane([0.2, 2.35, -2.26], [3.0, 1.1], "#3a3f5a")
        out[5] = cone([1.75, 2.9, -2.2], [0.35, 0.12], "#555a70", rot=[90, 0, 0])
        out += [P("plane", [0.3, 1.3, 0.37], [0.6, 0.6], "#ffffff", rot=[0, 0, 0])][:0]
    xs = [0.55] if n_boxes == 1 else [0.3, 0.8]
    for x in xs:
        out += miner(x, 0.85, 0.3, hot=hot)
    if meter:  # an electricity meter on the table, needle dial glowing red, and a cable to the box
        out += [box([0.05, 1.0, 0.25], [0.24, 0.3, 0.12], "#e6ebf0"), cyl([0.05, 1.05, 0.315], [0.08, 0.01], "#ff4d4d", glow=0.8, rot=[90, 0, 0]),
                box([0.05, 1.05, 0.325], [0.012, 0.07, 0.005], "#111111", rot=[0, 0, 35]),
                box([0.3, 0.88, 0.25], [0.3, 0.02, 0.02], "#111111")]
    return out


SUIT = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.45, 0, 0.25], "yaw": 0.45, "pose": "relax"}
STON = {"id": "stonks", "model": STK, "tall": 1.6, "at": [1.65, 0, 0.35], "yaw": -0.5, "pose": "relax"}


def H(a): return dict(a, hidden=True)


# ---------------------------------------------------------------- everyone else's machines: a warehouse field at night
FX = 14.0


def field(rows=4, cols=7, plug=False, coins=False):
    out = [box([FX, 0.02, -2], [14, 0.04, 14], "#1b2230")]
    for r in range(rows):
        for c in range(cols):
            x, z = FX - 3.0 + c * 1.0, -1.2 - r * 1.6
            out.append(box([x, 0.9, z], [0.7, 1.8, 0.5], "#3a4456"))
            for k in range(4):
                out.append(plane([x, 0.35 + k * 0.42, z + 0.26], [0.55, 0.06], "#4fe08a" if (r + c + k) % 3 else "#3bc9ee", glow=1))
    if plug:  # a big plug and cable lying in front of the first rack
        out += [box([FX + 0.2, 0.12, 0.4], [0.3, 0.2, 0.22], "#111111"), box([FX + 0.13, 0.14, 0.58], [0.04, 0.04, 0.16], "#c9cdd2"),
                box([FX + 0.27, 0.14, 0.58], [0.04, 0.04, 0.16], "#c9cdd2"), box([FX + 0.2, 0.05, -0.35], [0.06, 0.05, 1.3], "#111111")]
    if coins:  # one prize split into many small piles of gold coins, one in front of each rack
        for c in range(cols):
            x = FX - 3.0 + c * 1.0
            for k in range(1 + c % 3):
                out.append(cyl([x, 0.03 + k * 0.035, -0.75], [0.12, 0.03], GOLD, glow=0.35))
    return out


FIELD = field()
FIELD_PLUG = field(plug=True)
FIELD_COINS = field(coins=True)
FSTONKS = {"id": "stonks", "model": STK, "tall": 1.6, "at": [FX - 0.4, 0, 0.45], "yaw": 0.25, "pose": "relax"}

# ---------------------------------------------------------------- the friend's sofa
SX = 28.0


def sofa(bar=0.15, crown=False):
    out = [box([SX, 0.02, 0], [8, 0.04, 6], "#d9eef0"), box([SX, 2.0, -2.4], [8, 4.0, 0.1], "#9fd3d8"),
           # the sofa
           box([SX - 0.2, 0.22, -1.2], [2.0, 0.44, 0.85], "#e0703a"), box([SX - 0.2, 0.68, -1.55], [2.0, 0.55, 0.2], "#cf5f2c"),
           box([SX - 1.15, 0.38, -1.2], [0.2, 0.36, 0.85], "#cf5f2c"), box([SX + 0.75, 0.38, -1.2], [0.2, 0.36, 0.85], "#cf5f2c"),
           box([SX - 0.6, 0.5, -1.15], [0.4, 0.12, 0.35], "#ffd23f", rot=[0, 15, 0]),           # a cushion
           # a pizza box on the floor
           box([SX + 1.2, 0.05, -0.6], [0.45, 0.06, 0.45], "#d8b47a", rot=[0, 20, 0]),
           # his giant phone, floating beside him: the "mining balance" bar going up (no readable app, no brand)
           box([SX + 1.05, 1.35, -0.2], [0.62, 1.15, 0.05], "#15181d"), plane([SX + 1.05, 1.35, -0.17], [0.54, 1.02], "#0f2a20", glow=0.6),
           box([SX + 1.05, 0.88 + bar / 2, -0.165], [0.22, bar, 0.01], "#4fe08a", glow=1),
           cone([SX + 1.05, 0.96 + bar, -0.165], [0.13, 0.12], "#4fe08a", glow=1)]
    if crown:
        out += [cyl([SX + 0.2, 1.62, -0.05], [0.11, 0.07], GOLD, glow=0.6)] + \
               [cone([SX + 0.2 + 0.08 * math.cos(a), 1.7, -0.05 + 0.08 * math.sin(a)], [0.025, 0.08], GOLD, glow=0.6) for a in (0, 1.57, 3.14, 4.71)]
    return out


SSTONKS = {"id": "stonks", "model": STK, "tall": 1.6, "at": [SX + 0.2, 0, -0.05], "yaw": 0.15, "pose": "scroll"}
SSUIT = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [SX - 1.25, 0, 0.35], "yaw": 0.55, "pose": "relax"}


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, stamp=None, long=False,
       transition="cut"):
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


WIDE = ([0.15, 1.45, 5.6], [0.1, 1.0, 0.25], 40)
WAIST = ([-0.15, 1.45, 2.6], [-0.3, 1.3, 0.25], 30)
BOXCU = ([0.85, 1.25, 1.55], [0.55, 0.95, 0.3], 32)
HOOK = tag("ONCE IN 100 YEARS", 56, y=1450, tone="warm")

scenes = [
    # 1 You just bought a bitcoin miner. Small print: it wins about once every hundred years.
    sc(W(0), [W(0), W(6), W(11)], studio(), ["label:0+suit:proud", "cam", "suit:point"], cam(*WIDE, push=0.8, dur=150), "pink", "light",
       [SUIT, H(STON)], tags=[HOOK], long=True),
    # 2 [suit] I'll take two.
    sc(W(15), [W(15), W(17, at="end", plus=0.15)], studio(2), ["suit:cheer+suit:talk:0.9", "cam"], cam(*WAIST, push=0.15, dur=40), "pink", "light",
       [SUIT, H(STON)], sfx=[{"name": "ding", "beat": 1, "gain": 0.25}]),
    # 3 Fifty years. Bring the grandkids.
    sc(W(18), [W(18), W(20)], studio(2), ["cam", "suit:think"], cam(*BOXCU, push=0.3, dur=60), "pink", "light", [SUIT, H(STON)]),
    # 4 Every ten minutes or so, machines race to guess a lucky number.
    sc(W(23), [W(23), W(28), W(31)], FIELD, ["cam", "cam", "cam"], cam([FX + 2.6, 1.3, 2.6], [FX - 0.5, 1.0, -2.5], 40, push=1.2, dur=130),
       "night", "dark", [H(FSTONKS)], backdrop="sky", transition="whip", long=True, sfx=[{"name": "whoosh", "beat": 0, "gain": 0.2}]),
]
# 5 The winner adds the next page of bitcoin payments and gets new coins: this morning's real block
scenes.append({"anchor": W(35), "component": "Shot", "theme": "dark", "transition": "zoom", "long": True,
               "beats": [W(35), W(40), W(42), W(45)],
               "props": {"src": "block.png", "chrome": "browser", "width": 980,
                         "url": "mempool.space/block/00000000000000000000f47d182334a5c882f7dbc22feb343d718d8a8a225cc9",
                         "source": "mempool.space, block 978,274, 1 Dec 2026 03:09 UTC",
                         "cam": [{"x": 0.5, "y": 0.12, "zoom": 1.4}, {"x": 0.55, "y": 0.15, "zoom": 1.8}, {"x": 0.62, "y": 0.3, "zoom": 1.6}, {"x": 0.72, "y": 0.44, "zoom": 2.3}],
                         "marks": [{"beat": 1, "kind": "box", "x": 1095, "y": 205, "w": 260, "h": 440},
                                   {"beat": 3, "kind": "box", "x": 1130, "y": 1180, "w": 990, "h": 190}]},
               "sfx": [{"name": "cash", "beat": 3, "offset": 0.3, "gain": 0.22}]})
scenes += [
    # 6 Your box makes two hundred trillion guesses a second. (pause: it hums, he beams)
    sc(W(48), [W(48), W(51), W(56, at="end", plus=0.3)], studio(), ["cam", "label:0", "suit:proud"], cam(*BOXCU, push=0.4, dur=110), "pink", "light",
       [SUIT, H(STON)], tags=[tag("200 TRILLION/SEC", 56, y=1450)], transition="whip", long=True),
    # 7 Everyone else: millions of times more.
    sc(W(57), [W(57), W(59), W(62)], FIELD, ["cam", "label:0", "cam"], cam([FX + 0.4, 1.2, 1.6], [FX - 0.2, 1.1, -3.0], 44, push=-3.0, dur=110),
       "night", "dark", [H(FSTONKS)], backdrop="sky", tags=[tag("4.8 MILLION ×", 60, y=450)], transition="whip",
       sfx=[{"name": "dun", "beat": 2, "offset": 0.3, "gain": 0.25}]),
    # 8 [stonks] Unplug theirs.
    sc(W(63), [W(63)], FIELD_PLUG, ["stonks:point+stonks:talk:0.8"], cam([FX - 0.1, 1.45, 2.8], [FX - 0.35, 1.25, 0.3], 30, push=0.15, dur=30),
       "night", "dark", [dict(FSTONKS, pose="lean")], backdrop="sky"),
    # 9 Real miners pool together and split each prize.
    sc(W(65), [W(65), W(70)], FIELD_COINS, ["cam", "cam"], cam([FX + 0.3, 1.5, 1.4], [FX - 0.6, 0.0, -0.8], 52, push=0.3, dur=90),
       "night", "dark", [H(FSTONKS)], backdrop="sky", sfx=[{"name": "cash", "beat": 1, "offset": 0.4, "gain": 0.2}]),
    # 10 Small print two: even pooled, at ten cents a unit of power,
    sc(W(73), [W(73), W(76), W(79)], studio(meter=True), ["cam", "cam", "suit:think"], cam([0.2, 1.3, 1.9], [0.05, 1.02, 0.25], 32, push=0.3, dur=110),
       "pink", "light", [SUIT, H(STON)], transition="whip", long=True),
    # 10b your box loses about three dollars a day.
    sc(W(85), [W(85), W(87), W(89)], studio(meter=True), ["cam", "suit:panic", "stamp"], cam([0.6, 1.45, 3.0], [0.3, 1.0, 0.3], 36, push=0.4, dur=90),
       "pink", "light", [SUIT, H(STON)],
       stamp={"text": "−$3 A DAY", "x": 540, "y": 1450, "size": 110, "tone": "alert", "rot": -5},
       sfx=[{"name": "trombone", "beat": 2, "offset": 1.0, "gain": 0.22}]),
    # 11 [suit] Free heating. (warming his hands over the hot box)
    sc(W(93), [W(93)], studio(hot=True, meter=True), ["suit:beg+suit:talk:0.9"], cam([0.55, 1.42, 2.7], [0.2, 1.2, 0.45], 34, push=0.15, dur=40), "pink", "light",
       [dict(SUIT, at=[-0.05, 0, 0.45], yaw=0.9), H(STON)]),
    # 12 Your friend's cheaper plan: [stonks] Phone mining.
    sc(W(95), [W(95), W(99)], sofa(0.15), ["stonks:in", "stonks:scroll+stonks:talk:0.8"], cam([SX + 0.5, 1.45, 3.6], [SX + 0.4, 1.1, -0.5], 38, push=0.4, dur=80),
       "teal", "light", [SSTONKS, H(SSUIT)], transition="whip", sfx=[{"name": "ding", "beat": 1, "offset": 0.9, "gain": 0.22}]),
]
# 13 In 2021, security firm Trend Micro found eight fake mining apps on Google Play. None mined. (the report itself)
scenes.append({"anchor": W(101), "component": "Shot", "theme": "light", "transition": "zoom", "long": True,
               "beats": [W(101), W(103), W(105), W(108), W(111), W(113), W(115)],
               "props": {"src": "trend.png", "chrome": "browser", "width": 980,
                         "url": "trendmicro.com/en_gb/research/21/h/fake-cryptocurrency-mining-apps-trick-victims-into-watching-ads-.html",
                         "source": "Trend Micro research, 18 Aug 2021",
                         "cam": [{"x": 0.45, "y": 0.1, "zoom": 1.2}, {"x": 0.4, "y": 0.13, "zoom": 1.45}, {"x": 0.3, "y": 0.22, "zoom": 1.7}, {"x": 0.5, "y": 0.54, "zoom": 1.5}, {"x": 0.5, "y": 0.56, "zoom": 1.6}, {"x": 0.5, "y": 0.6, "zoom": 1.5}, {"x": 0.5, "y": 0.62, "zoom": 1.6}],
                         "marks": [{"beat": 3, "kind": "box", "x": 312, "y": 1478, "w": 540, "h": 60},
                                   {"beat": 6, "kind": "box", "x": 990, "y": 1718, "w": 670, "h": 60}]}})
scenes += [
    # 14 The rising balance was a counter.
    sc(W(117), [W(117), W(122)], sofa(0.45), ["cam", "stamp"], cam([SX + 1.4, 1.5, 2.2], [SX + 0.9, 1.3, -0.2], 34, push=0.3, dur=60),
       "teal", "light", [SSTONKS, H(SSUIT)], transition="whip",
       stamp={"text": "JUST A COUNTER", "x": 540, "y": 1450, "size": 80, "tone": "alert", "rot": -4}),
]
# 15 They sold subscriptions. (the same report: the monthly fee)
scenes.append({"anchor": W(123), "component": "Shot", "theme": "light", "transition": "cut",
               "beats": [W(123), W(125)],
               "props": {"src": "trend.png", "chrome": "browser", "width": 980,
                         "url": "trendmicro.com/en_gb/research/21/h/fake-cryptocurrency-mining-apps-trick-victims-into-watching-ads-.html",
                         "source": "Trend Micro research, 18 Aug 2021",
                         "cam": [{"x": 0.5, "y": 0.6, "zoom": 1.5}, {"x": 0.5, "y": 0.6, "zoom": 1.65}],
                         "marks": [{"beat": 1, "kind": "box", "x": 720, "y": 1657, "w": 1330, "h": 60}]}})
scenes += [
    # 16 [stonks] I'm premium. (crown on; the suit guy facepalms in the pause)
    sc(W(126), [W(126), W(127, at="end", plus=0.35)], sofa(0.75, crown=True), ["stonks:proud+stonks:talk:0.8", "suit:facepalm"],
       cam([SX - 0.5, 1.45, 4.6], [SX - 0.5, 1.05, -0.3], 44, push=0.2, dur=60), "teal", "light", [dict(SSTONKS, pose="proud"), SSUIT],
       sfx=[{"name": "ding", "beat": 0, "offset": 0.7, "gain": 0.22}]),
    # 17 Your box needs a century. (the box alone in the dark studio, still humming)
    sc(W(128), [W(128), W(132)], studio(night=True), ["cam", "cam"], cam([0.95, 1.3, 2.5], [0.55, 0.95, 0.3], 32, push=0.3, dur=60),
       "night", "dark", [H(SUIT), H(STON)], transition="whip", sfx=[{"name": "crickets", "beat": 0, "gain": 0.15, "dur": 1.6}]),
    # 18 Never pay an app to mine on your phone. (held)
    sc(W(133), [W(133), W(135)], studio(), ["suit:relax+stonks:scroll", "label:0"], cam([0.55, 1.45, 6.4], [0.55, 1.0, 0.3], 40, push=0.5, dur=150),
       "pink", "light", [dict(SUIT, at=[-0.3, 0, 0.55], yaw=0.3), dict(STON, at=[1.4, 0, 0.6], yaw=-0.3, pose="scroll")], long=True,
       tags=[tag("NEVER PAY TO MINE", 52, y=1450, tone="warm")]),
]

sb = {"slug": "the-small-print", "format": "skit", "genre": "infomercial", "bit": "fine-print", "topic_source": "plan",
      "theme": "light", "tail": 1.7,
      "emphasis": ["bitcoin miner.", "once every hundred years.", "I'll take two.", "Bring the grandkids.", "lucky number.", "new coins.",
                   "two hundred trillion", "millions of times more.", "Unplug theirs.", "split each prize.", "loses about three dollars a day.",
                   "Free heating.", "Phone mining.", "eight fake mining apps", "None mined.", "a counter.", "sold subscriptions.",
                   "I'm premium.", "a century.", "Never pay"],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1, ensure_ascii=False)
print(len(scenes), "scenes")
