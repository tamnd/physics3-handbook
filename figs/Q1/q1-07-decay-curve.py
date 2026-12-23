"""Q1, Chapter 7, fig:dcy-decay-curve. The decay law N/N0 = (1/2)^(t/t_half) against the time in half-lives:
(a) on linear axes, with dotted lines at one, two and three half-lives; (b) on a logarithmic axis, where it is a
straight line, with the mean life tau = t_half / ln 2 = 1.443 t_half at the share 1/e."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel (a), linear axes: the share left N over N zero, from 0 to 1, against the time in half-lives,"
       " from 0 to 6. A curve falls from 1 through 0.5 at 1, 0.25 at 2 and 0.125 at 3, with dotted lines to both axes "
       "at these points, and comes close to zero at 6. Panel (b): the same curve on a logarithmic vertical axis from "
       "0.01 to 1 is a straight falling line. A dotted vertical line at 1.443 half-lives is labelled tau, where the "
       "line reaches 1 over e.")

TAU = 1 / math.log(2)          # the mean life in half-lives, eq:dcy-mean-life
assert f"{TAU:.3f}" == "1.443" and abs(0.5 ** TAU - 1 / math.e) < 1e-12


@figure("q1-07-decay-curve", size=(FULL, 2.5), alt=ALT)
def decay_curve(c):
    g = ph.Frame(c, (0, 6), (0, 1), box=(0, 0, 2.9, 2.8))
    g.axes(r"t/t_{1/2}", r"N/N_0", xticks=range(7), yticks=[0, 0.25, 0.5, 0.75, 1])
    for m in (1, 2, 3):
        y = 0.5 ** m
        c.segment(g(m, 0), g(m, y), color="muted", width=style.CTRL, dash="dotted")
        c.segment(g(0, y), g(m, y), color="muted", width=style.CTRL, dash="dotted")
    g.curve(lambda x: 0.5 ** x, 0, 6, color="accent")
    c.text(g(6, 1) + (-0.05, 0.1), "(a)", pos="below left")
    h = ph.Frame(c, (0, 6), (-2, 0), box=(4.6, 0, 7.5, 2.8))
    h.axes(r"t/t_{1/2}", r"N/N_0", xticks=range(7), yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"])
    h.curve(lambda x: x * math.log10(0.5), 0, 6, color="accent")
    ye = math.log10(1 / math.e)
    c.segment(h(TAU, -2), h(TAU, ye), color="muted", width=style.CTRL, dash="dotted")
    c.label(h(TAU, ye), r"\tau", pos="above right")
    c.text(h(6, 0) + (-0.05, 0.1), "(b)", pos="below left")
