import json
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"
EP = "episodes/2026-12-13-previously-on"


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


def cone(at, size, color, glow=None):
    d = {"shape": "cone", "at": at, "size": size, "color": color}
    if glow: d["glow"] = glow
    return d


def H(a): return dict(a, hidden=True)
def at(a, **kw): return dict(a, **kw)


GOLD, CREAM, WINE, WINE_D, WOOD, DARK = "#c9a24a", "#efe4cf", "#6a1f33", "#4a1424", "#3a2418", "#121418"
BLUE, PINK, GREEN, ZEC = "#4fb3ff", "#ff4fa8", "#3cc85a", "#f4b728"


def chain(x0, y, z, n, color, size=0.13, gap=0.2, glow=0.9, tipped=False):
    """a row of glowing blocks joined by short links, running along +x"""
    o = []
    for i in range(n):
        x = x0 + i * gap
        if tipped:
            o.append(box([x, size / 2 + 0.002, z + (0.08 if i % 2 else -0.06)], [size, size, size], color, glow=0.15, rot=[0, 25 + i * 17, 90 if i % 2 else 0]))
        else:
            o.append(box([x, y + size / 2, z], [size, size, size], color, glow=glow))
            if i < n - 1:
                o.append(cyl([x + gap / 2, y + size / 2, z], [0.012, gap - size], "#d8dde3", rot=[0, 0, 90]))
    return o


# ---------------------------------------------------------------- the mansion (your exchange), x = 0. A soap-opera drawing room.
def mansion(coins="none", envelope=False, clock=False):
    o = [box([0, 0.0, 0], [10, 0.04, 10], WOOD), box([0, 1.9, -2.4], [10, 3.8, 0.1], WINE),
         box([0, 0.5, -2.33], [10, 1.0, 0.04], WINE_D), box([0, 1.02, -2.31], [10, 0.06, 0.04], GOLD),
         box([-3.0, 1.9, 0], [0.1, 3.8, 8], WINE_D), box([3.0, 1.9, 0], [0.1, 3.8, 8], WINE_D)]
    # a rug
    o += [box([0, 0.025, 0.2], [3.4, 0.01, 2.4], "#7a2a2a"), box([0, 0.03, 0.2], [3.0, 0.01, 2.0], "#a8573a")]
    # gilt portrait (an abstract landscape in a heavy frame)
    o += [box([-1.45, 2.25, -2.33], [1.1, 1.3, 0.06], GOLD), box([-1.45, 2.25, -2.29], [0.9, 1.1, 0.02], "#2c4a3a"),
          box([-1.45, 2.0, -2.27], [0.9, 0.4, 0.01], "#4e7a4a"), ball([-1.25, 2.5, -2.27], 0.09, "#f5e3a0", glow=0.8)]
    # fireplace with the ledger on the mantel: a row of blue blocks (the public chain)
    o += [box([1.5, 0.6, -2.15], [1.5, 1.2, 0.4], CREAM), box([1.5, 0.42, -1.94], [0.8, 0.7, 0.02], "#1a0d0a"),
          cone([1.5, 0.3, -1.98], [0.22, 0.4], "#ff8a2a", glow=1), cone([1.38, 0.24, -1.98], [0.12, 0.26], "#ffcf4a", glow=1),
          box([1.5, 1.24, -2.1], [1.75, 0.08, 0.55], "#d8ccb3")]
    o += chain(0.92, 1.28, -2.0, 6, BLUE, size=0.11, gap=0.23)
    # chandelier
    o += [cyl([0, 3.45, -0.6], [0.015, 0.7], GOLD), cyl([0, 3.08, -0.6], [0.35, 0.03], GOLD)]
    for k in range(8):
        import math
        a = k * math.pi / 4
        o.append(ball([0.35 * math.cos(a), 3.13, -0.6 + 0.35 * math.sin(a)], 0.045, "#fff2c0", glow=1))
    # the exchange's desk, beside you (left)
    o += [box([-1.75, 0.76, 0.35], [1.1, 0.06, 0.65], "#5a3520"), box([-1.75, 0.37, 0.35], [1.0, 0.72, 0.55], "#3e2414"),
          box([-1.75, 0.795, 0.35], [0.9, 0.012, 0.45], "#2f5a3a")]
    if coins == "green":
        for i, (dx, dz) in enumerate(((-0.3, 0.2), (-0.12, 0.25), (0.06, 0.2), (0.24, 0.27), (-0.22, 0.45), (0.0, 0.47), (0.2, 0.45))):
            h = 0.22 if i % 2 else 0.3
            o.append(cyl([-1.75 + dx, 0.8 + h / 2, 0.35 + dz - 0.3], [0.065, h], GREEN, glow=0.35))
    elif coins == "swap":
        for i, (dx, dz) in enumerate(((-0.3, 0.2), (-0.12, 0.25), (0.06, 0.2))):
            o.append(cyl([-1.75 + dx, 0.8 + 0.13, 0.35 + dz - 0.3], [0.065, 0.26], ZEC, glow=0.35))
        # a case by the door, full of yellow coins, on its way out
        o += [box([-2.35, 0.25, 1.5], [0.6, 0.45, 0.25], "#2a1a12"), box([-2.35, 0.5, 1.5], [0.18, 0.05, 0.05], GOLD)]
    if envelope:
        o += [box([0.95, 0.55, 0.9], [0.5, 0.04, 0.5], GOLD), cyl([0.95, 0.27, 0.9], [0.05, 0.52], GOLD),
              box([0.95, 0.585, 0.9], [0.32, 0.02, 0.22], CREAM), box([0.95, 0.597, 0.9], [0.06, 0.006, 0.06], "#b3201e", glow=0.3)]
    if clock:
        o += [cyl([-0.2, 2.45, -2.32], [0.32, 0.05], GOLD, rot=[90, 0, 0]), cyl([-0.2, 2.45, -2.29], [0.27, 0.02], CREAM, rot=[90, 0, 0]),
              box([-0.2, 2.53, -2.27], [0.025, 0.17, 0.01], DARK), box([-0.13, 2.45, -2.27], [0.15, 0.025, 0.01], DARK)]
    return o


SUIT = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [-0.45, 0, 0], "yaw": 0.35, "pose": "relax"}
STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.75, 0, -0.35], "yaw": -0.45, "pose": "relax"}
MA = [SUIT, STO]
C_WIDE = ([0.15, 1.6, 6.6], [0.15, 1.2, -0.4], 36)
C_DESK = ([-0.9, 1.45, 2.6], [-1.75, 0.95, 0.35], 32)
C_SUIT = ([-0.2, 1.52, 2.3], [-0.45, 1.5, 0], 30)
C_STK = ([0.55, 1.4, 2.0], [0.75, 1.36, -0.35], 30)
C_STKW = ([0.6, 1.25, 3.3], [0.72, 1.05, -0.35], 32)
C_MANT = ([1.5, 1.45, 2.3], [1.5, 1.05, -2.05], 32)
C_TWO = ([0.3, 1.45, 3.4], [0.15, 1.35, -0.2], 34)

# ---------------------------------------------------------------- the secret room, x = 40: rented machines and the secret chain
SX = 40.0


def secret(racks=2, chain_n=8):
    o = [box([SX, 0.0, 0], [10, 0.04, 10], "#2a2f38"), box([SX, 1.8, -2.2], [10, 3.6, 0.1], "#39404c"),
         box([SX - 3, 1.8, 0], [0.1, 3.6, 8], "#1a1d23"), box([SX + 3, 1.8, 0], [0.1, 3.6, 8], "#1a1d23")]
    xs = [-0.5, 0.5, -1.25, 1.25, -2.0, 2.0][:racks]
    zs = [-1.5, -1.5, -1.5, -1.5, -1.3, -1.3][:racks]
    for x, z in zip(xs, zs):
        o += [box([SX + x, 0.95, z], [0.6, 1.9, 0.7], "#15181d")]
        for r in range(8):
            y = 0.25 + r * 0.21
            o += [box([SX + x, y, z + 0.355], [0.52, 0.15, 0.01], "#23272e"), box([SX + x - 0.18, y, z + 0.362], [0.05, 0.02, 0.005], "#39ff88", glow=1),
                  box([SX + x + 0.08, y, z + 0.362], [0.2, 0.01, 0.005], "#ff4fa8" if r % 3 == 0 else "#39ff88", glow=0.8)]
    # a hanging bulb
    o += [cyl([SX, 3.2, -0.2], [0.008, 0.8], "#444"), ball([SX, 2.78, -0.2], 0.07, "#ffd27a", glow=1)]
    # the long table with the secret chain on it
    o += [box([SX, 0.76, 0.0], [2.2, 0.06, 0.7], "#2a2d33"), box([SX - 1.0, 0.37, 0], [0.06, 0.74, 0.6], "#2a2d33"), box([SX + 1.0, 0.37, 0], [0.06, 0.74, 0.6], "#2a2d33")]
    o += chain(SX - 0.85, 0.79, 0.0, chain_n, PINK, size=0.14, gap=0.24)
    return o


S_HID = [H(at(SUIT, at=[SX + 12, 0, 0])), H(at(STO, at=[SX + 13, 0, 0]))]
C_SEC = ([SX + 0.2, 1.45, 3.4], [SX, 1.05, -0.7], 36)
C_SECT = ([SX + 1.3, 1.25, 1.4], [SX, 0.86, 0.0], 32)
C_RACK = ([SX + 0.4, 1.4, 1.0], [SX - 0.5, 1.1, -1.15], 32)
C_RACKS = ([SX, 1.8, 5.2], [SX, 1.1, -1.0], 38)

# ---------------------------------------------------------------- the race, x = 80: the public chain (blue) and his (pink)
RX = 80.0


def race(stage="race"):
    o = [box([RX, 0.0, 0], [12, 0.04, 12], "#1b2a3d"), box([RX, 0.35, 0.0], [2.9, 0.7, 0.5], "#2b3d55"), box([RX, 0.35, -1.0], [2.9, 0.7, 0.5], "#2b3d55")]
    if stage == "race":       # the public chain in front, his longer one behind
        o += chain(RX - 1.25, 0.7, 0.0, 7, BLUE, size=0.2, gap=0.36)
        o += chain(RX - 1.25, 0.7, -1.0, 8, PINK, size=0.2, gap=0.36)
    elif stage == "won":      # his chain takes the front table; the blue blocks lie on the floor
        o += chain(RX - 1.25, 0.7, 0.0, 8, PINK, size=0.2, gap=0.36)
        o += chain(RX - 1.1, 0.0, 0.75, 7, BLUE, size=0.2, gap=0.36, tipped=True)
    elif stage == "again":    # it happens again: a longer pink chain again, more blue on the floor
        o += chain(RX - 1.25, 0.7, 0.0, 8, PINK, size=0.2, gap=0.36)
        o += chain(RX - 1.25, 0.7, -1.0, 8, PINK, size=0.2, gap=0.36)
        o += chain(RX - 1.3, 0.0, 0.75, 7, BLUE, size=0.2, gap=0.36, tipped=True)
        o += chain(RX - 1.0, 0.0, 1.25, 7, BLUE, size=0.2, gap=0.36, tipped=True)
    return o


R_HID = [H(at(SUIT, at=[RX + 12, 0, 0])), H(at(STO, at=[RX + 13, 0, 0]))]
C_RACE = ([RX + 0.05, 3.1, 6.6], [RX + 0.05, 0.7, -0.5], 42)
C_RACEL = ([RX + 2.6, 1.9, 4.6], [RX - 0.1, 0.7, -0.3], 40)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, long=False, transition="cut", stamp=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


M, T = "doom", "dark"
MAN = mansion()
RECEIPT = {"src": "receipt.png", "chrome": "browser", "width": 900, "url": "decrypt.co/38957/how-the-ethereum-classic-hacker-stole-5-6-million-from-okex", "source": "Decrypt"}

scenes = [
    # 1 Someone rewrote a blockchain's past, and an exchange lost five point six million dollars.
    sc(W(0), [W(0), W(4), W(8)], mansion("swap"), ["label:0+suit:panic+stonks:panic", "cam", "suit:facepalm"], cam(*C_WIDE, push=0.8, dur=110), M, T, [at(SUIT, pose="panic"), at(STO, pose="panic")],
       tags=[tag("$5.6 MILLION", 84, y=1500)], long=True),
    # 2 Previously, on Ethereum Classic: your exchange.
    sc(W(14), [W(14), W(16), W(18)], MAN, ["label:0", "cam", "cam"], cam(*C_MANT, push=0.35, dur=80), "pink", "light", [SUIT, H(at(STO, at=[13, 0, 0]))],
       tags=[tag("PREVIOUSLY ON…", 70, y=1480)], transition="rise", sfx=[{"name": "whoosh", "beat": 0, "offset": 0.0, "gain": 0.2}]),
    # 3 A customer deposits eight hundred thousand coins,
    sc(W(20), [W(20), W(23), W(26)], mansion("green"), ["cam", "label:0", "cam"], cam(*C_DESK, push=0.3, dur=70), "pink", "light", MA,
       tags=[tag("800,000 COINS", 76)], sfx=[{"name": "cash", "beat": 2, "offset": 0.25, "gain": 0.22}]),
    # 4 swaps them, and withdraws a different coin.
    sc(W(27), [W(27), W(29), W(31)], mansion("swap"), ["cam", "cam", "cam"], cam([-1.2, 1.35, 3.2], [-2.0, 0.7, 0.9], 34, push=0.3, dur=70), "pink", "light", MA),
    # 5 [suit] Lovely man.
    sc(W(34, plus=-0.12), [W(34, plus=-0.12), W(35, at="end", plus=0.1)], mansion("swap"), ["suit:wave+suit:talk:0.8", "suit:relax"], cam(*C_SUIT, push=0.2, dur=30), "pink", "light",
       [at(SUIT, pose="wave", yaw=-0.3), STO]),
    # 6 In secret, he writes a version of history
    sc(W(36), [W(36), W(39), W(43)], secret(2, 7), ["cam", "cam", "cam"], cam(*C_SEC, push=0.6, dur=90), "teal", T, S_HID,
       sfx=[{"name": "whoosh", "beat": 0, "offset": 0.0, "gain": 0.2}]),
    # 7 where he never paid you.
    sc(W(44), [W(44), W(46)], secret(2, 8), ["cam", "cam"], cam(*C_SECT, push=0.25, dur=50), "teal", T, S_HID),
    # 8 [stonks] An evil twin!  (+ pause: dun dun DUN, soap push-in)
    sc(W(49, plus=-0.12), [W(49, plus=-0.12), W(51, at="end", plus=0.05), W(51, at="end", plus=0.5)], MAN, ["stonks:panic+stonks:talk:0.7", "cam", "stonks:panic"],
       [{"pos": [0.6, 1.4, 2.6], "look": [0.75, 1.38, -0.35], "fov": 32, "beat": -1}, {"pos": [0.68, 1.42, 1.4], "look": [0.75, 1.42, -0.35], "fov": 30, "beat": 1, "dur": 25}],
       "doom", T, [at(STO, pose="panic"), SUIT], sfx=[{"name": "dun", "beat": 1, "offset": 0.0, "gain": 0.35}]),
    # 9 On a blockchain, the longest version wins.
    sc(W(52), [W(52), W(54), W(56)], race("race"), ["cam", "cam", "cam"], cam(*C_RACE, push=0.5, dur=80), "blue", T, R_HID, backdrop="sky"),
    # 10 Whoever has most of the computing power writes fastest.
    sc(W(59), [W(59), W(64), W(66)], secret(2, 8), ["cam", "cam", "cam"], cam(*C_RACK, push=0.3, dur=80), "teal", T, S_HID),
    # 11 So he rents over half, for about two hundred thousand dollars.
    sc(W(68), [W(68), W(71), W(75)], secret(6, 8), ["cam", "label:0", "hide:0+label:1"], cam(*C_RACKS, push=0.7, dur=110), "teal", T, S_HID,
       tags=[tag("OVER 50%", 96), tag("$192,000", 104)], sfx=[{"name": "cash", "beat": 2, "offset": 0.9, "gain": 0.22}], long=True),
    # 12 Then he publishes. His longer version wins.
    sc(W(79), [W(79), W(82), W(85)], race("won"), ["cam", "cam", "stamp"], cam(*C_RACEL, push=0.4, dur=80), "blue", T, R_HID, backdrop="sky",
       stamp={"text": "REWRITTEN", "x": 540, "y": 1450, "size": 110, "tone": "alert", "rot": -6}, sfx=[{"name": "whoosh", "beat": 0, "offset": 0.0, "gain": 0.22}]),
    # 13 [stonks] All a dream!
    sc(W(86, plus=-0.12), [W(86, plus=-0.12), W(88, at="end", plus=0.08)], MAN, ["stonks:point+stonks:talk:0.7", "stonks:point"], cam(*C_STK, push=0.15, dur=25), "doom", T,
       [at(STO, pose="point"), SUIT]),
    # 14a His deposit never happened.  (the green coins are still on the desk)
    sc(W(89), [W(89), W(91)], mansion("green"), ["suit:think", "cam"], cam([-1.15, 1.55, 6.0], [-1.15, 1.05, 0.1], 36, push=0.3, dur=60), "doom", T,
       [at(SUIT, at=[-0.95, 0, 0.1], yaw=-0.5, pose="think"), H(at(STO, at=[13, 0, 0]))]),
    # 14b ...happened. What he withdrew is gone. (+ pause)  the desk is empty; he slumps
    sc(W(92), [W(92), W(93), W(97, at="end", plus=0.2)], mansion("none"), ["suit:think", "suit:slump", "suit:facepalm"], cam([-1.1, 1.55, 6.2], [-1.1, 1.05, 0.1], 36, push=0.4, dur=110), "doom", T,
       [at(SUIT, at=[-0.95, 0, 0.1], yaw=-0.5, pose="think"), H(at(STO, at=[13, 0, 0]))], sfx=[{"name": "trombone", "beat": 2, "offset": 0.0, "gain": 0.3}], long=True),
    # 15 It happens twice more that month.
    sc(W(98), [W(98), W(100), W(103)], race("again"), ["cam", "cam", "cam"], cam(*C_RACE, push=0.4, dur=60), "blue", T, R_HID, backdrop="sky"),
    # 16 [stonks] Season three!
    sc(W(104, plus=-0.12), [W(104, plus=-0.12), W(105, at="end", plus=0.08)], MAN, ["stonks:cheer+stonks:talk:0.6", "stonks:cheer"], cam(*C_STKW, push=0.15, dur=25), "doom", T,
       [at(STO, pose="cheer"), SUIT], sfx=[{"name": "applause", "beat": 1, "offset": 0.0, "gain": 0.12}]),
    # 17 This happened to OKEx, in August twenty twenty.
    {"anchor": W(106), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(106), W(109), W(111)], "long": True,
     "props": dict(RECEIPT, cam=[{"x": 0.5, "y": 0.2, "zoom": 1.1}, {"x": 0.5, "y": 0.22, "zoom": 1.12}, {"x": 0.5, "y": 0.8, "zoom": 1.12}],
                   marks=[{"beat": 1, "kind": "box", "x": 24, "y": 100, "w": 760, "h": 210}, {"beat": 2, "kind": "box", "x": 95, "y": 945, "w": 690, "h": 160}])},
    # 18 Coinbase's fix: wait about two weeks before believing any Ethereum Classic deposit.
    sc(W(114), [W(114), W(117), W(121)], mansion("none", envelope=True, clock=True), ["cam", "label:0", "cam"], cam([0.2, 1.6, 5.0], [0.15, 1.45, -0.8], 38, push=0.6, dur=120), "pink", "light",
       [at(SUIT, pose="think"), at(STO, pose="relax")], tags=[tag("~2 WEEKS", 100)], long=True, sfx=[{"name": "tick", "beat": 1, "offset": 0.3, "gain": 0.18, "dur": 1.6}]),
    # 19 [stonks] DNA results!
    sc(W(126, plus=-0.12), [W(126, plus=-0.12), W(127, at="end", plus=0.05)], mansion("none", envelope=True, clock=True), ["stonks:beg+stonks:talk:0.8", "cam"],
       [{"pos": [0.6, 1.4, 2.6], "look": [0.75, 1.38, -0.35], "fov": 32, "beat": -1}, {"pos": [0.66, 1.42, 1.6], "look": [0.75, 1.42, -0.35], "fov": 30, "beat": 1, "dur": 20}],
       "pink", "light", [at(STO, pose="beg"), at(SUIT, pose="think")], sfx=[{"name": "dun", "beat": 1, "offset": 0.0, "gain": 0.3}]),
    # 20 On a small blockchain, the past is for rent.  (held last frame)
    sc(W(128), [W(128), W(132), W(136)], secret(6, 8), ["cam", "cam", "label:0"], cam(*C_RACKS, push=0.5, dur=130), "teal", T, S_HID,
       tags=[tag("PAST FOR RENT", 76)], long=True),
]

sb = {"slug": "previously-on", "format": "skit", "genre": "soap-opera", "bit": "soap-twists", "topic_source": "plan",
      "theme": "dark", "tail": 1.5, "captionScrim": True,
      "emphasis": ["rewrote", "blockchain's past,", "five point six million", "Previously,", "your exchange.", "eight hundred thousand", "different coin.",
                   "Lovely man.", "In secret,", "never paid you.", "evil twin!", "longest version wins.", "computing power", "over half,",
                   "two hundred thousand", "publishes.", "longer version", "All a dream!", "never happened.", "gone.", "twice more", "Season three!",
                   "OKEx,", "two weeks", "DNA results!", "for rent."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
