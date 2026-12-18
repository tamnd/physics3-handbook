"""M1, Chapter 5: the data, the models and the shared drawings of the figures of Momentum.

Each figure and the text use the numbers of this file, so that they agree. The asserts check the numbers that the
text prints.
"""

import math
import random

from phb.figlib import style, tint

G = 9.81  # m/s^2, the value of g in the worked examples and the drawn models

# ---------------------------------------------------------------------------------------------- the two toy cars
# The opening and the lab: car A (0.152 kg) runs at 0.80 m/s into car B (0.148 kg) at rest; clay makes them stick.
# The record is a model record: positions at 240 frames per second with a tracking error of 1 mm, and a small
# rolling friction (0.02 m/s^2). Velocities come from a straight-line fit over 12 frames (0.05 s); the fit gives an
# uncertainty of 0.020 m/s. The masses come from a kitchen scale with an uncertainty of 1 g.
CAR_MA, CAR_MB, CAR_SM = 0.152, 0.148, 0.001
CAR_V0, CAR_TC, CAR_AF = 0.80, 0.30, 0.02
FPS, SX = 240, 0.001
WIN = 12


def fit_sigma(n=WIN, dt=1 / FPS, sx=SX):
    """The standard uncertainty of the slope of a line fit to n points spaced dt with errors sx."""
    stt = n * (n * n - 1) / 12 * dt * dt
    return sx / math.sqrt(stt)


CAR_SV = fit_sigma()
assert abs(CAR_SV - 0.0201) < 0.0005


def car_true_v(t):
    """The model velocities of A and B at time t (s)."""
    if t < CAR_TC:
        return CAR_V0 - CAR_AF * t, 0.0
    v1 = CAR_MA * (CAR_V0 - CAR_AF * CAR_TC) / (CAR_MA + CAR_MB)
    v = v1 - CAR_AF * (t - CAR_TC)
    return v, v


def car_record(seed=5):
    """The windows of 0.05 s (12 frames) and the measured velocities: a list of (t, vA, vB). The window that holds
    the collision is left out."""
    rng = random.Random(seed)
    out = []
    for k in range(12):
        t = 0.025 + 0.05 * k
        if abs(t - CAR_TC) < 0.026:
            continue
        va, vb = car_true_v(t)
        out.append((t, va + rng.gauss(0, CAR_SV), vb + rng.gauss(0, CAR_SV)))
    return out


def p_and_sigma(m, v):
    """The momentum m v and its standard uncertainty from the mass and the velocity."""
    return m * v, math.hypot(m * CAR_SV, v * CAR_SM)


V_AFTER = CAR_MA * CAR_V0 / (CAR_MA + CAR_MB)
assert abs(V_AFTER - 0.405) < 0.001 and abs(CAR_MA * CAR_V0 - 0.1216) < 1e-9

# ---------------------------------------------------------------------------------------------- the kick
# A ball of 0.43 kg goes from rest to 25 m/s in 8 ms. The model force is a half sine with the same impulse.
BALL_M, BALL_V, KICK_T = 0.43, 25.0, 0.008
KICK_J = BALL_M * BALL_V
KICK_F = KICK_J / KICK_T
KICK_FMAX = math.pi * KICK_J / (2 * KICK_T)
assert abs(KICK_J - 10.75) < 1e-9 and abs(KICK_F - 1343.75) < 1e-9 and abs(KICK_FMAX - 2110.8) < 0.1

KICK_DT, KICK_SF = 0.0005, 60.0  # the sample step of the force sensor (s) and its noise (N)


def kick_force(t):
    return KICK_FMAX * math.sin(math.pi * t / KICK_T) if 0 <= t <= KICK_T else 0.0


def kick_record(seed=3):
    """The sampled force record of the kick: a list of (t, F) every 0.5 ms from 0 to 8 ms."""
    rng = random.Random(seed)
    n = round(KICK_T / KICK_DT)
    pts = []
    for i in range(n + 1):
        t = i * KICK_DT
        f = kick_force(t) + (rng.gauss(0, KICK_SF) if 0 < i < n else 0.0)
        pts.append((t, f))
    return pts


def trapezoid(pts):
    return sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(pts, pts[1:]))


KICK_JM = trapezoid(kick_record())
KICK_SJ = KICK_DT * KICK_SF * math.sqrt(round(KICK_T / KICK_DT) - 1)
assert abs(KICK_JM - KICK_J) < 2 * KICK_SJ and abs(KICK_SJ - 0.116) < 0.001

# ---------------------------------------------------------------------------------------------- the crash
# A person of 75 kg in a car at 50 km/h; the seat belt stops the body in 0.10 s (model pulse, a half sine).
CRASH_M, CRASH_V, CRASH_T = 75.0, 50 / 3.6, 0.10
CRASH_J = CRASH_M * CRASH_V
assert abs(CRASH_J - 1041.7) < 0.1
# The head of 5 kg at 50 km/h: stopped by the steering wheel in 6 ms, or by an airbag in 60 ms.
HEAD_M, HEAD_T1, HEAD_T2 = 5.0, 0.006, 0.060
HEAD_J = HEAD_M * CRASH_V
assert abs(HEAD_J / HEAD_T1 - 11574) < 1 and abs(HEAD_J / HEAD_T2 - 1157.4) < 0.1


def half_sine(J, tau):
    """The half sine pulse of impulse J and length tau: F(t) = (pi J / 2 tau) sin(pi t / tau)."""
    fm = math.pi * J / (2 * tau)
    return lambda t: fm * math.sin(math.pi * t / tau) if 0 <= t <= tau else 0.0


# ---------------------------------------------------------------------------------------------- the bat
# A ball of 0.145 kg comes in at 40 m/s and leaves at 45 m/s, 30 degrees above the line back to the pitcher.
BAT_M, BAT_V1, BAT_V2, BAT_A = 0.145, 40.0, 45.0, 30.0
BAT_P1 = (-BAT_M * BAT_V1, 0.0)
BAT_P2 = (BAT_M * BAT_V2 * math.cos(math.radians(BAT_A)), BAT_M * BAT_V2 * math.sin(math.radians(BAT_A)))
BAT_J = (BAT_P2[0] - BAT_P1[0], BAT_P2[1] - BAT_P1[1])
assert abs(math.hypot(*BAT_J) - 11.907) < 0.001

# ---------------------------------------------------------------------------------------------- recoil
RIFLE_M, BULLET_M, BULLET_V = 4.0, 0.010, 800.0
RIFLE_V = BULLET_M * BULLET_V / RIFLE_M
assert abs(RIFLE_V - 2.0) < 1e-12
ICE_M, ICE_MB, ICE_VB = 60.0, 5.0, 8.0
ICE_V = ICE_MB * ICE_VB / ICE_M
assert abs(ICE_V - 0.6667) < 0.0001

# ---------------------------------------------------------------------------------------------- centre of mass
MOON_D = 384400.0      # km, the semi-major axis of the orbit of the Moon (NSSDCA Moon fact sheet, williams2024)
MOON_RATIO = 1.23000371e-2  # the mass of the Moon over the mass of the Earth (IAU, pitjeva2009)
RE_MEAN = 6371.0       # km, the mean radius of the Earth (NSSDCA Earth fact sheet, volumetric mean radius)
EM_R = MOON_D * MOON_RATIO / (1 + MOON_RATIO)
assert abs(EM_R - 4670.6) < 0.1

# The shell: fired at 40 m/s at 60 degrees, it bursts at the top into two equal halves; one half falls from rest.
SHELL_V, SHELL_A = 40.0, 60.0


def shell_parts():
    """The top of the path, the range R and the landing points of the two halves."""
    vx = SHELL_V * math.cos(math.radians(SHELL_A))
    vy = SHELL_V * math.sin(math.radians(SHELL_A))
    t_top = vy / G
    R = 2 * vx * t_top
    return vx, vy, t_top, R


_vx, _vy, _tt, SHELL_R = shell_parts()
assert abs(SHELL_R - 141.2) < 0.1

# ---------------------------------------------------------------------------------------------- the lab
# A model record of five runs of the lab, made as the record of the opening: the velocities come from fits of
# 12 frames, with the uncertainty LAB_SV, and the masses from a kitchen scale, with LAB_SM. In the runs that stick,
# one fit gives the common velocity after. Columns: kind, mA (kg), mB (kg), vA, vB before, vA, vB after (m/s).
LAB_SV, LAB_SM = 0.020, 0.001
LAB_RUNS = [
    ("stick", 0.152, 0.148, 0.65, 0.03, 0.32, 0.32),
    ("stick", 0.152, 0.148, 0.78, -0.02, 0.41, 0.41),
    ("stick", 0.152, 0.248, 0.93, -0.03, 0.36, 0.36),
    ("bounce", 0.152, 0.148, 0.70, 0.01, 0.09, 0.60),
    ("bounce", 0.152, 0.248, 0.90, -0.03, -0.04, 0.59),
]


def lab_p(run):
    """The total momentum before and after one run, and their standard uncertainties."""
    kind, ma, mb, a0, b0, a1, b1 = run
    pb = ma * a0 + mb * b0
    sb = math.sqrt((ma * LAB_SV) ** 2 + (a0 * LAB_SM) ** 2 + (mb * LAB_SV) ** 2 + (b0 * LAB_SM) ** 2)
    pa = ma * a1 + mb * b1
    if kind == "stick":
        sa = math.sqrt(((ma + mb) * LAB_SV) ** 2 + 2 * (a1 * LAB_SM) ** 2)
    else:
        sa = math.sqrt((ma * LAB_SV) ** 2 + (a1 * LAB_SM) ** 2 + (mb * LAB_SV) ** 2 + (b1 * LAB_SM) ** 2)
    return pb, sb, pa, sa


LAB_TABLE = [(0.103, 0.004, 0.096, 0.006), (0.116, 0.004, 0.123, 0.006), (0.134, 0.006, 0.144, 0.008),
             (0.108, 0.004, 0.102, 0.004), (0.129, 0.006, 0.140, 0.006)]
for _run, _row in zip(LAB_RUNS, LAB_TABLE):
    assert all(abs(a - b) < 0.0006 for a, b in zip(lab_p(_run), _row))
    _pb, _sb, _pa, _sa = lab_p(_run)
    assert abs(_pa - _pb) < 1.5 * math.hypot(_sa, _sb)

# ---------------------------------------------------------------------------------------------- changing mass
# Sand falls at 20 kg/s onto a belt that runs at 1.5 m/s. The motor pushes with mu v; half its power warms the sand.
SAND_MU, SAND_V = 20.0, 1.5
SAND_F = SAND_MU * SAND_V
assert abs(SAND_F - 30.0) < 1e-12 and abs(SAND_F * SAND_V - 45.0) < 1e-12
assert abs(0.5 * SAND_MU * SAND_V ** 2 - 22.5) < 1e-12
# Rain falls into an open cart of 2.0 kg that rolls at 0.50 m/s; the cart gains 10 g of water each second.
RAIN_M0, RAIN_V0, RAIN_MU = 2.0, 0.50, 0.010


def rain_v(t):
    """The speed of the rain cart at time t: m v = m0 v0, since the rain brings no horizontal momentum."""
    return RAIN_M0 * RAIN_V0 / (RAIN_M0 + RAIN_MU * t)


assert abs(rain_v(200.0) - 0.25) < 1e-12

# ---------------------------------------------------------------------------------------------- rockets
U_EX = 2.6  # km/s, the exhaust speed of a kerosene and oxygen engine at sea level (F-1: 2594 N s/kg, msfc1969)
DV4 = U_EX * math.log(4)
assert abs(DV4 - 3.604) < 0.001


def staged_dv(u, x, n, eps=0.1):
    """The final speed of n equal stages: x is the start mass over the payload, eps the share of structure in
    each stage. Each stage multiplies the mass of the stack by k = x**(1/n) and burns to the ratio r."""
    k = x ** (1.0 / n)
    r = 1.0 / (eps + (1 - eps) / k)
    return n * u * math.log(r)


assert abs(staged_dv(U_EX, 100, 1) - 5.763) < 0.001
assert abs(staged_dv(U_EX, 100, 2) - 8.636) < 0.001
assert abs(staged_dv(U_EX, 100, 3) - 9.551) < 0.001

# One stage against two: a payload of 1.0 t on 20 t of rocket, a tenth of each stage is structure.
# One stage: 21 t -> 3 t. Two stages of 15 t and 5 t: 21 t -> 7.5 t, drop 1.5 t, 6 t -> 1.5 t.
STAGE1 = U_EX * math.log(21 / 3)
STAGE2 = U_EX * (math.log(21 / 7.5) + math.log(6 / 1.5))
assert abs(STAGE1 - 5.059) < 0.001 and abs(STAGE2 - 6.281) < 0.001

# The first stage (S-IC) of AS-506, Apollo 11, from the flight evaluation report (msfc1969).
# Range time (s), total vehicle mass (kg, Table 20-1), space-fixed speed (m/s, Table 4-2) and its nominal value.
# The speed at liftoff is the speed of the pad in the rotation of the Earth (latitude 28.6 degrees).
AS_EVENTS = [
    ("liftoff", 0.3, 2899008.0, None, None),
    ("CECO", 135.2, 1110189.0, 1979.0, 1989.8),
    ("OECO", 161.6, 827292.0, 2764.1, 2755.6),
]
AS_V0 = 2 * math.pi * 6378.137e3 / 86164.1 * math.cos(math.radians(28.6))
assert abs(AS_V0 - 408.4) < 0.1
# Table 5-1: the five F-1 engines reduced to standard sea-level conditions, reconstructed from the flight
# (data/M1/saturn-v-as506/extract/engines.csv). The means of the five engines:
AS_ISP = (2599 + 2598 + 2596 + 2595 + 2584) / 5        # N s/kg, the specific impulse, 2594.4
AS_F1 = (6740 + 6674 + 6725 + 6783 + 6674) / 5 * 1e3   # N, the thrust of one engine, 6719.2 kN
AS_RATE = (2594 + 2569 + 2590 + 2613 + 2582) / 5       # kg/s, the flowrate of one engine, 2589.6
assert abs(AS_ISP - 2594.4) < 1e-9 and abs(AS_F1 / AS_ISP - AS_RATE) < 1 and abs(5 * AS_F1 - 33.6e6) < 0.01e6
AS_FIRST_MOTION = 10.47  # m/s^2, the total inertial acceleration at first motion (Table 4-1)
assert abs(AS_FIRST_MOTION * 2899008.0 - 30.35e6) < 0.01e6
AS_BURN1 = (AS_EVENTS[0][2] - AS_EVENTS[1][2]) / (AS_EVENTS[1][1] - AS_EVENTS[0][1])
AS_BURN2 = (AS_EVENTS[1][2] - AS_EVENTS[2][2]) / (AS_EVENTS[2][1] - AS_EVENTS[1][1])
assert abs(AS_BURN1 - 13260) < 1 and abs(AS_BURN2 - 10716) < 1


def as_mass(t):
    """The model mass of AS-506 at range time t: straight lines between the three events of the table."""
    (_, t0, m0, _, _), (_, t1, m1, _, _), (_, t2, m2, _, _) = AS_EVENTS
    if t <= t1:
        return m0 - AS_BURN1 * (t - t0)
    return m1 - AS_BURN2 * (t - t1)


def as_ideal(t, u=AS_ISP):
    """The speed of the rocket equation with no gravity and no drag, from the speed of the pad."""
    return AS_V0 + u * math.log(AS_EVENTS[0][2] / as_mass(t))


AS_IDEAL_CECO, AS_IDEAL_OECO = as_ideal(135.2), as_ideal(161.6)
assert abs(AS_IDEAL_CECO - 2898.6) < 0.1 and abs(AS_IDEAL_OECO - 3661.6) < 0.1
assert abs(math.log(AS_EVENTS[0][2] / AS_EVENTS[2][2]) - 1.2540) < 0.0001
assert abs(AS_IDEAL_OECO - 2764.1 - 897.5) < 0.1

# The velocity at the outboard cutoff as a vector (Table 4-2: path angle 19.114 deg, heading 75.439 deg from north),
# against the velocity of the pad, east. The size of the change of velocity is a little more than the growth of the
# speed, and the loss counted with vectors is 0.86 km/s in place of 0.90 km/s.
_g, _h = math.radians(19.114), math.radians(75.439)
_e, _n, _u = 2764.1 * math.cos(_g) * math.sin(_h), 2764.1 * math.cos(_g) * math.cos(_h), 2764.1 * math.sin(_g)
AS_DV_VEC = math.sqrt((_e - AS_V0) ** 2 + _n ** 2 + _u ** 2)
assert abs(AS_DV_VEC - 2396) < 1 and abs(AS_IDEAL_OECO - AS_V0 - AS_DV_VEC - 857) < 1

# ---------------------------------------------------------------------------------------------- jets
JET_MU, JET_V = 2.0, 10.0
assert abs(JET_MU * JET_V - 20.0) < 1e-12
# A fire hose: 1000 litres a minute leave the nozzle at 30 m/s.
HOSE_MU, HOSE_V = 1000 / 60, 30.0
assert abs(HOSE_MU * HOSE_V - 500.0) < 1e-9

# ---------------------------------------------------------------------------------------------- drawings


def errbar(c, p, q, color="ink", cap=2.0):
    """An error bar from p to q (points of the drawing), with caps of cap points."""
    c.segment(p, q, color=color, width=style.CTRL)
    d = (q[0] - p[0], q[1] - p[1])
    across = (1, 0) if abs(d[1]) >= abs(d[0]) else (0, 1)
    c.tick(p, across, length=cap, color=color)
    c.tick(q, across, length=cap, color=color)


def num(v, nd=3):
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Frame:
    """A graph box on a canvas of equal aspect: the data range xr x yr is drawn in the box (x0, y0, x1, y1) of the
    drawing, so that the ticks and the arrows keep their shape whatever the units of the data."""

    def __init__(self, c, xr, yr, box):
        self.c, self.xr, self.yr, self.box = c, xr, yr, box
        self.kx = (box[2] - box[0]) / (xr[1] - xr[0])
        self.ky = (box[3] - box[1]) / (yr[1] - yr[0])

    def __call__(self, x, y):
        return (self.box[0] + (x - self.xr[0]) * self.kx, self.box[1] + (y - self.yr[0]) * self.ky)

    def pts(self, xs, ys):
        return [self(x, y) for x, y in zip(xs, ys)]

    def fn(self, f, x0, x1, n=200):
        return [self(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]

    def axes(self, xlabel="t\\,(\\mathrm{s})", ylabel="", xticks=(), yticks=(), xticklabels=None,
             yticklabels=None, grid=True, xat=0.0, yat=None, over=0.4, ticksize="footnotesize", xlabelpos="right",
             ylabelpos="right"):
        c = self.c
        yat = self.xr[0] if yat is None else yat
        x0, x1 = self.xr
        y0, y1 = self.yr
        if grid:
            for x in xticks:
                c.path([self(x, y0), self(x, y1)], color="light", width=style.GRID, layer=0)
            for y in yticks:
                c.path([self(x0, y), self(x1, y)], color="light", width=style.GRID, layer=0)
        a, b = self(x0, xat), self(x1, xat)
        c.path([a, (b[0] + over, b[1])], color="ink", width=style.AXIS, arrow="->", layer=0)
        a, b = self(yat, y0), self(yat, y1)
        c.path([a, (b[0], b[1] + over)], color="ink", width=style.AXIS, arrow="->", layer=0)
        if xlabel:
            p = self(x1, xat)
            c.label((p[0] + over, p[1]), xlabel, pos=xlabelpos, gap=2)
        if ylabel:
            p = self(yat, y1)
            c.label((p[0], p[1] + over), ylabel, pos=ylabelpos, gap=3)
        for i, x in enumerate(xticks):
            p = self(x, xat)
            c.tick(p, (0, 1))
            lab = xticklabels[i] if xticklabels else num(x)
            if lab != "":
                c.label(p, lab, pos="below", size=ticksize, gap=2.6)
        for i, y in enumerate(yticks):
            p = self(yat, y)
            c.tick(p, (1, 0))
            lab = yticklabels[i] if yticklabels else num(y)
            if lab != "":
                c.label(p, lab, pos="left", size=ticksize, gap=2.6)

    def errbar(self, x, y, sy=0.0, sx=0.0, color="ink", cap=2.0):
        if sy:
            errbar(self.c, self(x, y - sy), self(x, y + sy), color=color, cap=cap)
        if sx:
            errbar(self.c, self(x - sx, y), self(x + sx, y), color=color, cap=cap)


def cart(c, x, y, w=1.6, h=0.55, color="accent", k=0.75, label=None):
    """A toy car seen from the side: the body from (x, y + wheel) with width w and height h, and two wheels."""
    r = 0.16 * w / 1.6
    c.rounded_rect(x, y + r, x + w, y + r + h, 0.12, color=color, width=style.VECTOR, fill=tint(color, k))
    for wx in (x + 0.25 * w, x + 0.75 * w):
        c.circle((wx, y + r), r, color="ink", width=style.CTRL, fill=tint("ink", 0.55))
    if label:
        c.label((x + w / 2, y + r + h / 2), label, pos="center")


def ball(c, p, r, color="accent", k=0.6, label=None):
    c.circle(p, r, color=color, width=style.VECTOR, fill=tint(color, k))
    if label:
        c.label(p, label, pos="center")


def ground(c, x0, x1, y=0.0, hatch=0.25):
    """A floor line with short hatch marks under it."""
    c.segment((x0, y), (x1, y), color="ink", width=style.AXIS)
    n = int((x1 - x0) / hatch)
    for i in range(n):
        a = x0 + (i + 0.5) * hatch
        c.segment((a, y), (a - 0.12, y - 0.12), color="muted", width=style.CONSTR)


def person(c, x, y, h=2.0, color="ink", arm=None, lean=0.0):
    """A stick person with the feet at (x, y) and height h. arm is the angle in degrees of the arms (0 is
    forward, to the right); lean moves the head forward."""
    head_r = 0.11 * h
    hip = (x, y + 0.48 * h)
    neck = (x + lean, y + 0.78 * h)
    c.circle((neck[0], neck[1] + head_r + 0.02 * h), head_r, color=color, width=style.VECTOR, fill="white")
    c.segment(hip, neck, color=color, width=style.CURVE)
    c.segment(hip, (x - 0.13 * h, y), color=color, width=style.CURVE)
    c.segment(hip, (x + 0.13 * h, y), color=color, width=style.CURVE)
    sh = (neck[0], neck[1] - 0.05 * h)
    a = math.radians(0 if arm is None else arm)
    hand = (sh[0] + 0.32 * h * math.cos(a), sh[1] + 0.32 * h * math.sin(a))
    c.segment(sh, hand, color=color, width=style.CURVE)
    c.segment(sh, (sh[0] - 0.12 * h, sh[1] - 0.26 * h), color=color, width=style.CURVE)
    return hand


def skateboard(c, x, y, w=1.0, color="ink"):
    """A board of width w centred at x, with its wheels on the floor y."""
    r = 0.07
    c.segment((x - w / 2, y + 2 * r + 0.02), (x + w / 2, y + 2 * r + 0.02), color=color, width=2.0)
    for wx in (x - 0.3 * w, x + 0.3 * w):
        c.circle((wx, y + r), r, color=color, width=style.CTRL, fill=tint("ink", 0.55))
    return y + 2 * r + 0.06


def cm_mark(c, p, r=0.12, label=None, pos="above right"):
    """The symbol of a centre of mass: a circle in four quarters, two of them filled."""
    c.circle(p, r, color="ink", width=style.CTRL, fill="white")
    for a0 in (0, 180):
        pts = [p] + [(p[0] + r * math.cos(math.radians(a0 + 90 * i / 8)),
                      p[1] + r * math.sin(math.radians(a0 + 90 * i / 8))) for i in range(9)]
        c.path(pts, color=None, closed=True, fill=tint("ink", 0.0))
    if label:
        c.label(p, label, pos=pos, gap=3)


def rocket(c, x, y, w=0.5, h=2.2, color="accent", k=0.75, flame=True):
    """A rocket standing on (x, y) at its base centre, nose up."""
    body = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.75 * h), (x, y + h), (x - w / 2, y + 0.75 * h)]
    c.polygon(body, color=color, fill=tint(color, k))
    for s in (-1, 1):
        c.polygon([(x + s * w / 2, y), (x + s * (w / 2 + 0.22 * w), y - 0.08 * h), (x + s * w / 2, y + 0.2 * h)],
                  color=color, fill=tint(color, 0.55))
    if flame:
        c.polygon([(x - 0.3 * w, y), (x, y - 0.35 * h), (x + 0.3 * w, y)], color="muted",
                  fill=tint("muted", 0.6), width=style.CTRL)
