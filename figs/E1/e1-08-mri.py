"""E1, Chapter 8, fig:bsv-mri. A model of the magnet of an MRI scanner: six groups of turns on a cylinder of radius R,
in three pairs at z = +-0.2R, +-0.6R and +-1.1R, with the turns of each group in the ratio 0.399 : 0.352 : 1. The
ratios are solved here so that the second and fourth derivatives of the field on the axis vanish at the centre
(assert, from eq:bsv-loop-axis for each group). (a) The magnet cut along its axis, to scale, with the patient on the
axis. (b) The field on the axis, B/B(0), against z/R, for the six groups and for one solenoid of the same length 2.2R
with the turns spread evenly (solenoid_axis). Within |z| < 0.3R the six groups stay within 1e-4 of B(0) (assert);
the solenoid has fallen by more than 1 percent at 0.3R (assert)."""

import numpy as np
from _e1_08 import loop_axis, solenoid_axis

from _e1_02 import Frame
from phb.figlib import FULL, figure, style

POS = (0.2, 0.6, 1.1)
H = 0.02
ZZ = np.arange(-8, 9) * H


def taylor(z0):
    """The Taylor coefficients at z = 0 of the pair loop_axis(z - z0) + loop_axis(z + z0), by a polynomial fit."""
    return np.polynomial.polynomial.polyfit(ZZ, loop_axis(ZZ - z0) + loop_axis(ZZ + z0), 12)


T = [taylor(p) for p in POS]
A = np.array([[T[0][2], T[1][2]], [T[0][4], T[1][4]]])
W12 = np.linalg.solve(A, -np.array([T[2][2], T[2][4]]))
W = (float(W12[0]), float(W12[1]), 1.0)
assert abs(W[0] - 0.399) < 0.001 and abs(W[1] - 0.352) < 0.001, W


def six(z):
    """The field on the axis of the six groups, in units of its centre value."""
    b = sum(w * (loop_axis(z - p) + loop_axis(z + p)) for w, p in zip(W, POS))
    b0 = sum(w * 2 * float(loop_axis(p)) for w, p in zip(W, POS))
    return b / b0


def sol(z):
    """The field on the axis of a solenoid of length 2.2R, in units of its centre value."""
    return solenoid_axis(z, 2.2) / float(solenoid_axis(0.0, 2.2))


ZT = np.linspace(-0.3, 0.3, 61)
assert np.all(np.abs(six(ZT) - 1) < 1e-4)
assert float(sol(0.3)) < 0.99
ZS = np.linspace(-1.6, 1.6, 321)

ALT = ("(a) A cylinder cut along its axis, with six blocks of turns on each side of the axis: a small pair near the "
       "centre, a middle pair, and the largest pair at the two ends. A patient lies along the axis. (b) A graph of the "
       "field on the axis, as a fraction of its centre value, against z over R. The curve of the six groups is flat "
       "over the middle and falls near the ends. The curve of one solenoid of the same length is rounded at the top.")


@figure("e1-08-mri", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.2), share=False, alt=ALT)
def mri(a, b):
    a.view(-1.7, 1.7, -1.45, 1.45)
    a.segment((-1.7, 0), (1.7, 0), color="muted", width=style.CONSTR, dash="dashed")
    for sg in (1, -1):
        a.path([(-1.3, sg * 0.82), (1.3, sg * 0.82), (1.3, sg * 1.2), (-1.3, sg * 1.2)], color="muted",
               width=style.CTRL, closed=True)
    for w, p in zip(W, POS):
        hw = 0.06 + 0.1 * w
        for s in (1, -1):
            for y in (1.0, -1.0):
                box = [(s * p - hw / 2, y - 0.07), (s * p + hw / 2, y - 0.07), (s * p + hw / 2, y + 0.07),
                       (s * p - hw / 2, y + 0.07)]
                a.region(box, "accent", k=0.55, edge="accent")
    body = [(-1.55, -0.12), (0.6, -0.12), (0.75, -0.05), (0.75, 0.05), (0.6, 0.12), (-1.55, 0.12)]
    a.region(body, "muted", k=0.75, edge="ink")
    a.circle((0.88, 0.0), 0.12, color="ink", width=style.CTRL, fill="white")
    a.text((-0.6, -0.45), "patient", pos="center", size="small")
    a.text((0.0, 1.33), "coils", pos="center", size="small", color="accent")
    a.caption = "the magnet, cut along its axis"

    f = Frame(b, (-1.6, 1.6), (0.3, 1.05), (0, 0, 3.6, 2.0))
    f.axes(r"z/R", r"B/B(0)", xticks=(-1.5, -1, -0.5, 0, 0.5, 1, 1.5), yticks=(0.5, 0.75, 1))
    f.curve(ZS, sol(ZS), color="ink", width=style.CTRL, dash="dashed")
    f.curve(ZS, six(ZS), color="accent")
    b.text(f(0.0, 1.0), "six groups", pos="above", color="accent", size="small", gap=4)
    b.text(f(0.95, float(sol(0.95))), "one solenoid", pos="right", size="small", gap=4)
    b.caption = "the field on the axis"
