"""M1, Chapter 10, fig:ladder-slip-angle-vs-mu. The slip angle of a uniform ladder, eq:ladder-slip,
tan(theta_min) = (1 - mu_w mu_f) / (2 mu_f), against mu_f from 0.1 to 1.0, for mu_w = 0, 0.3 and 0.6. The dot is the
ruler of the opening question (mu_f = 0.35, mu_w = 0.30, 52 degrees); the dashed line is the rule of four to one,
arctan 4 = 76 degrees."""

import math

from _m1_10 import Frame, ladder_slip_deg

from phb.figlib import FULL, figure, style

RULE = math.degrees(math.atan(4.0))
assert abs(RULE - 75.96) < 0.01
assert round(ladder_slip_deg(0.35, 0.30)) == 52
assert abs(ladder_slip_deg(0.40, 0.0) - 51.34) < 0.01 and abs(ladder_slip_deg(0.5, 0.0) - 45.0) < 1e-9
CURVES = [(0.0, "accent", "solid"), (0.3, "ink", "dashed"), (0.6, "mutedtext", "dotted")]

ALT = ("A graph of the slip angle theta_min of a ladder, in degrees from 0 to 90, against the coefficient of friction "
       "of the floor mu_f from 0 to 1. Three curves fall from left to right: for mu_w = 0, from about 79 degrees at "
       "mu_f = 0.1 to 27 degrees at mu_f = 1; for mu_w = 0.3, a few degrees lower; and for mu_w = 0.6, lower again, "
       "to 11 degrees at mu_f = 1. The region above the curves is marked stays and the region below slips. A dot on "
       "the middle curve marks mu_f = 0.35 at 52 degrees. A dashed level line at 76 degrees marks the rule of four "
       "to one.")


@figure("m1-10-ladder-slip-angle-vs-mu", size=(FULL, 2.4), alt=ALT)
def slip(c):
    f = Frame(c, (0, 1.0), (0, 90), (0.0, 0.0, 4.6, 2.2))
    f.axes(xlabel="\\mu_f", ylabel="\\theta_\\text{min}", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           yticks=[0, 30, 60, 90], yticklabels=["0", "30^\\circ", "60^\\circ", "90^\\circ"])
    c.curve([f(0, RULE), f(1.0, RULE)], color="muted", width=style.CTRL, dash="dashed")
    c.text(f(1.0, RULE), "4 : 1", pos="right", color="mutedtext")
    for mw, col, dash in CURVES:
        c.curve(f.fn(lambda x: ladder_slip_deg(x, mw), 0.1, 1.0), color=col, dash=dash)
    c.label(f(0.75, ladder_slip_deg(0.75, 0.0)), "\\mu_w = 0", pos="above right", color="accent")
    c.label(f(0.62, ladder_slip_deg(0.62, 0.3)), "0.3", pos="below left", color="ink")
    c.label(f(0.9, ladder_slip_deg(0.9, 0.6)), "0.6", pos="below left", color="mutedtext")
    f.point(0.35, ladder_slip_deg(0.35, 0.3), color="ink", r=2.4)
    c.label(f(0.35, ladder_slip_deg(0.35, 0.3)), "52^\\circ", pos="above right")
    c.text(f(0.55, 68), "stays", pos="center", color="mutedtext")
    c.text(f(0.2, 25), "slips", pos="center", color="mutedtext")
