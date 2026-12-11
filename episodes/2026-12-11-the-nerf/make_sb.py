import json, math
EP = "episodes/2026-12-11-the-nerf"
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


def cone(at, r, h, color, rot=None, glow=None):
    d = {"shape": "cone", "at": at, "size": [r, h], "color": color}
    if rot: d["rot"] = rot
    if glow: d["glow"] = glow
    return d


def H(a): return dict(a, hidden=True)


WALL, WALL2, FLOOR, WOOD, INK, CREAM = "#2f2447", "#271d3b", "#2a2233", "#6b4a2b", "#15171d", "#f6efdc"
MAG, CYAN, GOLD = "#ff3df2", "#39e6ff", "#f2b720"


# ---------------------------------------------------------------- the gamer's bedroom (desk set at the origin)
def den(dark=False):
    out = [box([0, 0.0, 0.4], [7, 0.04, 6], FLOOR),
           box([0, 1.6, -1.35], [7, 3.2, 0.1], WALL),
           box([-2.4, 1.6, 0.4], [0.1, 3.2, 3.6], WALL2), box([2.4, 1.6, 0.4], [0.1, 3.2, 3.6], WALL2)]
    # RGB light strip along the top of the back wall and under the shelf
    out += [box([0, 2.9, -1.29], [6.6, 0.05, 0.02], MAG, glow=1), box([0, 0.06, -1.28], [6.6, 0.04, 0.02], CYAN, glow=1)]
    # poster, left: a sword (blade, crossguard, grip) on a dark-red poster
    out += [box([-1.0, 1.95, -1.29], [0.62, 0.9, 0.02], "#7a1f3d"),
            box([-1.0, 2.05, -1.27], [0.07, 0.55, 0.02], "#d9dde2"), box([-1.0, 1.77, -1.27], [0.3, 0.05, 0.02], GOLD),
            box([-1.0, 1.66, -1.27], [0.05, 0.17, 0.02], WOOD), cone([-1.0, 2.36, -1.27], 0.035, 0.08, "#d9dde2")]
    # poster, right: a wizard hat (a cone) and a moon on blue
    out += [box([1.25, 1.95, -1.29], [0.62, 0.9, 0.02], "#203a7a"),
            cone([1.2, 1.9, -1.27], 0.18, 0.42, "#7b3fd0"), box([1.2, 1.7, -1.27], [0.46, 0.04, 0.02], "#7b3fd0"),
            ball([1.42, 2.22, -1.27], 0.06, "#fff3b0", glow=0.8)]
    # the bed, left: frame, mattress, a purple duvet, pillow
    out += [box([-1.75, 0.2, 0.2], [1.0, 0.4, 2.0], WOOD), box([-1.75, 0.47, 0.2], [0.95, 0.16, 1.95], "#f0f0f0"),
            box([-1.75, 0.57, 0.45], [0.97, 0.06, 1.4], "#5b2c8a"), box([-1.75, 0.6, -0.55], [0.6, 0.12, 0.35], "#ffffff")]
    # shelf, right, with three energy-drink cans and a glowing figurine
    out += [box([2.0, 0.9, -0.6], [0.5, 0.05, 0.5], WOOD)]
    for i, c in enumerate(("#3fe05a", "#3fe05a", "#ff3a4c")):
        out.append(cyl([1.86 + i * 0.13, 1.0, -0.6], [0.04, 0.15], c, glow=0.3))
    out += [cone([2.0, 1.32, -0.75], 0.06, 0.2, "#7b3fd0", glow=0.6), ball([2.0, 1.45, -0.75], 0.05, "#c9a0ff", glow=1)]
    # a pizza box on the floor
    out += [box([1.3, 0.04, 0.8], [0.42, 0.05, 0.42], "#e8d3a6", rot=[0, 20, 0])]
    return out


SCREENS = {
    "spell": {"head": "SIPHON LIFE", "big": "DMG", "sub": "YOUR WARLOCK'S SPELL", "tone": "good"},
    "nerf": {"head": "SIPHON LIFE", "big": "0 DMG", "sub": "UPDATED FOR EVERYONE", "tone": "alert"},
    "quit": {"head": "WORLD OF WARCRAFT", "big": "CANCEL", "sub": "SUBSCRIPTION", "tone": "warm"},
    "btc": {"head": "NEW TAB", "big": "BITCOIN", "sub": "WHAT IS THIS?", "tone": "warm"},
    "plan": {"head": "THE PLAN", "big": "ETHEREUM", "sub": "NO SINGLE BOSS", "tone": "good"},
    "rules": {"head": "THIS APP", "big": "RULES?", "sub": "WHO CAN CHANGE THEM", "tone": "warm"},
}

D_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.05, 0, -0.18], "yaw": 0.05, "pose": "type"}
D_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.9, 0, -0.5], "yaw": -0.3, "pose": "relax"}
C_WIDE = ([0.35, 1.45, 4.6], [0.05, 1.05, 0.0], 40)
C_FACE = ([0.3, 1.52, 2.35], [0, 1.5, 0], 30)
C_SCREEN = ([0.0, 1.12, 3.3], [0.0, 1.02, 0.7], 30)


# ---------------------------------------------------------------- the game company's patch room (a villain's lair)
def lair():
    out = [box([0, 0.0, 0.0], [10, 0.04, 8], "#1c1416"),
           box([0, 2.2, -2.2], [10, 4.4, 0.1], "#2a1a1e")]
    # a wall of patch screens behind him: three red panels with bars
    for x in (-1.5, 0.0, 1.5):
        out.append(box([x, 2.1, -2.12], [1.3, 0.8, 0.03], "#ff3a4c", glow=0.45))
        for j in range(3):
            out.append(box([x - 0.35 + j * 0.3, 1.95 + 0.12 * (j % 2), -2.1], [0.2, 0.05, 0.01], "#ffd7da", glow=0.6))
    # the pedestal and THE button, in front of him
    out += [box([0, 0.475, 0.45], [0.5, 0.95, 0.4], "#3a3f48"), box([0, 0.96, 0.45], [0.56, 0.04, 0.46], "#22262d"),
            cyl([0, 1.0, 0.45], [0.15, 0.06], "#ffd23a"), cyl([0, 1.04, 0.45], [0.12, 0.08], "#ff2a3a", glow=0.9)]
    # two red lamps on stands
    for x in (-1.6, 1.6):
        out += [cyl([x, 0.6, -0.5], [0.04, 1.2], "#111"), ball([x, 1.25, -0.5], 0.12, "#ff5a3a", glow=1)]
    return out


L_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0, 0, 0], "yaw": 0.0, "pose": "relax"}
C_LAIR = ([0.9, 1.5, 3.6], [0.0, 1.2, 0.2], 36)
C_STOF = ([0.25, 1.45, 1.75], [0.0, 1.38, 0.0], 32)


# ---------------------------------------------------------------- the graveyard (three headstones, one tiny)
def graves():
    out = [box([0, 0.0, -3], [30, 0.04, 30], "#1f3324")]
    # wife (big), dog (medium), half a spell (tiny)
    for x, w, h in ((-1.05, 0.6, 1.0), (0.05, 0.45, 0.66), (0.85, 0.11, 0.16)):
        out += [box([x, h / 2 - 0.02, -0.6], [w, h * 0.82, 0.14], "#b4bac2"),
                cyl([x, h * 0.82 - 0.02, -0.6], [w / 2, 0.14], "#b4bac2", rot=[90, 0, 0]),
                box([x, 0.04, -0.1], [w * 0.9, 0.08, h * 0.7], "#3a2a1c")]                      # the mound
        out += [ball([x - w * 0.15, 0.1, -0.35], max(0.025, w * 0.07), "#ff4f7a"),
                ball([x + w * 0.1, 0.1, -0.33], max(0.02, w * 0.06), "#ffe35a")]                 # flowers
    # a bare tree, left back
    out += [cyl([-2.3, 1.2, -2.2], [0.09, 2.4], "#3a2a1c"), cyl([-2.05, 2.1, -2.2], [0.04, 0.9], "#3a2a1c", rot=[0, 0, -40]),
            cyl([-2.55, 1.9, -2.2], [0.035, 0.7], "#3a2a1c", rot=[0, 0, 35])]
    # an iron fence, back
    for i in range(14):
        out.append(cyl([-3.2 + i * 0.5, 0.5, -2.6], [0.02, 1.0], "#111"))
    out.append(box([0, 0.85, -2.6], [7, 0.04, 0.03], "#111"))
    return out


G_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [1.65, 0, -0.35], "yaw": -1.1, "pose": "slump"}
G_C0 = {"pos": [-1.05, 1.0, 2.5], "look": [-1.05, 0.55, -0.6], "fov": 34, "beat": -1}


# ---------------------------------------------------------------- the world computer on a hill
def hill(live=False, coins=False, empty_ped=False):
    out = [box([0, 0.0, -3], [30, 0.04, 30], "#1b2c4a")]
    g = "#bfe4ff" if live else "#5f8fd6"
    gl = 1.0 if live else 0.45
    out += [ball([0, 2.15, -2.6], 1.05, g, glow=gl),
            cyl([0, 2.15, -2.6], [1.12, 0.03], "#e8f6ff", glow=0.8 if live else 0.3),
            cyl([0, 2.15, -2.6], [1.12, 0.03], "#e8f6ff", rot=[90, 0, 0], glow=0.8 if live else 0.3),
            cyl([0, 0.55, -2.6], [0.18, 1.1], "#2b3a55")]                                          # the stand
    # nodes around it: no single one in charge
    for i in range(10):
        a = i * 2 * PI / 10
        out.append(ball([1.75 * math.cos(a), 2.15 + 1.75 * math.sin(a) * 0.55, -2.6 + 0.3 * math.sin(a)], 0.11,
                        GOLD if live else CYAN, glow=1))
    if coins:
        for i, (x, z, n) in enumerate(((-1.3, -1.3, 6), (-0.85, -1.0, 9), (1.0, -1.2, 7), (1.45, -0.9, 4))):
            for k in range(n):
                out.append(cyl([x, 0.04 + k * 0.045, z], [0.13, 0.04], GOLD, glow=0.35))
    if empty_ped:
        out += [box([1.35, 0.475, 0.75], [0.5, 0.95, 0.4], "#3a3f48"), box([1.35, 0.96, 0.75], [0.56, 0.04, 0.46], "#22262d"),
                cyl([1.35, 0.985, 0.75], [0.12, 0.012], "#0b0c10")]                                 # where a button would be
    return out


H_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.75, 0, 0.5], "yaw": 0.35, "pose": "relax"}
H_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [1.35, 0, 0.35], "yaw": -0.2, "pose": "relax"}
C_HILL = ([0.3, 1.9, 6.8], [-0.2, 1.75, -1.5], 42)
C_GLOBE = ([0.3, 2.0, 4.8], [0.0, 2.1, -2.6], 40)
C_PED = ([1.75, 1.45, 3.2], [1.3, 1.2, 0.5], 32)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, stamp=None, long=False,
       transition="cut", desk=False, screen=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "desk" if desk else "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions,
         "actors": actors}
    if desk:
        p["screens"] = SCREENS
        p["screen"] = screen or "spell"
        p["screenTurn"] = PI
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


DEN, DEN_N = den(), den(True)
LAIR = lair()
GRAVES = graves()
HILL, HILL_C, HILL_L, HILL_P = hill(), hill(coins=True), hill(live=True, coins=True), hill(live=True, coins=True, empty_ped=True)
R = [D_YOU, H(D_STO)]
TL, DM, NT, BL = "teal", "doom", "night", "blue"

scenes = [
    # 1 A game company weakened a teenager's favourite spell,   (the bedroom; the screen drops to 0 DMG + NERFED)
    sc(W(0), [W(0), W(3)], DEN, ["suit:type", "screen:nerf+stamp"], cam(*C_WIDE, push=0.6, dur=90), TL, "light", R, desk=True,
       screen="spell", stamp={"text": "NERFED", "x": 540, "y": 1450, "size": 110, "tone": "alert", "rot": -6}),
    # 2 and he went on to dream up Ethereum.   (flash-forward: the world computer on its hill)
    sc(W(8), [W(8), W(15)], HILL, ["cam", "label:0"], cam(*C_HILL, push=0.8, dur=80), BL, "dark", [H(H_YOU), H(H_STO)],
       backdrop="sky", tags=[tag("ETHEREUM", 96, y=1440, tone="good")], transition="whip",
       sfx=[{"name": "whoosh", "beat": 0, "gain": 0.3}]),
    # 3 You're that teenager. In World of Warcraft,
    sc(W(16), [W(16), W(19)], DEN, ["suit:type", "suit:look:-10"], cam(*C_FACE, push=0.15, dur=60), TL, "light", R, desk=True,
       screen="spell", transition="whip"),
    # 4 your warlock's spell just lost its damage.   (the screen)
    sc(W(23), [W(23), W(27)], DEN, ["cam", "screen:nerf"], cam(*C_SCREEN, push=0.3, dur=60), TL, "light", R, desk=True,
       screen="spell", sfx=[{"name": "trombone", "beat": 1, "offset": 0.7, "gain": 0.25}]),
    # 5 One button changed it for every player.   (the patch room, Stonks at the button)
    sc(W(30), [W(30), W(31)], LAIR, ["cam", "stonks:click"], cam(*C_LAIR, push=0.5, dur=70), DM, "dark", [L_STO],
       transition="whip", sfx=[{"name": "boom", "beat": 1, "offset": 0.3, "gain": 0.25}]),
    # 6 [stonks] You're welcome.
    sc(W(37, plus=-0.12), [W(37, plus=-0.12), W(38, at="end", plus=0.1)], LAIR, ["stonks:proud+stonks:talk:0.8", "stonks:look:-10"],
       cam(*C_STOF, push=0.1, dur=30), DM, "dark", [L_STO]),
    # 7 You cry yourself to sleep.  [pause]   (the bedroom goes dark)
    sc(W(39), [W(39), W(43)], DEN_N, ["suit:facepalm", "mood:night+suit:slump"], cam(*C_WIDE, push=0.4, dur=70), TL, "light", R,
       desk=True, screen="nerf", transition="whip",
       sfx=[{"name": "crickets", "beat": 1, "offset": 0.5, "gain": 0.2, "dur": 1.0}]),
    # 8 Other heroes lose a wife. Or a dog. You lose half a spell.   (three headstones, the last one tiny)
    sc(W(44), [W(44), W(49), W(52)], GRAVES,
       ["cam", "cam", "cam"],
       [G_C0,
        {"pos": [-1.0, 1.0, 2.3], "look": [-1.05, 0.6, -0.6], "fov": 34, "beat": 0, "dur": 60},
        {"pos": [0.05, 0.85, 2.0], "look": [0.05, 0.4, -0.6], "fov": 34, "beat": 1, "dur": 18},
        {"pos": [0.75, 1.15, 2.9], "look": [1.3, 0.75, -0.45], "fov": 38, "beat": 2, "dur": 18}],
       NT, "dark", [G_YOU], backdrop="sky", transition="whip", long=True),
    # 9 [suit] Unsubscribe.  You quit. You find bitcoin.
    sc(W(57, plus=-0.12), [W(57, plus=-0.12), W(59), W(61)], DEN, ["suit:click+suit:talk:0.9", "screen:quit", "screen:btc+suit:think"],
       cam(*C_FACE, push=0.2, dur=80), TL, "light", R, desk=True, screen="quit", transition="whip", long=True),
    # 10 At nineteen, you write the plan:
    sc(W(63), [W(63), W(68)], DEN, ["suit:type", "screen:plan"], cam(*C_SCREEN, push=0.3, dur=70), TL, "light", R, desk=True,
       screen="btc"),
    # 11 a world computer that no single company controls.   (the hill)
    sc(W(69), [W(69), W(73)], HILL, ["cam", "cam"], cam(*C_GLOBE, push=0.6, dur=80), BL, "dark", [H(H_YOU), H(H_STO)],
       backdrop="sky", transition="whip"),
    # 12 Strangers pay about eighteen million dollars in bitcoin for its first coins.
    sc(W(77), [W(77), W(80)], HILL_C, ["suit:proud", "label:0"], cam(*C_HILL, push=0.6, dur=110), BL, "dark", [H_YOU, H(H_STO)],
       backdrop="sky", tags=[tag("$18 MILLION", 90, y=640, tone="warm")], long=True),
    # 13 In twenty fifteen, Ethereum goes live.
    sc(W(89), [W(89), W(94)], HILL_L, ["cam", "suit:cheer"], cam(*C_HILL, push=0.5, dur=70), BL, "dark", [H_YOU, H(H_STO)],
       backdrop="sky", transition="cut", sfx=[{"name": "ding", "beat": 1, "offset": 0.35, "gain": 0.3}]),
    # 14 [stonks] Where's my button?  Nobody gets one.  [pause]
    sc(W(95, plus=-0.12), [W(95, plus=-0.12), W(98), W(100, at="end", plus=0.2)], HILL_P,
       ["stonks:shrug+stonks:talk:1.1", "stonks:look:20", "stonks:slump"], cam(*C_PED, push=0.2, dur=70), BL, "dark",
       [H(H_YOU), H_STO], backdrop="sky", transition="whip", long=True,
       sfx=[{"name": "crickets", "beat": 2, "gain": 0.18, "dur": 0.8}]),
    # 15 Your revenge for half a spell: a whole fucking world computer.
    sc(W(101), [W(101), W(107)], HILL_P, ["suit:proud", "cam"], cam([0.5, 1.7, 7.4], [0.1, 1.6, -1.2], 44, push=0.8, dur=120), BL,
       "dark", [H_YOU, dict(H_STO, pose="slump")], backdrop="sky", long=True),
    # 16 We made up the revenge. Not the crying: that's Vitalik Buterin, in his own words.   (the receipt)
    sc(W(112), [W(112), W(116)], HILL_P, ["suit:shrug", "suit:look:20"], cam([0.5, 1.45, 4.4], [0.85, 1.2, 0.5], 36, push=0.2, dur=50), BL, "dark",
       [dict(H_YOU, at=[0.55, 0, 0.6], yaw=0.2), dict(H_STO, pose="slump")], backdrop="sky", transition="whip"),
    {"anchor": W(117), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(117), W(120), W(124)],
     "props": {"src": "pcg-quote.png", "url": "pcgamer.com/the-creator-of-ethereum-got-into-crypto-because-blizzard-nerfed-his-character",
               "chrome": "browser", "width": 920, "source": "PC Gamer, 3 Oct 2021 (quoting Buterin's bio)",
               "cam": [{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.5, "y": 0.55, "zoom": 1.0}, {"x": 0.5, "y": 0.6, "zoom": 1.04}],
               "marks": [{"beat": 1, "kind": "box", "x": 30, "y": 250, "w": 720, "h": 115}]}},
    # 17 Before you trust an app with money, ask who can change its rules.   (held last frame)
    sc(W(127), [W(127), W(134)], DEN, ["suit:scroll+screen:rules", "label:0"], cam(*C_WIDE, push=0.5, dur=150), TL, "light", R,
       desk=True, screen="rules", tags=[tag("WHO CHANGES RULES?", 56, y=1440, tone="warm")], transition="whip", long=True),
]

sb = {"slug": "the-nerf", "format": "skit", "genre": "revenge", "bit": "petty-epic", "topic_source": "plan",
      "theme": "light", "tail": 1.2, "captionScrim": True,
      "emphasis": ["weakened", "favourite spell,", "Ethereum.", "lost its damage.", "One button", "You're welcome.",
                   "cry yourself to sleep.", "half a spell.", "Unsubscribe.", "find bitcoin.", "nineteen,", "world computer",
                   "eighteen million dollars", "goes live.", "Where's my button?", "Nobody gets one.", "made up the revenge.",
                   "his own words.", "who can change its rules."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
