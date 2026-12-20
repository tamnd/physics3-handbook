"""M2, Chapter 8, fig:stw-opening. (a) An ideal string plucked at d = L/5, drawn at release and at four later times
T_1/20 apart, from d'Alembert's solution (checked against the sum of 400 modes). (b) The coefficients |b_n|/h of the
first 15 modes; the modes 5, 10 and 15 have a node at the pluck point and are missing (open circles)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import dalembert, pluck, pluck_b, series, ends, rest

D = 0.2
TS = [0.0, 0.1, 0.2, 0.3, 0.4]          # t in L/v; T_1 = 2 L/v, so the steps are T_1/20
TLAB = ["t = 0", "T_1/20", "T_1/10", "3T_1/20", "T_1/5"]

ALT = ("Left: five drawings of a string fixed at both ends, one above the other. At the top the string is a "
       "triangle with its corner at one fifth of the length. Below, at later times, the corner has split into two "
       "corners that move apart, with a flat part between them that sinks toward the line of rest. Right: a bar "
       "chart of the amplitude of the modes 1 to 15. The bars fall with the mode number, and the bars of the modes "
       "5, 10 and 15 are missing.")


@figure("m2-08-opening", size=(FULL, 2.9), panels=2, ratios=(1.15, 1), share=False, alt=ALT)
def opening(a, b):
    xs = np.linspace(0, 1, 401)
    f = lambda x: pluck(x, D)
    bn = pluck_b(np.arange(1, 401), D)
    for i, (t, lab) in enumerate(zip(TS, TLAB)):
        y0 = -i * 1.25
        fr = ph.Frame(a, (0, 1), (-0.2, 1.05), box=(0, y0, 4, y0 + 1.0))
        exact = dalembert(f, xs, t)
        assert np.max(np.abs(exact - series(xs, bn, t))) < 5e-3      # the modes give the same motion
        rest(a, fr)
        ends(a, fr, -0.2, 1.0)
        fr.curve((xs, exact), color="ink", width=style.CURVE)
        a.label(fr(1.0, 0.45), lab, pos="right", gap=6)
    a.caption = "the string after the pluck"
    n = np.arange(1, 16)
    bb = np.abs(pluck_b(n, D))
    fb = ph.Frame(b, (0, 15.8), (0, 0.9), box=(0, 0, 4, 4.4))
    fb.axes("n", "|b_n|/h", xticks=[1, 5, 10, 15], yticks=[0, 0.4, 0.8], grid=False)
    for k, v in zip(n, bb):
        if v < 1e-9:
            fb.point(k, 0, hollow=True, r=2.2)
        else:
            b.polygon([fb(k - 0.3, 0), fb(k + 0.3, 0), fb(k + 0.3, v), fb(k - 0.3, v)], fill="accent", color="accent",
                      width=style.CONSTR)
    assert all(bb[[4, 9, 14]] < 1e-12) and abs(bb[0] - 2 * np.sin(np.pi / 5) / (np.pi ** 2 * 0.16)) < 1e-12
    b.caption = "the amplitude of each mode"
