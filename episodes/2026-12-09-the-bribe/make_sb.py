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

EP = "episodes/2026-12-09-the-bribe"
WALL, WALL2, FLOOR, WOOD, INK, GOLD, CREAM = "#5a3f6e", "#4b335c", "#3a2c3f", "#8a6a43", "#15171d", "#f2b720", "#f6efdc"


# ---------------------------------------------------------------- 2010: your bedroom (the desk set sits at the origin)
def bedroom(morning=False):
    out = [box([0, 0.0, 0.4], [7, 0.04, 6], FLOOR),
           box([0, 1.6, -1.35], [7, 3.2, 0.1], WALL),
           box([-2.4, 1.6, 0.4], [0.1, 3.2, 3.6], WALL2), box([2.4, 1.6, 0.4], [0.1, 3.2, 3.6], WALL2)]
    # window on the back wall, right: night sky or morning sun
    sky = "#ffe9a8" if morning else "#1b2a5c"
    out += [box([1.25, 1.85, -1.29], [1.05, 0.85, 0.02], sky, glow=0.9 if morning else 0.5),
            box([1.25, 1.85, -1.27], [1.13, 0.06, 0.03], CREAM), box([1.25, 1.85, -1.27], [0.06, 0.93, 0.03], CREAM),
            box([1.25, 2.29, -1.27], [1.13, 0.06, 0.03], CREAM), box([1.25, 1.41, -1.27], [1.13, 0.06, 0.03], CREAM)]
    if not morning:
        out.append(ball([1.5, 2.08, -1.27], 0.07, "#fff6d8", glow=1))                      # the moon in the window
    # a poster, left (a rocket-ish shape: a long box and a cone)
    out += [box([-1.0, 1.95, -1.29], [0.6, 0.85, 0.02], "#ff7a59"),
            box([-1.0, 1.9, -1.27], [0.1, 0.45, 0.02], CREAM), cone([-1.0, 2.2, -1.27], [0.07, 0.16], CREAM)]
    # the bed, left: frame, mattress, duvet, pillow, and a pizza box on it
    out += [box([-1.75, 0.2, 0.2], [1.0, 0.4, 2.0], WOOD), box([-1.75, 0.47, 0.2], [0.95, 0.16, 1.95], "#f0f0f0"),
            box([-1.75, 0.57, 0.45], [0.97, 0.06, 1.4], "#3b6fb5"), box([-1.75, 0.6, -0.55], [0.6, 0.12, 0.35], "#ffffff"),
            box([-1.65, 0.63, 0.5], [0.42, 0.05, 0.42], "#e8d3a6")]
    # a lamp on a shelf, right
    out += [box([2.0, 0.9, -0.6], [0.5, 0.05, 0.5], WOOD), cyl([2.0, 1.1, -0.6], [0.03, 0.35], INK),
            cone([2.0, 1.32, -0.6], [0.14, 0.18], "#ffd27a", glow=0.8)]
    # a bin of crisp packets, right
    out += [cyl([1.4, 0.18, 0.7], [0.15, 0.36], "#2b2f38"), box([1.4, 0.38, 0.7], [0.12, 0.05, 0.08], "#e34b4b", rot=[0, 30, 10])]
    return out


SCREENS = {
    "win": {"head": "YOUR WALLET · 15 AUG 2010", "big": "184B", "sub": "BITCOIN", "tone": "good"},
    "two": {"head": "TWO WALLETS", "big": "92B ×2", "sub": "BITCOIN EACH", "tone": "good"},
    "limit": {"head": "BITCOIN'S RULES", "big": "21M", "sub": "BITCOIN, EVER", "tone": "warm"},
    "times": {"head": "YOU HAVE", "big": "×8,784", "sub": "THE LIMIT", "tone": "alert"},
    "rule": {"head": "THE CHECK", "big": "OUT ≤ IN", "sub": "IN: 0.5 BTC", "tone": "warm"},
    "sum": {"head": "TOTAL OUT", "big": "92B+92B", "sub": "ADDING UP...", "tone": "warm"},
    "minus": {"head": "TOTAL OUT", "big": "MINUS", "sub": "THE SUM WRAPPED ROUND", "tone": "alert"},
    "pass": {"head": "THE CHECK", "big": "PASSED", "sub": "MINUS < 0.5 BTC", "tone": "good"},
    "fix": {"head": "VERSION 0.3.10", "big": "FIX", "sub": "WITHIN 5 HOURS", "tone": "good"},
    "erased": {"head": "YOUR PAYMENT", "big": "ERASED", "sub": "16 AUG 2010", "tone": "alert"},
    "half": {"head": "YOUR WALLET", "big": "0.5", "sub": "BITCOIN", "tone": "warm"},
    "update": {"head": "WALLET APP", "big": "UPDATE", "sub": "INSTALL IT", "tone": "good"},
}

R_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.05, 0, -0.18], "yaw": 0.05, "pose": "type"}
R_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.9, 0, -0.5], "yaw": -0.3, "pose": "relax"}
NIGHT, DAY = bedroom(False), bedroom(True)

C_WIDE = ([0.35, 1.45, 4.6], [0.05, 1.05, 0.0], 40)
C_FACE = ([0.3, 1.52, 2.35], [0, 1.5, 0], 30)        # face over the monitor
C_SUITF = ([-0.15, 1.55, 2.4], [-0.05, 1.5, -0.18], 28)
C_SCREEN = ([0.0, 1.12, 3.3], [0.0, 1.02, 0.7], 30)  # the monitor (turned to camera)

# ---------------------------------------------------------------- the marina (x = 30)
MX = 30.0


def marina(yacht=True):
    out = [box([MX, 0.0, 1.5], [14, 0.06, 3.0], "#a07a4c")]                             # the jetty, under Stonks
    for i in range(12):
        out.append(box([MX - 6 + i * 1.1, 0.035, 1.5], [0.04, 0.01, 3.0], "#7a5a36"))    # plank gaps
    out.append(box([MX, 0.008, -99], [300, 0.012, 198], "#2d9ccf"))                         # the sea
    for i in range(8):
        out.append(box([MX - 7 + i * 2.1, 0.02, -1.5 - (i % 3) * 2.2], [0.9, 0.01, 0.05], "#bfe9ff", glow=0.4))  # glints
    out += [cyl([MX - 1.6, 0.5, 0.1], [0.08, 1.1], "#6b4a2b"), cyl([MX + 2.2, 0.5, 0.1], [0.08, 1.1], "#6b4a2b")]  # posts
    if yacht:
        Y, Z = MX + 0.9, -11.0
        out += [box([Y, 0.45, Z], [6.4, 1.1, 1.9], "#ffffff"),                          # hull
                cone([Y + 3.55, 0.45, Z], [0.95, 1.4], "#ffffff", rot=[0, 0, -90]),     # bow
                box([Y, 0.12, Z + 0.96], [6.4, 0.18, 0.02], "#1f3b73"),                  # waterline stripe
                box([Y - 0.4, 1.35, Z], [4.0, 0.7, 1.6], "#f4f6f8"),                     # deck one
                box([Y - 0.4, 1.35, Z + 0.81], [3.8, 0.28, 0.02], "#1a2333", glow=0.2),  # windows
                box([Y - 0.8, 1.95, Z], [2.4, 0.5, 1.4], "#f4f6f8"),                     # deck two
                box([Y - 0.8, 1.95, Z + 0.71], [2.2, 0.22, 0.02], "#1a2333", glow=0.2),
                cyl([Y - 0.6, 2.5, Z], [0.04, 0.6], "#cfd5dd"), ball([Y - 0.6, 2.85, Z], 0.14, "#ffffff"),  # radar dome
                box([Y - 3.25, 1.2, Z], [0.03, 0.6, 0.03], "#cfd5dd"), box([Y - 3.25, 1.45, Z + 0.15], [0.02, 0.25, 0.35], "#e34b4b")]  # flag
    else:
        # what's left: an orange rubber ring bobbing by the jetty
        out += [cyl([MX + 0.55, 0.0, -0.5], [0.3, 0.14], "#ff7a1a"), cyl([MX + 0.55, 0.01, -0.5], [0.15, 0.15], "#2d9ccf")]
    return out


M_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [MX - 0.15, 0.06, 1.7], "yaw": 0.15, "pose": "phone"}
M_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [MX - 1.4, 0.06, 1.0], "yaw": 0.4, "pose": "relax"}
C_MARINA = ([MX + 0.15, 2.0, 6.4], [MX + 0.2, 1.2, -3.0], 44)
YACHT, RING = marina(True), marina(False)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, stamp=None, long=False,
       transition="cut", desk=False, screen=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "desk" if desk else "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions,
         "actors": actors}
    if desk:
        p["screens"] = SCREENS
        p["screen"] = screen or "win"
        p["screenTurn"] = PI
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


R = [R_YOU, H(R_STO)]
PK, DY = "pink", "day"
POST = {"src": "garzik-post.png", "chrome": "browser", "width": 940, "url": "bitcointalk.org/index.php?topic=822",
        "source": "Bitcoin Forum, 15 Aug 2010"}

scenes = [
    # 1 In twenty ten, one payment turned half a bitcoin into one hundred and eighty-four billion bitcoin.
    sc(W(0), [W(0), W(6), W(13)], NIGHT, ["label:0+suit:type", "cam", "suit:proud"], cam(*C_WIDE, push=0.7, dur=150),
       PK, "dark", R, desk=True, screen="win", tags=[tag("184 BILLION BTC", 66, y=560, tone="good")], long=True),
    # 2 You sent it. Congratulations.
    sc(W(16), [W(16), W(19)], NIGHT, ["suit:proud", "suit:cheer"], cam(*C_FACE, push=0.2, dur=50), PK, "dark", R, desk=True,
       screen="win", sfx=[{"name": "applause", "beat": 1, "offset": 0.5, "gain": 0.3, "dur": 1.2}]),
    # 3 Ninety-two billion, in each of two wallets.
    sc(W(20), [W(20), W(25)], NIGHT, ["screen:two", "cam"], cam(*C_SCREEN, push=0.3, dur=60), PK, "dark", R, desk=True, screen="two"),
    # 4 [stonks] Yacht's booked.   (the marina, a superyacht behind him)
    sc(W(27, plus=-0.15), [W(27, plus=-0.15), W(28, at="end", plus=0.1)], YACHT, ["stonks:phone+stonks:talk:1.0", "stonks:proud"],
       cam(*C_MARINA, push=0.4, dur=50), "teal", "light", [H(M_YOU), M_STO], backdrop="sky", transition="cut",
       sfx=[{"name": "cash", "beat": 1, "gain": 0.3}]),
    # 5 Bitcoin's rules allow twenty-one million bitcoin, ever. You have nearly nine thousand times that.
    sc(W(29), [W(29), W(36), W(41)], NIGHT, ["screen:limit", "screen:times", "suit:genius"], cam(*C_SCREEN, push=0.3, dur=110), PK,
       "dark", R, desk=True, screen="limit", transition="whip", long=True),
    # 6 [suit] Shh. Ten billion.   (to the narrator, over the monitor)
    sc(W(43, plus=-0.15), [W(43, plus=-0.15), W(44)], NIGHT, ["suit:point+suit:talk:2.0", "suit:point"], cam(*C_SUITF, push=0.15, dur=50),
       PK, "dark", R, desk=True, screen="times"),
    # 7 No. Bitcoin checks you never send out more than you put in.
    sc(W(46), [W(46), W(47), W(57)], NIGHT, ["suit:slump", "screen:rule", "cam"], cam(*C_SCREEN, push=0.3, dur=90), PK, "dark", R,
       desk=True, screen="times", long=True, sfx=[{"name": "buzzer", "beat": 0, "offset": 0.25, "gain": 0.22}]),
    # 8 Your two amounts add up so high the maths wraps round to a minus number.
    sc(W(58), [W(58), W(66), W(71)], NIGHT, ["screen:sum", "cam", "screen:minus+shake"], cam(*C_SCREEN, push=0.4, dur=120), PK, "dark",
       R, desk=True, screen="sum", long=True),
    # 9 Minus is less than half a bitcoin. Check passed.
    sc(W(73), [W(73), W(80)], NIGHT, ["suit:think", "screen:pass+stamp"], cam(*C_WIDE, push=0.4, dur=70), PK, "dark", R, desk=True,
       screen="minus", stamp={"text": "PASSED", "x": 540, "y": 1440, "size": 150, "tone": "good", "rot": -6}),
    # 10 [suit] Twenty billion.   (pause: crickets)
    sc(W(82, plus=-0.12), [W(82, plus=-0.12), W(83, at="end", plus=0.15)], NIGHT, ["suit:point+suit:talk:1.0", "suit:beg"],
       cam(*C_SUITF, push=0.2, dur=60), PK, "dark", R, desk=True, screen="pass",
       sfx=[{"name": "crickets", "beat": 1, "gain": 0.35, "dur": 1.1}]),
    # 11 That evening, developer Jeff Garzik posts: "The value out in this block is quite strange."
    {"anchor": W(84), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(84), W(87)],
     "props": dict(POST, cam=[{"x": 0.3, "y": 0.18, "zoom": 1.4}, {"x": 0.35, "y": 0.2, "zoom": 1.7}],
                   marks=[{"beat": 1, "kind": "box", "x": 300, "y": 222, "w": 320, "h": 62}])},
    {"anchor": W(90), "component": "Shot", "theme": "light", "transition": "cut", "beats": [W(90), W(97)],
     "props": dict(POST, cam=[{"x": 0.42, "y": 0.3, "zoom": 1.6}, {"x": 0.45, "y": 0.31, "zoom": 1.9}],
                   marks=[{"beat": 0, "kind": "box", "x": 236, "y": 378, "w": 630, "h": 54}])},
    # 12 [suit] Delete that.
    sc(W(99, plus=-0.12), [W(99, plus=-0.12), W(100)], NIGHT, ["suit:panic+suit:talk:0.9", "suit:point"], cam(*C_SUITF, push=0.15, dur=40),
       PK, "dark", R, desk=True, screen="pass", transition="whip"),
    # 13 Within five hours, a fix. Updated computers erase your payment.
    sc(W(101), [W(101), W(106), W(108)], NIGHT, ["screen:fix", "cam", "screen:erased+suit:slump"], cam(*C_SCREEN, push=0.35, dur=110),
       PK, "dark", R, desk=True, screen="fix", long=True, sfx=[{"name": "whoosh", "beat": 2, "gain": 0.3}]),
    # 14 By morning, you're back to half a bitcoin.   (the jetty: the yacht is gone, an orange rubber ring)
    sc(W(111), [W(111), W(116)], RING, ["stonks:phone", "stonks:shrug"], cam(*C_MARINA, push=0.4, dur=60), DY, "light", [H(M_YOU), M_STO],
       backdrop="sky", transition="cut", tags=[tag("0.5 BTC", 100, y=560, tone="warm")]),
    # 15 This was real: August twenty ten.   (the forum page again: the 92,233,720,368 BTC line)
    {"anchor": W(119), "component": "Shot", "theme": "light", "transition": "cut", "beats": [W(119), W(122)],
     "props": dict(POST, cam=[{"x": 0.45, "y": 0.75, "zoom": 1.3}, {"x": 0.5, "y": 0.86, "zoom": 1.6}],
                   marks=[{"beat": 1, "kind": "box", "x": 236, "y": 1118, "w": 300, "h": 46}])},
    # 16 [suit] Half a bitcoin?   (morning in the bedroom, to the narrator)
    sc(W(125, plus=-0.12), [W(125, plus=-0.12), W(127, at="end", plus=0.1)], DAY, ["suit:beg+suit:talk:1.3", "suit:look:10"],
       cam(*C_SUITF, push=0.2, dur=60), DY, "light", R, desk=True, screen="half", transition="whip"),
    # 17 Deal.
    sc(W(128), [W(128), W(128, at="end", plus=0.2)], DAY, ["suit:cheer", "stamp"], cam(*C_WIDE, push=0.3, dur=40), DY, "light", R,
       desk=True, screen="half", stamp={"text": "DEAL", "x": 540, "y": 1440, "size": 170, "tone": "good", "rot": -5},
       sfx=[{"name": "cash", "beat": 1, "offset": 0.1, "gain": 0.3}]),
    # 18 It was fixed by an update. Update your wallet app today.   (held last frame)
    sc(W(129), [W(129), W(135)], DAY, ["screen:update+suit:type", "label:0"], cam(*C_WIDE, push=0.5, dur=150), DY, "light", R, desk=True,
       screen="update", tags=[tag("UPDATE YOUR WALLET", 56, y=560, tone="good")], long=True),
]

sb = {"slug": "the-bribe", "format": "skit", "genre": "lottery-win", "bit": "argues-back", "topic_source": "plan",
      "theme": "dark", "tail": 1.8, "captionScrim": True,
      "emphasis": ["half a bitcoin", "one hundred and eighty-four billion bitcoin.", "Congratulations.", "two wallets.",
                   "Yacht's booked.", "twenty-one million", "nine thousand times", "Ten billion.", "No.", "more than you put in.",
                   "a minus number.", "Check passed.", "Twenty billion.", "Jeff Garzik", "quite strange.", "Delete that.",
                   "five hours,", "erase your payment.", "August twenty ten.", "Deal.", "Update your wallet app"],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
