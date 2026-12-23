"""S15, Chapter 3 (Kinetic and potential energy), sections 01 to 03 and the opening: the numbers of the text and the
drawing helpers of the figures s15-03-... of that part.

The energy-bar colours of the whole chapter are named here (COL_K and the rest, and BAR_COLORS), with a before and
after bar chart (bar_chart) that every bar chart of the chapter can use. A figure that uses them uses no accent
colour (the library does not let a figure mix the accent with the series colours). The colours follow the forces of
ph.FORCES: the store of the weight is blue as the weight, the store of a spring purple as the spring force, the
store of friction (thermal energy, Chapter 4) amber as friction; kinetic energy takes rose, the colour of drag,
which no figure of this chapter draws; the work of a force from outside is grey.

Run python3 _s15_03a.py on its own to print the numbers: the drawing part needs numpy and phb, and the numbers do
not. Every case of the text:

- FALL_*: the opening. A ball let go from rest, photographed every 0.1 s for 0.4 s: it has fallen y = g t^2 / 2,
  that is 0, 4.905, 19.62, 44.145 and 78.48 cm. Its kinetic energy at each image, m g y by the work of gravity, grows
  as the distance fallen, in the ratios 0 : 1 : 4 : 9 : 16.
- KV_*: K against v (sec:kpe-kinetic-energy) for a body of 2.0 kg: 1, 4, 9 and 16 J at 1, 2, 3 and 4 m/s.
- CAR_*: ex:kpe-car. A car of 1200 kg at 50 km/h = 13.888... m/s has K = 115 740.74 J, about 116 kJ.
- BALL_*: ex:kpe-ball. A ball of 0.50 kg falls 2.0 m from rest with no drag: gravity does m g h = 9.81 J, so K = 9.81 J
  and v = sqrt(2 K / m) = 6.2642 m/s, the same as sqrt(2 g h) of S14. From 4.0 m it lands at 8.8589 m/s, sqrt 2 times
  faster, not twice (the answer to the Predict of the opening).
- DBL_*: ex:kpe-double. The car of ex:kpe-car speeds up from 50 to 100 km/h: K grows 4 times, to 462 962.96 J, so the
  net work is 3 K_1 = 347 222.22 J, about 347 kJ.
- HC_*: the braking distances of the Highway Code (data/S14/highway-code-stopping): 6, 14, 24, 38, 55 and 75 m at 20 to
  70 mph. ex:kpe-hc-double: from 30 to 60 mph the speed doubles, so the braking distance grows 4 times: 14 m x 4 = 56 m,
  the code says 55 m. The curve of fig:kpe-braking is d = 14 m (v / 30 mph)^2, scaled from the 30 mph row.
- BRK_*: ex:kpe-brake-force. The car of ex:kpe-car at 48 km/h (the code's 30 mph) stops in 14 m: K = 106 666.67 J,
  so the net force (the braking force of the road) is K / d = 7619.05 N, about 7.62 kN, and a = 6.3492 m/s^2.
- SHELF_*: ex:kpe-shelf. A book of 2.0 kg goes from a table top 0.80 m above the floor to a shelf 2.00 m above the
  floor, a rise of 1.20 m. U_g with the zero at the floor, at the table top and at the shelf: table 15.696, 0 and
  -23.544 J; shelf 39.24, 23.544 and 0 J. The change is +23.544 J each time.
- HIKE_*: ex:kpe-hiker. A hiker of 60 kg climbs 300 m: Delta U_g = m g h = 176 580 J, about 177 kJ, and gravity does
  W_g = -176 580 J on her.
"""

import math

try:
    import numpy as np

    from phb.figlib import physics as ph
    from phb.figlib import style
except ImportError:  # python3 _s15_03a.py prints the numbers with no phb and no numpy
    np = ph = style = None

G = 9.81  # \const{g}, m/s^2

# ---- the energy-bar colours of the chapter (palette names) ----
COL_K = "series5"    # kinetic energy K, rose
COL_UG = "series1"   # gravitational potential energy U_g, blue as the weight
COL_US = "series4"   # elastic potential energy U_s, purple as the spring force
COL_W = "muted"      # the work W of a force from outside the system, grey
COL_ETH = "series2"  # thermal energy (Chapter 4), amber as friction
BAR_COLORS = {"K": COL_K, "Ug": COL_UG, "Us": COL_US, "W": COL_W, "Eth": COL_ETH}
BAR_NAMES = {"K": "K", "Ug": "U_g", "Us": "U_s", "W": "W", "Eth": r"E_\text{th}"}

# ---- the opening: a ball let go from rest, an image every 0.1 s ----
FALL_DT = 0.1
FALL_T = [i * FALL_DT for i in range(5)]
FALL_Y = [0.5 * G * t * t for t in FALL_T]           # m, fallen since the first image
assert [f"{100 * y:.3f}" for y in FALL_Y] == ["0.000", "4.905", "19.620", "44.145", "78.480"]
FALL_RATIO = [y / FALL_Y[1] for y in FALL_Y]          # K at each image over K at the second
assert [f"{r:.0f}" for r in FALL_RATIO] == ["0", "1", "4", "9", "16"]

# ---- K against v for a body of 2.0 kg ----
KV_M = 2.0
KV_V = [1.0, 2.0, 3.0, 4.0]
KV_K = [0.5 * KV_M * v * v for v in KV_V]
assert KV_K == [1.0, 4.0, 9.0, 16.0]

# ---- ex:kpe-car ----
CAR_M = 1200.0
CAR_KMH = 50.0
CAR_V = CAR_KMH / 3.6
CAR_K = 0.5 * CAR_M * CAR_V ** 2
assert f"{CAR_V:.3f}" == "13.889" and f"{CAR_K:.2f}" == "115740.74"
CAR_EST = 0.5 * 1000 * 14 ** 2                       # the estimate with 1000 kg and 14 m/s
assert CAR_EST == 98000

# ---- ex:kpe-ball ----
BALL_M = 0.50
BALL_H = 2.0
BALL_W = BALL_M * G * BALL_H                          # J, the work of gravity
BALL_V = math.sqrt(2 * BALL_W / BALL_M)
assert f"{BALL_W:.2f}" == "9.81" and f"{BALL_V:.4f}" == "6.2642"
assert abs(BALL_V - math.sqrt(2 * G * BALL_H)) < 1e-12
BALL_V4 = math.sqrt(2 * G * 2 * BALL_H)               # from twice the height
assert f"{BALL_V4:.4f}" == "8.8589" and f"{BALL_V4 / BALL_V:.4f}" == "1.4142"

# ---- ex:kpe-double ----
DBL_KMH = 100.0
DBL_V = DBL_KMH / 3.6
DBL_K = 0.5 * CAR_M * DBL_V ** 2
DBL_W = DBL_K - CAR_K
assert f"{DBL_V:.3f}" == "27.778" and f"{DBL_K:.2f}" == "462962.96" and f"{DBL_W:.2f}" == "347222.22"
assert abs(DBL_K / CAR_K - 4) < 1e-12 and abs(DBL_W / CAR_K - 3) < 1e-12

# ---- the Highway Code (data/S14/highway-code-stopping/extract/stopping.csv) ----
HC_MPH = [20, 30, 40, 50, 60, 70]
HC_KMH = [32, 48, 64, 80, 96, 112]                    # as the code prints them
HC_BRAKE = [6, 14, 24, 38, 55, 75]                    # m
MPH = 0.44704                                         # m/s in one mile per hour, exact
HC_V = [m * MPH for m in HC_MPH]
assert [f"{v:.2f}" for v in HC_V] == ["8.94", "13.41", "17.88", "22.35", "26.82", "31.29"]
HC_CURVE = [14 * (m / 30) ** 2 for m in HC_MPH]       # m, d = 14 m (v / 30 mph)^2
assert [f"{d:.2f}" for d in HC_CURVE] == ["6.22", "14.00", "24.89", "38.89", "56.00", "76.22"]
HC_DOUBLE = 14 * (60 / 30) ** 2
assert HC_DOUBLE == 56.0

# ---- ex:kpe-brake-force ----
BRK_KMH = 48.0
BRK_V = BRK_KMH / 3.6
BRK_K = 0.5 * CAR_M * BRK_V ** 2
BRK_D = 14.0
BRK_F = BRK_K / BRK_D
BRK_A = BRK_F / CAR_M
assert f"{BRK_V:.3f}" == "13.333" and f"{BRK_K:.2f}" == "106666.67"
assert f"{BRK_F:.2f}" == "7619.05" and f"{BRK_A:.4f}" == "6.3492"
assert abs(BRK_A - BRK_V ** 2 / (2 * BRK_D)) < 1e-12  # the same as v^2 = 2 a d of S14

# ---- ex:kpe-shelf ----
SHELF_M = 2.0
SHELF_TABLE = 0.80                                    # m above the floor
SHELF_TOP = 2.00                                      # m above the floor
SHELF_ZEROS = {"floor": 0.0, "table": SHELF_TABLE, "shelf": SHELF_TOP}
SHELF_U = {z: (SHELF_M * G * (SHELF_TABLE - h0), SHELF_M * G * (SHELF_TOP - h0)) for z, h0 in SHELF_ZEROS.items()}
assert {z: (f"{a:.3f}", f"{b:.3f}") for z, (a, b) in SHELF_U.items()} == {
    "floor": ("15.696", "39.240"), "table": ("0.000", "23.544"), "shelf": ("-23.544", "0.000")}
SHELF_DU = SHELF_M * G * (SHELF_TOP - SHELF_TABLE)
assert f"{SHELF_DU:.3f}" == "23.544" and all(abs(b - a - SHELF_DU) < 1e-12 for a, b in SHELF_U.values())

# ---- ex:kpe-hiker ----
HIKE_M = 60.0
HIKE_H = 300.0
HIKE_DU = HIKE_M * G * HIKE_H
assert f"{HIKE_DU:.2f}" == "176580.00"


# ---- the drawing helpers ----

def unit(t):
    """The unit vector at t degrees from the x axis."""
    return np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])


def open_arrow(c, p, q, color="ink", w=0.035, head=0.13):
    """A displacement or a velocity: an open arrow from p to q, a white shaft w wide each side and a head `head`
    long, outlined in thin ink (as in S14 and Chapter 2)."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / np.hypot(*d)
    n = np.array([-u[1], u[0]])
    b = q - head * u
    pts = [p + w * n, b + w * n, b + 2.6 * w * n, q, b - 2.6 * w * n, b - w * n, p - w * n]
    c.path([tuple(x) for x in pts], color=color, width=style.CTRL, closed=True, fill="white")


def bar_chart(c, p, before, after, work=None, scale=1.0, w=0.32, gap=0.12, sep=0.42, keys=("K", "Ug", "Us"),
              heads=("before", "after"), work_name="W", values=None, head_drop=0.5):
    """An energy bar chart with its base line at p: one bar for each store of `keys` before, then (if work is not
    None) a grey bar for the work of a force from outside, then the same stores after. before and after map a key of
    BAR_COLORS to its value (a missing key is 0); a value of 0 draws no bar but keeps its name. Each bar is
    scale * value high (down for a negative value) and w wide, gap apart in a group and sep between groups, with its
    name below the base line in the colour of the bar. The words of `heads` stand under the two groups, head_drop
    below the lowest bar or name, with a thin dashed grey line between the groups. values maps (group, key) to a
    label (math) set above a bar that rises, below one that falls; group is "before", "work" or "after". Gives back
    the centre of the top of each bar as {(group, key): (x, y)}, and the right end x under the key "right"."""
    x0, y0 = float(p[0]), float(p[1])
    groups = [("before", [(k, before.get(k, 0.0)) for k in keys])]
    if work is not None:
        groups.append(("work", [("W", work)]))
    groups.append(("after", [(k, after.get(k, 0.0)) for k in keys]))
    low = min([0.0] + [scale * v for _, items in groups for _, v in items])
    high = max([0.0] + [scale * v for _, items in groups for _, v in items])
    tops, mids, x = {}, {}, x0
    for gi, (g, items) in enumerate(groups):
        if gi:
            c.path([(x - sep / 2, y0 + high + 0.15), (x - sep / 2, y0 + low - head_drop + 0.1)],
                   color="muted", width=style.CONSTR, dash="dashed")
        xs = x
        for k, v in items:
            col = BAR_COLORS[k]
            if abs(v) > 1e-12:
                c.path([(x, y0), (x + w, y0), (x + w, y0 + scale * v), (x, y0 + scale * v)], color=col,
                       width=style.CTRL, closed=True, fill=f"{col}!35")
            name = work_name if k == "W" else BAR_NAMES[k]
            c.label((x + w / 2, y0 + min(0.0, scale * v)), name, pos="below", gap=2, color=col)
            tops[(g, k)] = (x + w / 2, y0 + scale * v)
            if values and (g, k) in values:
                c.label((x + w / 2, y0 + scale * v), values[(g, k)], pos="below" if v < -1e-12 else "above", gap=2)
            x += w + gap
        mids[g] = (xs + x - gap) / 2
        x += sep - gap
    right = x - sep + gap
    c.path([(x0 - gap, y0), (right, y0)], color="ink", width=style.AXIS)
    if heads:
        for g, words in zip(("before", "after"), heads, strict=True):
            c.text((mids[g], y0 + low - head_drop), words, pos="below")
    tops["right"] = right
    return tops


def car(c, x, y, s=1.0, fill="white"):
    """A small car seen from the side, facing right, its front at x and its wheels on the line y, s units long."""
    body = [(-1.0, 0.1), (0.0, 0.1), (0.0, 0.25), (-0.08, 0.3), (-0.3, 0.33), (-0.42, 0.5), (-0.78, 0.5),
            (-0.9, 0.33), (-1.0, 0.3)]
    c.path([(x + s * a, y + s * b) for a, b in body], color="ink", width=style.VECTOR, closed=True, fill=fill)
    win = [(-0.45, 0.35), (-0.58, 0.46), (-0.76, 0.46), (-0.84, 0.35)]
    c.path([(x + s * a, y + s * b) for a, b in win], color="ink", width=style.CTRL, closed=True, fill="muted!20")
    for wx in (-0.78, -0.22):
        c.circle((x + s * wx, y + s * 0.1), s * 0.1, color="ink", width=style.VECTOR, fill="white")


def metre_stick(c, x, top, length=1.0, w=0.1, step=0.1, every=2, side="left", scale=1.0):
    """A vertical metre stick w wide with its right edge at x, its zero at `top` and its marks going down, drawn
    scale units for each metre: a tick each `step` m and the number of every `every`-th tick on the `side` of it."""
    bot = top - scale * length
    c.path([(x - w, top), (x, top), (x, bot), (x - w, bot)], color="ink", width=style.CTRL, closed=True,
           fill="series2!12")
    n = round(length / step)
    for i in range(n + 1):
        y = top - scale * i * step
        big = i % every == 0
        c.path([(x - w, y), (x - w + (0.6 if big else 0.35) * w, y)], color="ink", width=style.CONSTR)
        if big:
            xs, pos = ((x - w, "left") if side == "left" else (x, "right"))
            c.label((xs, y), f"{i * step:g}", pos=pos, size="footnotesize", gap=2)


def person(c, p, h, arm=-60.0, back=None, lean=0.0, stride=0.13, color="ink"):
    """A stick person of height h with the feet about p, facing right, with the head on the neck (as in Chapter 2).
    arm is the angle of the front arm (degrees, 0 forward), back that of the other arm (None: it hangs back), lean
    moves the neck forward and stride sets the half gap of the feet. Gives back the front hand."""
    x, y = float(p[0]), float(p[1])
    hr = 0.11 * h
    hip, neck = np.array([x, y + 0.48 * h]), np.array([x + lean, y + 0.78 * h])
    c.circle(tuple(neck + (0.0, hr)), hr, color=color, width=style.VECTOR, fill="white")
    for q in (neck, (x - stride * h, y), (x + stride * h, y)):
        c.path([tuple(hip), tuple(q)], color=color, width=style.CURVE)
    sh = neck - (0.0, 0.05 * h)
    tip = sh + 0.32 * h * unit(arm)
    c.path([tuple(sh), tuple(tip)], color=color, width=style.CURVE)
    other = sh + (-0.12 * h, -0.26 * h) if back is None else sh + 0.32 * h * unit(back)
    c.path([tuple(sh), tuple(other)], color=color, width=style.CURVE)
    return tip


def book(c, x, y, w=0.3, h=0.08, dashed=False):
    """A closed book lying flat, w long and h thick, the middle of its bottom at (x, y); dashed=True draws a grey
    dashed outline (a place the book had)."""
    pts = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)]
    if dashed:
        c.path(pts, color="muted", width=style.CTRL, closed=True, dash="dashed")
    else:
        c.path(pts, color="ink", width=style.VECTOR, closed=True, fill="series1!30")


def table(c, x0, x1, top, foot=0.0, thick=0.05, fill="muted!35"):
    """A table seen from the side, its top surface at `top` and its feet on y = foot."""
    c.path([(x0, top - thick), (x1, top - thick), (x1, top), (x0, top)], color="ink", width=style.VECTOR,
           closed=True, fill=fill)
    lw = 0.04
    for xl in (x0 + 0.06, x1 - 0.06 - lw):
        c.path([(xl, foot), (xl + lw, foot), (xl + lw, top - thick), (xl, top - thick)], color="ink",
               width=style.CTRL, closed=True, fill=fill)


def shelf(c, x_wall, x1, top, thick=0.04, fill="muted!35"):
    """A shelf fixed to a wall at x_wall, reaching to x1 (x1 > x_wall), its top surface at `top`, with a bracket."""
    c.path([(x_wall, top - thick), (x1, top - thick), (x1, top), (x_wall, top)], color="ink", width=style.VECTOR,
           closed=True, fill=fill)
    d = 0.6 * (x1 - x_wall)
    c.path([(x_wall, top - thick - d), (x_wall + d, top - thick)], color="ink", width=style.CTRL)


if __name__ == "__main__":
    print("bar colours:", BAR_COLORS)
    print("opening, fallen (cm):", [round(100 * y, 3) for y in FALL_Y], "K ratios:", FALL_RATIO)
    print("K against v, 2.0 kg (J):", KV_K)
    print(f"car: v = {CAR_V:.6f} m/s, K = {CAR_K:.4f} J (estimate {CAR_EST} J)")
    print(f"ball: W_g = {BALL_W:.4f} J, v = {BALL_V:.6f} m/s; from 4.0 m v = {BALL_V4:.6f} m/s, ratio {BALL_V4 / BALL_V:.6f}")
    print(f"double: v = {DBL_V:.6f} m/s, K = {DBL_K:.4f} J, W_net = {DBL_W:.4f} J, K ratio {DBL_K / CAR_K:.6f}")
    print("Highway Code v (m/s):", [round(v, 4) for v in HC_V], "braking (m):", HC_BRAKE)
    print("curve 14 m (v/30 mph)^2 (m):", [round(d, 4) for d in HC_CURVE], "30 to 60 mph:", HC_DOUBLE, "m")
    print(f"brake force: v = {BRK_V:.6f} m/s, K = {BRK_K:.4f} J, F = {BRK_F:.4f} N, a = {BRK_A:.6f} m/s^2")
    print("shelf U_g (table, shelf) by zero (J):", {z: (round(a, 4), round(b, 4)) for z, (a, b) in SHELF_U.items()},
          f"change {SHELF_DU:.4f} J")
    print(f"hiker: Delta U_g = {HIKE_DU:.4f} J")
