"""M2, Chapter 8, fig:stw-coefficient-decay. |b_n|/h on logarithmic axes for the odd n from 1 to 99: the square wave
4/(n pi) (accent) and the pluck at the middle 8/(n pi)^2 (ink), with the lines 1/n and 1/n^2 (dashed)."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph on logarithmic axes of the size of the coefficients against n, for the odd n from 1 to 99. The "
       "points of the square wave fall along a straight line of slope minus one, parallel to a dashed line 1 over "
       "n. The points of the pluck at the middle fall twice as steeply, along a dashed line 1 over n squared, and "
       "at n = 99 they are about a hundred times smaller than those of the square wave.")


@figure("m2-08-coefficient-decay", size=(WIDE, 2.6), alt=ALT)
def coefficient_decay(c):
    fr = ph.Frame(c, (0, 2.1), (-4.5, 0.4), box=(0, 0, 4.5, 3))
    fr.axes("n", "|b_n|/h", xticks=[0, 1, 2], xticklabels=["1", "10", "100"], yticks=[-4, -3, -2, -1, 0],
            yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"])
    lx = np.linspace(0, 2.05, 50)
    fr.curve((lx, -lx), color="muted", width=style.CONSTR, dash="dashed", label="1/n", at=0.98, pos="below")
    fr.curve((lx, -2 * lx), color="muted", width=style.CONSTR, dash="dashed", label="1/n^2", at=0.98, pos="right")
    n = np.arange(1, 100, 2)
    sq, pl = 4 / (n * np.pi), 8 / (n * np.pi) ** 2
    for x, y in zip(np.log10(n), np.log10(sq)):
        fr.point(x, y, color="accent", r=1.5)
    for x, y in zip(np.log10(n), np.log10(pl)):
        fr.point(x, y, color="ink", r=1.5)
    assert abs(np.polyfit(np.log10(n), np.log10(pl), 1)[0] + 2) < 1e-9
    c.label(fr(np.log10(5), np.log10(4 / (5 * np.pi))), "\\text{square wave}", pos="above right", color="accent")
    c.label(fr(np.log10(25), np.log10(8 / (25 * np.pi) ** 2)), "\\text{pluck at the middle}", pos="below left",
            color="ink")
