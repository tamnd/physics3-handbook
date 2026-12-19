"""E1, Chapter 3, fig:gau-carnegie. The fair-weather field near the ground over the oceans against universal time,
from the cruise of the research ship Carnegie in 1928 and 1929 as reanalysed by Harrison (2013): the 24 hourly
values of his Table 5 (dots), the annual harmonic fit of his Table 4 (curve), and the band from the least to the
largest of the 12 seasonal fits. The field points down. The right scale is the charge per area on the sea under it,
sigma = eps0 E from Gauss's law (a pillbox at the surface), as a size: the charge is negative. The mean field of the
annual fit is 132.2 V/m (assert), which gives sigma = 1.17 nC/m^2."""

import numpy as np
from _e1_03 import EPS0, Frame, carnegie

from phb.figlib import WIDE, figure, style, tint

D = carnegie()
UT, T5, FIT, LO, HI = D.T
assert len(UT) == 24 and abs(FIT.mean() - 132.2) < 0.05
assert abs(EPS0 * 132.2 * 1e9 - 1.17) < 0.005
SIG = (0.8, 1.0, 1.2, 1.4)  # nC/m^2 on the right scale

ALT = ("A graph of the fair-weather field over the oceans, in volts per metre, against universal time over one day. "
       "The hourly values rise from about 111 at 3 hours to about 156 at 19 hours and fall again. A smooth curve "
       "fits them, and a light band around it shows the spread between the seasons. A scale on the right gives the "
       "charge per square metre on the sea, from 0.8 to 1.4 nanocoulombs.")


@figure("e1-03-carnegie", size=(WIDE, 2.5), alt=ALT)
def curve(c):
    f = Frame(c, (0, 24), (80, 165), (0, 0, 4.2, 2.5))
    f.axes(r"t\ (\mathrm{h,\ UT})", r"E\ (\mathrm{V/m})", xticks=(0, 6, 12, 18, 24), yticks=(80, 100, 120, 140, 160))
    band = f.pts(UT, HI) + f.pts(UT[::-1], LO[::-1])
    c.path(band, color=None, closed=True, fill=tint("accent", 0.8), layer=1)
    f.curve(UT, FIT, color="accent")
    for t, v in zip(UT, T5):
        f.mark(t, v, color="ink")
    x1 = f(24, 80)[0]
    c.path([f(24, 80), f(24, 165)], color="ink", width=style.AXIS, layer=0)
    for s in SIG:
        p = (x1, f(0, s * 1e-9 / EPS0)[1])
        c.tick(p, (1, 0))
        c.label(p, f"{s:.1f}", pos="right", gap=2.6, tick=True)
    c.label((x1, f(0, 165)[1] + 0.15), r"|\sigma|\ (\mathrm{nC/m^2})", pos="above", gap=1)
    c.text(f(15.5, 102), "range of the seasons", pos="center", color="mutedtext")
    c.text(f(7.5, 135), "annual fit", pos="center", color="accent")
