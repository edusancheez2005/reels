import json

EP = "episodes/2026-11-29-the-silver-brothers"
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


SILVER = ["#d9dfe6", "#c3cbd4", "#e6ebf0"]


def bar(x, y, z, i=0, s=1.0, rot=None):
    """one silver bar lying on y: a body and a lighter top face"""
    return [box([x, y + 0.045 * s, z], [0.3 * s, 0.09 * s, 0.14 * s], SILVER[i % 3], rot=rot),
            box([x, y + 0.092 * s, z], [0.25 * s, 0.006 * s, 0.1 * s], "#f4f7fa", rot=rot)]


def pyramid(x, z, base, s=1.0, y=0.0):
    out, k = [], 0
    for r in range(base):
        n = base - r
        for j in range(n):
            out += bar(x + (j - (n - 1) / 2) * 0.33 * s, y + r * 0.1 * s, z, k, s); k += 1
    return out


def wall_of_bars(x, z, cols, rows, depth=1, y=0.0):
    out, k = [], 0
    for d in range(depth):
        for r in range(rows):
            for c in range(cols):
                out += bar(x + (c - (cols - 1) / 2) * 0.32, y + r * 0.1, z - d * 0.17, k); k += 1
    return out


# ---------------------------------------------------------------- Texas: an oil derrick, a fence, a cactus, the first bars
def derrick(x, z, h=5.2):
    out, n = [], 6
    seg = h / n
    for i in range(n):
        w = 0.75 - i * 0.11
        y0 = i * seg
        for sx in (-1, 1):
            for sz in (-1, 1):
                out.append(box([x + sx * w, y0 + seg / 2, z + sz * w], [0.08, seg, 0.08], "#3a2f2a"))
        for sz in (-1, 1):
            out.append(box([x, y0 + seg, z + sz * w], [2 * w + 0.08, 0.07, 0.07], "#3a2f2a"))
            out.append(box([x, y0 + seg / 2, z + sz * w], [2.2 * w, 0.05, 0.05], "#4a3c34", rot=[0, 0, (1 if i % 2 else -1) * 28]))
        for sx in (-1, 1):
            out.append(box([x + sx * w, y0 + seg, z], [0.07, 0.07, 2 * w + 0.08], "#3a2f2a"))
    out += [box([x, h + 0.12, z], [0.34, 0.24, 0.34], "#2a2220")]
    return out


def cactus(x, z, h=1.5):
    g = "#3f8f4f"
    return [cyl([x, h / 2, z], [0.13, h], g), ball([x, h, z], 0.13, g),
            cyl([x - 0.26, h * 0.55, z], [0.07, 0.3], g, rot=[0, 0, 90]), cyl([x - 0.41, h * 0.72, z], [0.07, 0.4], g), ball([x - 0.41, h * 0.72 + 0.2, z], 0.07, g),
            cyl([x + 0.26, h * 0.4, z], [0.07, 0.3], g, rot=[0, 0, 90]), cyl([x + 0.41, h * 0.55, z], [0.07, 0.36], g), ball([x + 0.41, h * 0.55 + 0.18, z], 0.07, g)]


def fence(x0, x1, z):
    out, n = [], int((x1 - x0) / 0.9) + 1
    for i in range(n):
        out.append(box([x0 + i * 0.9, 0.5, z], [0.09, 1.0, 0.09], "#7a5a3a"))
    out += [box([(x0 + x1) / 2, 0.82, z], [x1 - x0, 0.07, 0.05], "#8a6844"), box([(x0 + x1) / 2, 0.45, z], [x1 - x0, 0.07, 0.05], "#8a6844")]
    return out


SUN = [ball([3.2, 2.2, -14], 1.5, "#ffd27a", glow=1)]
GROUND = [box([0, 0.02, -2], [30, 0.04, 22], "#c9834f")]
RANCH = GROUND + SUN + derrick(-2.3, -3.6) + derrick(3.6, -7.5, 4.2) + fence(-6, 6, -2.2) + cactus(2.2, -1.5) + cactus(-3.6, -0.9, 1.1)
SUITX, STKX = -0.5, 0.55
YOU = {"id": "suit", "model": BIZ, "tall": 1.75, "at": [SUITX, 0, 0], "yaw": 0.14, "pose": "relax"}
BRO = {"id": "stonks", "model": STK, "tall": 1.6, "at": [STKX, 0, 0], "yaw": -0.14, "pose": "relax"}


def H(a): return dict(a, hidden=True)


def P(a, x, **kw):
    d = dict(a, at=[a["at"][0] + x, 0, a["at"][2]]); d.update(kw); return d


NOBODY = [H(YOU), H(BRO)]
FIRST = pyramid(0.03, 0.95, 3)
BIG = pyramid(0.03, 1.0, 7)
NOTES = [box([SUITX + 0.5 + i * 0.13, 0.03 + i * 0.002, 0.55 + (i % 3) * 0.12], [0.22, 0.004, 0.1], "#6fae7c", rot=[0, 20 * i, 0]) for i in range(7)]
NOTES += [box([SUITX + 0.36, 1.12, 0.3], [0.2, 0.09, 0.004], "#6fae7c", rot=[20, 10, 30]), box([SUITX - 0.3, 0.95, 0.35], [0.2, 0.09, 0.004], "#7fbe8c", rot=[-30, 40, -20]), box([SUITX + 0.3, 0.8, 0.4], [0.2, 0.09, 0.004], "#6fae7c", rot=[10, -30, 50])]
# the plan: a blueprint on an easel with one bar drawn on it
PX = STKX + 0.95
PLAN = [box([PX, 1.25, -0.1], [1.0, 0.75, 0.03], "#1f4fa8", glow=0.9), box([PX, 1.25, -0.08], [0.94, 0.69, 0.01], "#2a62c9", glow=0.9),
        box([PX, 1.25, -0.07], [0.42, 0.16, 0.01], "#ffffff", glow=1), box([PX, 1.25, -0.065], [0.38, 0.12, 0.01], "#2a62c9", glow=0.9),
        box([PX - 0.3, 0.45, -0.1], [0.05, 0.95, 0.05], "#7a5a3a", rot=[0, 0, 8]), box([PX + 0.3, 0.45, -0.1], [0.05, 0.95, 0.05], "#7a5a3a", rot=[0, 0, -8]),
        box([PX, 0.5, -0.4], [0.05, 1.0, 0.05], "#7a5a3a", rot=[-18, 0, 0])]

# ---------------------------------------------------------------- the crew: a dozen cowboys (pegs with hats and rifles)
CX = 12.0


def peg(x, z, hat=True, shirt="#3d5a80", h=1.0):
    out = [cyl([x, h / 2, z], [0.17, h], shirt), ball([x, h + 0.15, z], 0.16, "#e2b48c")]
    if hat:
        out += [cyl([x, h + 0.27, z], [0.3, 0.03], "#6b4423"), cyl([x, h + 0.36, z], [0.15, 0.17], "#7a4f2a"),
                cyl([x + 0.2, h * 0.75, z + 0.1], [0.02, 0.95], "#2b2b2b", rot=[0, 0, -12])]
    return out


SHIRTS = ["#3d5a80", "#8a3b2f", "#4f6b3a", "#7a5a8a", "#b0803a", "#2f5f6b"]
COWBOYS = [box([CX, 0.02, -2], [30, 0.04, 22], "#5a4636")]
for i in range(6):
    COWBOYS += peg(CX - 1.75 + i * 0.7, 0, shirt=SHIRTS[i]) + peg(CX - 1.4 + i * 0.7, -0.9, shirt=SHIRTS[(i + 3) % 6])
COWBOYS += fence(CX - 5, CX + 5, -2.4) + cactus(CX + 3.0, -1.6, 1.3)

# ---------------------------------------------------------------- the getaway: three jets on a runway, crates of bars
JX = 24.0


def jet(x, z, L=4.2, r=0.36):
    y = 0.75
    out = [cyl([x, y, z], [r, L], "#eef1f4", rot=[0, 0, 90]), cone([x + L / 2 + 0.4, y, z], [r, 0.8], "#eef1f4", rot=[0, 0, -90]),
           cone([x - L / 2 - 0.3, y + 0.05, z], [r * 0.9, 0.6], "#dfe4ea", rot=[0, 0, 90]),
           box([x - 0.1, y - 0.08, z], [0.95, 0.07, 4.0], "#cfd6de"), box([x - L / 2 + 0.15, y + 0.6, z], [0.7, 0.9, 0.06], "#c0392b", rot=[0, 0, 22]),
           box([x - L / 2 + 0.1, y + 0.1, z], [0.45, 0.05, 1.5], "#cfd6de"),
           box([x, y + 0.04, z + r - 0.01], [L * 0.8, 0.07, 0.02], "#3b6cf6"),
           cyl([x + 0.3, 0.2, z + 0.5], [0.12, 0.1], "#22252b", rot=[90, 0, 0]), cyl([x + 0.3, 0.2, z - 0.5], [0.12, 0.1], "#22252b", rot=[90, 0, 0]),
           cyl([x + 1.7, 0.2, z], [0.12, 0.1], "#22252b", rot=[90, 0, 0])]
    for k in (-1, 1):
        out.append(cyl([x + 0.1, y - 0.22, z + k * 1.1], [0.14, 0.5], "#9aa1ab", rot=[0, 0, 90]))
    return out


JETS = [box([JX, 0.02, -4], [40, 0.04, 26], "#4a4f5a")]
for i in range(9):
    JETS.append(box([JX - 8 + i * 2.2, 0.045, 2.4], [1.1, 0.01, 0.12], "#f4f1e4"))
JETS += jet(JX - 0.6, 0.6) + jet(JX + 0.6, -3.2) + jet(JX + 1.8, -7.0)
JETS += [box([JX - 1.6, 0.2, 2.9], [0.9, 0.4, 0.6], "#8a6844")] + wall_of_bars(JX - 1.6, 2.9, 2, 2, 2, y=0.4)
JETS += [box([JX + 0.2, 0.2, 3.3], [0.9, 0.4, 0.6], "#8a6844")] + wall_of_bars(JX + 0.2, 3.3, 2, 3, 2, y=0.4)

# ---------------------------------------------------------------- the inside man: an empty chair under a lamp
HX = 36.0


def chair(x, z, col="#6b4a2f"):
    out = [box([x, 0.46, z], [0.48, 0.06, 0.46], col), box([x, 0.82, z - 0.21], [0.48, 0.66, 0.05], col)]
    for sx in (-1, 1):
        for sz in (-1, 1):
            out.append(box([x + sx * 0.2, 0.22, z + sz * 0.19], [0.05, 0.44, 0.05], col))
    return out


def lamp_spot(x, z, col="#ffe9a8"):
    return [cyl([x, 0.012, z], [1.05, 0.02], col, glow=1), cyl([x, 3.3, z], [0.02, 1.6], "#22252b"),
            cone([x, 2.42, z], [0.3, 0.3], "#22252b"), ball([x, 2.3, z], 0.09, col, glow=1)]


CHAIR = chair(HX, 0) + lamp_spot(HX, 0) + [box([HX - 0.42, 0.37, 0.25], [0.3, 0.02, 0.3], "#f4f1ea", glow=0.7)]  # a name card nobody filled in
CHAIR_RED = chair(HX, 0) + lamp_spot(HX, 0, "#ff8a7a")

# ---------------------------------------------------------------- the vault in Switzerland
VX = -12.0


def vault(n_cols, n_rows, depth=1):
    out = [box([VX, 0.02, 0], [9, 0.04, 6], "#8f98a3"),
           cyl([VX - 1.5, 1.5, -2.36], [1.15, 0.16], "#aeb6c0", rot=[90, 0, 0]), cyl([VX - 1.5, 1.5, -2.27], [0.95, 0.06], "#8d96a1", rot=[90, 0, 0]),
           cyl([VX - 1.5, 1.5, -2.2], [0.2, 0.1], "#5d6670", rot=[90, 0, 0]),
           box([VX - 1.5, 1.5, -2.19], [1.3, 0.07, 0.05], "#5d6670"), box([VX - 1.5, 1.5, -2.19], [0.07, 1.3, 0.05], "#5d6670"),
           box([VX - 1.5, 1.5, -2.19], [1.3, 0.07, 0.05], "#5d6670", rot=[0, 0, 45]), box([VX - 1.5, 1.5, -2.19], [1.3, 0.07, 0.05], "#5d6670", rot=[0, 0, -45])]
    for i in range(4):
        out.append(cyl([VX - 2.55, 0.9 + i * 0.4, -2.3], [0.07, 0.14], "#5d6670", rot=[90, 0, 0]))
    out += [box([VX + 0.05, 0.03, -1.0], [3.4, 0.06, 0.6], "#5d6670")]
    out += wall_of_bars(VX + 0.05, -1.0, n_cols, n_rows, depth, y=0.06)
    return out


V1, V2, V3, V4 = vault(4, 2), vault(7, 6), vault(9, 12, 2), vault(10, 17, 2)
VYOU = P(YOU, VX, yaw=0.3)
VBRO = P(BRO, VX, yaw=-0.2)
POLISH = bar(VX + STKX, 1.08, 0.2, 2) + [box([VX + STKX + 0.05, 1.19, 0.21], [0.13, 0.02, 0.1], "#f6d34a")]
HELD = bar(VX + STKX, 1.08, 0.2, 2)

# ---------------------------------------------------------------- the exchange: one enormous rulebook on a lectern
RX = -24.0


def rulebook(x, z=0.0, y=1.1):
    return [box([x, y / 2, z], [0.7, y, 0.55], "#3a2f2a"), box([x, y + 0.03, z], [1.5, 0.06, 0.95], "#2a2220"),
            box([x, y + 0.16, z], [1.3, 0.2, 0.82], "#f1e9d2", rot=[-10, 0, 0]),
            box([x, y + 0.275, z + 0.02], [1.36, 0.04, 0.88], "#8e1b1b", rot=[-10, 0, 0]),
            box([x, y + 0.3, z + 0.03], [0.8, 0.012, 0.16], "#e2b93a", glow=0.9, rot=[-10, 0, 0]),
            box([x, y + 0.3, z + 0.27], [1.1, 0.012, 0.035], "#e2b93a", glow=0.9, rot=[-10, 0, 0]),
            box([x, y + 0.3, z - 0.22], [1.1, 0.012, 0.035], "#e2b93a", glow=0.9, rot=[-10, 0, 0]),
            cyl([x + 1.05, y + 0.13, z + 0.1], [0.07, 0.24], "#6b4a2f", rot=[0, 0, 90]), cyl([x + 1.05, y + 0.3, z + 0.1], [0.022, 0.4], "#8a6844", rot=[20, 0, 0]),
            cyl([x + 1.05, y + 0.02, z + 0.1], [0.16, 0.04], "#2a2220")]


BOARD = [box([RX, 2.2, -2.4], [5.2, 3.6, 0.1], "#141a24")]
for r in range(3):
    for c in range(8):
        BOARD.append(box([RX - 2.1 + c * 0.6, 2.6 - r * 0.42, -2.33], [0.42, 0.16, 0.02], "#ff5a4e" if (r * 3 + c) % 4 else "#ffc531", glow=0.8))
EXCH = [box([RX, 0.02, 0], [9, 0.04, 6], "#3a3f48")] + BOARD + rulebook(RX)
RYOU = P(YOU, RX - 0.5, yaw=0.5)
RBRO = P(BRO, RX + 0.45, yaw=-0.55)

# ---------------------------------------------------------------- the court: a bench and a jury box of twelve
KX = -36.0
COURT = [box([KX, 0.02, 0], [9, 0.04, 6], "#b08a5a"),
         box([KX - 1.5, 0.85, -1.2], [1.9, 1.7, 0.6], "#6b4a2f"), box([KX - 1.5, 1.73, -1.2], [2.1, 0.07, 0.75], "#4a321f"),
         cyl([KX - 1.5, 2.9, -2.33], [0.36, 0.05], "#e2b93a", rot=[90, 0, 0], glow=0.8),
         cyl([KX - 1.15, 1.83, -1.1], [0.07, 0.2], "#4a321f", rot=[0, 0, 90]), cyl([KX - 1.15, 1.9, -1.1], [0.02, 0.3], "#8a6844", rot=[25, 0, 0]),
         box([KX + 1.3, 0.3, 0.05], [3.2, 0.6, 0.1], "#6b4a2f"), box([KX + 1.3, 0.63, 0.05], [3.3, 0.06, 0.16], "#4a321f"),
         box([KX + 1.3, 0.2, -0.9], [3.2, 0.4, 0.8], "#7a5a3a")]
for i in range(6):
    COURT += peg(KX + 0.05 + i * 0.5, -0.35, hat=False, shirt=SHIRTS[i], h=0.95) + peg(KX + 0.05 + i * 0.5, -0.95, hat=False, shirt=SHIRTS[(i + 2) % 6], h=1.35)


def sc(anchor, beats, props, actions, cam_, mood, theme, actors, backdrop="wall", tags=None, sfx=None, stamp=None, long=False,
       transition="cut"):
    p = {"set": "studio", "mood": mood, "backdrop": backdrop, "props": props, "cam": cam_, "actions": actions, "actors": actors}
    if tags: p["tags"] = tags
    if stamp: p["stamp"] = stamp
    s = {"anchor": anchor, "component": "Actor3D", "transition": transition, "moving": True, "beats": beats, "theme": theme, "props": p}
    if sfx: s["sfx"] = sfx
    if long: s["long"] = True
    return s


HOOK = tag("$6 → $49", 92, y=1450, tone="warm")
scenes = [
    # 1 You and your brother are about to buy so much silver: the ranch at sunset, the first bars, the number
    sc(W(0), [W(0), W(3), W(7)], RANCH + FIRST, ["label:0", "suit:point+stonks:look:-20", "stonks:proud"], cam([0.5, 1.3, 6.0], [0.03, 0.8, 0], 34, push=0.5, dur=95),
       "pink", "dark", [YOU, BRO], backdrop="sky", tags=[HOOK]),
    # 2 the price goes from six dollars an ounce to almost fifty: the pile is now enormous
    sc(W(11), [W(11), W(15), W(20)], RANCH + BIG, ["label:0", "suit:genius", "suit:proud+stonks:cheer"], cam([0.03, 1.25, 5.6], [0.03, 0.75, 0.3], 36, push=0.7, dur=110),
       "pink", "dark", [YOU, BRO], backdrop="sky", tags=[HOOK], sfx=[{"name": "cash", "beat": 0, "gain": 0.25}], long=True),
    # 3 Texas. Your dad's an oilman.
    sc(W(22), [W(22), W(23), W(26)], RANCH, ["suit:wave", "cam", "suit:proud"], cam([-1.6, 1.2, 5.4], [-2.2, 2.2, -3.6], 44, push=0.35, dur=70),
       "pink", "dark", [P(YOU, -1.2, yaw=0.2), H(BRO)], backdrop="sky", transition="whip"),
    # 4 You don't trust paper money.
    sc(W(27), [W(27), W(30)], GROUND + SUN + fence(-6, 6, -2.2) + NOTES, ["suit:think", "suit:shrug"], cam([SUITX + 0.2, 1.42, 3.4], [SUITX, 1.1, 0], 28, push=0.2, dur=45),
       "pink", "dark", [YOU, H(BRO)], backdrop="sky"),
    # 5 [suit] Buy silver.
    sc(W(32), [W(32), W(33, at="end")], RANCH + FIRST, ["suit:point+suit:talk:1.0", "stonks:proud"], cam([0.2, 1.4, 5.7], [0.03, 1.0, 0], 32, push=0.2, dur=30),
       "pink", "dark", [YOU, BRO], backdrop="sky", sfx=[{"name": "ding", "beat": 0, "gain": 0.25}]),
    # 6 That's the plan: a blueprint with one bar on it
    sc(W(34), [W(34), W(36)], GROUND + SUN + PLAN, ["stonks:proud", "stonks:look:25"], cam([PX - 0.5, 1.35, 5.4], [PX - 0.5, 1.0, 0], 32, push=0.3, dur=35),
       "pink", "dark", [H(YOU), BRO], backdrop="sky", sfx=[{"name": "rimshot", "beat": 1, "offset": 0.3, "gain": 0.28}]),
    # 7 Every heist needs a crew: night falls
    sc(W(37), [W(37), W(39), W(41)], RANCH, ["suit:lean+stonks:lean", "suit:look:-25", "stonks:look:25"], cam([-0.4, 1.5, 6.2], [0.03, 0.95, 0], 34, push=0.3, dur=50),
       "night", "dark", [YOU, BRO], backdrop="sky", transition="whip", sfx=[{"name": "dun", "beat": 0, "gain": 0.22}]),
    # 8 The muscle: a dozen sharpshooting cowboys
    sc(W(42), [W(42), W(45), W(47)], COWBOYS, ["cam", "cam", "cam"], cam([CX - 3.4, 2.3, 7.2], [CX - 0.1, 0.5, -0.4], 40, push=0.6, dur=75),
       "pink", "dark", NOBODY, backdrop="sky"),
    # 9 The getaway: three jets, taking your silver to Switzerland
    sc(W(48), [W(48), W(50), W(54), W(56)], JETS, ["cam", "cam", "cam", "cam"], cam([JX - 4.5, 5.2, 12.5], [JX + 0.5, 0.0, -2.6], 40, push=1.0, dur=105),
       "teal", "light", NOBODY, backdrop="sky", transition="whip", sfx=[{"name": "whoosh", "gain": 0.3}], long=True),
    # 10 The inside man: you don't have one. (+pause) an empty chair
    sc(W(57), [W(57), W(60), W(63, at="end", plus=0.3)], CHAIR, ["cam", "cam", "cam"], cam([HX + 0.2, 1.7, 5.4], [HX, 0.45, 0], 30, push=0.6, dur=100),
       "night", "dark", NOBODY, transition="cut", sfx=[{"name": "crickets", "beat": 2, "gain": 0.3, "dur": 0.9}], long=True),
    # 11 The price climbs: the vault, a first shelf
    sc(W(64), [W(64), W(66)], V1, ["suit:genius", "stonks:look:20"], cam([VX + 0.4, 1.5, 6.0], [VX + 0.05, 0.9, 0], 34, push=0.3, dur=40),
       "blue", "dark", [VYOU, VBRO], transition="whip"),
    # 12 [suit] One more.
    sc(W(67), [W(67), W(68, at="end")], V2, ["suit:point+suit:talk:0.9", "suit:proud"], cam([VX + SUITX + 0.5, 1.5, 2.7], [VX + SUITX + 0.15, 1.42, 0], 30, push=0.15, dur=25),
       "blue", "dark", [VYOU, VBRO], sfx=[{"name": "cash", "beat": 0, "offset": 0.5, "gain": 0.25}]),
    # 13 [stonks] Nearly done: he is polishing one bar, in front of a wall of them
    sc(W(69), [W(69), W(70, at="end")], V3 + POLISH, ["stonks:beg+stonks:talk:0.8", "stonks:look:15"], cam([VX + STKX + 0.3, 1.3, 2.3], [VX + STKX + 0.1, 1.2, 0], 30, push=0.15, dur=25),
       "blue", "dark", [VYOU, VBRO]),
    # 14 [suit] One more. (+pause)
    sc(W(71), [W(71), W(72, at="end", plus=0.1), W(72, at="end", plus=0.7)], V4 + POLISH, ["suit:point+suit:talk:0.9+stonks:beg", "suit:proud", "cam"],
       cam([VX + 0.9, 1.9, 6.6], [VX + 0.05, 0.95, -0.3], 36, push=0.4, dur=55), "blue", "dark", [VYOU, VBRO],
       sfx=[{"name": "cash", "beat": 1, "gain": 0.25}]),
    # 15 Then the silver exchange adds one more rule: no new buyers.
    sc(W(73), [W(73), W(77), W(81), W(83, at="end")], EXCH, ["cam", "label:0", "stamp", "shake"], cam([RX + 0.6, 3.0, 4.2], [RX + 0.1, 1.0, 0], 32, push=0.6, dur=110),
       "doom", "dark", NOBODY, transition="whip", long=True,
       stamp={"text": "NO NEW BUYERS", "x": 540, "y": 1420, "size": 92, "tone": "alert", "rot": -5}, tags=[tag("THE RULEBOOK", 60, y=600)],
       sfx=[{"name": "slam", "beat": 0, "gain": 0.3}]),
    # 16 The price slides.
    sc(W(84), [W(84), W(86)], V4, ["mood:doom+suit:panic", "stonks:look:-30"], cam([VX - 0.5, 1.45, 5.2], [VX + 0.05, 0.95, 0], 34, push=0.3, dur=35),
       "blue", "dark", [VYOU, VBRO], sfx=[{"name": "trombone", "beat": 0, "offset": 0.2, "gain": 0.25}]),
    # 17 That's what an inside man is for: the chair again
    sc(W(87), [W(87), W(90), W(93)], CHAIR_RED, ["cam", "cam", "cam"], cam([HX - 0.5, 2.6, 3.0], [HX, 0.6, 0], 32, push=0.4, dur=60),
       "doom", "dark", NOBODY),
    # 18 March twenty-seventh, 1980: ten dollars eighty.
    sc(W(94), [W(94), W(96), W(97), W(99)], V4, ["label:0+suit:slump", "cam", "label:1", "stonks:think"], cam([VX + 0.05, 1.35, 6.0], [VX + 0.05, 0.9, 0], 32, push=0.4, dur=110),
       "doom", "dark", [VYOU, VBRO], long=True,
       tags=[tag("27 MAR 1980", 60, y=600), tag("$10.80", 112, y=1440, tone="alert")]),
    # 19 And you'd borrowed to buy: the phone rings
    sc(W(100), [W(100), W(102)], V4, ["suit:phone", "suit:look:-15"], cam([VX + SUITX + 0.35, 1.52, 2.3], [VX + SUITX, 1.45, 0], 28, push=0.15, dur=35),
       "doom", "dark", [VYOU, H(VBRO)]),
    # 20 [stonks] One more? (+pause)
    sc(W(105), [W(105), W(106, at="end", plus=0.15), W(106, at="end", plus=0.8)], V4 + HELD, ["stonks:beg+stonks:talk:0.7+suit:phone", "suit:facepalm", "cam"],
       cam([VX + 0.3, 1.4, 4.8], [VX + 0.05, 1.0, 0], 32, push=0.25, dur=50), "doom", "dark", [VYOU, VBRO],
       sfx=[{"name": "crickets", "beat": 1, "gain": 0.3, "dur": 0.9}]),
]
# 21 the receipt: the regulator's own history page
scenes.append({"anchor": W(107), "component": "Shot", "theme": "light", "transition": "zoom", "long": True,
               "beats": [W(107), W(110)],
               "props": {"src": "cftc.png", "chrome": "browser", "width": 980, "url": "cftc.gov/About/HistoryoftheCFTC",
                         "source": "US regulator (CFTC), History of the CFTC · cftc.gov",
                         "cam": [{"x": 0.5, "y": 0.45, "zoom": 1.0}, {"x": 0.5, "y": 0.5, "zoom": 1.05}],
                         "marks": [{"beat": 1, "kind": "underline", "x": 351, "y": 309, "w": 952, "h": 60}]}})
scenes += [
    # 22 A civil jury found they conspired to corner the market
    sc(W(114), [W(114), W(117), W(121)], COURT, ["label:0", "cam", "label:1+label:2"], cam([KX + 0.3, 2.2, 7.0], [KX + 0.6, 0.55, -0.5], 36, push=0.5, dur=95),
       "teal", "light", NOBODY, transition="whip", long=True,
       tags=[tag("CIVIL JURY, 1988", 54, y=600), tag("CORNER THE MARKET", 50, y=1380, tone="warm"), tag("= SET ITS PRICE", 50, y=1470)]),
    # 23 You can own the silver.
    sc(W(124), [W(124), W(126)], V4 + POLISH, ["stonks:beg+suit:proud", "suit:look:-20"], cam([VX + 0.7, 1.6, 5.6], [VX + 0.05, 0.95, 0], 34, push=0.3, dur=40),
       "blue", "dark", [VYOU, VBRO], transition="whip"),
    # 24 You can't own the rulebook. held
    sc(W(129), [W(129), W(131), W(133, at="end", plus=0.2)], EXCH, ["suit:lean+stonks:think", "suit:look:20+stonks:look:-20", "suit:shrug"],
       cam([RX, 2.2, 7.4], [RX, 0.85, 0], 34, push=-0.5, dur=140), "night", "dark", [RYOU, RBRO], long=True),
]

sb = {"slug": "the-silver-brothers", "format": "skit", "genre": "heist", "bit": "one-more", "topic_source": "plan",
      "theme": "dark", "tail": 1.7,
      "emphasis": ["so much silver", "six dollars", "almost fifty.", "an oilman.", "paper money.", "Buy silver.", "That's the plan.",
                   "a crew.", "sharpshooting cowboys.", "three jets,", "Switzerland.", "inside man:", "don't have one.", "One more.",
                   "Nearly done.", "one more rule:", "no new buyers.", "slides.", "inside man is for.", "ten dollars eighty.",
                   "borrowed", "One more?", "Bunker and Herbert Hunt.", "civil jury", "corner the market.", "own the silver.", "rulebook."],
      "scenes": scenes}
json.dump(sb, open(EP + "/storyboard.json", "w"), indent=1)
print(len(scenes), "scenes")
