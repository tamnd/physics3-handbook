"""M1, Chapter 9: the numbers and the shared drawings of the figures of Angular momentum.

The swivel chair of the lab (lab:swivel-chair) is a model, not a measured run: the record of the opening and of the lab
is computed here, with the noise of a phone gyroscope, so that the text and the figures use the same numbers. The graph
box `Frame` and the drawings `ground` and `wall` are those of Chapter 6 (_m1_06.py).
"""

import math
import random

from _m1_06 import Frame, ground, wall  # noqa: F401  (shared with the figures of this chapter)

from phb.figlib import style, tint  # noqa: F401

# ------------------------------------------------------------------------------------------- the swivel chair model
# Chair and rider: moment of inertia about the vertical axis with the arms in (no bottles) P, and the extra moment of
# inertia of the two arms when they are held out Q (two arms of 3.5 kg as rods from 0.2 m to 0.8 m from the axis,
# less the arms folded in). The bottles: two of mass mb, at r_out with the arms out and r_in with the arms in.
P_TRUE = 2.28        # kg m^2
Q_TRUE = 1.68        # kg m^2
R_OUT, R_IN = 0.75, 0.20   # m, the distance of the centre of a bottle from the axis
TAU_F = 0.25         # N m, the friction torque of the bearing (constant, against the turning)
T_PULL, T_MOVE = 4.0, 0.4  # s, the start of the pull and its length
RATE = 100           # samples per second of the gyroscope
NOISE = 0.015        # rad/s, the standard noise of one sample
BOTTLE = {"A": 0.0, "B": 1.5, "C": 0.5}   # kg, the mass of one bottle in each run


def bottles(mb, r_out=R_OUT, r_in=R_IN):
    """The moments of inertia of the two bottles out and in (point masses)."""
    return 2 * mb * r_out ** 2, 2 * mb * r_in ** 2


def inertia(mb, q=Q_TRUE, r_out=R_OUT, r_in=R_IN):
    """(I_out, I_in) of chair, rider and bottles."""
    bo, bi = bottles(mb, r_out, r_in)
    return P_TRUE + q + bo, P_TRUE + bi


def chair_record(mb, omega0=2.05, seed=None, t_end=7.0, q=Q_TRUE, r_out=R_OUT, r_in=R_IN):
    """The gyroscope record of one run: lists t (s) and omega (rad/s). The angular momentum falls only by the
    friction torque, L(t) = L0 - tau t; the moment of inertia goes linearly from I_out to I_in during the pull."""
    i_out, i_in = inertia(mb, q, r_out, r_in)
    rng = random.Random(seed)
    L0 = i_out * omega0
    t, w = [], []
    n = int(t_end * RATE)
    for k in range(n + 1):
        tk = k / RATE
        if tk < T_PULL:
            i = i_out
        elif tk < T_PULL + T_MOVE:
            u = (tk - T_PULL) / T_MOVE
            i = i_out + (i_in - i_out) * (3 * u * u - 2 * u ** 3)
        else:
            i = i_in
        L = L0 - TAU_F * tk
        t.append(tk)
        w.append(L / i + (rng.gauss(0, NOISE) if seed is not None else 0.0))
    return t, w


def fit_line(t, w, a, b):
    """The least-squares line w = c0 + c1 t over a <= t <= b."""
    xs = [x for x in t if a <= x <= b]
    ys = [y for x, y in zip(t, w) if a <= x <= b]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    c1 = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    return my - c1 * mx, c1


BEFORE = (T_PULL - 2.0, T_PULL - 0.1)
AFTER = (T_PULL + T_MOVE + 0.2, T_PULL + T_MOVE + 2.0)


def ratio(t, w):
    """omega before at the start of the pull, omega after at its end, and their ratio, from the two line fits."""
    a0, a1 = fit_line(t, w, *BEFORE)
    b0, b1 = fit_line(t, w, *AFTER)
    wb = a0 + a1 * T_PULL
    wa = b0 + b1 * (T_PULL + T_MOVE)
    return wb, wa, wa / wb


# Three runs of each kind. The rider does not reach the same place each time: q, r_out and r_in vary a little.
RUNS = []
for _k, _run in enumerate("AAABBBCCC"):
    _rng = random.Random(90 + _k)
    RUNS.append(dict(run=_run, n=_k % 3 + 1, mb=BOTTLE[_run], omega0=round(1.9 + 0.3 * _rng.random(), 2),
                     q=Q_TRUE * (1 + _rng.gauss(0, 0.02)), r_out=R_OUT + _rng.gauss(0, 0.01),
                     r_in=R_IN + _rng.gauss(0, 0.01), seed=200 + _k))


def lab_table():
    """For each run: (run, n, omega before, omega after, ratio)."""
    out = []
    for r in RUNS:
        t, w = chair_record(r["mb"], r["omega0"], r["seed"], q=r["q"], r_out=r["r_out"], r_in=r["r_in"])
        wb, wa, k = ratio(t, w)
        out.append((r["run"], r["n"], wb, wa, k))
    return out


def mean_sd(xs):
    m = sum(xs) / len(xs)
    s = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))
    return m, s


def lab_analysis():
    """The ratios R1 (A), R2 (B), R3 (C) with their standard uncertainties (sd / sqrt 3), P and Q from A and B, and
    the predicted R3."""
    tab = lab_table()
    R = {}
    for run in "ABC":
        m, s = mean_sd([k for r, _, _, _, k in tab if r == run])
        R[run] = (m, s / math.sqrt(3))
    bo, bi = bottles(BOTTLE["B"])
    r1, r2 = R["A"][0], R["B"][0]
    P = (bo - r2 * bi) / (r2 - r1)
    Q = (r1 - 1) * P
    co, ci = bottles(BOTTLE["C"])
    pred = (P + Q + co) / (P + ci)
    return tab, R, P, Q, pred


# ------------------------------------------------------------------------------------------- the other numbers
# The skater of ex:skater-spin and ex:skater-energy.
SK_I1, SK_I2, SK_REV = 3.5, 1.2, 1.5
SK_L = SK_I1 * 2 * math.pi * SK_REV

# Comet Halley (refs/sbdb2026.yaml, solution 75), as in Chapter 12.
HALLEY_E, HALLEY_Q, HALLEY_QQ = 0.96794, 0.5749, 35.3


# ------------------------------------------------------------------------------------------- drawings
def disc_top(c, center, r, color="accent", k=0.55, spokes=0, edge="ink"):
    """A disc seen from above, tinted, with an edge and optional spokes."""
    c.circle(center, r, color=edge, width=style.VECTOR, fill=tint(color, k))
    for j in range(spokes):
        a = 2 * math.pi * j / spokes
        c.segment(center, (center[0] + r * math.cos(a), center[1] + r * math.sin(a)), color="muted",
                  width=style.CONSTR)


def turn_arrow(c, center, r, a0, a1, color="ink", label=None, pos="auto", width=None):
    """A curved arrow on the circle (center, r) from a0 to a1 degrees (counterclockwise when a1 > a0)."""
    n = 40
    pts = [(center[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
            center[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    c.path(pts, color=color, width=width or style.VECTOR, arrow="->")
    if label:
        c.label(pts[n // 2], label, pos=pos, color=color)


def person_top(c, p, heading, arms=0.75, color="ink", body=0.28, k=0.35):
    """A person seen from above: a head on round shoulders, arms out to the distance `arms` from the centre, facing
    the angle `heading` (degrees)."""
    h = math.radians(heading)
    fx, fy = math.cos(h), math.sin(h)
    sx, sy = -fy, fx
    x, y = p
    c.circle((x, y), body, color=color, width=style.VECTOR, fill=tint("muted", k))
    c.circle((x + 0.05 * fx, y + 0.05 * fy), 0.13, color=color, width=style.VECTOR, fill="white")
    for s in (1, -1):
        a = (x + s * body * sx, y + s * body * sy)
        b = (x + s * arms * sx, y + s * arms * sy)
        c.segment(a, b, color=color, width=2.2)


def bottle(c, p, angle=90.0, length=0.30, width=0.09, color="accent", k=0.6):
    """A bottle of water centred at p, with its long side along `angle` (degrees)."""
    a = math.radians(angle)
    ux, uy = math.cos(a) * length / 2, math.sin(a) * length / 2
    vx, vy = -math.sin(a) * width / 2, math.cos(a) * width / 2
    x, y = p
    pts = [(x - ux - vx, y - uy - vy), (x + ux - vx, y + uy - vy), (x + ux + vx, y + uy + vy),
           (x - ux + vx, y - uy + vy)]
    c.polygon(pts, color="ink", width=style.CTRL, fill=tint(color, k))
    cap = (x + ux * 1.15, y + uy * 1.15)
    c.segment((x + ux, y + uy), cap, color="ink", width=2.4)


def chair_front(c, x=0.0, arms="out", bottles=True, phone=True, axis=True, color="accent"):
    """A person on a swivel chair seen from the front, in metres, the floor at y = 0 and the axis of the chair at x.
    arms is "out" (hands at 0.75 m from the axis) or "in" (hands at the chest, 0.20 m). Returns the two hands."""
    ink = "ink"
    # the base: a star of legs on wheels, the column and the seat
    c.segment((x - 0.42, 0.10), (x + 0.42, 0.10), color=ink, width=2.0)
    for wx in (x - 0.40, x, x + 0.40):
        c.circle((wx, 0.05), 0.05, color=ink, width=style.CTRL, fill=tint("ink", 0.55))
    c.segment((x, 0.10), (x, 0.50), color=ink, width=3.0)
    c.rounded_rect(x - 0.28, 0.50, x + 0.28, 0.60, 0.03, color=ink, width=style.VECTOR, fill=tint("muted", 0.6))
    # the legs hang from the knees, feet off the floor
    for s in (-1, 1):
        c.segment((x + s * 0.12, 0.60), (x + s * 0.13, 0.28), color=ink, width=2.6)
        c.segment((x + s * 0.13, 0.28), (x + s * 0.20, 0.26), color=ink, width=2.6)
    # the body and the head
    c.rounded_rect(x - 0.15, 0.60, x + 0.15, 1.17, 0.07, color=ink, width=style.VECTOR, fill=tint("muted", 0.8))
    c.circle((x, 1.31), 0.11, color=ink, width=style.VECTOR, fill="white")
    if phone:
        c.rounded_rect(x - 0.05, 0.86, x + 0.05, 1.02, 0.015, color=ink, width=style.CTRL, fill=tint("ink", 0.4))
    hands = []
    for s in (-1, 1):
        sh = (x + s * 0.15, 1.10)
        if arms == "out":
            hand = (x + s * R_OUT, 1.10)
            c.segment(sh, hand, color=ink, width=2.6)
        else:
            elbow = (x + s * 0.30, 0.88)
            hand = (x + s * R_IN, 1.00)
            c.path([sh, elbow, hand], color=ink, width=2.6)
        hands.append(hand)
        if bottles:
            bottle(c, hand, color=color)
    if axis:
        c.segment((x, -0.05), (x, 1.62), color="muted", width=style.CTRL, dash="dashed")
    return hands
