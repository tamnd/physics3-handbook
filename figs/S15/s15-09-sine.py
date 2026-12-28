"""S15, Chapter 9, fig:trq-sine. The torque tau = rF sin(theta) of the push of ex:trq-spanner-angle (40 N, 0.25 m
from the axis) against its angle theta to the handle, from 0 to 180 degrees: a sine curve with its top rF = 10 N m at
90 degrees. Dots at 60 degrees (8.66 N m, printed 8.7) and at 90 degrees (10 N m).
"""

import math

from _s15_09a import SA_TH, SP_F, SP_R, tau

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{tau(SP_F, SP_R, SA_TH):.1f}" == "8.7" and f"{tau(SP_F, SP_R, 90):.0f}" == "10"

ALT = ("A graph of the torque in newton metres, from 0 to 10, against the angle theta, from 0 to 180 degrees. The "
       "curve starts at 0, rises to a flat top of 10 at 90 degrees and falls back to 0 at 180 degrees, the same on "
       "both sides. A dot at 60 degrees is marked 8.7, and a dot at the top, at 90 degrees, is marked 10.")


@figure("s15-09-sine", size=(3.2, 1.9), alt=ALT)
def sine(c):
    f = ph.Frame(c, (0, 180), (0, 11), box=(0, 0, 2.6, 1.45))
    xt = [0, 30, 60, 90, 120, 150, 180]
    f.axes(r"\theta", r"\tau", "", r"N\,m", xticks=xt, yticks=[0, 2, 4, 6, 8, 10],
           xticklabels=[rf"{t}^\circ" for t in xt], over=(0.15, 0.12))
    f.curve(lambda t: tau(SP_F, SP_R, t), 0, 180, color="accent")
    for t, words, pos in ((SA_TH, "8.7", "below right"), (90.0, "10", "above")):
        y = tau(SP_F, SP_R, t)
        c.path([tuple(f(t, 0)), tuple(f(t, y))], color="muted", width=style.CTRL, dash="dashed")
        f.point(t, y, words, pos=pos, color="accent")
