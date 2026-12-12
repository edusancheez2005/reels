import json, math, random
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


def H(a): return dict(a, hidden=True)
def at(a, **kw): return dict(a, **kw)


EP = "episodes/2026-12-12-say-cheese"
PANEL, PANEL_D, ORANGE, MUSTARD, LINO, STEEL = "#8a5a34", "#5e3b20", "#e07a2c", "#d9a520", "#c9c2a8", "#9aa3ad"
CAMB, CAMB2, DARK, PCB, CREAM, YELLOW, RED = "#7f93aa", "#a9b9c9", "#15171d", "#2f7d4a", "#f3ecd8", "#f5c400", "#c8281e"

# the face the camera saw: 12 x 12 greys (a head and shoulders)
FACE = ["000000000000", "000011110000", "000122221000", "001233332100", "001232232100", "001233332100", "001231132100",
        "000123321000", "000012210000", "001122221100", "012222222210", "122222222221"]
GREYS = ["#1c1c1c", "#555555", "#9a9a9a", "#e2e2e2"]
COLS = ["#16324f", "#2f6f9f", "#f0a23a", "#ffe2a8"]


def pixels(cx, cy, z, size, pal, glow=0.9):
    o = []
    px = size / 12
    for r, row in enumerate(FACE):
        for c, ch in enumerate(row):
            o.append(box([cx - size / 2 + px * (c + 0.5), cy + size / 2 - px * (r + 0.5), z], [px * 0.94, px * 0.94, 0.01], pal[int(ch)], glow=glow))
    return o


def camera(cx, cy, cz, s=1.7, covered=False, glow=False):
    """the 1975 prototype: a blue box, a movie-camera lens, a cassette deck on the side, circuit boards underneath. Lens faces -z."""
    if covered:
        return [box([cx, cy + 0.2 * s, cz], [0.34 * s, 0.4 * s, 0.42 * s], "#8d8f8a"), box([cx, cy + 0.01, cz], [0.46 * s, 0.02, 0.54 * s], "#7c7e79"),
                box([cx + 0.1 * s, cy + 0.405 * s, cz], [0.2 * s, 0.012, 0.42 * s], "#a1a39d")]
    o = [box([cx, cy + 0.05 * s, cz], [0.26 * s, 0.1 * s, 0.32 * s], DARK)]
    for i in range(3):
        o.append(box([cx, cy + (0.025 + i * 0.03) * s, cz], [0.27 * s, 0.008 * s, 0.33 * s], PCB))
    o += [box([cx, cy + 0.17 * s, cz], [0.24 * s, 0.14 * s, 0.3 * s], CAMB),
          box([cx - 0.02 * s, cy + 0.29 * s, cz - 0.04 * s], [0.18 * s, 0.1 * s, 0.2 * s], CAMB2),
          cyl([cx - 0.02 * s, cy + 0.29 * s, cz - 0.2 * s], [0.05 * s, 0.14 * s], DARK, rot=[90, 0, 0]),
          cyl([cx - 0.02 * s, cy + 0.29 * s, cz - 0.275 * s], [0.042 * s, 0.01 * s], "#6fb7ff", rot=[90, 0, 0], glow=1 if glow else 0.4),
          # cassette deck on the +x side
          box([cx + 0.135 * s, cy + 0.17 * s, cz], [0.03 * s, 0.12 * s, 0.2 * s], DARK),
          box([cx + 0.153 * s, cy + 0.17 * s, cz], [0.006 * s, 0.07 * s, 0.13 * s], CREAM),
          cyl([cx + 0.158 * s, cy + 0.17 * s, cz - 0.035 * s], [0.018 * s, 0.006 * s], DARK, rot=[0, 0, 90]),
          cyl([cx + 0.158 * s, cy + 0.17 * s, cz + 0.035 * s], [0.018 * s, 0.006 * s], DARK, rot=[0, 0, 90]),
          # viewfinder and the button
          box([cx + 0.07 * s, cy + 0.37 * s, cz + 0.02 * s], [0.04 * s, 0.05 * s, 0.14 * s], DARK),
          ball([cx - 0.07 * s, cy + 0.35 * s, cz + 0.03 * s], 0.016 * s, RED, glow=1)]
    return o


def tv(cx, cy, cz, on="grey", s=1.0, yaw=0):
    o = [box([cx, cy + 0.26 * s, cz], [0.62 * s, 0.52 * s, 0.46 * s], "#6b4a2b"), box([cx - 0.05 * s, cy + 0.27 * s, cz + 0.232 * s], [0.46 * s, 0.44 * s, 0.01], DARK),
         box([cx + 0.245 * s, cy + 0.27 * s, cz + 0.232 * s], [0.09 * s, 0.44 * s, 0.01], "#3a2a18"),
         cyl([cx + 0.245 * s, cy + 0.4 * s, cz + 0.24 * s], [0.025 * s, 0.02], STEEL, rot=[90, 0, 0]), cyl([cx + 0.245 * s, cy + 0.3 * s, cz + 0.24 * s], [0.025 * s, 0.02], STEEL, rot=[90, 0, 0]),
         cyl([cx - 0.12 * s, cy + 0.66 * s, cz], [0.006, 0.34 * s], STEEL, rot=[0, 0, 25]), cyl([cx + 0.04 * s, cy + 0.66 * s, cz], [0.006, 0.34 * s], STEEL, rot=[0, 0, -25])]
    if on == "grey":
        o.append(box([cx - 0.05 * s, cy + 0.27 * s, cz + 0.236 * s], [0.42 * s, 0.4 * s, 0.006], "#101010", glow=0.5))
        o += pixels(cx - 0.05 * s, cy + 0.27 * s, cz + 0.242 * s, 0.38 * s, GREYS)
    return o


def phone(cx, cy, cz, s=1.0):
    o = [box([cx, cy + 0.2 * s, cz], [0.2 * s, 0.4 * s, 0.018 * s], "#0c0d10"), box([cx, cy + 0.2 * s, cz + 0.011 * s], [0.18 * s, 0.37 * s, 0.004], "#16324f", glow=0.8)]
    o += pixels(cx, cy + 0.235 * s, cz + 0.016 * s, 0.17 * s, COLS, glow=1)
    o += [ball([cx - 0.05 * s, cy + 0.07 * s, cz + 0.016 * s], 0.012 * s, "#ff4d6a", glow=1), box([cx + 0.02 * s, cy + 0.07 * s, cz + 0.016 * s], [0.08 * s, 0.012 * s, 0.004], "#ffffff", glow=1)]
    return o


# ---------------------------------------------------------------- the lab, 1975 (x = 0). You are behind the bench; we never see you.
BY = 0.92


def lab(state="cam", night=False):
    o = [box([0, 0.0, 0], [10, 0.04, 10], LINO), box([0, 1.8, -2.4], [10, 3.6, 0.1], PANEL), box([-3.2, 1.8, 0], [0.1, 3.6, 8], PANEL_D), box([3.2, 1.8, 0], [0.1, 3.6, 8], PANEL_D)]
    for i in range(-6, 7):
        o.append(box([i * 0.5, 1.8, -2.34], [0.02, 3.6, 0.02], PANEL_D))
    o += [box([0, 0.62, -2.33], [10, 0.16, 0.02], ORANGE), box([0, 0.42, -2.33], [10, 0.1, 0.02], MUSTARD)]
    # the portrait sheet behind the model, on two stands
    o += [box([0.38, 1.5, -1.5], [1.7, 2.6, 0.03], "#efe9da"), cyl([-0.5, 1.4, -1.52], [0.02, 2.8], STEEL), cyl([1.26, 1.4, -1.52], [0.02, 2.8], STEEL)]
    # a lamp on a stand
    o += [cyl([1.25, 0.95, -0.7], [0.018, 1.9], DARK), box([1.2, 1.95, -0.7], [0.26, 0.2, 0.2], DARK, rot=[0, 0, 20]),
          box([1.13, 1.93, -0.66], [0.02, 0.16, 0.16], "#fff3c4", glow=0 if night else 1, rot=[0, 0, 20])]
    # the bench (you stand behind it)
    o += [box([0, BY - 0.03, 1.35], [2.9, 0.06, 0.8], "#b98a55"), box([0, (BY - 0.06) / 2, 1.35], [2.8, BY - 0.06, 0.7], "#6f7d86")]
    # oscilloscope, soldering iron, a coil of wire
    o += [box([0.78, BY + 0.14, 1.5], [0.34, 0.28, 0.36], "#cfd3d6"), box([0.72, BY + 0.16, 1.31], [0.17, 0.15, 0.01], "#0c2a16", glow=0 if night else 0.9),
          box([0.72, BY + 0.16, 1.305], [0.13, 0.012, 0.01], "#57ff8a", glow=0 if night else 1),
          cyl([0.88, BY + 0.2, 1.315], [0.016, 0.02], DARK, rot=[90, 0, 0]), cyl([0.88, BY + 0.1, 1.315], [0.016, 0.02], DARK, rot=[90, 0, 0]),
          cyl([-0.95, BY + 0.02, 1.5], [0.012, 0.3], ORANGE, rot=[90, 0, 30]), cyl([-0.78, BY + 0.015, 1.25], [0.07, 0.03], "#b0552b")]
    if state:
        o += camera(-0.25, BY, 1.3, covered=(state == "covered"), glow=(state == "glow"))
    return o


STO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [0.38, 0, -0.55], "yaw": -0.12, "pose": "proud"}
SU_HID = H({"id": "suit", "model": BIZ, "tall": 1.75, "at": [14, 0, 0], "yaw": 0, "pose": "relax"})
LA = [STO, SU_HID]
C_LAB = ([-0.05, 1.75, 6.0], [-0.05, 1.2, 0], 36)                 # the bench, the camera, the model against the sheet
C_CAMF = ([-1.75, 1.75, -0.35], [-0.25, 1.24, 1.3], 30)        # the camera from the front left (lens)
C_CAMS = ([1.55, 1.55, 2.5], [-0.2, 1.22, 1.3], 30)            # the cassette side
C_CAMB = ([0.0, 2.05, 4.3], [0.05, 1.25, 0.6], 32)             # from where you stand
C_LENS = ([-0.75, 1.46, 0.05], [-0.28, 1.41, 0.9], 30)
C_STK = ([0.55, 1.42, 2.0], [0.38, 1.3, -0.55], 30)
C_STKW = ([0.5, 1.3, 3.4], [0.38, 1.0, -0.55], 32)

# ---------------------------------------------------------------- the playback TV, close (x = 30)
TX = 30.0


def tvroom(with_phone=False):
    o = [box([TX, 0.0, 0], [10, 0.04, 10], LINO), box([TX, 1.8, -1.2], [10, 3.6, 0.1], PANEL), box([TX, 0.62, -1.13], [10, 0.16, 0.02], ORANGE),
         box([TX, 0.42, -1.13], [10, 0.1, 0.02], MUSTARD), box([TX, 0.45, 0], [1.5, 0.9, 0.7], "#6f7d86"), box([TX, 0.93, 0], [1.6, 0.06, 0.8], "#b98a55")]
    for i in range(-6, 7):
        o.append(box([TX + i * 0.5, 1.8, -1.14], [0.02, 3.6, 0.02], PANEL_D))
    o += tv(TX - (0.22 if with_phone else 0), 0.96, 0, s=1.25)
    if with_phone:
        o += phone(TX + 0.52, 0.96, 0.22, s=1.15)
    return o


T_HID = [H(dict(STO, at=[TX + 12, 0, 0])), H(dict(SU_HID, at=[TX + 13, 0, 0]))]
C_TV = ([TX + 0.1, 1.45, 3.3], [TX - 0.05, 1.3, 0], 30)
C_TV2 = ([TX + 0.25, 1.4, 3.7], [TX + 0.1, 1.28, 0], 30)
C_PH = ([TX + 0.62, 1.3, 1.9], [TX + 0.5, 1.2, 0.2], 30)

# ---------------------------------------------------------------- the filing cabinet (x = 90)
DX = 90.0


def cabinet(open_=True):
    o = [box([DX, 0.0, 0], [10, 0.04, 10], LINO), box([DX, 1.8, -1.0], [10, 3.6, 0.1], PANEL), box([DX, 0.62, -0.93], [10, 0.16, 0.02], ORANGE),
         box([DX, 0.42, -0.93], [10, 0.1, 0.02], MUSTARD), box([DX, 0.85, -0.4], [0.9, 1.7, 0.8], "#7d8a70")]
    for i in range(-6, 7):
        o.append(box([DX + i * 0.5, 1.8, -0.94], [0.02, 3.6, 0.02], PANEL_D))
    for k, y in enumerate((0.3, 0.86)):
        o += [box([DX, y, 0.005], [0.82, 0.5, 0.02], "#8f9c81"), box([DX, y + 0.08, 0.02], [0.26, 0.04, 0.03], STEEL)]
    if open_:
        o += [box([DX, 1.2, 0.3], [0.82, 0.04, 0.72], "#6d7862"), box([DX - 0.4, 1.36, 0.3], [0.02, 0.36, 0.72], "#8f9c81"), box([DX + 0.4, 1.36, 0.3], [0.02, 0.36, 0.72], "#8f9c81"),
              box([DX, 1.4, 0.66], [0.82, 0.5, 0.02], "#8f9c81"), box([DX, 1.5, 0.68], [0.26, 0.04, 0.03], STEEL)]
        o += camera(DX, 1.22, 0.28, s=1.15)
    else:
        o += [box([DX, 1.42, 0.005], [0.82, 0.5, 0.02], "#8f9c81"), box([DX, 1.5, 0.02], [0.26, 0.04, 0.03], STEEL),
              box([DX + 0.3, 1.42, 0.03], [0.09, 0.1, 0.03], MUSTARD, glow=0.6), cyl([DX + 0.3, 1.49, 0.03], [0.03, 0.012], STEEL, rot=[90, 0, 0])]
    return o


D_HID = [H(dict(STO, at=[DX + 12, 0, 0])), H(dict(SU_HID, at=[DX + 13, 0, 0]))]
C_DRW = ([DX + 0.9, 2.3, 2.9], [DX, 1.35, 0.3], 32)
C_DRC = ([DX + 0.2, 1.5, 4.2], [DX, 1.15, 0], 32)

# ---------------------------------------------------------------- the boardroom (x = 60). The boss at the far end of a long table.
BX = 60.0


def boardroom(night=False):
    o = [box([BX, 0.0, 0.6], [10, 0.04, 12], "#5b3a52" if not night else "#2a2030"), box([BX, 1.8, -2.6], [10, 3.6, 0.1], "#6e4a2f"),
         box([BX - 2.4, 1.8, 0.6], [0.1, 3.6, 9], "#5a3c26"), box([BX + 2.4, 1.8, 0.6], [0.1, 3.6, 9], "#5a3c26")]
    # window with a skyline
    sky = "#9fd3ee" if not night else "#101a33"
    o += [box([BX, 2.2, -2.54], [2.6, 1.5, 0.02], sky, glow=0.8 if not night else 0.3)]
    for dx, h, c in ((-1.0, 0.5, "#6c7a89"), (-0.6, 0.8, "#566270"), (-0.15, 0.6, "#7b8794"), (0.4, 0.95, "#4d5966"), (0.9, 0.55, "#6c7a89")):
        o.append(box([BX + dx, 1.45 + h / 2, -2.52], [0.36, h, 0.02], c))
    for dx in (-1.3, -0.43, 0.43, 1.3):
        o.append(box([BX + dx, 2.2, -2.5], [0.05, 1.56, 0.04], "#3b2616"))
    for dy in (-0.76, 0.76):
        o.append(box([BX, 2.2 + dy, -2.5], [2.66, 0.05, 0.04], "#3b2616"))
    # the long table, running towards us
    o += [box([BX, 0.76, 1.5], [1.15, 0.07, 4.4], "#3b2616"), box([BX, 0.37, 1.5], [0.7, 0.74, 3.8], "#2b1b10")]
    for i in range(4):
        for sx in (-0.85, 0.85):
            z = -0.1 + i * 1.0
            o += [box([BX + sx, 0.46, z], [0.4, 0.06, 0.4], ORANGE), box([BX + sx + (0.19 if sx > 0 else -0.19), 0.78, z], [0.05, 0.62, 0.4], ORANGE)]
    # the product: yellow boxes of film, stacked by the boss
    random.seed(5)
    for i, (dx, dz, n) in enumerate(((0.36, -0.35, 4), (0.2, -0.05, 2), (-0.38, -0.3, 3))):
        for k in range(n):
            o += [box([BX + dx, 0.84 + k * 0.1, dz], [0.2, 0.1, 0.13], YELLOW), box([BX + dx, 0.84 + k * 0.1, dz + 0.066], [0.2, 0.03, 0.002], RED)]
    # your camera and the TV, at your end of the table
    if not night:
        o += camera(BX - 0.25, 0.795, 2.6, s=1.2)
    o.append(box([BX + 1.75, 2.55, -2.53], [0.5, 0.5, 0.03], CREAM))  # a wall clock
    o += [box([BX + 1.75, 2.62, -2.5], [0.02, 0.16, 0.02], DARK), box([BX + 1.81, 2.55, -2.5], [0.12, 0.02, 0.02], DARK)]
    return o


BOSS = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [BX, 0, -1.25], "yaw": 0, "pose": "relax"}
ST_HID = H(dict(STO, at=[BX + 13, 0, 0]))
BA = [BOSS, ST_HID]
C_BR = ([BX + 0.15, 1.95, 6.4], [BX, 1.15, 0], 40)
C_BOSS = ([BX + 0.25, 1.55, 1.9], [BX, 1.45, -1.25], 30)
C_BOSSW = ([BX + 0.5, 1.5, 3.2], [BX + 0.05, 1.2, -0.9], 32)
C_FILM = ([BX + 1.1, 1.5, 2.3], [BX + 0.15, 1.5, -0.8], 32)
C_CLOCK = ([BX + 0.9, 1.7, 3.0], [BX + 0.9, 1.9, -2.5], 34)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, long=False, transition="cut"):
    assert len(beats) == len(actions), anchor
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


M, T = "pink", "light"
L_CAM, L_COV, L_GLOW = lab("cam"), lab("covered"), lab("glow")
RECEIPT = {"src": "receipt.png", "chrome": "browser", "width": 900, "url": "spectrum.ieee.org/first-digital-camera-history", "source": "IEEE Spectrum"}

scenes = [
    # 1 A twenty-four-year-old at Kodak
    sc(W(0), [W(0), W(1), W(3)], L_CAM, ["label:0+stonks:proud", "cam", "stonks:wave"], cam(*C_LAB, push=0.9, dur=80), M, T, LA, tags=[tag("1975", 110, x=700, y=1505)]),
    # 2 built the first digital camera, in nineteen seventy-five.
    sc(W(4), [W(4), W(6), W(8), W(10)], L_CAM, ["cam", "cam", "cam", "cam"], cam(*C_CAMF, push=0.35, dur=110), M, T, LA, long=True,
       sfx=[{"name": "ding", "beat": 2, "offset": 0.0, "gain": 0.2}]),
    # 3 He couldn't talk about it outside Kodak
    sc(W(12), [W(12), W(14), W(17)], cabinet(True), ["cam", "cam", "cam"], cam(*C_DRW, push=0.4, dur=70), M, T, D_HID,
       sfx=[{"name": "whoosh", "beat": 0, "offset": 0.0, "gain": 0.2}]),
    # 4 until two thousand and one.
    sc(W(19), [W(19), W(20), W(23)], cabinet(False), ["cam", "label:0", "cam"], cam(*C_DRC, push=0.6, dur=60), "night", "dark", D_HID,
       tags=[tag("UNTIL 2001", 90)]),
    # 5 It's on your desk now.
    sc(W(24), [W(24), W(27)], L_CAM, ["stonks:relax", "stonks:think"], cam(*C_CAMB, push=0.5, dur=60), M, T, [at(STO, pose="relax"), SU_HID]),
    # 6 You've seen the future.
    sc(W(29), [W(29), W(32)], L_GLOW, ["cam", "cam"], cam(*C_LENS, push=0.12, dur=50), M, T, LA, sfx=[{"name": "ding", "beat": 1, "offset": 0.0, "gain": 0.22}]),
    # 7 It weighs eight pounds.
    sc(W(33), [W(33), W(35), W(36, at="end")], L_CAM, ["cam", "label:0", "shake"], cam(*C_CAMS, push=0.3, dur=50), M, T, LA, tags=[tag("8 POUNDS", 100)],
       sfx=[{"name": "slam", "beat": 2, "offset": 0.0, "gain": 0.3}]),
    # 8 [stonks] Cheese!
    sc(W(37, plus=-0.12), [W(37, plus=-0.12), W(37, at="end", plus=0.1)], L_CAM, ["stonks:proud+stonks:talk:0.6", "stonks:proud"], cam(*C_STK, push=0.15, dur=30), M, T, LA),
    # 9 Saving one photo takes twenty-three seconds.
    sc(W(38), [W(38), W(40), W(42)], L_GLOW, ["cam", "cam", "label:0"], cam(*C_LAB, push=0.5, dur=80), M, T, LA, tags=[tag("23 SECONDS", 96, y=1515)]),
    # 10 Onto a cassette tape.
    sc(W(44), [W(44), W(46)], L_GLOW, ["cam", "cam"], cam([1.25, 1.4, 1.9], [-0.05, 1.2, 1.3], 30, push=0.15, dur=50), M, T, LA),
    # 11 (pause) he holds the smile; the tape turns
    sc(W(47, at="end", plus=0.15), [W(47, at="end", plus=0.15), W(47, at="end", plus=1.1)], L_GLOW, ["stonks:proud", "cam"], cam(*C_STKW, push=0.5, dur=60), M, T, LA,
       sfx=[{"name": "tick", "beat": 0, "offset": 0.0, "gain": 0.3, "dur": 1.9}]),
    # 12 [stonks] Still cheese.
    sc(W(48, plus=-0.12), [W(48, plus=-0.12), W(49, at="end", plus=0.1)], L_GLOW, ["stonks:proud+stonks:talk:0.8", "stonks:proud"], cam(*C_STK, push=0.25, dur=30), M, T, LA),
    # 13 Black and white. On a television.
    sc(W(50), [W(50), W(52), W(53), W(55)], tvroom(), ["cam", "cam", "cam", "cam"], cam(*C_TV, push=0.7, dur=90), M, T, T_HID, long=True,
       sfx=[{"name": "pop", "beat": 0, "offset": 0.0, "gain": 0.25}]),
    # 14 You show the bosses.
    sc(W(56), [W(56), W(57), W(59)], boardroom(), ["suit:relax", "cam", "suit:think"], cam(*C_BR, push=1.0, dur=70), "teal", T, BA,
       sfx=[{"name": "whoosh", "beat": 0, "offset": 0.0, "gain": 0.2}]),
    # 15 You call it filmless photography.
    sc(W(60), [W(60), W(63), W(64)], boardroom(), ["cam", "label:0", "cam"], cam([BX - 0.9, 1.5, 4.6], [BX - 0.2, 1.05, 2.6], 30, push=0.3, dur=60), "teal", T, BA,
       tags=[tag("FILMLESS PHOTOGRAPHY", 46)]),
    # 16 [suit] We sell film.
    sc(W(65, plus=-0.12), [W(65, plus=-0.12), W(67), W(67, at="end", plus=0.1)], boardroom(), ["suit:point+suit:talk:1.0", "cam", "suit:relax"], cam(*C_FILM, push=0.2, dur=40), "teal", T,
       [at(BOSS, pose="point"), ST_HID], sfx=[{"name": "cash", "beat": 2, "offset": 0.1, "gain": 0.2}]),
    # 17 Ready when?
    sc(W(68), [W(68), W(69)], boardroom(), ["suit:think", "suit:shrug"], cam(*C_BOSS, push=0.2, dur=30), "teal", T, BA),
    # 18 Fifteen to twenty years, you say.
    sc(W(70), [W(70), W(72), W(74)], boardroom(), ["label:0", "cam", "suit:relax"], cam(*C_BR, push=0.5, dur=60), "teal", T, BA, tags=[tag("15–20 YEARS", 88)]),
    # 19 [suit] No rush.
    sc(W(76, plus=-0.12), [W(76, plus=-0.12), W(77, at="end", plus=0.1)], boardroom(), ["suit:lean+suit:talk:0.9", "suit:lean"], cam(*C_BOSSW, push=0.2, dur=30), "teal", T, BA,
       sfx=[{"name": "rimshot", "beat": 1, "offset": 0.05, "gain": 0.25}]),
    # 20 Your words, years later:
    sc(W(78), [W(78), W(80)], L_CAM, ["cam", "cam"], cam(*C_CAMF, push=0.25, dur=50), M, T, [at(STO, hidden=True, at=[13, 0, 0]), SU_HID]),
    # 21 they were convinced that no one would ever want to look at their pictures on a television set.
    {"anchor": W(82), "component": "Quote", "theme": "light", "transition": "rise", "beats": [W(82), W(96)], "long": True, "moving": True,
     "props": {"source": "Steven Sasson, to The New York Times, 2015", "text": "“They were convinced that no one would ever want to look at their pictures on a television set.”", "mark": "on a television set", "note": "As quoted by PetaPixel and Business Insider"}},
    # 22 (pause) the television
    sc(W(99, at="end", plus=0.1), [W(99, at="end", plus=0.1), W(99, at="end", plus=0.6)], tvroom(), ["cam", "cam"], cam(*C_TV2, push=0.3, dur=40), M, T, T_HID,
       sfx=[{"name": "crickets", "beat": 0, "offset": 0.0, "gain": 0.28, "dur": 1.0}]),
    # 23 They were right.
    sc(W(100), [W(100), W(102)], boardroom(), ["suit:genius", "suit:cheer"], cam(*C_BOSSW, push=0.2, dur=30), "teal", T, [at(BOSS, pose="genius"), ST_HID]),
    # 24 You're watching on a phone.
    sc(W(103), [W(103), W(104), W(107)], tvroom(True), ["cam", "cam", "cam"], cam(*C_PH, push=0.25, dur=50), M, T, T_HID,
       sfx=[{"name": "ding", "beat": 2, "offset": 0.0, "gain": 0.22}]),
    # 25 This happened to Steven Sasson, Rochester, New York.
    {"anchor": W(108), "component": "Shot", "theme": "light", "transition": "zoom", "beats": [W(108), W(111), W(113), W(115)], "long": True,
     "props": dict(RECEIPT, cam=[{"x": 0.5, "y": 0.5, "zoom": 1.0}, {"x": 0.5, "y": 0.5, "zoom": 1.01}, {"x": 0.5, "y": 0.5, "zoom": 1.02}, {"x": 0.5, "y": 0.5, "zoom": 1.03}],
                   marks=[{"beat": 1, "kind": "box", "x": 24, "y": 112, "w": 690, "h": 204}])},
    # 26 In twenty twelve, Kodak files for bankruptcy.
    sc(W(116), [W(116), W(117), W(119), W(122)], boardroom(True), ["suit:relax", "label:0", "cam", "suit:slump"], cam(*C_BR, push=0.8, dur=90), "night", "dark", BA, long=True,
       tags=[tag("2012", 130)]),
    # 27 [stonks] Cheese?
    sc(W(123, plus=-0.12), [W(123, plus=-0.12), W(123, at="end", plus=0.08)], lab("cam", night=True), ["stonks:shrug+stonks:talk:0.5", "stonks:shrug"], cam(*C_STK, push=0.15, dur=20), "night", "dark",
       [at(STO, pose="shrug"), SU_HID]),
    # 28 The future turns up heavy, slow,
    sc(W(124), [W(124), W(128), W(129)], L_CAM, ["cam", "shake", "cam"], cam(*C_CAMS, push=0.3, dur=70), M, T, LA),
    # 29 and in black and white.
    sc(W(130), [W(130), W(132), W(134)], tvroom(), ["cam", "cam", "cam"], cam(*C_TV, push=0.4, dur=50), M, T, T_HID),
    # 30 Don't laugh at it.   (held last frame)
    sc(W(135), [W(135), W(136)], L_GLOW, ["label:0", "cam"], cam([-1.45, 1.7, -0.1], [-0.25, 1.26, 1.3], 30, push=0.3, dur=110), M, T, [at(STO, hidden=True, at=[13, 0, 0]), SU_HID],
       tags=[tag("DON'T LAUGH AT IT", 58)], long=True),
]

sb = {"slug": "say-cheese", "format": "skit", "genre": "time-travel", "bit": "right-too-early", "topic_source": "plan",
      "theme": "light", "tail": 1.5, "captionScrim": True,
      "emphasis": ["twenty-four-year-old", "first digital camera,", "outside Kodak", "two thousand and one.", "the future.", "eight pounds.", "Cheese!",
                   "twenty-three seconds.", "cassette tape.", "Still cheese.", "Black and white.", "television.", "filmless photography.", "We sell film.",
                   "Fifteen to twenty years,", "No rush.", "no one", "television set.", "right.", "a phone.", "Steven Sasson,", "bankruptcy.", "Cheese?",
                   "heavy,", "slow,", "Don't laugh"],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
