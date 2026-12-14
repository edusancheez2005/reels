import json, math
BIZ, STK = "Bizdude.vrm", "StonksReporter.vrm"
EP = "episodes/2026-12-14-the-mimic"


def W(n, **kw):
    d = {"word": n}; d.update(kw); return d


def cam(pos, look, fov, push=0.25, dur=70):
    p2 = [pos[0] + (look[0] - pos[0]) * push / 4, pos[1], pos[2] - push]
    return [{"pos": pos, "look": look, "fov": fov, "beat": -1}, {"pos": p2, "look": look, "fov": fov, "beat": 0, "dur": dur}]


def tag(text, size=84, x=520, y=1440, tone=None):
    t = {"text": text, "x": x, "y": y, "size": size, "pill": True, "raw": True}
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
def at(a, **kw): return dict(a, **kw)


GREEN, MIMIC, GOLD, WHITE = "#2f6b3a", "#1fae5b", "#e0b33a", "#f4f6f2"
LEAF, LEAF2, TRUNK = "#2c7a3f", "#3f9a4f", "#5a3b22"


# ---------------------------------------------------------------- the App Store jungle, x = 0
def app_tile(x, y, z, color, s=0.62, stem=True, glow=0.55):
    """an app icon growing like a flower: a glowing square tile on a thin stem, with a darker rim"""
    o = [box([x, y, z], [s, s, 0.08], color, glow=glow), box([x, y, z - 0.03], [s + 0.06, s + 0.06, 0.05], "#14301c")]
    if stem:
        o += [cyl([x, (y - s / 2) / 2, z - 0.02], [0.025, y - s / 2], "#3d6b35"), cone([x - 0.1, 0.12, z], [0.12, 0.25], LEAF2), cone([x + 0.1, 0.1, z], [0.1, 0.2], LEAF)]
    return o


def padlock(x, y, z, s=1.0, color=WHITE):
    """a plain padlock (body + shackle) on the front of a tile"""
    return [box([x, y - 0.06 * s, z], [0.26 * s, 0.21 * s, 0.03], color),
            box([x, y - 0.075 * s, z + 0.018], [0.045 * s, 0.07 * s, 0.01], "#1fae5b" if color == WHITE else "#333"),
            cyl([x - 0.085 * s, y + 0.085 * s, z], [0.022 * s, 0.13 * s], color), cyl([x + 0.085 * s, y + 0.085 * s, z], [0.022 * s, 0.13 * s], color),
            cyl([x, y + 0.15 * s, z], [0.022 * s, 0.19 * s], color, rot=[0, 0, 90])]


def mimic_tile(x, y, z, color=MIMIC, s=0.9, lock=True, coin=False):
    o = app_tile(x, y, z, color, s=s, glow=0.6)
    if lock:
        o += padlock(x, y, z + 0.05, s=1.25)
    if coin:   # the bitcoin wallet it turns into: a gold coin with a darker rim on an orange tile
        o += [cyl([x, y, z + 0.06], [0.24, 0.03], GOLD, rot=[90, 0, 0], glow=0.3), cyl([x, y, z + 0.08], [0.17, 0.01], "#b88a1c", rot=[90, 0, 0])]
    return o


def stars(x, y, z, n=5, last=0.75):
    """five gold stars, each a ball with five rays; the last one a little smaller (nearly five)"""
    o = []
    for i in range(n):
        k = 1.0 if i < n - 1 else last
        cx = x - 0.5 + i * 0.25
        o.append(ball([cx, y, z], 0.035 * k, GOLD, glow=0.9))
        for j in range(5):
            a = math.radians(90 + j * 72)
            o.append(box([cx + 0.05 * k * math.cos(a), y + 0.05 * k * math.sin(a), z], [0.035 * k, 0.1 * k, 0.02], GOLD, glow=0.9, rot=[0, 0, j * 72]))
    return o


def tree(x, z, h=3.2, r=0.9):
    return [cyl([x, h / 2, z], [0.16, h], TRUNK), ball([x, h, z], r, LEAF), ball([x + 0.45, h - 0.3, z + 0.2], r * 0.7, LEAF2), ball([x - 0.5, h - 0.25, z - 0.1], r * 0.65, "#246b36")]


def ferns(pts):
    o = []
    for (x, z, s) in pts:
        o += [cone([x, 0.22 * s, z], [0.32 * s, 0.45 * s], LEAF), cone([x + 0.18 * s, 0.17 * s, z + 0.1], [0.22 * s, 0.34 * s], LEAF2)]
    return o


def jungle(mimic="lock", stars_on=False, extra_mimics=False, gone=False):
    o = [box([0, 0.02, 0], [60, 0.08, 60], "#2a4a2c"), box([0, 0.05, 0.6], [3.0, 0.02, 2.2], "#36593a")]
    o += tree(-2.6, -2.4) + tree(2.8, -2.8, 3.6, 1.0) + tree(-1.1, -5.2, 4.0, 1.1) + tree(1.6, -6.5, 3.8) + tree(-4.2, -6.0, 3.4)
    o += ferns([(-1.6, 0.9, 1.0), (1.9, 0.8, 1.1), (-2.2, -0.6, 1.2), (2.4, -0.9, 1.0), (-0.9, -1.6, 0.9), (0.9, -1.9, 1.0), (-3.0, 1.4, 1.3), (3.2, 1.6, 1.2)])
    # ordinary apps growing in the undergrowth
    for (x, y, z, c) in [(-1.55, 1.05, -0.9, "#3b82f6"), (-2.35, 1.4, -1.6, "#ec4899"), (1.75, 1.2, -1.2, "#f59e0b"), (2.5, 0.9, -0.3, "#8b5cf6"),
                         (-0.6, 1.6, -2.6, "#ef4444"), (0.9, 1.55, -3.1, "#06b6d4"), (-3.2, 1.0, -0.2, "#22c55e"), (3.4, 1.3, -1.9, "#e11d48")]:
        o += app_tile(x, y, z, c, s=0.5)
    # fireflies
    for (x, y, z) in [(-1.2, 1.9, -0.4), (1.1, 2.2, -0.8), (0.3, 2.6, -2.0), (-2.0, 2.3, -1.2), (2.2, 1.8, 0.2)]:
        o.append(ball([x, y, z], 0.025, "#fff6a8", glow=1))
    if not gone:
        if mimic == "lock":
            o += mimic_tile(-0.55, 1.25, -0.35)
        elif mimic == "grey":
            o += mimic_tile(-0.55, 1.25, -0.35, color="#8d969e")
        elif mimic == "coin":
            o += mimic_tile(-0.55, 1.25, -0.35, color="#f7931a", lock=False, coin=True)
    else:
        o += [cyl([-0.55, 0.06, -0.35], [0.18, 0.04], "#1d3320")]   # just the stump of its stem
    if stars_on:
        o += stars(-0.55, 1.95, -0.3)
    if extra_mimics:
        o += mimic_tile(1.05, 1.15, -1.5, s=0.7) + mimic_tile(-1.15, 1.05, -1.2, s=0.7)
    return o


STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.35, 0, 0.0], "yaw": -0.15, "pose": "relax", "hat": {"color": "#1f8f4a", "band": "#134d28"}}
SUIT = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [0, 0, 0], "yaw": 0.0, "pose": "scroll"}
J_STO = [STO, H(at(SUIT, at=[14, 0, 0]))]
J_HID = [H(at(STO, at=[15, 0, 0])), H(at(SUIT, at=[14, 0, 0]))]
C_JWIDE = ([0.4, 1.7, 6.6], [-0.05, 1.1, -0.4], 36)
C_JLOW = ([1.1, 0.55, 3.6], [0.1, 1.0, -0.2], 34)
C_TILE = ([-0.15, 1.4, 4.4], [-0.15, 1.15, -0.2], 36)
C_STK = ([0.6, 1.42, 2.4], [0.35, 1.32, 0.0], 30)
C_CRANE = ([0.0, 4.6, 6.0], [0.0, 0.6, -1.8], 40)

# ---------------------------------------------------------------- Apple's gate, x = 40
GX = 40.0


def gate(up=False):
    o = [box([GX, 0.02, 0], [60, 0.08, 60], "#2a4a2c"), box([GX, 0.04, 0], [2.4, 0.02, 30], "#3b3f45")]
    o += tree(GX - 3.0, -3.0) + tree(GX + 3.2, -3.5, 3.6) + ferns([(GX - 2.0, 1.2, 1.2), (GX + 2.2, 1.0, 1.1), (GX - 2.6, -1.0, 1.0)])
    # the booth: a white cabin with a glowing window and a grey roof
    o += [box([GX - 1.55, 1.1, -0.6], [1.0, 2.2, 1.0], "#e9ecef"), box([GX - 1.55, 2.28, -0.6], [1.2, 0.14, 1.2], "#6b7280"),
          box([GX - 1.04, 1.4, -0.6], [0.02, 0.6, 0.7], "#bfe6ff", glow=0.7), box([GX - 1.55, 2.5, -0.6], [0.5, 0.3, 0.05], "#111827"),
          ball([GX - 1.55, 2.5, -0.57], 0.08, "#e5e7eb", glow=0.8)]
    # the barrier: a post and a red-and-white arm across the road
    o += [box([GX - 0.95, 0.55, 0.2], [0.18, 1.1, 0.18], "#4b5563")]
    if up:
        for k in range(6):
            o.append(box([GX - 0.95 + 0.04, 1.1 + 0.25 + k * 0.4, 0.2], [0.1, 0.4, 0.1], "#dc2626" if k % 2 else WHITE))
    else:
        for k in range(6):
            o.append(box([GX - 0.95 + 0.25 + k * 0.4, 1.0, 0.2], [0.4, 0.1, 0.1], "#dc2626" if k % 2 else WHITE))
    return o


G_STO = [at(STO, at=[GX + 0.2, 0, 1.0], yaw=-0.35), H(at(SUIT, at=[GX + 14, 0, 0]))]
G_STO_IN = [at(STO, at=[GX + 0.3, 0, -1.4], yaw=0.3), H(at(SUIT, at=[GX + 14, 0, 0]))]
C_GATE = ([GX + 1.2, 1.5, 5.4], [GX - 0.3, 1.0, 0.0], 36)

# ---------------------------------------------------------------- your living room at night, x = 80
HX = 80.0


def device(x, y, z, s=1.0, glow=0.8):
    """a small hardware wallet: a dark slab with a glowing little screen, two buttons and a USB cable"""
    return [box([x, y, z], [0.16 * s, 0.025 * s, 0.075 * s], "#1f2328"), box([x - 0.02 * s, y + 0.014 * s, z], [0.08 * s, 0.003, 0.05 * s], "#9fe7ff", glow=glow),
            box([x + 0.05 * s, y + 0.014 * s, z - 0.018 * s], [0.018 * s, 0.004, 0.018 * s], "#6b7280"), box([x + 0.05 * s, y + 0.014 * s, z + 0.018 * s], [0.018 * s, 0.004, 0.018 * s], "#6b7280"),
            cyl([x - 0.17 * s, y - 0.004, z], [0.008 * s, 0.2 * s], "#111", rot=[0, 0, 90]), box([x - 0.28 * s, y - 0.004, z + 0.04 * s], [0.03 * s, 0.012 * s, 0.11 * s], "#111")]


def card(x, y, z):
    """a cream recovery-words card with two columns of written lines"""
    o = [box([x, y, z], [0.3, 0.004, 0.2], "#f3ead2")]
    for col in (-0.07, 0.07):
        for r in range(6):
            o.append(box([x + col, y + 0.004, z - 0.075 + r * 0.03], [0.1, 0.002, 0.009], "#2b2b2b"))
    return o


def coins(x, y, z, n=9):
    o = []
    for i in range(n):
        o.append(cyl([x + (i % 3) * 0.07 - 0.07, y + 0.012 + (i // 3) * 0.022, z + ((i * 7) % 3) * 0.025 - 0.025], [0.045, 0.018], GOLD, glow=0.15))
    return o


def room(coins_on=True, card_on=False, window_mimic=False, lamp_x=1.9):
    o = [box([HX, 0.02, 0], [10, 0.08, 10], "#3a2e2a"), box([HX, 1.9, -2.0], [10, 3.8, 0.1], "#26324a"),
         box([HX - 3, 1.9, 0], [0.1, 3.8, 8], "#1f2a3e"), box([HX + 3, 1.9, 0], [0.1, 3.8, 8], "#1f2a3e"), box([HX, 0.04, 0.4], [3.2, 0.02, 2.2], "#7a3b3b")]
    # sofa behind him
    o += [box([HX + 0.1, 0.25, -1.3], [2.2, 0.5, 0.8], "#3d5a80"), box([HX + 0.1, 0.75, -1.65], [2.2, 0.6, 0.2], "#33507a"),
          box([HX - 0.95, 0.55, -1.3], [0.2, 0.3, 0.8], "#33507a"), box([HX + 1.15, 0.55, -1.3], [0.2, 0.3, 0.8], "#33507a"),
          box([HX + 0.6, 0.62, -1.4], [0.4, 0.3, 0.12], "#e0b33a", rot=[0, 0, 10])]
    # window with the jungle outside, a floor lamp
    o += [box([HX - 1.45, 1.75, -1.94], [1.2, 1.3, 0.04], "#121a28"), box([HX - 1.45, 1.75, -1.92], [1.1, 1.2, 0.01], "#0f3a2a", glow=0.35),
          ball([HX - 1.75, 1.45, -1.9], 0.22, "#1d5c33"), ball([HX - 1.15, 1.6, -1.9], 0.26, "#246b36"), box([HX - 1.45, 1.75, -1.9], [0.04, 1.2, 0.02], "#121a28"),
          cyl([HX + lamp_x, 0.8, -1.3], [0.025, 1.6], "#222"), cone([HX + lamp_x, 1.72, -1.3], [0.25, 0.32], "#ffe8b0", glow=0.9)]
    if window_mimic:   # a green tile with a padlock peeking through the window, and two eyes
        o += [box([HX - 1.45, 1.6, -1.88], [0.32, 0.32, 0.02], MIMIC, glow=0.7)] + padlock(HX - 1.45, 1.6, -1.86, s=0.5)
    # coffee table in front of him
    o += [box([HX + 0.45, 0.42, 0.75], [1.0, 0.05, 0.55], "#6b4a2b"), box([HX + 0.05, 0.2, 0.55], [0.05, 0.4, 0.05], "#4a3220"),
          box([HX + 0.85, 0.2, 0.55], [0.05, 0.4, 0.05], "#4a3220"), box([HX + 0.05, 0.2, 0.95], [0.05, 0.4, 0.05], "#4a3220"), box([HX + 0.85, 0.2, 0.95], [0.05, 0.4, 0.05], "#4a3220")]
    o += device(HX + 0.28, 0.462, 0.8, s=1.4)
    if coins_on:
        o += coins(HX + 0.56, 0.445, 0.72)
    if card_on:
        o += card(HX + 0.45, 0.447, 0.97)
    return o


R_SUIT = at(SUIT, at=[HX - 0.2, 0, 0.1], yaw=0.15)
R_A = [R_SUIT, H(at(STO, at=[HX + 12, 0, 0]))]
R_MIMIC = [R_SUIT, at(STO, at=[HX - 0.95, 0, -0.35], yaw=0.55, pose="relax")]
C_ROOM = ([HX + 0.6, 1.55, 4.4], [HX + 0.05, 1.0, -0.2], 36)
C_SUIT = ([HX + 0.1, 1.42, 2.45], [HX - 0.15, 1.3, 0.1], 30)
C_TABLE = ([HX + 0.42, 1.3, 2.35], [HX + 0.42, 0.46, 0.85], 30)
C_TWO = ([HX - 0.2, 1.4, 3.4], [HX - 0.55, 1.25, -0.1], 34)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="sky", tags=None, sfx=None, long=False, transition="cut", stamp=None):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


JG = dict(mood="teal", theme="dark", backdrop="sky")
NIGHT = dict(mood="night", theme="dark", backdrop="wall")
RECEIPT = {"src": "receipt.png", "chrome": "browser", "width": 900, "url": "macrumors.com/2021/03/30/bitcoin-scam-app-costs-iphone-user-life-savings/", "source": "MacRumors, 30 Mar 2021"}

scenes = [
    # A fake app took six hundred thousand dollars in bitcoin
    sc(W(0), [W(0), W(4), W(7)], jungle(), ["label:0", "cam", "cam"], cam(*C_JWIDE, push=1.3, dur=80), actors=J_STO, tags=[tag("$600,000", 110, y=1420)], **JG),
    # from one man, in under a second.
    sc(W(10), [W(10), W(12), W(14)], room(coins_on=True), ["cam", "cam", "cam"], cam(*C_TABLE, push=0.25, dur=40), actors=R_A, **NIGHT),
    sc(W(16), [W(16), W(16, at="end")], room(coins_on=False), ["cam", "cam"], cam(*C_TABLE, push=0.15, dur=20), actors=R_A,
       sfx=[{"name": "whoosh", "beat": 0, "offset": 0.0, "gain": 0.35}], **NIGHT),
    # Quiet. It's feeding.
    sc(W(17), [W(17), W(18)], jungle(), ["cam", "stonks:look:-25"], cam(*C_JLOW, push=0.4, dur=60), actors=J_STO, **JG),
    # In the App Store lives the mimic.
    sc(W(20), [W(20), W(22)], jungle(), ["cam", "cam"], cam(*C_CRANE, push=1.0, dur=60), actors=J_STO, **JG),
    sc(W(24), [W(24), W(26)], jungle(), ["cam", "stonks:point"], cam(*C_TILE, push=0.2, dur=40), actors=[at(STO, pose="relax"), J_STO[1]], **JG),
    # It copies Trezor, who make crypto wallets.
    sc(W(27), [W(27), W(29), W(32)], jungle(), ["cam", "label:0", "cam"], cam([-0.3, 1.35, 3.0], [-0.4, 1.2, -0.3], 32, push=0.2, dur=60), actors=J_STO,
       tags=[tag("TREZOR", 100, y=1430)], **JG),
    # Their name, padlock and green.
    sc(W(34), [W(34), W(36), W(38)], jungle(), ["stonks:point", "cam", "cam"], cam(*C_TILE, push=0.3, dur=50), actors=[at(STO, pose="point"), J_STO[1]], **JG),
    # Nearly five stars.
    sc(W(39), [W(39), W(41)], jungle(stars_on=True), ["cam", "label:0"], cam([-0.35, 1.55, 4.3], [-0.4, 1.45, -0.3], 36, push=0.25, dur=40), actors=J_STO,
       tags=[tag("155 REVIEWS", 84, y=1440)], sfx=[{"name": "ding", "beat": 1, "offset": 0.2, "gain": 0.25}], **JG),
    # [stonks] Very real app.
    sc(W(42, plus=-0.12), [W(42, plus=-0.12), W(44, at="end")], jungle(stars_on=True), ["stonks:proud+stonks:talk:0.95", "cam"], cam(*C_STK, push=0.12, dur=25),
       actors=[at(STO, pose="proud"), J_STO[1]], **JG),
    # At Apple's gate, it says it just stores passwords.
    sc(W(45), [W(45), W(47), W(50)], gate(), ["label:0", "cam", "stonks:shrug"], cam(*C_GATE, push=0.6, dur=80), mood="blue", theme="dark", backdrop="sky",
       actors=G_STO, tags=[tag("APPLE REVIEW", 80, y=1440)], long=True),
    # Once inside, it changes colour: a bitcoin wallet.
    sc(W(54), [W(54), W(56)], gate(up=True), ["cam", "stonks:relax"], cam([GX + 1.0, 1.6, 3.2], [GX + 0.1, 1.0, -1.4], 36, push=0.4, dur=45), mood="blue", theme="dark",
       backdrop="sky", actors=G_STO_IN),
    sc(W(58), [W(58), W(60)], jungle(mimic="coin"), ["cam", "cam"], cam(*C_TILE, push=0.3, dur=50), actors=J_STO,
       sfx=[{"name": "ding", "beat": 0, "offset": 0.0, "gain": 0.3}], **JG),
    # The prey: you.
    sc(W(62), [W(62), W(64)], room(), ["cam", "label:0+suit:look:10"], cam(*C_ROOM, push=0.5, dur=40), actors=R_A, tags=[tag("THE PREY", 92, y=1440)],
       sfx=[{"name": "dun", "beat": 1, "offset": 0.1, "gain": 0.3}], **NIGHT),
    # You own a real Trezor: a small device.
    sc(W(65), [W(65), W(69), W(71)], room(), ["cam", "cam", "cam"], cam([HX + 0.42, 0.95, 1.75], [HX + 0.3, 0.46, 0.8], 30, push=0.1, dur=60), actors=R_A, long=True, **NIGHT),
    # You search for its app, and download the mimic.
    sc(W(73), [W(73), W(77), W(81)], room(), ["suit:scroll", "cam", "stonks:in"], cam(*C_TWO, push=0.3, dur=60), actors=[R_SUIT, at(STO, at=[HX - 0.95, 0, -0.35], yaw=0.55, pose="relax", hidden=True)],
       **NIGHT),
    # The mimic asks for your recovery words: the master key to your coins.
    sc(W(82), [W(82), W(84), W(86)], room(card_on=True), ["stonks:beg", "cam", "cam"], cam(*C_TWO, push=0.3, dur=60), actors=[R_SUIT, at(R_MIMIC[1], pose="beg")], **NIGHT),
    sc(W(87), [W(87), W(89)], room(card_on=True), ["label:0", "cam"], cam([HX + 0.5, 1.0, 1.75], [HX + 0.45, 0.45, 0.97], 30, push=0.1, dur=60), actors=R_A,
       tags=[tag("RECOVERY WORDS", 72, y=1450)], long=True, **NIGHT),
    # [suit] Happy to help.
    sc(W(95, plus=-0.12), [W(95, plus=-0.12), W(97, at="end")], room(card_on=True), ["suit:proud+suit:talk:0.9", "cam"], cam(*C_SUIT, push=0.12, dur=25),
       actors=[at(R_SUIT, pose="proud"), H(at(STO, at=[HX + 12, 0, 0]))], **NIGHT),
    # Under a second.
    sc(W(98), [W(98), W(100)], room(card_on=True), ["cam", "cam"], cam(*C_TABLE, push=0.15, dur=25), actors=R_A, **NIGHT),
    # Gone.
    sc(W(101), [W(101), W(101, at="end")], room(coins_on=False, card_on=True), ["stamp", "cam"], cam(*C_TABLE, push=0.1, dur=20), actors=R_A,
       stamp={"text": "GONE", "x": 540, "y": 1430, "size": 150, "tone": "alert", "rot": -6},
       sfx=[{"name": "whoosh", "beat": 0, "offset": -0.15, "gain": 0.35}], **NIGHT),
    # [stonks] Delicious.
    sc(W(102, plus=-0.1), [W(102, plus=-0.1), W(102, at="end")], room(coins_on=False, card_on=True), ["stonks:genius+stonks:talk:0.8", "cam"],
       cam([HX - 0.6, 1.4, 2.2], [HX - 0.95, 1.3, -0.35], 30, push=0.12, dur=25), actors=[H(at(R_SUIT, at=[HX + 12, 0, 0])), at(R_MIMIC[1], pose="genius")], **NIGHT),
    # Trezor had no iPhone app.
    sc(W(103), [W(103), W(106)], room(coins_on=False, card_on=True), ["cam", "label:0"], cam([HX + 0.42, 0.95, 1.75], [HX + 0.3, 0.46, 0.8], 30, push=0.1, dur=50), actors=R_A,
       tags=[tag("NO iPHONE APP", 76, y=1440)], **NIGHT),
    # This happened to a real man, February twenty twenty-one.
    {"anchor": W(108), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(108), W(112), W(114), W(116)], "long": True,
     "props": dict(RECEIPT, cam=[{"x": 0.5, "y": 0.35, "zoom": 1.08}, {"x": 0.5, "y": 0.5, "zoom": 1.1}, {"x": 0.5, "y": 0.65, "zoom": 1.12}, {"x": 0.5, "y": 0.68, "zoom": 1.13}],
                   marks=[{"beat": 0, "kind": "box", "x": 50, "y": 30, "w": 880, "h": 140}, {"beat": 2, "kind": "box", "x": 50, "y": 495, "w": 980, "h": 70}])},
    # Apple removed it.
    sc(W(117), [W(117), W(118)], jungle(gone=True), ["cam", "stamp"], cam(*C_TILE, push=0.2, dur=35), actors=J_HID,
       stamp={"text": "REMOVED", "x": 540, "y": 1430, "size": 120, "tone": "alert", "rot": -5}, **JG),
    # Two days later, another appeared. They breed.
    sc(W(120), [W(120), W(123)], jungle(gone=True, extra_mimics=True), ["cam", "stonks:in"], cam(*C_JWIDE, push=0.6, dur=60), actors=[at(STO, at=[1.4, 0, -0.9], yaw=-0.3, hidden=True), J_STO[1]], **JG),
    sc(W(125), [W(125), W(126)], jungle(gone=True, extra_mimics=True),
       ["stonks:in+stonks2:in+stonks3:in", "cam"], cam(*C_JWIDE, push=0.5, dur=45),
       actors=[at(STO, at=[1.4, 0, -0.9], yaw=-0.3), at(STO, id="stonks2", at=[-0.75, 0, -0.6], yaw=0.3, hidden=True), at(STO, id="stonks3", at=[0.35, 0, 0.3], yaw=0.0, hidden=True), J_STO[1]], **JG),
    # Type your recovery words into the device itself. Never into an app.  (held last frame, no label)
    sc(W(127), [W(127), W(131)], room(coins_on=False, card_on=True), ["cam", "cam"], cam(*C_TABLE, push=0.2, dur=80), actors=R_A, **NIGHT),
    sc(W(135), [W(135), W(137)], room(coins_on=False, card_on=True, lamp_x=1.45), ["cam", "cam"], cam([HX + 0.9, 1.6, 5.2], [HX + 0.4, 1.0, -0.6], 38, push=0.7, dur=110),
       actors=[at(R_SUIT, pose="relax"), at(STO, at=[HX + 1.15, 0, -0.95], yaw=-0.35, pose="relax")], long=True, **NIGHT),
]

sb = {"slug": "the-mimic", "format": "skit", "genre": "nature-doc", "bit": "field-guide", "topic_source": "plan",
      "theme": "dark", "tail": 1.5, "captionScrim": True,
      "emphasis": ["six hundred thousand dollars", "under a second.", "feeding.", "the mimic.", "Trezor,", "padlock", "green.", "five stars.",
                   "Very real app.", "passwords.", "changes colour:", "The prey:", "small device.", "download the mimic.", "recovery words:",
                   "Happy to help.", "Gone.", "Delicious.", "no iPhone app.", "They breed.", "device itself.", "Never into an app."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
