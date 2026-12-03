import json, math, random

EP = "episodes/2026-12-03-the-stakeout"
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


GOLD, INK, CUP, LID = "#f2c230", "#15171d", "#f4f1ea", "#7a4a2a"
GLASS = "#d8f3ff"


def frame(cx, cy, cz, w, h, d, t=0.02, col=GLASS):
    """a glass box drawn as its twelve glowing edges"""
    out = []
    for sy in (-1, 1):
        for sz in (-1, 1):
            out.append(box([cx, cy + sy * h / 2, cz + sz * d / 2], [w, t, t], col, glow=0.9))
    for sx in (-1, 1):
        for sz in (-1, 1):
            out.append(box([cx + sx * w / 2, cy, cz + sz * d / 2], [t, h, t], col, glow=0.9))
    for sx in (-1, 1):
        for sy in (-1, 1):
            out.append(box([cx + sx * w / 2, cy + sy * h / 2, cz], [t, t, d], col, glow=0.9))
    return out


# ---------------------------------------------------------------- the van, inside (x = 0: the desk set is fixed at the origin)
VAN_WALL, VAN_RIB, VAN_FLOOR = "#2b3242", "#3a4357", "#1d222d"


def cup(x, z, y=0.80, tilt=None):
    out = [cyl([x, y, z], [0.042, 0.11], CUP, rot=tilt), cyl([x, y + 0.058, z], [0.045, 0.012], LID, rot=tilt)]
    return out


def van(cups=2, pizza=0, mess=0):
    out = [box([0, 0.02, 0.3], [3.2, 0.04, 3.4], VAN_FLOOR),
           box([0, 1.2, -1.25], [3.2, 2.4, 0.08], VAN_WALL),                 # back wall
           box([-1.55, 1.2, 0.2], [0.08, 2.4, 3.0], VAN_WALL), box([1.55, 1.2, 0.2], [0.08, 2.4, 3.0], VAN_WALL),
           box([0, 2.4, 0.2], [3.2, 0.08, 3.0], "#232a38")]                   # roof
    for i in range(-3, 4):
        out.append(box([i * 0.42, 1.2, -1.2], [0.06, 2.3, 0.04], VAN_RIB))
    # the van's back window: a dark street with one orange lamp in it
    out += [box([0.55, 1.62, -1.19], [0.7, 0.42, 0.02], "#0e1a2e", glow=0.5), ball([0.75, 1.7, -1.18], 0.035, "#ffb347", glow=1),
            box([0.55, 1.62, -1.17], [0.74, 0.04, 0.02], "#11141b")]
    # equipment rack on the left wall, blinking lights; a red light on the roof
    out += [box([-1.3, 0.9, -0.6], [0.4, 1.8, 0.5], "#171b24")]
    for r in range(6):
        out += [box([-1.3, 0.35 + r * 0.26, -0.34], [0.34, 0.16, 0.02], "#262c38"),
                box([-1.38 + (r % 3) * 0.06, 0.38 + r * 0.26, -0.325], [0.025, 0.025, 0.01], ["#3bc9ee", "#5ee08a", "#ff5b6b"][r % 3], glow=1)]
    rnd = random.Random(4)
    spots = [(0.6, 0.55), (0.66, 0.92), (-0.62, 0.6), (-0.55, 0.96), (0.48, 0.75), (-0.42, 0.82), (0.7, 0.72), (-0.68, 0.78)]
    for i in range(min(cups, len(spots))):
        x, z = spots[i]
        out += cup(x, z)
    # cups beyond the desk: stacked towers on the desk corners, then on the floor
    extra = max(0, cups - len(spots))
    for i in range(extra):
        if i < 8:
            col = i % 2
            out += cup(0.66 - col * 1.32, 0.48, y=0.80 + 0.125 * (i // 2 + 1))
        else:
            out += cup(rnd.uniform(-1.2, 1.2), rnd.uniform(1.15, 1.6), y=0.06, tilt=[0, 0, 90] if i % 3 == 0 else None)
    for i in range(pizza):
        out.append(box([1.15, 0.05 + i * 0.055, 0.9], [0.45, 0.05, 0.45], "#d9a066" if i % 2 else "#c98f55", rot=[0, rnd.uniform(-12, 12), 0]))
    for i in range(mess):
        out.append(box([rnd.uniform(-1.1, 1.2), 0.012, rnd.uniform(1.0, 1.7)], [0.21, 0.004, 0.29], "#f4f1ea", rot=[0, rnd.uniform(0, 90), 0]))
    return out


V_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.3, 0, -0.18], "yaw": 0.08, "pose": "think"}
V_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.42, 0, -0.32], "yaw": -0.12, "pose": "relax"}

SCREENS = {
    "watch": {"head": "WATCHING: ONE WALLET", "big": "119,754 BTC", "sub": "STOLEN · 2016", "tone": "warm"},
    "gary": {"head": "WALLET: GARY", "big": "119,754 BTC", "sub": "NO MOVES TODAY", "tone": "warm"},
    "gary6": {"head": "WALLET: GARY", "big": "STILL HERE", "sub": "YEAR 6 · NO MOVES", "tone": "warm"},
    "gary10": {"head": "GARY · GOVERNMENT WALLET", "big": "94,643 BTC", "sub": "UNTOUCHED SINCE 2022", "tone": "warm"},
}

C_SCREEN = ([0.0, 1.06, 2.75], [0.0, 1.02, 0.82], 32)        # the monitor, full frame
C_FACES = ([0.12, 1.5, 3.45], [0.06, 1.32, 0.0], 36)          # both faces over the monitor
C_WIDE = ([0.35, 1.45, 4.6], [0.05, 1.05, 0.0], 40)           # the van interior

# ---------------------------------------------------------------- the van outside, at night (x = 20)
OX = 20.0


def street():
    out = [box([OX, 0.01, 0.5], [30, 0.02, 20], "#232835"), box([OX, 0.02, 2.6], [30, 0.03, 0.12], "#d7c36a", glow=0.3)]
    vx, vz = OX - 0.2, 0.0
    body, roof = "#e9edf2", "#d4d9e0"
    out += [box([vx, 1.2, vz], [3.8, 1.75, 1.8], body), box([vx + 2.25, 0.9, vz], [0.9, 1.15, 1.75], body),
            box([vx + 2.62, 1.2, vz], [0.16, 0.5, 1.5], "#0e1a2e", glow=0.25, rot=[0, 0, -18]),
            box([vx + 2.3, 1.25, 0.88], [0.6, 0.42, 0.02], "#0e1a2e", glow=0.2),
            box([vx, 2.1, vz], [3.7, 0.06, 1.7], roof), box([vx - 0.4, 1.35, 0.905], [2.2, 0.06, 0.02], "#3bc9ee", glow=0.6),
            box([vx - 0.4, 1.0, 0.905], [1.1, 0.5, 0.01], "#c8cfd8"),        # a blank side panel
            box([vx + 2.7, 0.45, 0.0], [0.08, 0.3, 1.6], "#9aa3b2")]
    for wx in (vx - 1.25, vx + 1.25, vx + 2.25):
        out += [cyl([wx, 0.36, 0.92], [0.36, 0.22], INK, rot=[90, 0, 0]), cyl([wx, 0.36, 0.95], [0.18, 0.22], "#8a93a3", rot=[90, 0, 0])]
    # the surveillance dish on the roof, and a tiny red light
    out += [cyl([vx - 0.9, 2.25, 0.0], [0.04, 0.25], "#9aa3b2"), cone([vx - 0.9, 2.45, 0.0], [0.34, 0.18], "#c8cfd8", rot=[160, 0, 0]),
            ball([vx + 1.2, 2.17, 0.5], 0.05, "#ff5b6b", glow=1)]
    # a street lamp and a dark shop front
    out += [cyl([OX - 2.9, 1.9, 1.2], [0.06, 3.8], "#3a4150"), box([OX - 2.55, 3.78, 1.2], [0.8, 0.08, 0.14], "#3a4150"),
            cone([OX - 2.2, 3.6, 1.2], [0.28, 0.35], "#ffcf7a", glow=1),
            box([OX + 1.0, 2.2, -3.2], [9, 4.4, 0.3], "#1a2030")]
    for i in range(5):
        out.append(box([OX - 2.6 + i * 1.6, 2.6, -3.03], [0.9, 1.1, 0.02], "#ffd98a" if i in (1, 4) else "#25304a", glow=0.6 if i in (1, 4) else None))
    return out


STREET = street()
O_HIDE = [{"id": "suit", "model": BIZ, "tall": 1.75, "at": [OX + 6, 0, -6], "hidden": True}, {"id": "stonks", "model": STK, "tall": 1.6, "at": [OX + 7, 0, -6], "hidden": True}]

# ---------------------------------------------------------------- the wallet in the open: a glass box of gold (x = 40)
GX = 40.0


def coins_in(cx, cz, n=16, h=10, bottom=0.92):
    out = []
    for i in range(n):
        x = cx - 0.33 + (i % 4) * 0.22
        z = cz - 0.33 + (i // 4) * 0.22
        hh = 0.03 * h
        out.append(cyl([x, bottom + hh / 2, z], [0.085, hh], GOLD))
        out.append(cyl([x, bottom + hh + 0.004, z], [0.06, 0.008], "#ffe27a", glow=0.6))
    return out


def wallet_world(stacks=16, h=10, trail=False, rising=False):
    out = [box([GX, 0.02, 0.5], [16, 0.04, 14], "#d9dee6"), cyl([GX, 0.45, 0], [0.75, 0.9], "#f4f1ea"), cyl([GX, 0.91, 0], [0.82, 0.04], "#c9ced8")]
    out += frame(GX, 1.43, 0, 1.0, 1.0, 1.0)
    out += coins_in(GX, 0, n=stacks, h=h)
    # three spotlights on poles, aimed at the box
    if trail:   # a thin line of coins sneaking out of the box towards three grey doors
        for i in range(14):
            t = i / 13
            out.append(cyl([GX + 0.55 + t * 1.3, 0.95 - t * 0.9 + math.sin(t * PI) * 0.4, 0.15 + t * 0.6], [0.06, 0.02], GOLD, rot=[70, 0, 20]))
        for j in range(3):
            dx = GX + 2.0 + j * 0.55
            out += [box([dx, 0.95, 0.9 - j * 0.35], [0.62, 1.9, 0.08], "#8d96a6", rot=[0, -25, 0]), ball([dx + 0.2, 0.95, 0.95 - j * 0.35], 0.035, "#f2c230")]
    if rising:   # a column of coins lifted out of the box (the seizure)
        for i in range(36):
            a = i * 0.55
            out.append(cyl([GX + 0.32 * math.cos(a), 2.0 + i * 0.07, 0.32 * math.sin(a)], [0.075, 0.02], GOLD, rot=[20 * math.cos(a), 0, 20 * math.sin(a)]))
    return out


G_YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [GX - 1.45, 0, 1.55], "yaw": 0.75, "pose": "think"}
G_STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [GX - 0.85, 0, 1.95], "yaw": 0.6, "pose": "relax"}
PUBLIC = wallet_world()
SNEAK = wallet_world(stacks=13, h=9, trail=True)
SEIZE = wallet_world(stacks=2, h=3, rising=True)
G_HIDE = [dict(G_YOU, hidden=True), dict(G_STO, hidden=True)]

# ---------------------------------------------------------------- the cloud (x = 60)
CX_ = 60.0


def cloud_world(key=True):
    out = [box([CX_, 0.02, 0.5], [16, 0.04, 14], "#cfe0ff")]
    rnd = random.Random(2)
    for i in range(16):
        a = i / 16 * 2 * PI
        out.append(ball([CX_ + 1.05 * math.cos(a) * rnd.uniform(0.6, 1.0), 2.35 + 0.32 * math.sin(a) * rnd.uniform(0.5, 1.0) + rnd.uniform(0, 0.2), rnd.uniform(-0.3, 0.1)],
                        rnd.uniform(0.32, 0.5), "#ffffff", glow=0.15))
    # a folder under the cloud, open, a sheet sticking out
    out += [box([CX_, 1.35, 0.2], [0.8, 0.55, 0.04], "#f0c05a", rot=[-10, 0, 0]), box([CX_, 1.42, 0.24], [0.66, 0.5, 0.02], "#ffffff", rot=[-10, 0, 0]),
            box([CX_ - 0.26, 1.67, 0.2], [0.28, 0.08, 0.04], "#f0c05a", rot=[-10, 0, 0])]
    for r in range(5):
        out.append(box([CX_ - 0.05, 1.56 - r * 0.07, 0.255], [0.46, 0.018, 0.005], "#8595a8", rot=[-10, 0, 0]))
    if key:   # the gold key, floating out of the folder
        kx, ky, kz = CX_ + 0.05, 0.92, 0.55
        out += [cyl([kx - 0.3, ky, kz], [0.14, 0.05], GOLD, rot=[90, 0, 0], glow=0.35), cyl([kx - 0.3, ky, kz + 0.01], [0.07, 0.07], "#cfe0ff", rot=[90, 0, 0]),
                box([kx + 0.05, ky, kz], [0.56, 0.06, 0.05], GOLD, glow=0.35), box([kx + 0.25, ky - 0.07, kz], [0.06, 0.1, 0.05], GOLD, glow=0.35),
                box([kx + 0.13, ky - 0.06, kz], [0.05, 0.08, 0.05], GOLD, glow=0.35)]
    return out


CLOUD = cloud_world()
C_HIDE = [{"id": "suit", "model": BIZ, "tall": 1.75, "at": [CX_ + 6, 0, -6], "hidden": True}, {"id": "stonks", "model": STK, "tall": 1.6, "at": [CX_ + 7, 0, -6], "hidden": True}]


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, stamp=None, long=False, transition="cut",
       desk=False, screen=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "desk" if desk else "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if desk:
        p["screens"] = SCREENS
        p["screen"] = screen or "watch"
        p["screenTurn"] = PI
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


VAN0, VAN2, VAN6, VAN10 = van(2), van(8, pizza=1), van(22, pizza=5, mess=4), van(26, pizza=7, mess=7)
V = [V_YOU, V_STO]

DOJ = {"src": "doj_sentenced.png", "chrome": "browser", "width": 900, "url": "justice.gov/archives/opa/pr/bitfinex-hacker-sentenced",
       "source": "US Department of Justice, 14 Nov 2024"}
MEM = {"src": "mempool_gary.png", "chrome": "browser", "width": 900, "url": "mempool.space/address/bc1qazcm763858nkj2dj986etajv6wquslv8uxwczt",
       "source": "mempool.space, 3 Dec 2026"}

scenes = [
    # 1 You're a federal agent,   (the van, parked, at night)
    sc(W(0), [W(0), W(2)], STREET, ["label:0", "cam"], cam([OX + 0.9, 1.7, 13.0], [OX + 0.2, 1.3, 0], 40, push=1.2, dur=60),
       "night", "dark", O_HIDE, backdrop="sky", tags=[tag("120,000 BTC", 84, y=1420, tone="warm")]),
    # 2 watching a wallet that holds   (inside: the two of you over the monitor)
    sc(W(4), [W(4), W(6), W(8)], VAN0, ["suit:think", "stonks:look:-10", "cam"], cam(*C_FACES, push=0.35, dur=70), "night", "dark", V, desk=True, screen="watch"),
    # 3 a hundred and twenty thousand stolen bitcoin.   (the monitor)
    sc(W(9), [W(9), W(13), W(15)], VAN0, ["cam", "cam", "cam"], cam(*C_SCREEN, push=0.3, dur=70), "night", "dark", V, desk=True, screen="watch"),
    # 4 [stonks] Anything?
    sc(W(16), [W(16), W(16, at="end", plus=0.1)], VAN0, ["stonks:talk:0.7+stonks:look:-25", "suit:look:0"], cam([0.55, 1.5, 2.6], [0.42, 1.4, -0.3], 30, push=0.15, dur=25),
       "night", "dark", V, desk=True, screen="watch"),
    # 5 [suit] Nothing.
    sc(W(17), [W(17), W(17, at="end", plus=0.15)], VAN0, ["suit:talk:0.6", "suit:slump"], cam([-0.4, 1.55, 2.6], [-0.3, 1.5, -0.18], 30, push=0.15, dur=25),
       "night", "dark", V, desk=True, screen="watch", sfx=[{"name": "crickets", "beat": 1, "gain": 0.25, "dur": 0.6}]),
    # 6 Twenty sixteen. A hacker breaks into Bitfinex, a crypto exchange,
    {"anchor": W(18), "component": "Vault3D", "theme": "dark", "transition": "whip", "moving": True, "beats": [W(18), W(21), W(22)],
     "props": {"plate": "BITFINEX", "opened": True, "actions": ["label:0", "cam", "drain"],
               "tags": [tag("BITFINEX, 2016", 72, y=1430, tone="alert")],
               "cam": [{"beat": -1, "pos": [0.9, 1.2, 9.4], "look": [0.2, -0.45, 0], "fov": 38}, {"beat": 1, "pos": [0.5, 0.8, 7.8], "look": [0.1, -0.5, 0], "fov": 38, "dur": 60}]},
     "sfx": [{"name": "dun", "beat": 2, "offset": 0.05, "gain": 0.2}]},
    # 6b a crypto exchange,   (closer: the coins pouring out)
    {"anchor": W(25), "component": "Vault3D", "theme": "dark", "transition": "cut", "moving": True, "beats": [W(25), W(26), W(27)],
     "props": {"plate": "BITFINEX", "opened": True, "actions": ["drain", "cam", "cam"],
               "cam": [{"beat": -1, "pos": [-1.6, 0.4, 6.4], "look": [0.3, -0.6, 0], "fov": 36}, {"beat": 1, "pos": [-1.9, 0.2, 5.6], "look": [0.4, -0.7, 0], "fov": 36, "dur": 60}]}},
    # 7 and moves the coins into this one wallet.   (the glass box, full)
    sc(W(28), [W(28), W(31), W(34)], PUBLIC, ["cam", "cam", "cam"], cam([GX + 0.3, 1.55, 3.4], [GX, 1.35, 0], 36, push=0.6, dur=70),
       "night", "dark", G_HIDE, backdrop="sky", sfx=[{"name": "cash", "beat": 2, "gain": 0.2}]),
    # 8 Bitcoin's record book is public. Anyone can watch any wallet. (+pause: the two of you, in broad daylight, watching)
    sc(W(36), [W(36), W(41), W(45), W(45, at="end", plus=0.6)], PUBLIC, ["cam", "suit:look:20", "stonks:think", "stonks:look:20"],
       cam([GX - 0.45, 1.6, 7.6], [GX - 0.7, 1.15, 0.8], 40, push=0.6, dur=150), "day", "light", [G_YOU, G_STO], backdrop="sky", long=True, transition="whip"),
    # 9 Year two. Your partner names the wallet.
    sc(W(46), [W(46), W(48), W(50)], VAN2, ["label:0", "suit:think", "stonks:look:-15"], cam(*C_WIDE, push=0.4, dur=80), "night", "dark", V,
       desk=True, screen="watch", tags=[tag("YEAR 2", 96, y=560)], transition="whip", sfx=[{"name": "whoosh", "beat": 0, "gain": 0.25}]),
    # 10 [stonks] Morning, Gary.
    sc(W(53), [W(53), W(53, at="end"), W(54, at="end", plus=0.15)], VAN2, ["screen:gary+stonks:wave", "stonks:talk:0.9", "suit:look:25"],
       cam([0.15, 1.25, 3.6], [0.15, 1.2, 0.2], 40, push=0.15, dur=30), "night", "dark", V, desk=True, screen="watch"),
    # 11 About a fifth sneaks out, laundered through fake accounts.
    sc(W(55), [W(55), W(58), W(62)], SNEAK, ["cam", "cam", "cam"], cam([GX + 1.6, 1.5, 7.2], [GX + 1.6, 0.95, 0.3], 40, push=0.5, dur=90),
       "day", "light", G_HIDE, backdrop="sky", transition="whip"),
    # 12 Year six. Most of it still hasn't moved.
    sc(W(64), [W(64), W(66), W(70)], VAN6, ["label:0", "suit:slump", "stonks:lean"], cam(*C_WIDE, push=0.4, dur=80), "night", "dark", V,
       desk=True, screen="gary6", tags=[tag("YEAR 6", 96, y=560)], transition="whip", sfx=[{"name": "whoosh", "beat": 0, "gain": 0.25}]),
    # 13 Neither have you.
    sc(W(72), [W(72), W(74, at="end", plus=0.1)], VAN6, ["cam", "cam"], cam([-0.25, 1.6, 2.4], [-0.3, 1.45, -0.18], 30, push=0.15, dur=30), "night", "dark", V,
       desk=True, screen="gary6"),
    # 14 A warrant opens the hacker's cloud storage.
    sc(W(75), [W(75), W(77), W(80)], CLOUD, ["cam", "cam", "cam"], cam([CX_ + 0.2, 1.8, 5.4], [CX_, 1.8, 0], 38, push=0.6, dur=90), "blue", "light", C_HIDE,
       backdrop="sky", transition="whip", sfx=[{"name": "ding", "beat": 1, "gain": 0.2}]),
    # 15 Inside: the private keys. The passwords to Gary.
    sc(W(82), [W(82), W(84), W(87)], CLOUD, ["cam", "cam", "cam"], cam([CX_ + 0.1, 1.25, 3.2], [CX_ + 0.0, 1.15, 0.4], 36, push=0.4, dur=80), "blue", "light", C_HIDE,
       backdrop="sky", long=True),
    # 16 [suit] Six years.
    sc(W(90), [W(90), W(91, at="end", plus=0.1)], VAN6, ["suit:talk:0.8+suit:facepalm", "stonks:look:-25"], cam([-0.25, 1.62, 2.5], [-0.27, 1.55, -0.18], 30, push=0.15, dur=30),
       "night", "dark", V, desk=True, screen="gary6", transition="whip"),
    # 17 February twenty twenty-two. Three point six billion dollars.
    sc(W(92), [W(92), W(95), W(98)], SEIZE, ["cam", "label:0", "cam"], cam([GX + 0.4, 1.9, 5.0], [GX, 2.2, 0], 40, push=0.6, dur=90), "teal", "light", G_HIDE,
       backdrop="sky", transition="whip", tags=[tag("$3.6 BILLION", 84, y=1420, tone="warm")], sfx=[{"name": "cash", "beat": 1, "gain": 0.2}]),
    # 18 The Justice Department's biggest financial seizure ever.
    sc(W(100), [W(100), W(103), W(105)], SEIZE, ["cam", "stamp", "cam"], cam([GX - 0.3, 1.3, 3.6], [GX, 2.0, 0], 40, push=0.3, dur=60), "teal", "light", G_HIDE,
       backdrop="sky", stamp={"text": "SEIZED", "x": 540, "y": 1400, "size": 150, "tone": "alert", "rot": -6}),
    # 19 The real hacker, Ilya Lichtenstein, got five years.   (the receipt)
    {"anchor": W(107), "component": "Shot", "theme": "light", "transition": "zoom", "long": True, "beats": [W(107), W(110), W(112)],
     "props": dict(DOJ, cam=[{"x": 0.5, "y": 0.3, "zoom": 1.0}, {"x": 0.5, "y": 0.5, "zoom": 1.15}, {"x": 0.5, "y": 0.5, "zoom": 1.15}],
                   marks=[{"beat": 2, "kind": "box", "x": 0, "y": 765, "w": 1990, "h": 115}])},
    # 20 Year ten. Gary sits in a government wallet, untouched.   (the explorer, today)
    {"anchor": W(115), "component": "Shot", "theme": "dark", "transition": "zoom", "long": True, "beats": [W(115), W(117), W(120), W(123)],
     "props": dict(MEM, cam=[{"x": 0.5, "y": 0.2, "zoom": 1.0}, {"x": 0.35, "y": 0.15, "zoom": 2.2}, {"x": 0.5, "y": 0.5, "zoom": 1.15}, {"x": 0.5, "y": 0.6, "zoom": 1.05}],
                   marks=[{"beat": 1, "kind": "box", "x": 590, "y": 205, "w": 360, "h": 60}, {"beat": 3, "kind": "box", "x": 225, "y": 780, "w": 1880, "h": 50}])},
    # 21 [stonks] Morning, Gary. (+pause)
    sc(W(124), [W(124), W(124, at="end"), W(125, at="end", plus=0.5)], VAN10, ["stonks:wave", "stonks:talk:0.9", "suit:look:25"],
       cam([0.15, 1.25, 3.6], [0.15, 1.2, 0.2], 40, push=0.2, dur=40), "night", "dark", V, desk=True, screen="gary10", transition="whip"),
    # 22 Your recovery words are your keys. Write them on paper, never in the cloud.   (held)
    sc(W(126), [W(126), W(132), W(139, at="end", plus=0.2)], VAN10, ["cam", "label:0", "stonks:wave"], cam(*C_WIDE, push=0.5, dur=170), "night", "dark", V,
       desk=True, screen="gary10", long=True, tags=[tag("PAPER, NOT CLOUD", 62, y=560, tone="good")]),
]

sb = {"slug": "the-stakeout", "format": "skit", "genre": "stakeout", "bit": "fast-forward", "topic_source": "plan",
      "theme": "dark", "tail": 1.7,
      "emphasis": ["federal agent,", "stolen bitcoin.", "Anything?", "Nothing.", "Twenty sixteen.", "Bitfinex,", "one wallet.", "public.",
                   "Anyone can watch", "Year two.", "Morning, Gary.", "a fifth", "fake accounts.", "Year six.", "Neither have you.", "cloud storage.",
                   "private keys.", "Six years.", "Three point six billion dollars.", "biggest financial seizure ever.", "five years.", "Year ten.",
                   "untouched.", "on paper,", "never in the cloud."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes", sum(len(s["props"].get("props", [])) for s in scenes if s["component"] == "Actor3D"), "solids")
