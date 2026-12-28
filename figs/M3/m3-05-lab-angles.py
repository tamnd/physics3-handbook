"""M3, Chapter 5, fig:orb-lab-angles. The angle theta_1 of the beam particle in the lab against the angle Theta of the
relative motion, tan(theta_1) = sin(Theta) / (cos(Theta) + m1/m2), for an alpha on gold (m1/m2 = 0.0203), for equal
masses (theta_1 = Theta/2) and for an alpha on hydrogen (m1/m2 = 3.97), where theta_1 never passes 14.6 degrees."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import figure, style
from phb.figlib import physics as ph

R_AU, R_H = k.M_ALPHA / k.M_AU, k.M_ALPHA / k.M_H
assert round(R_AU, 3) == 0.020 and round(R_H, 2) == 3.97
TS = np.radians(np.linspace(0, 180, 721))
DIFF = np.degrees(TS - k.lab_angle(TS, R_AU))
assert round(DIFF.max(), 1) == 1.2
assert round(np.degrees(k.lab_angle(TS, R_H)).max(), 1) == 14.6
assert np.allclose(k.lab_angle(TS[:-1], 1.0), TS[:-1] / 2)

ALT = ("A graph of the lab angle against the angle of the relative motion, both from 0 to 180 degrees. The curve for "
       "an alpha on gold lies almost on the diagonal. The curve for equal masses is a straight line to 90 degrees. "
       "The curve for an alpha on hydrogen rises to a top of 14.6 degrees near 104 degrees and falls back to zero.")


@figure("m3-05-lab-angles", size=(3.4, 2.4), aspect="auto", alt=ALT)
def lab_angles(c):
    f = ph.Frame(c, (0, 180), (0, 180), box=(0, 0, 2.4, 2.0))
    f.axes(r"\Theta", r"\theta_1", r"^\circ", r"^\circ", xticks=[0, 45, 90, 135, 180], yticks=[0, 45, 90, 135, 180])
    c.path([f(0, 0), f(180, 180)], color="muted", width=style.CONSTR, dash="dotted")
    deg = np.degrees(TS)
    for r, col in ((R_AU, "series1"), (1.0, "series2"), (R_H, "series3")):
        c.path(f.pts(deg, np.degrees(k.lab_angle(TS, r))), color=col, width=style.CURVE)
    c.label(f(115, 113), r"m_1/m_2 = 0.020", pos="above left", color="series1", gap=3)
    c.label(f(150, 75), r"m_1/m_2 = 1", pos="below right", color="series2", gap=3)
    c.label(f(104, 14.6), r"m_1/m_2 = 3.97", pos="above", color="series3", gap=3)
