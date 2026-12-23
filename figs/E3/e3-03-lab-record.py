"""E3, Chapter 3, fig:lns-lab-record (lab:lns-torch-focal-length). The SIMULATED readings of the lab, not a measurement:
s_o = 150, 175, 200, 250, 300, 400, 500, 700 mm and s_i = 314, 245, 204, 173, 153, 136, 130, 119 mm.

(a) 1/s_i against 1/s_o in m^-1, with the least-squares straight line (unweighted, ph.linear_fit): the slope is
-0.989 and the intercept 9.78 m^-1, so f = 102.3 mm (asserted). The error bars are 1.2 per cent of s_i, carried to
1/s_i (the same 1.2 per cent of 1/s_i). The axes start at 0 so that the intercept 1/f shows.
(b) The residuals, 1/s_i minus the line, against 1/s_o, with the zero line.
"""

import numpy as np

from _e3_03 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

SO = np.array([150, 175, 200, 250, 300, 400, 500, 700], float)
SI = np.array([314, 245, 204, 173, 153, 136, 130, 119], float)
X, Y = 1000.0 / SO, 1000.0 / SI
DY = 0.012 * Y
FIT = ph.linear_fit(X, Y)
RES = Y - FIT(X)
assert round(FIT.slope, 3) == -0.989 and round(FIT.intercept, 2) == 9.78
assert round(1000.0 / FIT.intercept, 1) == 102.3 and round(FIT.slope_err, 3) == 0.014
assert round(FIT.intercept_err, 2) == 0.06 and np.abs(RES).max() < 0.12

ALT = ("Two graphs of simulated readings. (a) The reciprocal of the image distance against the reciprocal of the "
       "object distance, both in inverse metres, for eight points. The points lie on a falling straight line with "
       "the slope minus 0.989. The line cuts the vertical axis at 1 over f, 9.78 inverse metres. (b) The residuals "
       "of the eight points from the line. They scatter above and below zero by less than 0.12 inverse metres, "
       "with no trend.")


@figure("e3-03-lab-record", size=(W(1.0), 2.15), panels=2, alt=ALT)
def lab_record(a, b):
    f = ph.Frame(a, (0.0, 7.0), (0.0, 12.0), box=(0.0, 0.0, 3.5, 2.6))
    f.axes(r"1/s_\mathrm{o}", r"1/s_\mathrm{i}", "m^{-1}", "m^{-1}", xticks=range(8), yticks=[0, 2, 4, 6, 8, 10, 12])
    f.fit_line(FIT, 0.0, 7.0)
    f.errorbars(X, Y, yerr=DY)
    f.point(0.0, FIT.intercept, r=2.2)
    a.label(f(0.0, FIT.intercept), "1/f", pos="above right", halo=True)
    a.text(f(7.0, 11.2), "simulated", pos="left", halo=True)
    a.caption = "readings and the fitted line"

    g = ph.Frame(b, (0.0, 7.0), (-0.25, 0.25), box=(0.0, 0.0, 3.5, 2.6))
    g.axes(r"1/s_\mathrm{o}", "", "m^{-1}", "", xticks=range(8), yticks=[-0.2, -0.1, 0, 0.1, 0.2],
           xat=-0.25)
    g.curve(([0.0, 7.0], [0.0, 0.0]), color="ink", width=style.CTRL, dash="dashed")
    g.errorbars(X, RES, yerr=DY)
    b.text(g(0.0, 0.25) + (0.0, 0.25), r"residual ($\mathrm{m}^{-1}$)", pos="right")
    b.caption = "residuals"
