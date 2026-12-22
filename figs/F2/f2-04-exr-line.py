"""F2, Chapter 4, fig:dis-exr-line (exr:dis-fwhm). A Gaussian peak of counts against energy, computed, centred at
662 keV with a full width at half height of 50 keV (sigma = 50 / 2.355 = 21.2 keV), on an axis from 500 keV to
800 keV. A dashed line marks half the peak height; the two points where it meets the curve, 637 keV and 687 keV, are
marked and labelled. The counts are in arbitrary units, with the peak at 1000.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

FWHM = 50.0
SIG = FWHM / (2 * math.sqrt(2 * math.log(2)))
LO, HI = 662 - FWHM / 2, 662 + FWHM / 2
assert round(SIG, 1) == 21.2 and (LO, HI) == (637, 687)
assert abs(math.exp(-0.5 * ((HI - 662) / SIG) ** 2) - 0.5) < 1e-12

ALT = ("A smooth symmetric peak of counts against energy from 500 keV to 800 keV, centred at 662 keV, with its top at "
       "1000. A dashed horizontal line at 500 meets the curve at two points, marked and labelled 637 keV and 687 keV.")


@figure("f2-04-exr-line", size=(WIDE, 2.2), alt=ALT)
def exr_line(c):
    f = ph.Frame(c, (500, 800), (0, 1150), box=(0, 0, 3.6, 1.9))
    f.axes("E", "", "keV", "", xticks=(500, 600, 700, 800), yticks=(0, 500, 1000), grid=False, over=0.1)
    f.curve(lambda e: 1000 * math.exp(-0.5 * ((e - 662) / SIG) ** 2), 500, 800, color="accent", width=style.CURVE)
    c.segment(f(500, 500), f(800, 500), color="muted", width=style.CTRL, dash="dashed")
    for e, side in ((LO, "left"), (HI, "right")):
        c.point(f(e, 500), color="ink")
        c.label(f(e, 500), rf"{e:.0f}\ \mathrm{{keV}}", pos=f"above {side}", gap=3)
