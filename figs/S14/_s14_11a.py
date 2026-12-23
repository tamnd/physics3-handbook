"""S14, Chapter 11, sections index to 3 (part W1): the numbers of index.md, 01-drg-air-pushes, 02-drg-terminal and
03-drg-raindrops, and the drawing helpers of the figures s14-11-* of these sections. Run this file to print every number
that the text gives. g is \\const{g}, 9.81 m/s^2. All values are made up but close to real ones, except the raindrop
data of Gunn and Kinzer (data/M1/gunn-kinzer-1949).

CAR (ex:drg-car): b = 0.40 kg/m, about 1/2 C_D rho A of a family car (C_D 0.30, front area 2.2 m^2, air 1.20 kg/m^3
give 0.396). At 30 m/s the drag is 360 N; at 60 m/s it is 1440 N, four times more. At 100 km/h it is 309 N, close to
the 320 N of ex:inr-car.

CYCLIST (fig:drg-cyclist): b about 0.30 kg/m upright and 0.20 kg/m crouched; at 10 m/s the drag is 30 N and 20 N.

SHUTTLECOCK (02, the body of the whole section, fig:drg-fall-fbd, fig:drg-steps, fig:drg-vt-curve, ex:drg-three-steps,
moving figures drg-fall and drg-steps): m = 5.0 g, b = 1.0e-3 kg/m, so v_t = sqrt(m g / b) = 7.00 m/s. The table of
the step-by-step computation has a time step of 0.1 s; in each step the acceleration is taken as constant. The rows carry
full precision; the table prints v to 0.01 m/s, the forces to 0.01 mN and a to 0.01 m/s^2. At 0.6 s the steps of
0.1 s give 4.98 m/s, steps of 0.05 s give 4.89 m/s, and steps of 0.001 s give 4.81 m/s. At midway (fig:drg-fall-fbd) the
drag is half the weight, at v = v_t / sqrt(2) = 4.95 m/s.

SKYDIVER (ex:drg-skydiver, fig:drg-parachute, fig:drg-parachute-fbd, moving figure drg-parachute): m = 80 kg (with the
gear), b = 0.25 kg/m before the parachute opens, so v_t = 56.0 m/s (202 km/h). The parachute opens at t = 30 s; its b
grows evenly from 0.25 kg/m to 30 kg/m in 3.0 s while the canopy fills, then stays at 30 kg/m: the new terminal speed
is 5.11 m/s. For a short time the drag is several times the weight (7.6 times at most, 0.3 s after the opening starts).

RAINDROP (ex:drg-raindrop, fig:drg-raindrops): a ball of water of diameter d = 2.0 mm, density 1000 kg/m^3, mass
pi/6 rho d^3 = 4.19 mg, cross-section pi d^2 / 4 = 3.14 mm^2. For a small ball in air b is about 0.30 kg/m^3 times its
cross-section (1/2 C_D rho with C_D = 0.50 and rho = 1.20 kg/m^3; Volume M1, Chapter 4), so b = 9.42e-7 kg/m and
v_t = 6.60 m/s. Gunn and Kinzer measured 6.49 m/s: the model is 1.7 percent high. The model gives v_t in proportion
to sqrt(d); the curve of fig:drg-raindrops is this model.

STACKED CASES (ex:drg-stacked, the predict of index.md): the cases of W2 (_s14_11b.py): m = 0.50 g, b = 0.0050 kg/m;
one case 0.990 m/s, four cases 1.981 m/s, twice as fast.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import style

G = 9.81                 # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ 01: a car, a cyclist
CAR_B = 0.40             # kg/m
CAR_V = 30.0             # m/s
CAR_F = CAR_B * CAR_V ** 2
CAR_F2 = CAR_B * (2 * CAR_V) ** 2
CAR_F100 = CAR_B * (100 / 3.6) ** 2
CAR_CHECK = 0.5 * 0.30 * 1.20 * 2.2           # 1/2 C_D rho A of a family car
assert abs(CAR_CHECK - CAR_B) < 0.01
assert round(CAR_F) == 360 and round(CAR_F2) == 1440 and CAR_F2 == 4 * CAR_F

CYC_B = (0.30, 0.20)     # kg/m, upright and crouched
CYC_V = 10.0             # m/s
CYC_F = tuple(b * CYC_V ** 2 for b in CYC_B)

# ------------------------------------------------------------------------------------------------ 02: a shuttlecock
SH_M = 5.0e-3            # kg
SH_B = 1.0e-3            # kg/m
SH_DT = 0.1              # s, the time step of the table
SH_ROWS = 6              # rows of the table in the text
SH_W = SH_M * G          # N, the weight
SH_VT = math.sqrt(SH_M * G / SH_B)
SH_VMID = SH_VT / math.sqrt(2)                # the drag is half the weight
assert abs(SH_VT - 7.0036) < 1e-4


def step_rows(m=SH_M, b=SH_B, dt=SH_DT, n=SH_ROWS):
    """The table of the step-by-step computation of a fall from rest with the drag b v^2. Each row is a dict of the
    time t at the start of the step, the speed v at the start, the drag, the net force (down), the acceleration (taken
    as constant within the step) and the speed v1 at the end, all in full precision and SI units."""
    rows, v = [], 0.0
    for i in range(n):
        fd = b * v * v
        fn = m * G - fd
        a = fn / m
        v1 = v + a * dt
        rows.append(dict(t=i * dt, v=v, drag=fd, net=fn, a=a, v1=v1))
        v = v1
    return rows


def steps(m, b, dt, t_end, bfun=None):
    """A fall from rest with the drag b v^2, step by step: in each step the acceleration (m g - b v^2) / m is taken as
    constant. bfun(t), if given, is b at the time t (for the parachute). Gives back the arrays t and v."""
    n = int(round(t_end / dt))
    t = np.arange(n + 1) * dt
    v = np.zeros(n + 1)
    for i in range(n):
        bb = b if bfun is None else bfun(t[i])
        v[i + 1] = v[i] + (m * G - bb * v[i] ** 2) / m * dt
    return t, v


def speed_at(m, b, dt, t):
    """The speed at the time t of a fall from rest, step by step with the step dt."""
    return float(steps(m, b, dt, t)[1][-1])


ROWS = step_rows()
FINE_DT = 0.001          # s, the step of the fine curve
T_CMP = 0.6              # s, the time where the text compares the steps
V_CMP = {dt: speed_at(SH_M, SH_B, dt, T_CMP) for dt in (0.1, 0.05, FINE_DT)}
assert abs(V_CMP[0.1] - ROWS[-1]["v1"]) < 1e-9

# ------------------------------------------------------------------------------------------------ 02, 03: a skydiver
SKY_M = 80.0             # kg, with the gear
SKY_B = 0.25             # kg/m, before the parachute opens
SKY_VT = math.sqrt(SKY_M * G / SKY_B)
PARA_B = 30.0            # kg/m, the parachute open
PARA_VT = math.sqrt(SKY_M * G / PARA_B)
PARA_T0 = 30.0           # s, the parachute starts to open
PARA_FILL = 3.0          # s, the time in which the canopy fills
PARA_DT = 0.001          # s
PARA_END = 45.0          # s, the end of the graph


def para_b(t):
    """The drag factor of the skydiver at the time t: SKY_B before the opening, then growing evenly to PARA_B in
    PARA_FILL seconds."""
    if t <= PARA_T0:
        return SKY_B
    if t >= PARA_T0 + PARA_FILL:
        return PARA_B
    return SKY_B + (PARA_B - SKY_B) * (t - PARA_T0) / PARA_FILL


PARA_T, PARA_V = steps(SKY_M, SKY_B, PARA_DT, PARA_END, para_b)
_drag = np.array([para_b(t) for t in PARA_T]) * PARA_V ** 2
PARA_PEAK = float(_drag.max() / (SKY_M * G))                  # the largest drag, in weights
PARA_TPEAK = float(PARA_T[_drag.argmax()] - PARA_T0)
PARA_V_OPEN = float(np.interp(PARA_T0, PARA_T, PARA_V))       # the speed when the parachute starts to open
T99 = float(PARA_T[np.argmax(PARA_V >= 0.99 * SKY_VT)])        # 99 percent of v_t before the opening
PARA_VPEAK = float(PARA_V[_drag.argmax()])                   # the speed at the largest drag
PARA_BPEAK = para_b(PARA_T0 + PARA_TPEAK)                     # b at the largest drag
PARA_H = PARA_VT ** 2 / (2 * G)                               # m, the jump that lands at PARA_VT

# ------------------------------------------------------------------------------------------------ 03: raindrops
HERE = os.path.dirname(os.path.abspath(__file__))
GK_CSV = os.path.join(HERE, "..", "..", "data", "M1", "gunn-kinzer-1949", "extract", "raindrops.csv")
GK_REL = 0.007           # the relative uncertainty of the speeds (conditions.json)


def gunn_kinzer():
    """The 34 rows of Gunn and Kinzer: the diameters in mm and the terminal speeds in m/s."""
    with open(GK_CSV, newline="") as f:
        rows = list(csv.DictReader(f))
    return [float(r["d_mm"]) for r in rows], [float(r["v_t_m_s"]) for r in rows]


RHO_W = 1000.0           # kg/m^3, water
K_BALL = 0.5 * 0.50 * 1.20                    # kg/m^3, b of a small ball for each m^2 of cross-section
assert abs(K_BALL - 0.30) < 1e-12
D_EX = 2.0e-3            # m


def drop_vt(d):
    """The terminal speed of a ball of water of diameter d (m) with b = K_BALL times its cross-section."""
    m = RHO_W * math.pi / 6 * d ** 3
    b = K_BALL * math.pi * d ** 2 / 4
    return math.sqrt(m * G / b)


DROP_M = RHO_W * math.pi / 6 * D_EX ** 3
DROP_A = math.pi * D_EX ** 2 / 4
DROP_B = K_BALL * DROP_A
DROP_VT = math.sqrt(DROP_M * G / DROP_B)
_D, _V = gunn_kinzer()
GK_VT = dict(zip(_D, _V))
DROP_GK = GK_VT[2.0]
DROP_DIFF = DROP_VT / DROP_GK - 1

# ------------------------------------------------------------------------------------------------ 03: stacked cases
CASE_M = 0.50e-3         # kg, one case (M_CASE of _s14_11b)
CASE_B = 0.0050          # kg/m, one stack (B of _s14_11b)
CASE_VT = [math.sqrt(n * CASE_M * G / CASE_B) for n in (1, 2, 3, 4)]

# ------------------------------------------------------------------------------------------------ drawing helpers


def drop(c, p, r, flat=0.0, fill="muted!30"):
    """A raindrop with its middle at p and radius r. flat = 0 is a round ball; flat up to about 0.4 squashes it from
    below into the shape of a bun (a flat base and a round top), as large drops fall. Gives back the lowest point."""
    n = 72
    pts = []
    for k in range(n + 1):
        th = 2 * math.pi * k / n
        x, y = r * math.cos(th), r * math.sin(th)
        if y < 0:
            y *= 1 - 1.6 * flat
        y *= 1 - 0.3 * flat
        pts.append((p[0] + x * (1 + 0.15 * flat), p[1] + y))
    c.path(pts, color="ink", width=style.CTRL, closed=True, fill=fill)
    return (p[0], min(q[1] for q in pts))


def shuttle(c, p, s=1.0, fill="muted!30"):
    """A shuttlecock that falls cork first, with the middle of its cork at p and length about 0.8 s: a round cork at
    the bottom and a skirt of feathers that opens upward. Gives back the top middle of the skirt."""
    x, y = p
    r = 0.11 * s
    top, w0, w1, h = y + 0.75 * s, 0.1 * s, 0.3 * s, 0.68 * s
    c.path([(x - w0, y + 0.05 * s), (x - w1, top), (x + w1, top), (x + w0, y + 0.05 * s)], color="ink",
           width=style.CTRL, closed=True, fill="white")
    for k in range(1, 6):
        f = -1 + 2 * k / 6
        c.path([(x + f * w0, y + 0.05 * s), (x + f * w1, top)], color="muted", width=0.5)
    for f in (0.4, 0.75):
        yy = y + 0.05 * s + f * (h - 0.05 * s)
        ww = w0 + f * (w1 - w0)
        c.path([(x - ww, yy), (x + ww, yy)], color="muted", width=0.5)
    c.circle((x, y), r, color="ink", width=style.CTRL, fill=fill)
    return (x, top)


def case(c, p, w=0.5, h=0.16, n=1, fill="muted!30"):
    """A stack of n nested paper cupcake cases seen from the side, falling bottom first, with the middle of the bottom
    at p: a cup wider at the top than at the bottom, with pleats. Gives back the middle of the top rim."""
    x, y = p
    b0, b1 = 0.32 * w, 0.5 * w
    pts = [(x - b0, y), (x + b0, y), (x + b1, y + h), (x - b1, y + h)]
    c.path(pts, color="ink", width=style.CTRL, closed=True, fill=fill)
    for k in range(1, 8):
        f = -1 + 2 * k / 8
        c.path([(x + f * b0, y), (x + f * b1, y + h)], color="muted", width=0.5)
    for k in range(1, n):
        yy = y + h + 0.035 * k
        c.path([(x - b1 - 0.01 * k, yy), (x + b1 + 0.01 * k, yy)], color="ink", width=style.CTRL)
        c.path([(x - b1 - 0.01 * k, yy), (x - b1, y + h)], color="ink", width=style.CTRL)
        c.path([(x + b1 + 0.01 * k, yy), (x + b1, y + h)], color="ink", width=style.CTRL)
    return (x, y + h + 0.035 * (n - 1))


def skydiver(c, p, s=1.0, arms="out", color="ink"):
    """A skydiver seen from the side, lying flat on the belly with arms and legs spread, the middle of the body at p
    and length about 1.2 s. arms="up" draws the arms raised to the lines of a parachute (upright body). color is
    the colour of the lines: a light grey lets force arrows drawn over the body show."""
    x, y = p
    w = style.CURVE
    if arms == "out":
        c.circle((x - 0.5 * s, y), 0.09 * s, color=color, width=style.VECTOR, fill="white")
        c.path([(x - 0.41 * s, y), (x + 0.2 * s, y)], color=color, width=1.6 * w)
        c.path([(x - 0.3 * s, y), (x - 0.48 * s, y + 0.22 * s), (x - 0.62 * s, y + 0.3 * s)], color=color, width=w)
        c.path([(x + 0.2 * s, y), (x + 0.45 * s, y + 0.12 * s), (x + 0.65 * s, y + 0.28 * s)], color=color, width=w)
    else:
        c.circle((x, y + 0.42 * s), 0.09 * s, color=color, width=style.VECTOR, fill="white")
        c.path([(x, y + 0.33 * s), (x, y - 0.12 * s)], color=color, width=1.6 * w)
        for k in (-1, 1):
            c.path([(x, y - 0.12 * s), (x + 0.1 * k * s, y - 0.55 * s)], color=color, width=w)
            c.path([(x, y + 0.25 * s), (x + 0.16 * k * s, y + 0.5 * s)], color=color, width=w)


def canopy(c, p, half=0.6, h=0.3, hands=None):
    """A parachute canopy, a dome with the middle of its rim at p, half its width `half` and height h, and lines from
    the rim down to the points of `hands` (a list of two points), if given."""
    x, y = p
    n = 40
    dome = [(x + half * math.cos(math.pi * k / n), y + h * math.sin(math.pi * k / n)) for k in range(n + 1)]
    rim = [(x - half + 2 * half * k / n, y + 0.06 * math.sin(math.pi * k / n)) for k in range(n + 1)]
    c.path(dome + rim, color="ink", closed=True, fill="muted!35")
    if hands:
        for hx, hy in hands:
            s = 1 if hx >= x else -1
            for xx in (half, 0.35 * half):
                c.path([(x + s * xx, y), (hx, hy)], color="muted", width=0.5)


def cyclist(c, p, s=1.0, pose="upright"):
    """A cyclist on a racing bicycle seen from the side, facing right, with the middle under the bicycle at p and
    length about 1.2 s. pose "upright" sits up with straight arms on the top of the handlebars; "crouched" bends low
    with the back almost level and the hands on the low part of the bars. Gives back (front, top): the point at the
    front of the rider (head or chest) and the highest point of the rider."""
    x, y = p
    r = 0.24 * s
    back, front = (x - 0.38 * s, y + r), (x + 0.38 * s, y + r)
    for w in (back, front):
        c.circle(w, r, color="ink", width=style.CTRL)
    crank, seat, bar = (x - 0.02 * s, y + r), (x - 0.12 * s, y + 0.62 * s), (x + 0.28 * s, y + 0.62 * s)
    c.path([back, crank, bar, front], color="ink", width=1.4)
    c.path([back, seat, crank], color="ink", width=1.4)
    c.path([seat, bar], color="ink", width=1.4)
    hip = (x - 0.14 * s, y + 0.68 * s)
    if pose == "upright":
        shoulder, head, hand = (x - 0.02 * s, y + 1.12 * s), (x + 0.03 * s, y + 1.27 * s), (x + 0.3 * s, y + 0.7 * s)
    else:
        shoulder, head, hand = (x + 0.2 * s, y + 0.86 * s), (x + 0.33 * s, y + 0.93 * s), (x + 0.33 * s, y + 0.6 * s)
    knee = (x + 0.06 * s, y + 0.5 * s)
    c.path([crank, knee, hip], color="ink", width=2.6, smooth=False)
    c.path([hip, shoulder], color="ink", width=4.0)
    c.path([shoulder, hand], color="ink", width=2.0)
    c.circle(head, 0.08 * s, color="ink", width=style.CTRL, fill="muted!30")
    return (head[0] + 0.08 * s, head[1]), head[1] + 0.08 * s


if __name__ == "__main__":
    print(f"car: b {CAR_B} (1/2 C_D rho A {CAR_CHECK:.4f}); F(30) {CAR_F:.1f} N, F(60) {CAR_F2:.1f} N, "
          f"F(100 km/h) {CAR_F100:.1f} N")
    print(f"cyclist at {CYC_V} m/s: {CYC_F[0]:.1f} N upright, {CYC_F[1]:.1f} N crouched")
    print(f"shuttle: m {SH_M * 1e3} g, b {SH_B} kg/m, weight {SH_W * 1e3:.4f} mN, v_t {SH_VT:.4f} m/s, "
          f"mid {SH_VMID:.4f} m/s (drag {SH_B * SH_VMID ** 2 * 1e3:.4f} mN)")
    print(" t    v(start)  drag(mN)  net(mN)   a(m/s2)  v(end)")
    for r in step_rows(n=20):
        print(f" {r['t']:.1f}  {r['v']:.4f}  {r['drag'] * 1e3:8.4f}  {r['net'] * 1e3:8.4f}  {r['a']:.4f}  {r['v1']:.4f}")
    print(f"at {T_CMP} s:", ", ".join(f"dt {k}: {v:.4f}" for k, v in V_CMP.items()))
    print(f"skydiver: v_t {SKY_VT:.4f} m/s = {SKY_VT * 3.6:.1f} km/h; 99% after {T99:.2f} s; at opening "
          f"{PARA_V_OPEN:.4f} m/s")
    print(f"parachute: b {PARA_B}, v_t {PARA_VT:.4f} m/s; peak drag {PARA_PEAK:.2f} weights at {PARA_TPEAK:.3f} s; "
          f"v end {PARA_V[-1]:.4f}; v at t0+fill {np.interp(PARA_T0 + PARA_FILL, PARA_T, PARA_V):.3f}; "
          f"v at t0+6 {np.interp(PARA_T0 + 6, PARA_T, PARA_V):.3f}")
    print(f"at the peak: v {PARA_VPEAK:.3f} m/s, b {PARA_BPEAK:.3f} kg/m; landing like a jump from {PARA_H:.3f} m; "
          f"99 % after {T99:.2f} s")
    print(f"drop 2.0 mm: m {DROP_M * 1e6:.4f} mg, A {DROP_A * 1e6:.4f} mm^2, b {DROP_B:.4e} kg/m, v_t {DROP_VT:.4f} "
          f"m/s; GK {DROP_GK} ({DROP_DIFF * 100:+.2f} %)")
    for d in (0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 5.8):
        print(f"  d {d} mm: model {drop_vt(d * 1e-3):.3f}, GK {GK_VT[d]:.2f}")
    print("cases:", " ".join(f"{v:.4f}" for v in CASE_VT), f"ratio {CASE_VT[3] / CASE_VT[0]:.4f}")
    try:
        import _s14_11b as w2
        print("W2 agrees:", w2.M_CASE == CASE_M and w2.B == CASE_B)
    except ImportError:
        print("W2 helper not found")
