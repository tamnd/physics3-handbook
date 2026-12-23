"""B1, Chapter 2, fig:jmp-opening. A model force plate record of one countermovement jump of a person of 70 kg, with
stick figures of the phases above it. The record is a model, not a measurement: the force F_N/mg is joined by
cosine pieces between the points of KNOTS, and the motion of the centre of mass follows from Newton's second law,
a = g (F_N/mg - 1), by the trapezoid rule in steps of 0.1 ms. Take-off is where the force reaches zero; the flight
lasts 2 v_0/g; the landing force has its peak chosen so that its impulse stops the body. The asserts check the
numbers of Section 1 of the chapter."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

G, M, DT = 9.81, 70.0, 1e-4
KNOTS = [(0.0, 1.0), (0.40, 1.0), (0.58, 0.30), (0.74, 1.0), (0.84, 2.6), (1.05, 2.4), (1.10, 0.0)]


def joined(knots, t):
    """The force of the knots at the time t: a cosine piece between each pair, so the slope is zero at each knot."""
    for (t0, f0), (t1, f1) in zip(knots, knots[1:]):
        if t0 <= t <= t1:
            s = (t - t0) / (t1 - t0)
            return f0 + (f1 - f0) * (1 - math.cos(math.pi * s)) / 2
    raise ValueError(t)


def integrate(ts, f):
    a = G * (f - 1)
    v = np.concatenate([[0.0], np.cumsum((a[1:] + a[:-1]) / 2 * DT)])
    y = np.concatenate([[0.0], np.cumsum((v[1:] + v[:-1]) / 2 * DT)])
    return v, y


TS = np.arange(0, KNOTS[-1][0] + DT / 2, DT)
FS = np.array([joined(KNOTS, t) for t in TS])
V, Y = integrate(TS, FS)
V0 = V[-1]
T_OFF, T_F = TS[-1], 2 * V0 / G
T_LAND = T_OFF + T_F
H = V0 ** 2 / (2 * G)
BOTTOM = TS[int(np.argmin(V)) + int(np.argmax(V[int(np.argmin(V)):] > 0))]
assert abs(V0 - 2.806) < 1e-3 and abs(H - 0.401) < 1e-3 and abs(T_F - 0.572) < 1e-3
assert abs(BOTTOM - 0.8645) < 2e-3 and abs(Y.min() + 0.292) < 1e-3 and abs(Y[-1] - 0.110) < 1e-3


def landing(peak):
    return [(T_LAND, 0.0), (T_LAND + 0.04, peak), (T_LAND + 0.20, 1.3), (T_LAND + 0.45, 1.0)]


def landing_impulse(peak):
    """The impulse of F_N - mg over the landing, per m: it must equal v_0 to stop the body."""
    tl = np.arange(T_LAND, T_LAND + 0.45 + DT / 2, DT)
    return float(np.trapezoid([G * (joined(landing(peak), t) - 1) for t in tl], tl))


lo, hi = 1.0, 8.0
for _ in range(50):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if landing_impulse(mid) < V0 else (lo, mid)
PEAK = (lo + hi) / 2
assert abs(landing_impulse(PEAK) - V0) < 1e-6 and 3.0 < PEAK < 5.0
END = T_LAND + 0.45


def force_at(t):
    if t <= T_OFF:
        return joined(KNOTS, t)
    if t < T_LAND:
        return 0.0
    if t <= END:
        return joined(landing(PEAK), t)
    return 1.0


def person(c, x, y, pose, h=1.25, color="ink"):
    """A stick person with the feet at (x, y) in one of five poses, drawn, not to scale."""
    poses = {
        "stand": dict(knee=(0, 0.27), hip=(0, 0.52), sh=(0, 0.80), head=(0, 0.90), hand=[(0.06, 0.63), (0.08, 0.48)]),
        "crouch": dict(knee=(0.18, 0.22), hip=(-0.05, 0.33), sh=(0.12, 0.58), head=(0.17, 0.67),
                       hand=[(0.02, 0.45), (-0.16, 0.38)]),
        "off": dict(knee=(-0.01, 0.33), hip=(0, 0.58), sh=(0, 0.86), head=(0, 0.96), hand=[(0.13, 0.97), (0.20, 1.10)],
                    toe=True),
        "air": dict(knee=(0.01, 0.30), hip=(0, 0.55), sh=(0, 0.83), head=(0, 0.93), hand=[(0.14, 0.95), (0.21, 1.07)],
                    toe=True),
        "land": dict(knee=(0.13, 0.23), hip=(-0.04, 0.40), sh=(0.06, 0.67), head=(0.09, 0.77),
                     hand=[(0.16, 0.62), (0.30, 0.58)]),
    }
    q = poses[pose]
    s = lambda p: (x + h * p[0], y + h * p[1])  # noqa: E731
    ankle = (0.0, 0.07) if q.get("toe") else (0.0, 0.0)
    c.path([s((0.09, 0)), s((0, 0)) if not q.get("toe") else s((0.05, 0)), s(ankle), s(q["knee"]), s(q["hip"]),
            s(q["sh"])], color=color, width=1.1)
    c.path([s((q["sh"][0], q["sh"][1] - 0.02)), s(q["hand"][0]), s(q["hand"][1])], color=color, width=1.1)
    c.circle(s((q["head"][0], q["head"][1] + 0.05)), 0.07 * h, color=color, width=1.0, fill="white")


ALT = ("A graph of the force of the floor on the feet, divided by the weight, from 0 to 4, against the time in "
       "seconds, from 0 to 2.2. The force stays at 1 while the person stands still, falls to about 0.3 in the dip, "
       "rises to about 2.6 in the push and falls to zero at take-off near 1.1 seconds. It stays at zero during the "
       "flight of about 0.57 seconds, then jumps to a peak near 4 at the landing and settles back to 1. Above the "
       "graph, five stick figures show the phases: standing still, crouched at the bottom of the dip, stretched on "
       "the toes at take-off, in the air, and landing with bent knees.")


@figure("b1-02-opening", size=(5.2, 3.1), alt=ALT)
def opening(c):
    f = ph.Frame(c, (0, 2.2), (0, 4.0), box=(0.9, 0.5, 10.2, 3.9))
    f.axes("t", r"F_\mathrm{N}/mg", "s", "", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 1, 2, 3, 4])
    f.curve(force_at, 0, 2.2, color="accent", n=2200)
    f.curve(lambda t: 1.0, 0, 2.2, color="muted", width=0.5, dash="dashed", n=2)
    for t in (0.40, BOTTOM, T_OFF, T_LAND, END):
        c.segment(f(t, 0), f(t, 4.0), color="muted", width=0.4, dash="dotted")
    for t0, t1, name in ((0, 0.40, "still"), (0.40, BOTTOM, "dip"), (BOTTOM, T_OFF, "push"),
                         (T_OFF, T_LAND, "flight"), (T_LAND, 2.2, "landing")):
        c.text(f((t0 + t1) / 2, 3.75), name, pos="center")
    base = 4.55
    for t, pose, dy in ((0.2, "stand", 0), (BOTTOM, "crouch", 0), (T_OFF, "off", 0),
                        (T_OFF + T_F / 2, "air", 0.45), (T_LAND + 0.1, "land", 0)):
        x = f(t, 0)[0]
        if dy == 0:
            c.segment((x - 0.35, base), (x + 0.35, base), color="muted", width=0.5)
        person(c, x - 0.05, base + dy, pose)
