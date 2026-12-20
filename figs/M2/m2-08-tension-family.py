"""M2, Chapter 8, fig:stw-tension-family. f_1 = sqrt(F_T/mu)/(2L) against F_T from 0 to 100 N for L = 0.65 m and
mu = 0.40, 1.6 and 6.4 g/m. At 70 N (dashed) the three strings give 322, 161 and 80 Hz."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L = 0.65
MU = 0.40e-3


def f1(ft, mu):
    return np.sqrt(ft / mu) / (2 * L)


ALT = ("A graph of the fundamental frequency, from 0 to 400 hertz, against the tension, from 0 to 100 newtons, for "
       "three strings 0.65 metres long. Each curve rises steeply at first and then more slowly, as a square root. "
       "The lightest string is highest. A dashed vertical line at 70 newtons meets the curves at about 322, 161 and "
       "80 hertz: each heavier string, four times the mass per length, gives half the frequency.")


@figure("m2-08-tension-family", size=(WIDE, 2.4), alt=ALT)
def tension_family(c):
    fr = ph.Frame(c, (0, 100), (0, 420), box=(0, 0, 6, 3.2))
    fr.axes("F_\\mathrm{T}", "f_1", "N", "Hz", xticks=[0, 20, 40, 60, 80, 100], yticks=[0, 100, 200, 300, 400])
    labs = ["\\mu", "4\\mu", "16\\mu"]
    vals = []
    for k, lab in zip((1, 4, 16), labs):
        fr.curve(lambda t, k=k: f1(t, k * MU), 0.2, 100, color="accent" if k == 1 else "ink",
                 width=style.CURVE if k == 1 else style.VECTOR, label=lab, at=0.97, pos="above left")
        vals.append(f1(70, k * MU))
        fr.point(70, vals[-1])
    assert abs(vals[0] - 321.8) < 0.1 and abs(vals[0] / vals[1] - 2) < 1e-12 and abs(vals[1] / vals[2] - 2) < 1e-12
    c.path([fr(70, 0), fr(70, 400)], color="mutedtext", width=style.CTRL, dash="dashed")
