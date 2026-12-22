"""B1, Chapter 2, fig:jmp-impulse-area. The model force plate record of the opening figure, from the still start to
take-off, as F_N/mg against t, with the line of the weight. The area between the curve and the line is the impulse
of the net force per unit weight: the part below the line (the dip and the end of the push, where F_N < mg) is
negative, the part above it is positive, and their sum times m g is m v_0. The record is the same model as in
b1-02-opening.py (a person of 70 kg; the force joined by cosine pieces between the points of KNOTS; the motion by
the trapezoid rule in steps of 0.1 ms). The asserts check the impulses that the text prints."""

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


TS = np.arange(0, KNOTS[-1][0] + DT / 2, DT)
FS = np.array([joined(KNOTS, t) for t in TS])
NET = M * G * (FS - 1)                                     # F_N - m g in newtons
J_NET = float(np.trapezoid(NET, TS))
J_NEG = float(np.trapezoid(np.minimum(NET, 0), TS))
J_POS = float(np.trapezoid(np.maximum(NET, 0), TS))
V0 = J_NET / M
assert abs(J_NET - 196.4) < 0.05 and abs(J_NEG + 91.6) < 0.05 and abs(J_POS - 288.0) < 0.05
assert abs(V0 - 2.806) < 1e-3 and abs(J_NEG + J_POS - J_NET) < 1e-9

ALT = ("A graph of the force of the floor on the feet, divided by the weight, from 0 to 3, against the time in "
       "seconds, from 0 to 1.2. A dashed horizontal line marks the weight at 1. The curve stays on the line until "
       "0.4 seconds, falls to 0.3 near 0.58 seconds, rises to 2.6 near 0.84 seconds and falls to zero at take-off "
       "at 1.1 seconds. The area between the curve and the line is shaded in two colours: below the line, in the "
       "dip and at the end of the push, it is labelled minus 91.6 newton seconds; above the line it is labelled "
       "plus 288.0 newton seconds.")


@figure("b1-02-impulse-area", size=(4.7, 2.3), aspect="auto", alt=ALT)
def impulse_area(c):
    ph.plot_frame(c, 0, 1.2, 0, 3.0, x="t", xunit="s", y=r"F_\mathrm{N}/mg", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2],
                  yticks=[0, 1, 2, 3])
    ts, fs = TS[::20], FS[::20]
    low, high = np.minimum(fs, 1), np.maximum(fs, 1)
    c.region([(t, 1.0) for t in ts] + [(t, f) for t, f in zip(ts[::-1], low[::-1])], color="series2", k=0.6)
    c.region([(t, 1.0) for t in ts] + [(t, f) for t, f in zip(ts[::-1], high[::-1])], color="series1", k=0.6)
    c.segment((0, 1.0), (1.2, 1.0), color="muted", width=0.5, dash="dashed")
    c.curve(list(zip(ts, fs)), color="ink", width=1.0)
    c.label((0.30, 0.55), rf"{J_NEG:.1f}\ \mathrm{{N\,s}}", pos="center", color="series2")
    c.label((0.93, 1.75), rf"+{J_POS:.1f}\ \mathrm{{N\,s}}", pos="center")
    c.text((1.11, 0.45), "take-off", pos="right")
    c.text((0.2, 1.0), "weight", pos="above")
