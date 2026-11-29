import json

EP = "episodes/2026-11-29-overboard"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"


def W(n, **kw):
    d = {"word": n}; d.update(kw); return d


def cam(pos, look, fov, push=0.25, dur=70):
    p2 = [pos[0] + (look[0] - pos[0]) * push / 4, pos[1], pos[2] - push]
    return [{"pos": pos, "look": look, "fov": fov, "beat": -1}, {"pos": p2, "look": look, "fov": fov, "beat": 0, "dur": dur}]


def tag(text, size=84, x=540, y=450, tone=None):
    t = {"text": text, "x": x, "y": y, "size": size, "pill": True}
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


SEA_C, SEA_D = "#2f8fd0", "#1d5f9a"
SAND = "#e9d39a"

# ---------------------------------------------------------------- place 1: a wooden jetty over the sea
SEA = [box([0, 0.005, -10], [80, 0.01, 60], SEA_C)]
JETTY = SEA + [box([0, 0.015, 1.5], [1.9, 0.03, 7.0], "#8a5a34")]
for i in range(9):
    JETTY.append(box([0, 0.032, -1.8 + i * 0.75], [1.9, 0.006, 0.04], "#5e3b20"))
for x in (-0.95, 0.95):
    for z in (-1.9, 0.2, 2.3):
        JETTY.append(cyl([x, 0.25, z], [0.07, 0.5], "#5e3b20"))
# far island on the horizon
JETTY += [ball([-6, -0.6, -24], 3.2, SAND), cyl([-5.6, 2.4, -23.5], [0.12, 2.6], "#7a5430", rot=[0, 0, 10]),
          cone([-5.4, 3.7, -23.5], [1.3, 0.5], "#3f9a4a")]
# the splash where the phone went in: white rings and spray just past the end of the jetty
SPLASH = [cyl([0.35, 0.012, -2.9], [0.55, 0.006], "#eaf6ff"), cyl([0.35, 0.014, -2.9], [0.4, 0.006], SEA_C),
          cyl([0.35, 0.016, -2.9], [0.28, 0.006], "#eaf6ff"), cyl([0.35, 0.018, -2.9], [0.16, 0.006], SEA_C)]
for dx, dy, dz, r in ((0.3, 0.25, -2.9, 0.06), (0.45, 0.4, -2.85, 0.05), (0.25, 0.5, -2.95, 0.04), (0.4, 0.15, -2.8, 0.07),
                      (0.35, 0.65, -2.9, 0.035)):
    SPLASH.append(ball([dx, dy, dz], r, "#ffffff", glow=0.3))

# ---------------------------------------------------------------- place 2: the island
BEACH = [box([0, 0.005, -14], [80, 0.01, 30], SEA_C), box([0, 0.012, 2.0], [30, 0.02, 9.0], SAND),
         box([0, 0.014, -2.6], [30, 0.006, 0.25], "#f6f1e2")]  # surf line
PALM_X, PALM_Z = -1.35, -1.9
PALM = [cyl([PALM_X + 0.18, 1.5, PALM_Z], [0.11, 3.0], "#8a6038", rot=[0, 0, -7])]
for a in (0, 72, 144, 216, 288):
    PALM.append(box([PALM_X + 0.36, 3.0, PALM_Z], [1.5, 0.04, 0.38], "#3f9a4a", rot=[0, a, -22]))
for dx, dz in ((0.28, 0.1), (0.44, -0.06), (0.36, 0.14)):
    PALM.append(ball([PALM_X + dx, 2.86, PALM_Z + dz], 0.09, "#6b4a2a"))
ROCK_X, ROCK_Z = 1.25, -1.5
ROCK = [box([ROCK_X, 0.33, ROCK_Z], [0.95, 0.66, 0.6], "#8b8f96", rot=[0, -18, 0]),
        box([ROCK_X - 0.1, 0.72, ROCK_Z + 0.02], [0.6, 0.18, 0.45], "#9aa0a8", rot=[0, -10, 0])]


def tally(n):
    out = []
    for i in range(n):
        out.append(box([ROCK_X - 0.22 + i * 0.12, 0.38, ROCK_Z + 0.33], [0.035, 0.34, 0.02], "#2b2b30", rot=[0, -18, 0]))
    return out


ISLAND = BEACH + PALM + ROCK
# the drowned phone ringing: rings on the water and bubbles, out past the surf
RINGING = [cyl([0.2, 0.012, -5.0], [0.9, 0.006], "#eaf6ff"), cyl([0.2, 0.014, -5.0], [0.72, 0.006], SEA_C),
           cyl([0.2, 0.016, -5.0], [0.5, 0.006], "#eaf6ff"), cyl([0.2, 0.018, -5.0], [0.34, 0.006], SEA_C),
           cyl([0.2, 0.02, -5.0], [0.16, 0.006], "#eaf6ff")]
for dx, dy, dz, r in ((0.1, 0.06, -5.0, 0.07), (0.3, 0.12, -4.9, 0.05), (0.22, 0.2, -5.1, 0.04), (0.05, 0.3, -5.05, 0.03),
                      (0.35, 0.05, -5.1, 0.06)):
    RINGING.append(ball([dx, dy, dz], r, "#ffffff", glow=0.4))

# the blockchain: a row of glowing blocks linked over the sea
CHAIN = []
for i in range(5):
    x = -1.6 + i * 0.8
    CHAIN.append(box([x, 2.75, -3.2], [0.4, 0.4, 0.4], "#3bc9ee", glow=0.8, rot=[12, 20, 0]))
    if i < 4:
        CHAIN.append(cyl([x + 0.4, 2.75, -3.2], [0.03, 0.42], "#bdefff", rot=[0, 0, 90], glow=0.6))

# the key: gold, glowing, floating over the spot where the phone sank
KEY_AT = [0.0, 1.55, -2.0]


def key(at, s=1.0):
    x, y, z = at
    return [cyl([x - 0.42 * s, y, z], [0.2 * s, 0.06 * s], "#f2c14e", rot=[90, 0, 0], glow=0.7),
            cyl([x - 0.42 * s, y, z + 0.01], [0.09 * s, 0.07 * s], "#1d5f9a", rot=[90, 0, 0]),
            box([x + 0.12 * s, y, z], [0.72 * s, 0.08 * s, 0.05 * s], "#f2c14e", glow=0.7),
            box([x + 0.34 * s, y - 0.1 * s, z], [0.07 * s, 0.14 * s, 0.05 * s], "#f2c14e", glow=0.7),
            box([x + 0.44 * s, y - 0.08 * s, z], [0.07 * s, 0.1 * s, 0.05 * s], "#f2c14e", glow=0.7)]


# the recovery phrase: a card with twelve word lines
def card(at, s=1.0, glow=0.5):
    x, y, z = at
    out = [box([x, y, z], [0.7 * s, 0.95 * s, 0.02 * s], "#fbf7ec", glow=glow),
           box([x, y + 0.38 * s, z + 0.012 * s], [0.5 * s, 0.05 * s, 0.004 * s], "#1d5f9a", glow=0.4)]
    for i in range(12):
        col, row = i // 6, i % 6
        out.append(box([x - 0.16 * s + col * 0.32 * s, y + 0.25 * s - row * 0.11 * s, z + 0.012 * s],
                       [0.24 * s, 0.035 * s, 0.004 * s], "#3a3f48"))
    return out


# the last picture: night, a campfire, the card safe and dry on the rock
FIRE = [cyl([0.15, 0.06, 0.75], [0.32, 0.1], "#4a3020"), cone([0.15, 0.36, 0.75], [0.22, 0.5], "#ff9a3c", glow=1),
        cone([0.15, 0.3, 0.75], [0.3, 0.32], "#ff5b2e", glow=1)]
for a in (0, 60, 120):
    FIRE.append(cyl([0.15, 0.1, 0.75], [0.04, 0.7], "#5e3b20", rot=[90, a, 0]))
DRY_ROCK = [box([0.85, 0.3, -0.7], [0.8, 0.6, 0.5], "#8b8f96", rot=[0, -15, 0])]
DRY_CARD = DRY_ROCK + card([0.85, 0.9, -0.66], 0.6, glow=0.6)

SUITX, STKX = -0.45, 0.5
YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [SUITX, 0, 0], "yaw": 0.12, "pose": "relax"}
FRIEND = {"id": "stonks", "model": STK, "tall": 1.6, "at": [STKX, 0, 0], "yaw": -0.12, "pose": "relax"}
# on the jetty: both near its end, facing the camera, the sea behind
J_YOU = dict(YOU, at=[-0.35, 0.03, -0.9], yaw=0.2, pose="panic")
J_FRIEND = dict(FRIEND, at=[0.45, 0.03, -0.6], yaw=-0.25)
# facing the sea (backs to the camera) for the ringing shot
SEA_FRIEND = dict(FRIEND, at=[0.25, 0, -0.6], yaw=3.14, pose="phone")
SEA_YOU = dict(YOU, at=[-0.55, 0, -0.4], yaw=3.0, pose="relax")


def H(a): return dict(a, hidden=True)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="sky", tags=None, sfx=None, stamp=None, long=False,
       transition="cut"):
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


BOTH = [0.03, 1.4, 5.0], [0.03, 1.1, 0], 32
WIDE = [1.2, 1.5, 6.4], [0.1, 1.05, -0.6], 34
C_SUIT = [SUITX + 0.25, 1.55, 2.5], [SUITX, 1.45, 0], 28
C_STK = [STKX - 0.2, 1.42, 2.4], [STKX, 1.33, 0], 28
NOBODY = [H(YOU), H(FRIEND)]
PAIR = [YOU, FRIEND]

scenes = [
    # 1 your phone just fell into the sea: the jetty, the splash, you mid-panic
    sc(W(0), [W(0), W(3)], JETTY + SPLASH, ["label:0", "suit:panic+stonks:look:-40"], cam([0.9, 1.6, 4.2], [0.05, 0.8, -1.6], 38, push=0.4, dur=60),
       "day", "light", [J_YOU, J_FRIEND], tags=[tag("12 WORDS", 96, y=430)], sfx=[{"name": "whoosh", "beat": 1, "gain": 0.3}]),
    # 2 twelve words can save your crypto: close on you, staring at the water
    sc(W(7), [W(7), W(10)], JETTY + SPLASH, ["suit:look:-30", "suit:beg"], cam([-0.1, 1.55, 1.6], [-0.35, 1.45, -0.9], 30, push=0.15, dur=50),
       "day", "light", [J_YOU, J_FRIEND]),
    # 3 hour one: the island, one tally mark
    sc(W(13), [W(13), W(14)], ISLAND + tally(1), ["label:0", "cam"], cam([0.2, 2.6, 6.0], [0.1, 0.9, -1.0], 38, push=0.4, dur=40),
       "day", "light", [dict(YOU, pose="slump"), FRIEND], transition="whip", tags=[tag("HOUR 1", 84, y=420)], sfx=[{"name": "whoosh", "gain": 0.25}]),
    # 4 [suit] My coins!
    sc(W(15), [W(15)], ISLAND + tally(1), ["suit:panic+suit:talk:0.9"], cam(*C_SUIT, push=0.15, dur=30), "day", "light", PAIR),
    # 5 False alarm.
    sc(W(17), [W(17), W(18)], ISLAND + tally(1), ["stamp", "stonks:shrug"], cam(*BOTH, push=0.3, dur=40), "day", "light", PAIR,
       stamp={"text": "FALSE ALARM", "x": 540, "y": 1420, "size": 120, "tone": "good", "rot": -5}),
    # 6 your coins were never in the phone
    sc(W(19), [W(19), W(22)], ISLAND + tally(1), ["suit:think", "suit:look:-20"], cam(*WIDE, push=0.3, dur=60), "day", "light", PAIR),
    # 7 they're on the blockchain, a public record: glowing blocks over the sea
    sc(W(26), [W(26), W(29)], ISLAND + CHAIN, ["cam", "label:0"], cam([0.4, 1.3, 4.6], [0.0, 2.2, -2.5], 40, push=0.4, dur=80),
       "day", "light", [dict(YOU, yaw=3.0), dict(FRIEND, yaw=3.2)], tags=[tag("BLOCKCHAIN", 84, y=1400)], long=True,
       sfx=[{"name": "ding", "beat": 1, "gain": 0.25}]),
    # 8 the phone only held the key that moves them: a gold key over the water
    sc(W(33), [W(33), W(38)], ISLAND + CHAIN + key(KEY_AT), ["cam", "cam"], cam([0.1, 1.6, 2.4], [0.0, 1.7, -2.0], 34, push=0.3, dur=60),
       "day", "light", NOBODY),
    # 9 hour two. your friend rings your phone.
    sc(W(42), [W(42), W(44), W(46)], ISLAND + tally(2), ["label:0", "stonks:phone", "cam"], cam(*BOTH, push=0.3, dur=60), "teal", "light", PAIR,
       transition="whip", tags=[tag("HOUR 2", 84, y=420)], sfx=[{"name": "whoosh", "gain": 0.25}]),
    # 10 [stonks] It's ringing! (+pause): behind him, rings and bubbles out on the water
    sc(W(49), [W(49), W(50, at="end", plus=0.2)], ISLAND + RINGING, ["stonks:talk:0.8", "cam"],
       cam([1.5, 2.2, 2.4], [0.3, 0.3, -4.8], 34, push=0.3, dur=70), "teal", "light", [SEA_YOU, SEA_FRIEND],
       sfx=[{"name": "crickets", "beat": 1, "gain": 0.3, "dur": 0.9}]),
    # 11 hour three. you borrow his.
    sc(W(51), [W(51), W(53)], ISLAND + tally(3), ["label:0", "suit:scroll"], cam(*BOTH, push=0.3, dur=50), "pink", "light", PAIR,
       transition="whip", tags=[tag("HOUR 3", 84, y=420)], sfx=[{"name": "whoosh", "gain": 0.25}]),
    # 12 no wallet app.
    sc(W(56), [W(56), W(58)], ISLAND + tally(3), ["suit:scroll", "suit:panic"], cam([SUITX + 0.05, 1.5, 1.9], [SUITX, 1.35, 0.2], 30, push=0.15, dur=40),
       "pink", "light", PAIR),
    # 13 false alarm. download it again.
    sc(W(59), [W(59), W(61)], ISLAND + tally(3), ["stonks:shrug", "suit:scroll"], cam(*WIDE, push=0.3, dur=50), "pink", "light", PAIR,
       sfx=[{"name": "ding", "beat": 1, "gain": 0.25}]),
    # 14 [suit] And the key?
    sc(W(64), [W(64)], ISLAND + tally(3), ["suit:think+suit:talk:1.0"], cam(*C_SUIT, push=0.15, dur=30), "pink", "light", PAIR),
    # 15 false alarm. at setup, the wallet gave you twelve words
    sc(W(67), [W(67), W(75)], ISLAND + card([0.0, 1.45, -0.6], 1.1), ["cam", "cam"], cam([0.05, 1.45, 2.0], [0.0, 1.45, -0.6], 32, push=0.35, dur=90),
       "teal", "light", NOBODY, long=True),
    # 16 your recovery phrase
    sc(W(77), [W(77), W(78)], ISLAND + card([0.0, 1.45, -0.6], 1.1), ["label:0", "cam"], cam([0.05, 1.45, 1.6], [0.0, 1.45, -0.6], 32, push=0.2, dur=40),
       "teal", "light", NOBODY, tags=[tag("RECOVERY PHRASE", 64, y=1430)]),
    # 17 type them in, in order, and you're back in
    sc(W(80), [W(80), W(86)], ISLAND + tally(3), ["suit:scroll", "suit:proud+stonks:proud"], cam(*BOTH, push=0.3, dur=50), "pink", "light", PAIR,
       sfx=[{"name": "cash", "beat": 1, "gain": 0.25}]),
    # 18 [suit] Where are they?
    sc(W(89), [W(89), W(91)], ISLAND + tally(3), ["suit:think+suit:talk:0.9", "stonks:look:-30"], cam(*C_SUIT, push=0.15, dur=30), "pink", "light", PAIR),
    # 19 in a photo. on your phone.
    sc(W(92), [W(92), W(95)], ISLAND + tally(3), ["suit:think", "suit:panic"], cam([SUITX + 0.1, 1.5, 1.7], [SUITX, 1.47, 0], 28, push=0.2, dur=50),
       "pink", "light", PAIR),
    # 20 in the sea. (+pause): the empty water where it went in
    sc(W(98), [W(98), W(100, at="end", plus=0.25)], BEACH + RINGING[:5], ["cam", "cam"], cam([0.2, 1.1, -1.0], [0.2, 0.1, -5.0], 40, push=0.4, dur=70),
       "pink", "light", NOBODY, sfx=[{"name": "dun", "beat": 1, "gain": 0.35}]),
    # 21 this one's a real fucking alarm
    sc(W(101), [W(101), W(104)], ISLAND + tally(3), ["mood:doom+suit:panic", "stamp+shake"], cam(*BOTH, push=0.4, dur=50), "doom", "dark", PAIR,
       transition="whip", stamp={"text": "REAL ALARM", "x": 540, "y": 1420, "size": 130, "tone": "alert", "rot": 4}),
]
# 22 lose the phone and the words, and nobody can reset your wallet: the wallet maker's own help page
scenes.append({"anchor": W(107), "component": "Shot", "theme": "light", "transition": "zoom", "long": True,
               "beats": [W(107), W(111), W(116)],
               "props": {"src": "blockstream.png", "chrome": "browser", "width": 940, "url": "help.blockstream.com",
                         "source": "Blockstream Help Center · help.blockstream.com",
                         "cam": [{"x": 0.5, "y": 0.45, "zoom": 1.0}, {"x": 0.5, "y": 0.55, "zoom": 1.05}, {"x": 0.5, "y": 0.7, "zoom": 1.12}],
                         "marks": [{"beat": 2, "kind": "underline", "x": 86, "y": 470, "w": 395, "h": 44}]}})
scenes += [
    # 23 [stonks] Mine's my wallpaper.
    sc(W(119), [W(119), W(121)], ISLAND + tally(3), ["stonks:scroll+stonks:talk:1.1", "stonks:proud"], cam(*C_STK, push=0.15, dur=40), "doom", "dark", PAIR,
       sfx=[{"name": "rimshot", "beat": 1, "offset": 0.4, "gain": 0.3}]),
    # 24 anyone who sees those words can take everything: you, reading his screen over his shoulder
    sc(W(122), [W(122), W(127), W(129, at="end", plus=0.2)], ISLAND + tally(3),
       ["stonks:scroll+suit:lean", "suit:look:-25", "suit:facepalm"], cam([0.15, 1.5, 3.0], [0.2, 1.25, 0], 30, push=0.2, dur=60), "doom", "dark",
       [dict(YOU, at=[0.0, 0, -0.3], yaw=0.5), dict(FRIEND, pose="scroll")], sfx=[{"name": "trombone", "beat": 2, "gain": 0.25}]),
    # 25 find your twelve words today. on paper. somewhere dry. — night, the fire, the card safe on the rock; held
    sc(W(130), [W(130), W(135)], ISLAND + tally(3) + FIRE + DRY_CARD, ["label:0", "cam"],
       cam([0.2, 1.5, 4.2], [0.2, 0.85, -0.4], 40, push=-0.4, dur=170), "night", "dark",
       [dict(YOU, at=[-0.45, 0, -0.1], yaw=0.45), dict(FRIEND, at=[0.15, 0, -0.65], yaw=0.35)], transition="whip", long=True,
       tags=[tag("FIND YOUR WORDS", 64, y=430)]),
]

sb = {"slug": "overboard", "format": "skit", "genre": "survival", "bit": "false-alarm", "topic_source": "plan",
      "theme": "light", "tail": 1.7,
      "emphasis": ["fell into the sea.", "Twelve words", "Hour one.", "My coins!", "False alarm.", "never in the phone.",
                   "blockchain,", "the key", "Hour two.", "It's ringing!", "Hour three.", "No wallet app.", "And the key?",
                   "twelve words:", "recovery phrase.", "in order,", "In a photo.", "In the sea.", "real", "reset your wallet.",
                   "wallpaper.", "take everything.", "On paper.", "Somewhere dry."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
