import json

EP = "episodes/2026-11-28-the-burger-index"
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"


def W(n, **kw):
    d = {"word": n}; d.update(kw); return d


def cam(pos, look, fov, push=0.25, dur=70):
    p2 = [pos[0] + (look[0] - pos[0]) * push / 4, pos[1], pos[2] - push]
    return [{"pos": pos, "look": look, "fov": fov, "beat": -1}, {"pos": p2, "look": look, "fov": fov, "beat": 0, "dur": dur}]


def tag(text, size=84, x=540, y=450, tone=None, raw=False):
    t = {"text": text, "x": x, "y": y, "size": size, "pill": True}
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


def cone(at, size, color, glow=None):
    d = {"shape": "cone", "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    return d


def burger(x, y, z, r):
    """a generic double burger standing on y: bun, patty, cheese, lettuce, middle bun, patty, lettuce, domed bun with seeds"""
    out, h = [], y
    def layer(rad, th, col):
        nonlocal h
        out.append(cyl([x, h + th / 2, z], [rad, th], col)); h += th
    layer(r, 0.3 * r, "#d99a4e")
    layer(1.06 * r, 0.24 * r, "#5a3320")
    out.append(box([x, h + 0.025 * r, z], [1.9 * r, 0.05 * r, 1.9 * r], "#f6c21c", rot=[0, 45, 0])); h += 0.05 * r
    layer(1.12 * r, 0.1 * r, "#5fae3c")
    layer(r, 0.2 * r, "#d99a4e")
    layer(1.06 * r, 0.24 * r, "#5a3320")
    layer(1.12 * r, 0.1 * r, "#5fae3c")
    layer(r, 0.3 * r, "#e0a458")
    layer(0.86 * r, 0.17 * r, "#e0a458")
    layer(0.62 * r, 0.12 * r, "#e3aa60")
    for dx, dz, dy in ((0.0, 0.3, 0.0), (0.35, 0.1, -0.06), (-0.35, 0.15, -0.06), (0.15, -0.3, -0.03), (-0.2, -0.25, -0.03), (0.0, 0.0, 0.02)):
        out.append(ball([x + dx * r, h + dy * r, z + dz * r], 0.05 * r, "#fff3d6"))
    return out


def pedestal(x, z, h=0.95, w=0.44, col="#f4f1ea"):
    return [box([x, h / 2, z], [w, h, w], col), box([x, h + 0.015, z], [w + 0.06, 0.03, w + 0.06], "#d9b24a")]


def swiss_flag(x, y, z, s=0.46):
    return [cyl([x - s / 2 - 0.03, y - 0.45, z], [0.016, s + 0.9], "#9aa1ab"),
            box([x, y, z], [s, s, 0.02], "#d52b1e", glow=0.75),
            box([x, y, z + 0.012], [s * 0.6, s * 0.19, 0.01], "#ffffff", glow=0.9),
            box([x, y, z + 0.012], [s * 0.19, s * 0.6, 0.01], "#ffffff", glow=0.9)]


def japan_flag(x, y, z, s=0.46):
    return [cyl([x - s * 0.75 - 0.03, y - 0.45, z], [0.016, s + 0.9], "#9aa1ab"),
            box([x, y, z], [s * 1.5, s, 0.02], "#ffffff", glow=0.85),
            cyl([x, y, z + 0.012], [s * 0.3, 0.01], "#bc002d", rot=[90, 0, 0], glow=0.8)]


def coins(x, z, n, base=0.98):
    return [cyl([x, base + 0.012 + i * 0.024, z], [0.055, 0.02], "#e9b93a" if i % 2 else "#f4cf5c") for i in range(n)]


# ---------------------------------------------------------------- the prize display: two burgers, two flags
DX = -9.0
SWX, JPX = DX - 0.33, DX + 0.33
DISPLAY = (pedestal(SWX, 0) + burger(SWX, 0.98, 0, 0.15) + pedestal(JPX, 0) + burger(JPX, 0.98, 0, 0.15)
           + swiss_flag(SWX, 1.62, -0.5, 0.4) + japan_flag(JPX, 1.62, -0.5, 0.36)
           + [box([DX, 0.02, 0], [2.4, 0.04, 1.6], "#7a2f8f"), box([DX, 1.3, -2.4], [3.6, 2.6, 0.08], "#1b2440")])
for i in range(9):
    DISPLAY.append(ball([DX - 1.6 + i * 0.4, 2.68, -2.33], 0.05, "#ffe27a", glow=1))
SW_COINS = coins(SWX + 0.3, 0.3, 9, 0.0) + coins(SWX + 0.42, 0.22, 9, 0.0) + coins(SWX + 0.3, 0.3, 9, 0.216)
JP_COINS = coins(JPX + 0.36, 0.3, 6, 0.0)
DCAM = [DX, 1.5, 5.0], [DX, 1.32, 0], 30  # ends at z 4.6

# ---------------------------------------------------------------- the game-show studio
SUITX, STKX = -0.45, 0.5


def podium(x, lit="#ff5fa2"):
    return [box([x, 0.5, 0.42], [0.62, 1.0, 0.4], "#3a1d5c"), box([x, 1.015, 0.42], [0.68, 0.03, 0.46], "#d9b24a"),
            box([x, 0.62, 0.625], [0.48, 0.3, 0.02], lit, glow=1), box([x, 0.2, 0.625], [0.48, 0.06, 0.02], "#ffe27a", glow=1),
            cyl([x + 0.16, 1.045, 0.5], [0.07, 0.03], "#22252b"), ball([x + 0.16, 1.07, 0.5], 0.052, "#e2332b", glow=0.6)]


SCREEN = [box([0, 2.3, -2.4], [3.4, 4.2, 0.08], "#1b2440"), box([0, 2.4, -2.35], [3.1, 3.7, 0.02], "#2b4fb0", glow=0.5),
          box([-2.3, 1.4, -2.3], [0.5, 4.4, 0.2], "#ff5fa2", glow=0.6), box([2.3, 1.4, -2.3], [0.5, 4.4, 0.2], "#ff5fa2", glow=0.6),
          box([0, 0.02, 0.1], [3.6, 0.04, 2.2], "#7a2f8f")]
for i in range(10):
    SCREEN.append(ball([-1.62 + i * 0.36, 0.72, -2.3], 0.055, "#ffe27a", glow=1))
# a big question mark of light on the screen: a hook of dots and a dot
for (qx, qy) in ((-0.22, 2.25), (-0.08, 2.38), (0.1, 2.38), (0.24, 2.25), (0.2, 2.05), (0.06, 1.9), (0.0, 1.7), (0.0, 1.32)):
    SCREEN.append(ball([qx, qy - 0.1, -2.32], 0.07, "#ffffff", glow=1))
STUDIO = SCREEN + podium(SUITX, "#3bc9ee") + podium(STKX, "#ff5fa2")
# the screen showing the answer: a burger where the question mark was
SCREEN_B = [p for p in SCREEN if not (p["shape"] == "ball" and p["color"] == "#ffffff")] + burger(0, 1.55, -2.25, 0.5)
STUDIO_B = SCREEN_B + podium(SUITX, "#3bc9ee") + podium(STKX, "#49e07c")

SCREEN_C = [p for p in SCREEN if not (p["shape"] == "ball" and p["color"] == "#ffffff")]
STUDIO_C = SCREEN_C + podium(SUITX, "#3bc9ee") + podium(STKX, "#49e07c")
YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [SUITX, 0, 0], "yaw": 0.12, "pose": "relax"}
FRIEND = {"id": "stonks", "model": STK, "tall": 1.6, "at": [STKX, 0, 0], "yaw": -0.12, "pose": "relax"}


def H(a): return dict(a, hidden=True)


MENU = [box([STKX, 1.2, 0.7], [0.3, 0.42, 0.012], "#f7efdc", glow=0.6), box([STKX, 1.36, 0.708], [0.26, 0.06, 0.006], "#d1433a", glow=0.8)]
MENU += burger(STKX - 0.07, 1.2, 0.71, 0.035) + burger(STKX - 0.07, 1.07, 0.71, 0.035)
MENU += [box([STKX + 0.06, 1.24, 0.708], [0.1, 0.018, 0.006], "#3a3f48"), box([STKX + 0.06, 1.11, 0.708], [0.1, 0.018, 0.006], "#3a3f48")]
MAG = [box([SUITX, 1.12, 0.7], [0.3, 0.4, 0.012], "#f4f1ea", glow=0.6), box([SUITX, 1.27, 0.708], [0.3, 0.1, 0.006], "#c62828", glow=0.8),
       box([SUITX, 1.1, 0.708], [0.22, 0.02, 0.006], "#3a3f48"), box([SUITX, 1.05, 0.708], [0.22, 0.02, 0.006], "#3a3f48"),
       box([SUITX, 1.0, 0.708], [0.16, 0.02, 0.006], "#3a3f48")]
LUNCH = burger(STKX, 1.12, 0.42, 0.11)

# ---------------------------------------------------------------- Zurich: mountains, a lake, a chalet, a flag
ZX = 9.0


def mountain(x, z, R, Hh):
    c = 0.32
    return [cone([x, Hh / 2, z], [R, Hh], "#7d8fa3"), cone([x, Hh * (1 - c / 2) + 0.01, z], [R * c * 1.06, Hh * c], "#ffffff")]


ZURICH = (mountain(ZX - 2.6, -9, 3.2, 4.6) + mountain(ZX + 0.6, -10, 3.8, 5.6) + mountain(ZX + 3.6, -9, 3.0, 4.2)
          + [box([ZX, 0.02, -4.5], [16, 0.04, 3.0], "#4aa3d8"), box([ZX, 0.03, 0], [16, 0.06, 6.0], "#7cc36a")]
          + [box([ZX - 1.5, 0.45, -1.6], [1.3, 0.9, 1.0], "#8a5a34"), box([ZX - 1.84, 1.1, -1.6], [0.85, 0.07, 1.15], "#b3362b", rot=[0, 0, 32]),
             box([ZX - 1.16, 1.1, -1.6], [0.85, 0.07, 1.15], "#b3362b", rot=[0, 0, -32]),
             box([ZX - 1.5, 0.38, -1.09], [0.26, 0.5, 0.02], "#4a2f1a"), box([ZX - 1.1, 0.6, -1.09], [0.22, 0.22, 0.02], "#cfeeff", glow=0.6)]
          + swiss_flag(ZX + 1.25, 2.1, -1.2, 0.5))
WINNER = dict(FRIEND, at=[ZX + 0.25, 0, 0.3], yaw=-0.1)
ONE = pedestal(ZX - 0.4, 0.4, 0.8, 0.4) + burger(ZX - 0.4, 0.83, 0.4, 0.13)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, stamp=None, long=False,
       transition="cut"):
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


BOTH = [0.03, 1.45, 5.3], [0.03, 1.15, 0], 32
C_SUIT = [SUITX + 0.25, 1.55, 2.5], [SUITX, 1.45, 0], 28
C_STK = [STKX - 0.2, 1.42, 2.4], [STKX, 1.33, 0], 28
NOBODY = [H(YOU), H(FRIEND)]

scenes = [
    # 1 hook: the two burgers, the two flags, the two prices in the first seconds
    sc(W(0), [W(0), W(4), W(9)], DISPLAY, ["cam", "label:0", "label:1"], cam(*DCAM, push=0.4, dur=120), "blue", "dark", NOBODY,
       tags=[tag("$9", 96, x=300, y=1178, tone="warm"), tag("$3", 96, x=780, y=1178, tone="warm")],
       sfx=[{"name": "cash", "beat": 1, "gain": 0.25}], long=True),
    # 2 and you're about to lose a game show over it: the studio, the two of you at the buzzers
    sc(W(12), [W(12), W(16), W(19)], STUDIO, ["suit:proud", "stonks:wave", "suit:lean"], cam(*BOTH, push=0.5, dur=80), "pink", "dark",
       [YOU, FRIEND], transition="whip", sfx=[{"name": "applause", "gain": 0.22, "dur": 1.6}]),
    # 3 fingers on buzzers
    sc(W(22), [W(22), W(24)], STUDIO, ["suit:lean+stonks:lean", "suit:look:-10"], cam([0.9, 1.25, 3.4], [0.05, 1.15, 0.2], 34, push=0.2, dur=40),
       "pink", "dark", [YOU, FRIEND]),
    # 4 the capital of Switzerland: you think
    sc(W(25), [W(25), W(28)], STUDIO, ["suit:think", "suit:genius"], cam(*C_SUIT, push=0.15, dur=45), "pink", "dark", [YOU, FRIEND]),
    # 5 [stonks] Burger.
    sc(W(29), [W(29), W(29, at="end", plus=0.05)], STUDIO, ["stonks:click+stonks:talk:0.55", "stonks:proud"], cam(*C_STK, push=0.12, dur=25),
       "pink", "dark", [YOU, FRIEND], sfx=[{"name": "buzzer", "beat": 1, "gain": 0.3}]),
    # 6 it is not burger. the chemical symbol for gold
    sc(W(30), [W(30), W(34), W(38)], STUDIO, ["suit:look:-35+stonks:proud", "suit:look:0+suit:think", "suit:lean"],
       cam([-0.9, 1.4, 4.0], [0.05, 1.2, 0], 32, push=0.3, dur=90), "pink", "dark", [YOU, FRIEND], long=True),
    # 7 [stonks] Burger. (+pause)
    sc(W(39), [W(39), W(39, at="end", plus=0.1), W(39, at="end", plus=0.7)], STUDIO,
       ["stonks:click+stonks:talk:0.55", "stonks:cheer+suit:facepalm", "cam"], cam([0.2, 1.4, 3.6], [0.1, 1.22, 0], 32, push=0.2, dur=50),
       "pink", "dark", [YOU, FRIEND], sfx=[{"name": "buzzer", "beat": 1, "gain": 0.3}]),
    # 8 your opponent has prepared. he read a menu.
    sc(W(40), [W(40), W(44), W(47)], SCREEN + MENU, ["stonks:scroll", "cam", "stonks:look:10"], cam([STKX - 0.05, 1.36, 2.5], [STKX, 1.27, 0.3], 28, push=0.3, dur=70),
       "pink", "dark", [H(YOU), FRIEND], sfx=[{"name": "rimshot", "beat": 2, "offset": 0.3, "gain": 0.3}]),
    # 9 final round, for a weekend in Zurich
    sc(W(48), [W(48), W(52), W(54)], ZURICH, ["cam", "cam", "cam"], cam([ZX + 0.3, 1.5, 6.4], [ZX, 1.5, -2.0], 40, push=0.6, dur=80), "teal", "light",
       NOBODY, backdrop="sky", transition="whip", sfx=[{"name": "ding", "beat": 1, "gain": 0.3}]),
    # 10 how does a magazine compare money in over fifty countries?
    sc(W(55), [W(55), W(59), W(63)], STUDIO, ["suit:think+stonks:think", "suit:genius", "stonks:look:20"],
       cam([1.3, 1.9, 4.6], [0.05, 1.2, -0.2], 34, push=0.35, dur=100), "pink", "dark", [YOU, FRIEND], long=True,
       sfx=[{"name": "tick", "beat": 0, "gain": 0.2, "dur": 3.2}]),
    # 11 you know this one
    sc(W(65), [W(65), W(68)], STUDIO, ["suit:genius", "suit:proud"], cam([SUITX + 0.1, 1.5, 2.2], [SUITX, 1.47, 0], 28, push=0.15, dur=35), "pink", "dark",
       [YOU, FRIEND]),
    # 12 [suit] Exchange rates.
    sc(W(69), [W(69), W(70)], STUDIO, ["suit:click+suit:talk:1.3", "suit:proud"], cam([-0.2, 1.4, 3.3], [-0.2, 1.3, 0], 30, push=0.15, dur=40), "pink",
       "dark", [YOU, FRIEND], sfx=[{"name": "pop", "beat": 0, "gain": 0.3}]),
    # 13 [stonks] Burger. (+pause 1: nobody moves)
    sc(W(71), [W(71), W(71, at="end", plus=0.15), W(71, at="end", plus=0.9)], STUDIO, ["stonks:click+stonks:talk:0.55", "suit:look:-35+stonks:shrug", "cam"],
       cam(*BOTH, push=0.3, dur=60), "pink", "dark", [YOU, FRIEND], sfx=[{"name": "crickets", "beat": 1, "gain": 0.3, "dur": 1.0}]),
    # 14 Correct. (+pause): the screen turns into a burger
    sc(W(72), [W(72), W(72, at="end", plus=0.1), W(72, at="end", plus=0.45)], STUDIO_B, ["stamp+mood:teal", "stonks:cheer", "suit:slump"],
       cam([0.1, 1.5, 5.6], [0.03, 1.3, 0], 32, push=0.3, dur=50), "pink", "dark", [YOU, FRIEND],
       stamp={"text": "CORRECT", "x": 540, "y": 1380, "size": 140, "tone": "good", "rot": -5},
       sfx=[{"name": "ding", "beat": 0, "gain": 0.4}]),
    # 15 [suit] For fuck's sake.
    sc(W(73), [W(73), W(75)], STUDIO_B, ["suit:facepalm+suit:talk:1.1", "suit:slump"], cam(*C_SUIT, push=0.15, dur=40), "teal", "dark", [YOU, FRIEND]),
    # 16 the Big Mac index: one burger, large
    sc(W(76), [W(76), W(77)], pedestal(DX, 0) + burger(DX, 0.98, 0, 0.2) + DISPLAY[-11:], ["cam", "label:0"],
       cam([DX + 0.3, 1.3, 2.6], [DX, 1.03, 0], 30, push=0.3, dur=45), "blue", "dark", NOBODY, transition="whip",
       tags=[tag("BIG MAC INDEX", 78, y=1490)], sfx=[{"name": "whoosh", "gain": 0.3}]),
]
# 17 the receipt: The Economist's own data repository
scenes.append({"anchor": W(80), "component": "Shot", "theme": "light", "transition": "zoom", "long": True,
               "beats": [W(80), W(82)],
               "props": {"src": "github.png", "chrome": "browser", "width": 940, "url": "github.com/TheEconomist/big-mac-data",
                         "source": "The Economist's published data · github.com",
                         "cam": [{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.4, "y": 0.45, "zoom": 1.3}],
                         "marks": [{"beat": 1, "kind": "underline", "x": 705, "y": 562, "w": 480, "h": 44}]}})
ROW = []
for i in range(6):
    ROW += pedestal(DX - 3.0 + i * 1.0, -i * 0.9, 0.95, 0.44) + burger(DX - 3.0 + i * 1.0, 0.98, -i * 0.9, 0.15)
ROW += [box([DX, 0.02, -2.2], [9, 0.04, 7], "#7a2f8f")]
PRICED = DISPLAY + SW_COINS + JP_COINS
scenes += [
    # 18 almost the same burger everywhere: a row of them
    sc(W(84), [W(84), W(88)], ROW, ["cam", "cam"], cam([DX - 3.9, 1.5, 2.4], [DX - 1.2, 1.05, -1.6], 40, push=0.5, dur=60), "blue", "dark", NOBODY),
    # 19 so its price shows how far your money goes in each country: coins beside each burger
    sc(W(89), [W(89), W(93), W(98)], PRICED, ["cam", "cam", "cam"], cam([DX + 0.7, 1.55, 5.0], [DX + 0.05, 1.3, 0], 30, push=0.4, dur=90), "blue", "dark",
       NOBODY, long=True, sfx=[{"name": "cash", "beat": 1, "gain": 0.25}]),
    # 20 July 2026
    sc(W(101), [W(101), W(102)], PRICED, ["label:0", "cam"], cam([DX, 1.5, 5.4], [DX, 1.3, 0], 30, push=0.3, dur=50), "blue", "dark", NOBODY,
       tags=[tag("JULY 2026", 84, y=650)]),
    # 21 Switzerland: about nine dollars
    sc(W(103), [W(103), W(105)], PRICED, ["label:0", "cam"], cam([SWX - 0.05, 1.45, 3.6], [SWX - 0.05, 1.35, 0], 30, push=0.25, dur=60), "blue", "dark", NOBODY,
       tags=[tag("CHF 7.30", 88, y=1183, tone="warm")]),
    # 22 Japan: about three
    sc(W(107), [W(107), W(109)], PRICED, ["label:0", "cam"], cam([JPX - 0.1, 1.45, 3.6], [JPX + 0.04, 1.35, 0], 30, push=0.25, dur=50), "blue", "dark", NOBODY,
       tags=[tag("¥500", 92, y=1183, tone="warm")]),
    # 23 the magazine calls it a lighthearted guide: you, reading it
    sc(W(110), [W(110), W(112), W(115)], SCREEN_C + MAG, ["suit:scroll", "cam", "suit:shrug"], cam([SUITX + 0.1, 1.42, 2.6], [SUITX, 1.3, 0.3], 28, push=0.25, dur=70),
       "teal", "dark", [YOU, H(FRIEND)], transition="whip"),
    # 24 he calls it lunch
    sc(W(117), [W(117), W(120)], STUDIO_C + LUNCH, ["stonks:beg", "stonks:proud"], cam([STKX - 0.15, 1.4, 2.3], [STKX, 1.3, 0.2], 28, push=0.15, dur=35),
       "teal", "dark", [YOU, FRIEND], sfx=[{"name": "rimshot", "beat": 1, "offset": 0.35, "gain": 0.3}]),
    # 25 he wins Zurich
    sc(W(121), [W(121), W(123)], ZURICH, ["stonks:wave", "stonks:proud"], cam([ZX + 0.5, 1.4, 5.6], [ZX + 0.2, 1.3, -1.0], 38, push=0.4, dur=45), "teal", "light",
       [H(YOU), WINNER], backdrop="sky", transition="whip"),
    # 26 he can afford one burger
    sc(W(124), [W(124), W(127), W(128, at="end", plus=0.1)], ZURICH + ONE, ["stonks:look:-30+stonks:think", "stonks:beg", "cam"],
       cam([ZX - 0.05, 1.35, 3.6], [ZX - 0.08, 1.05, 0.3], 32, push=0.25, dur=60), "teal", "light", [H(YOU), WINNER], backdrop="sky",
       sfx=[{"name": "trombone", "beat": 2, "gain": 0.28}]),
    # 27 to compare two currencies, price the same thing in both: the two burgers again; held
    sc(W(129), [W(129), W(133)], PRICED, ["cam", "cam"], cam([DX, 1.5, 4.6], [DX, 1.32, 0], 30, push=-0.5, dur=170), "blue", "dark", NOBODY, long=True),
]

sb = {"slug": "the-burger-index", "format": "skit", "genre": "game-show", "bit": "wrong-answer", "topic_source": "plan",
      "theme": "light", "tail": 1.7,
      "emphasis": ["same burger", "nine dollars", "three", "lose a game show", "Fingers on buzzers.", "Burger.", "not burger.",
                   "He read a menu.", "weekend in Zurich.", "over fifty countries?", "Exchange rates.", "Correct.", "sake.",
                   "Big Mac index.", "since 1986.", "how far your money goes", "July 2026.", "about nine dollars.", "about three.",
                   "lighthearted guide.", "lunch.", "one burger.", "price the same thing"],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
