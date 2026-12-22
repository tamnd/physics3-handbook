"""B1, Chapter 2, fig:jmp-push-distance. The height of a jump from the work of the push: with the mean force F over
the push distance d (the mean over the distance, not over the time), the work-energy theorem from rest at the bottom
to the top of the flight gives (F - m g) d = m g h, so h = d (F/mg - 1). Three lines for d = 0.30, 0.40 and 0.50 m.
Two points: the model force plate record of the opening figure (d = 0.401 m, F/mg = 2.000 over the distance, h =
0.401 m), and the jumper of M1 (d = 0.40 m, F/mg = 2.25, h = 0.50 m). The model record is computed here as in
b1-02-opening.py (70 kg, cosine pieces between the points of KNOTS, the trapezoid rule in steps of 0.1 ms)."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

G, DT = 9.81, 1e-4
KNOTS = [(0.0, 1.0), (0.40, 1.0), (0.58, 0.30), (0.74, 1.0), (0.84, 2.6), (1.05, 2.4), (1.10, 0.0)]
DS = (0.30, 0.40, 0.50)
COLORS = ("series1", "series2", "series3")


def joined(knots, t):
    """The force of the knots at the time t: a cosine piece between each pair, so the slope is zero at each knot."""
    for (t0, f0), (t1, f1) in zip(knots, knots[1:]):
        if t0 <= t <= t1:
            s = (t - t0) / (t1 - t0)
            return f0 + (f1 - f0) * (1 - math.cos(math.pi * s)) / 2
    raise ValueError(t)


TS = np.arange(0, KNOTS[-1][0] + DT / 2, DT)
FS = np.array([joined(KNOTS, t) for t in TS])
A = G * (FS - 1)
V = np.concatenate([[0.0], np.cumsum((A[1:] + A[:-1]) / 2 * DT)])
Y = np.concatenate([[0.0], np.cumsum((V[1:] + V[:-1]) / 2 * DT)])
I0 = int(np.argmin(Y))                              # the bottom of the dip, where v = 0
D_MODEL = Y[-1] - Y[I0]
F_MODEL = float(np.trapezoid(FS[I0:] * V[I0:], TS[I0:])) / D_MODEL   # the mean of F_N/mg over the distance
H_MODEL = V[-1] ** 2 / (2 * G)
assert abs(D_MODEL - 0.401) < 5e-4 and abs(F_MODEL - 2.000) < 5e-4 and abs(H_MODEL - 0.401) < 5e-4
assert abs(D_MODEL * (F_MODEL - 1) - H_MODEL) < 2e-4
assert abs(0.40 * (2.25 - 1) - 0.50) < 1e-12        # the jumper of M1

ALT = ("A graph of the height of the jump in metres, from 0 to 1, against the mean force of the push divided by "
       "the weight, from 1 to 3. Three straight lines start at zero height at a force of 1 and rise; the steepest "
       "is labelled 0.50 metres, the middle one 0.40 metres and the lowest 0.30 metres. Two points lie on the "
       "middle line: one at 2.0 and 0.40 metres, labelled model, and one at 2.25 and 0.50 metres, labelled M1.")


@figure("b1-02-push-distance", size=(3.6, 2.4), aspect="auto", alt=ALT)
def push_distance(c):
    ph.plot_frame(c, 1, 3, 0, 1.0, x=r"\bar F/mg", y="h", yunit="m", xticks=[1, 1.5, 2, 2.5, 3],
                  yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0])
    for d, col in zip(DS, COLORS):
        c.curve([(1, 0), (3, 2 * d)], color=col)
        c.label((3, 2 * d), rf"d = {d:.2f}\ \mathrm{{m}}", pos="right", color=col)
    ph.particle(c, (F_MODEL, H_MODEL))
    c.text((F_MODEL, H_MODEL), "model", pos="below right")
    ph.particle(c, (2.25, 0.50))
    c.label((2.25, 0.50), r"\mathrm{M1}", pos="below right")
