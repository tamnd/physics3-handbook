"""M3, Chapter 3, fig:act-arrows. The sum over paths for the sine bends eps sin(pi t/T) of a throw, with u =
eps/eps_hbar. (a) The angle of the arrow of each bent path, Delta S/hbar = u^2 by @eq:act-eps-hbar, against u, with
the dashed level of one turn, 2 pi. (b) The arrows of 40 paths with u from -3 to 3 in steps of 0.15, each of length
0.15 at the angle u^2 (the middle of its step), head to tail: a discrete Cornu spiral. The arrows with |u| < 1 are in
ink."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DU = 0.15
US = -3 + DU * (np.arange(40) + 0.5)
STEPS = DU * np.exp(1j * US ** 2)
PTS = np.concatenate([[0j], np.cumsum(STEPS)])
assert abs(US[-1] - 2.925) < 1e-12 and abs(PTS[-1] - 2 * np.sum(STEPS[20:])) < 1e-12
ALT = ("Two panels. (a) A graph of the angle of the arrow, Delta S over h bar, from 0 to 9, against epsilon over "
       "epsilon h bar, from minus 3 to 3: a parabola with its bottom at zero. A dashed level line marks one turn, "
       "at 2 pi. (b) A chain of small arrows laid head to tail. In the middle a run of black arrows points nearly "
       "the same way and makes a long straight stretch; at both ends the grey arrows curl into tight spirals.")


@figure("m3-03-arrows", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def arrows(a, b):
    f = ph.Frame(a, (-3, 3), (0, 9), box=(0, 0, 3.0, 2.0))
    f.axes(r"\varepsilon/\varepsilon_\hbar", r"\Delta S/\hbar", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 3, 6, 9])
    f.curve(lambda u: u * u, -3, 3, color="accent", width=style.VECTOR)
    a.segment(f(-3, 2 * math.pi), f(3, 2 * math.pi), color="muted", width=style.CONSTR, dash="dashed")
    a.text(f(0, 2 * math.pi), "one turn", pos="above", gap=2)
    a.caption = "the angle of each arrow"
    for i, u in enumerate(US):
        p, q = PTS[i], PTS[i + 1]
        mid = abs(u) < 1
        b.path([(p.real, p.imag), (q.real, q.imag)], color="ink" if mid else "muted",
               width=style.VECTOR if mid else style.CTRL, arrow="->")
    b.caption = "the arrows head to tail"
