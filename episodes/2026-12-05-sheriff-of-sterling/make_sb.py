import json, math

EP = "episodes/2026-12-05-sheriff-of-sterling"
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


def cone(at, size, color, glow=None, rot=None):
    d = {"shape": "cone", "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    if rot: d["rot"] = rot
    return d


def H(a): return dict(a, hidden=True)
def at(a, **kw): return dict(a, **kw)


WOOD, WOOD2, PLANK, DARK = "#b9834f", "#a06c3c", "#8a5a33", "#4a2f1b"
FELT, GOLD, RED, CREAM, INK = "#2f7d4f", "#f2c230", "#b3262b", "#f3e7c9", "#2a1c12"
WZ = -1.7       # the back wall
TH = 1.02       # table top height (a standing card table)
TZ = 0.15
SIGN = [0.0, 2.52, WZ + 0.09]


def chips(x, z, stacks, color=GOLD):
    """stacks = list of heights (number of chips); little columns of coins on the table"""
    out = []
    for i, n in enumerate(stacks):
        if n <= 0: continue
        cx = x + (i % 3) * 0.095 - 0.095
        cz = z + (i // 3) * 0.095
        out.append(cyl([cx, TH + 0.03 + n * 0.011, cz], [0.04, n * 0.022], color))
        out.append(cyl([cx, TH + 0.031 + n * 0.022, cz], [0.041, 0.004], "#d6a514"))
    return out


def sign(state="up"):
    """the promise: a cream board with a red frame and a big pound sign, nailed to the wall; 'down' = hanging by one nail"""
    x, y, z = SIGN
    r = 0 if state == "up" else -58
    a = math.radians(r)
    px, py = x - 0.7, y + 0.3          # the nail that holds

    def P(dx, dy):                      # board-local (from the board centre) -> world, swung about the nail
        lx, ly = dx + 0.7, dy - 0.3
        return px + lx * math.cos(a) - ly * math.sin(a), py + lx * math.sin(a) + ly * math.cos(a)

    def part(dx, dy, w, h, col, dz, extra=0):
        cx, cy = P(dx, dy)
        return box([cx, cy, z + dz], [w, h, 0.02], col, rot=[0, 0, r + extra])

    out = [part(0, 0, 1.62, 0.78, RED, 0.0), part(0, 0, 1.5, 0.66, CREAM, 0.02)]
    # the pound sign: stem, hook, crossbar, foot
    for dx, dy, w, h, e in [(-0.03, 0.02, 0.075, 0.4, 0), (0.07, 0.2, 0.2, 0.07, 0), (0.15, 0.14, 0.07, 0.1, 0), (0.0, 0.0, 0.26, 0.06, 0), (0.03, -0.2, 0.34, 0.075, 0)]:
        out.append(part(dx, dy, w, h, INK, 0.04, e))
    out.append(cyl([px, py, z + 0.05], [0.025, 0.03], INK, rot=[90, 0, 0]))
    if state == "up":
        out.append(cyl([x + 0.7, y + 0.3, z + 0.05], [0.025, 0.03], INK, rot=[90, 0, 0]))
    else:
        out.append(box([x, y, z - 0.02], [1.62, 0.78, 0.01], "#c99560"))   # the paler patch where it used to hang
    return out


def saloon(you=(6, 6, 6, 5, 5), him=(2,), pot=(), sign_="up", night=False, folded=False, lamp=True):
    wall = "#7b5330" if night else WOOD
    out = [box([0, -0.02, 1.0], [14, 0.04, 12], "#6d4526" if night else PLANK),
           box([0, 2.6, WZ], [14, 5.2, 0.1], wall)]
    for k in range(7):          # plank lines on the wall
        out.append(box([0, 0.45 + k * 0.62, WZ + 0.055], [14, 0.025, 0.01], WOOD2 if not night else "#5f3d22"))
    for k in range(9):          # floorboards
        out.append(box([-4 + k * 1.0, 0.003, 1.0], [0.02, 0.01, 12], "#6f4526"))
    # a window (left) and the swing doors (right)
    out += [box([-2.15, 2.0, WZ + 0.06], [1.0, 1.2, 0.04], "#22304d" if night else "#bfe4ff", glow=0.15 if night else 0.6),
            box([-2.15, 2.0, WZ + 0.09], [1.0, 0.05, 0.03], DARK), box([-2.15, 2.0, WZ + 0.09], [0.05, 1.2, 0.03], DARK),
            box([-2.15, 1.36, WZ + 0.1], [1.16, 0.07, 0.1], DARK)]
    out += [box([2.3, 1.25, WZ + 0.06], [1.3, 2.5, 0.04], "#1b2238" if night else "#ffe2a6", glow=0.1 if night else 0.5),
            box([1.98, 1.15, WZ + 0.12], [0.6, 0.95, 0.04], DARK, rot=[0, 14, 0]), box([2.62, 1.15, WZ + 0.12], [0.6, 0.95, 0.04], DARK, rot=[0, -14, 0]),
            box([1.62, 1.25, WZ + 0.1], [0.08, 2.5, 0.1], DARK), box([2.98, 1.25, WZ + 0.1], [0.08, 2.5, 0.1], DARK)]
    # the bar along the left with a shelf of bottles
    out += [box([-2.2, 0.55, -0.95], [1.5, 1.1, 0.5], DARK), box([-2.2, 1.12, -0.95], [1.62, 0.06, 0.6], "#6b4423")]
    for i, c in enumerate(["#2f7d4f", "#c98a2b", "#7a3b2e", "#3b6cf6"]):
        out += [cyl([-2.7 + i * 0.32, 1.29, -0.95], [0.05, 0.28], c), cyl([-2.7 + i * 0.32, 1.48, -0.95], [0.02, 0.1], c)]
    # the card table: a green felt top on a barrel
    out += [cyl([0, 0.45, TZ], [0.3, 0.9], "#7a4a26"), cyl([0, 0.25, TZ], [0.31, 0.05], INK), cyl([0, 0.7, TZ], [0.31, 0.05], INK),
            cyl([0, TH - 0.03, TZ], [0.56, 0.06], DARK), cyl([0, TH + 0.005, TZ], [0.51, 0.02], FELT)]
    # the lamp over it
    out += [cyl([0, 3.6, TZ], [0.012, 1.6], INK), cone([0, 2.85, TZ], [0.3, 0.26], "#3a2a1c")]
    if lamp:
        out.append({"shape": "ball", "at": [0, 2.74, TZ], "size": [0.09], "color": "#ffe9a8", "glow": 1})
    # your savings (left), his winnings (right), the pot (middle)
    out += chips(-0.24, TZ - 0.04, list(you)) + chips(0.24, TZ + 0.14, list(him)) + chips(0.02, TZ + 0.0, list(pot))
    # cards: yours face up in front of you; his two face down, square, untouched
    if folded:
        out += [box([-0.12, TH + 0.02, TZ + 0.1], [0.085, 0.004, 0.12], "#ffffff", rot=[0, 35, 0]), box([0.02, TH + 0.024, TZ + 0.22], [0.085, 0.004, 0.12], "#ffffff", rot=[0, -50, 0])]
    else:
        out += [box([-0.3, TH + 0.02, TZ + 0.3], [0.085, 0.004, 0.12], "#ffffff", rot=[0, 12, 0]), box([-0.2, TH + 0.022, TZ + 0.33], [0.085, 0.004, 0.12], "#ffffff", rot=[0, -8, 0])]
    out += [box([0.2, TH + 0.02, TZ - 0.22], [0.085, 0.004, 0.12], RED), box([0.3, TH + 0.02, TZ - 0.22], [0.085, 0.004, 0.12], RED)]
    out += sign(sign_)
    return out


S_START = saloon()
S_SELL = saloon(you=(6, 6, 6, 5), him=(2, 3), pot=(3,))
S_BUY = saloon(you=(6, 6, 5), him=(4, 4, 3), pot=(4, 3))
S_R1 = saloon(you=(6, 4), him=(5, 5, 4, 3), pot=(5, 4, 3))
S_R2 = saloon(you=(3,), him=(6, 6, 5, 5, 4), pot=(6, 5, 4))
S_FOLD = saloon(you=(), him=(7, 7, 7, 6, 6, 6), pot=(), night=True, folded=True)
S_DOWN = saloon(you=(), him=(7, 7, 7, 6, 6, 6), pot=(), night=True, folded=True, sign_="down")

YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.8, 0, 0.2], "yaw": 0.95, "pose": "relax", "hat": {"color": "#e9dcc0", "band": "#6b4423", "badge": True}}
HIM = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.8, 0, 0.2], "yaw": -0.95, "pose": "relax", "hat": {"color": "#23252b", "band": "#b3262b"}}
V = [YOU, HIM]

C_WIDE = ([0.4, 1.75, 7.4], [0.0, 1.45, 0.0], 36)
C_TWO = ([0.2, 1.55, 6.3], [0.0, 1.4, 0.1], 36)
C_YOU = ([0.55, 1.6, 2.7], [-0.78, 1.5, 0.2], 30)
C_HIM = ([-0.55, 1.5, 2.7], [0.78, 1.38, 0.2], 30)
C_HIM_LOW = ([0.1, 1.1, 2.5], [0.95, 1.45, 0.2], 32)
C_SIGN = ([0.5, 1.7, 4.4], [0.0, 2.35, WZ], 36)
C_SIGN2 = ([-0.9, 1.3, 3.6], [0.1, 2.3, WZ], 40)
C_TABLE = ([0.0, 1.95, 1.75], [0.0, 1.0, 0.12], 40)
C_CARDS = ([0.8, 1.5, 1.2], [0.25, 1.02, -0.05], 30)
C_OVER_YOU = ([-2.3, 1.9, 2.7], [0.62, 1.25, 0.1], 36)
C_OVER_HIM = ([2.2, 1.85, 2.3], [-0.6, 1.25, 0.1], 34)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, tags=None, sfx=None, stamp=None, long=False, transition="cut"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": "wall", "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


scenes = [
    # 1 Britain raised interest rates twice in one day     (the saloon: two hats at a card table)
    sc(W(0), [W(0), W(4), W(6)], S_START, ["suit:point", "label:0", "stonks:look:-15"], cam(*C_WIDE, push=1.1, dur=75), "day", "light", V,
       tags=[tag("TWICE IN ONE DAY", 60, y=1470, tone="warm")]),
    # 2 to save the pound, and quit by dinner.
    sc(W(8), [W(8), W(11), W(13)], S_START, ["suit:proud", "suit:look:20", "suit:shrug"], cam(*C_YOU, push=0.3, dur=70), "day", "light", [YOU, H(HIM)]),
    # 3 You're the sheriff of Sterling.
    sc(W(16), [W(16), W(18), W(20)], S_START, ["suit:genius", "cam", "suit:proud"], cam(*C_OVER_HIM, push=0.5, dur=50), "day", "light", V, transition="whip"),
    # 4 Your promise, nailed up:
    sc(W(21), [W(21), W(23), W(24)], S_START, ["suit:point", "cam", "label:0"], cam(*C_SIGN, push=0.5, dur=60), "day", "light",
       [at(YOU, at=[-1.25, 0, -0.6], yaw=0.5, pose="relax", look=20), H(HIM)], tags=[tag("£1 = DM 2.778", 64, x=520, y=1345)]),
    # 5 the pound stays above a set price.
    sc(W(25), [W(25), W(27), W(30)], S_START, ["suit:proud", "suit:look:-20", "cam"], cam(*C_SIGN2, push=0.4, dur=60), "day", "light",
       [at(YOU, at=[-0.5, 0, -0.75], yaw=0.2, pose="proud"), H(HIM)]),
    # 6 Across the table:
    sc(W(32), [W(32), W(34)], S_START, ["suit:look:25", "stonks:wave"], cam(*C_OVER_YOU, push=0.5, dur=40), "day", "light", V, transition="whip"),
    # 7 every currency trader on earth, in one hat.
    sc(W(35), [W(35), W(37), W(40), W(42)], S_START, ["stonks:relax", "stonks:look:15", "stonks:think", "cam"], cam(*C_HIM, push=0.3, dur=80), "day", "light", [H(YOU), HIM]),
    # 8 He thinks your pound's worth less, so he sells.
    sc(W(43), [W(43), W(47), W(49), W(51)], S_SELL, ["stonks:shrug", "cam", "stonks:point", "cam"], cam(*C_TWO, push=0.5, dur=70), "day", "light", V,
       sfx=[{"name": "cash", "beat": 3, "gain": 0.3}]),
    # 9 To hold your price, you buy every pound,
    sc(W(52), [W(52), W(55), W(57), W(59)], S_BUY, ["suit:point", "cam", "suit:click", "cam"], cam(*C_TABLE, push=0.25, dur=70), "day", "light", V),
    # 10 with the nation's savings.
    sc(W(60), [W(60), W(62), W(63)], S_BUY, ["suit:look:-30", "label:0", "suit:think"], cam(*C_OVER_HIM, push=0.5, dur=50), "day", "light", V,
       tags=[tag("THE RESERVES", 72, y=1470, tone="warm")]),
    # 11 Then you raise.
    sc(W(64), [W(64), W(66)], S_BUY, ["suit:genius", "suit:proud"], cam(*C_YOU, push=0.3, dur=30), "day", "light", [YOU, H(HIM)], transition="whip",
       sfx=[{"name": "ding", "beat": 1, "gain": 0.3, "offset": 0.3}]),
    # 12 Interest rates, ten percent to twelve,
    sc(W(67), [W(67), W(69), W(72)], S_R1, ["suit:point", "label:0", "stonks:look:-10"], cam(*C_TWO, push=0.5, dur=70), "day", "light", V,
       tags=[tag("10% → 12%", 96, y=1470, tone="warm")]),
    # 13 so keeping pounds pays more.
    sc(W(73), [W(73), W(75), W(77)], S_R1, ["cam", "suit:proud", "cam"], cam(*C_TABLE, push=0.3, dur=50), "day", "light", V),
    # 14 [stonks] Call.
    sc(W(78), [W(78), W(78, at="end", plus=0.15)], S_R1, ["stonks:talk:0.5", "stonks:look:10"], cam(*C_HIM, push=0.15, dur=20), "day", "light", [H(YOU), HIM]),
    # 15 After lunch, you raise again.
    sc(W(79), [W(79), W(81), W(83)], S_R2, ["suit:think", "suit:point", "cam"], cam(*C_OVER_HIM, push=0.5, dur=50), "day", "light", V, transition="whip"),
    # 16 Fifteen.
    sc(W(84), [W(84), W(84, at="end", plus=0.1)], S_R2, ["label:0+suit:genius", "suit:proud"], cam(*C_YOU, push=0.25, dur=25), "day", "light", [YOU, H(HIM)],
       tags=[tag("15%", 150, y=1450, tone="warm")]),
    # 17 [stonks] Call.   (+ pause: nobody moves)
    sc(W(85), [W(85), W(85, at="end", plus=0.3), W(85, at="end", plus=1.0)], S_R2, ["stonks:talk:0.5", "cam", "suit:look:25"], cam(*C_TWO, push=0.3, dur=60), "day", "light", V,
       sfx=[{"name": "crickets", "beat": 1, "gain": 0.3, "dur": 1.0}]),
    # 18 He hasn't looked at his cards.
    sc(W(86), [W(86), W(88), W(90)], S_R2, ["cam", "cam", "cam"], cam(*C_CARDS, push=0.25, dur=60), "day", "light", [H(YOU), H(HIM)]),
    # 19 [suit] Bollocks.
    sc(W(92), [W(92), W(92, at="end", plus=0.15)], S_R2, ["suit:facepalm+suit:talk:0.7", "suit:shrug"], cam(*C_YOU, push=0.2, dur=25), "day", "light", [YOU, H(HIM)]),
    # 20 That evening, you fold.
    sc(W(93), [W(93), W(95), W(96)], S_FOLD, ["suit:facepalm", "cam", "suit:shrug"], cam(*C_WIDE, push=1.0, dur=60), "night", "dark", V, transition="whip",
       sfx=[{"name": "trombone", "beat": 2, "gain": 0.28, "offset": 0.35}]),
    # 21 The promise is off,
    sc(W(97), [W(97), W(98), W(100)], S_FOLD, ["cam", "cam", "cam"], cam(*C_SIGN, push=0.4, dur=50), "night", "dark", [H(YOU), H(HIM)]),
    # 22 and the pound drops.
    sc(W(101), [W(101), W(103), W(104)], S_DOWN, ["shake", "cam", "suit:panic"], cam(*C_SIGN2, push=0.4, dur=50), "night", "dark",
       [at(YOU, at=[-1.5, 0, -0.5], yaw=0.4, pose="relax", look=20), H(HIM)], sfx=[{"name": "slam", "beat": 0, "gain": 0.35}]),
    # 23 Fifteen percent, due tomorrow, is cancelled.
    sc(W(105), [W(105), W(107), W(110)], S_DOWN, ["label:0+suit:think", "suit:shrug", "stamp"], cam(*C_OVER_HIM, push=0.4, dur=70), "night", "dark", V,
       tags=[tag("15%", 150, y=1340, tone="warm")], stamp={"text": "CANCELLED", "x": 520, "y": 1490, "size": 110, "tone": "alert", "rot": -8}),
    # 24 Black Wednesday, September sixteenth, nineteen ninety-two.
    sc(W(111), [W(111), W(113), W(115)], S_DOWN, ["cam", "label:0", "suit:think"], cam(*C_WIDE, push=0.9, dur=90), "night", "dark", V,
       tags=[tag("16 SEP 1992", 84, y=1470)]),
    # 25 The Treasury's count: three point three billion pounds lost.   (the Treasury's own paper, named)
    {"anchor": W(117), "component": "Quote", "theme": "light", "transition": "zoom", "beats": [W(117), W(120), W(124)],
     "props": {"source": "HM Treasury minute · released 9 Feb 2005", "text": "The cost of Black Wednesday reconsidered: a loss of £3.3bn.",
               "mark": "a loss of £3.3bn", "stamp": "BLACK WEDNESDAY", "stampTop": 760}},
    # 26 [stonks] Sign's wrong.
    sc(W(126), [W(126), W(127), W(127, at="end", plus=0.02)], S_DOWN, ["stonks:point+stonks:talk:0.7", "stonks:look:-25", "suit:look:-30"], cam(*C_TWO, push=0.3, dur=40), "night", "dark",
       [at(YOU, pose="shrug"), at(HIM, yaw=-0.4, look=-25)], transition="whip"),
    # 27 (pause) the sign, hanging by one nail
    sc(W(128, plus=-0.95), [W(128, plus=-0.95), W(128), W(130)], S_DOWN, ["cam", "cam", "cam"], cam(*C_SIGN, push=0.4, dur=40), "night", "dark", [H(YOU), H(HIM)]),
    # 28 If you have to buy it all day,
    sc(W(132), [W(132), W(134), W(135)], S_DOWN, ["suit:think", "cam", "suit:shrug"], cam(*C_OVER_HIM, push=0.5, dur=70), "night", "dark", V),
    # 29 that's not the price.   (held: the sheriff alone under his sign)
    sc(W(136), [W(136), W(138), W(139, at="end", plus=0.5)], S_DOWN, ["stonks:out", "label:0", "suit:look:-20"], cam(*C_WIDE, push=0.8, dur=100), "night", "dark",
       [at(YOU, pose="think", look=-15), HIM], tags=[tag("THAT'S NOT THE PRICE", 48, y=1470, tone="warm")], long=True),
]

sb = {"slug": "sheriff-of-sterling", "format": "skit", "genre": "western", "bit": "literal", "topic_source": "plan",
      "theme": "light", "tail": 1.6,
      "emphasis": ["twice in one day", "quit by dinner.", "sheriff of Sterling.", "nailed up:", "set price.", "every currency trader", "in one hat.",
                   "worth less,", "he sells.", "buy every pound,", "nation's savings.", "you raise.", "ten percent to twelve,", "pays more.", "Call.",
                   "raise again.", "Fifteen.", "his cards.", "Bollocks.", "you fold.", "pound drops.", "cancelled.", "Black Wednesday,",
                   "three point three billion pounds", "Sign's wrong.", "not the price."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1, ensure_ascii=False)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes), "solids")
