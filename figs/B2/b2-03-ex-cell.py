"""B2, Chapter 3, fig:ghg-ex-cell, the exercises (exr:ghg-cell). The share P/P0 of a beam in the wing of the band at
15 micrometres that passes a cell of carbon dioxide, against the mass of gas on each square metre of the path, the
model values of tbl:ghg-ex-cell, made from P/P0 = exp(-kappa Sigma) with kappa = 2.0 m^2/kg and rounded to three
decimals. The figure shows the points only; the problem asks for the straight line of ln(P/P0)."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

SIG = [0, 0.2, 0.4, 0.6, 0.8, 1.0]
SHARE = [1.000, 0.670, 0.449, 0.301, 0.202, 0.135]
assert [round(math.exp(-2.0 * s), 3) for s in SIG] == SHARE

ALT = ("A graph of the share of the beam that gets through, from 0 to 1, against the mass of carbon dioxide on each "
       "square metre from 0 to 1 kilogram per square metre. Six dots fall along a curve that bends upward: 1.000 at "
       "0, 0.670 at 0.2, 0.449 at 0.4, 0.301 at 0.6, 0.202 at 0.8 and 0.135 at 1.0.")


@figure("b2-03-ex-cell", size=(3.8, 2.4), aspect="auto", alt=ALT)
def ex_cell(c):
    ph.plot_frame(c, 0, 1.1, 0, 1.1, x=r"\Sigma", xunit="kg/m^2", y="P/P_0", xticks=SIG,
                  xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"], yticks=[0, 0.25, 0.5, 0.75, 1],
                  yticklabels=["0", "0.25", "0.5", "0.75", "1"], grid=True)
    for s, p in zip(SIG, SHARE):
        c.point((s, p), color="series1", r=2.0)
