"""M2, Chapter 6, fig:weq-large-pluck. Two limits of the linear wave equation, for slopes that are not small.

(a) The error of the step sin(theta) = tan(theta) of sec:weq-string, (tan - sin)/tan = 1 - cos(theta), against the
slope tan(theta): 0.5 percent at a slope of 0.1, 4.2 percent at 0.3 and 10.6 percent at 0.5. (b) The rise of the
tension of the guitar string of _m2_06 (EA = 14137 N, F_T = 70 N, L = 0.65 m) when its middle is pulled aside by h:
the string stretches by 2h^2/L, so Delta F_T / F_T = 2 EA h^2 / (L^2 F_T); 0.86 percent at h = 3 mm and 9.6 percent
at 10 mm.
"""

import math

from _m2_06 import EA_GUITAR, FT_GUITAR, L_GUITAR

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A graph of the error of the small-slope step, in percent, against the slope of the string from 0 to "
       "0.5. It starts at zero and grows faster and faster, to about 11 percent at a slope of 0.5. (b) A graph of "
       "the rise of the tension of a guitar string, in percent, against how far its middle is pulled aside, from 0 "
       "to 10 millimetres. It is a parabola: below 1 percent for 3 millimetres, near 10 percent for 10 "
       "millimetres.")


def slope_err(s):
    return 100 * (1 - 1 / math.sqrt(1 + s * s))


def rise(h_mm):
    h = h_mm * 1e-3
    return 100 * 2 * EA_GUITAR * h * h / (L_GUITAR ** 2 * FT_GUITAR)


assert abs(slope_err(0.1) - 0.50) < 0.01 and abs(slope_err(0.3) - 4.2) < 0.05 and abs(slope_err(0.5) - 10.6) < 0.05
assert abs(rise(3) - 0.86) < 0.005 and abs(rise(10) - 9.6) < 0.05


@figure("m2-06-large-pluck", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def large_pluck(a, b):
    f = ph.Frame(a, (0, 0.5), (0, 12), box=(0, 0, 3.2, 2.0))
    f.axes("\\tan\\theta", "1 - \\cos\\theta", "", "\\%", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5),
           xticklabels=("0", "0.1", "0.2", "0.3", "0.4", "0.5"), yticks=(0, 4, 8, 12), over=0.25)
    f.curve(slope_err, 0, 0.5, color="accent")
    f.point(0.1, slope_err(0.1), color="accent", r=2.2)
    f.point(0.3, slope_err(0.3), color="accent", r=2.2)
    a.caption = "$\\sin\\theta$ in place of $\\tan\\theta$"

    g = ph.Frame(b, (0, 10), (0, 12), box=(0, 0, 3.2, 2.0))
    g.axes("h", "\\Delta F_\\mathrm{T}/F_\\mathrm{T}", "mm", "\\%", xticks=(0, 2, 4, 6, 8, 10),
           yticks=(0, 4, 8, 12), over=0.25)
    g.curve(rise, 0, 10, color="accent")
    g.point(3, rise(3), color="accent", r=2.2)
    b.caption = "the tension of a plucked string"
