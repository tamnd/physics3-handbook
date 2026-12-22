"""Q1, Chapter 1, fig:cri-firas. The spectrum of the cosmic microwave background from FIRAS (data/Q1/cobe-firas) and
the Rayleigh-Jeans law at 2.725 K, the blackbody temperature of the file.

The program checks the numbers of the alt text: the first point near 200 MJy/sr at 68 GHz, the peak near 384 MJy/sr
near 160 GHz, the Rayleigh-Jeans value 388 MJy/sr at the first point, the curve leaving the top (800 MJy/sr) near
100 GHz, and that the law lies above every point. The moving figure rayleigh-jeans draws the same plot with a slider.
"""

import math

from _q1_01 import C, K_B, MJY, T_CMB, firas, rj_nu

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PTS = firas()
NU0, I0, _ = PTS[0]
PEAK = max(PTS, key=lambda p: p[1])
assert abs(NU0 - 68.05) < 0.1 and abs(I0 - 200.7) < 0.1
assert 150 < PEAK[0] < 170 and 380 < PEAK[1] < 390
assert round(rj_nu(NU0 * 1e9, T_CMB) / MJY) == 388
YMAX = 800.0
NU_TOP = math.sqrt(YMAX * MJY * C ** 2 / (2 * K_B * T_CMB)) / 1e9
assert 95 < NU_TOP < 100
assert all(rj_nu(nu * 1e9, T_CMB) / MJY > i for nu, i, _ in PTS)
assert PTS[-1][0] > 635 and PTS[-1][1] < 5

ALT = ("A plot of brightness in MJy per steradian against frequency from 0 to 650 GHz. The FIRAS points rise "
       "from about 200 at 68 GHz to a peak of about 384 near 160 GHz and fall to near zero at 640 GHz. The "
       "Rayleigh-Jeans curve for 2.725 K is a parabola that starts at about 388 at 68 GHz, already above the "
       "points, and leaves the top of the plot near 100 GHz.")


@figure("q1-01-firas", size=(FULL, 2.5), alt=ALT)
def firas_plot(c):
    g = ph.Frame(c, (0, 650), (0, YMAX), box=(0, 0, 9.0, 3.2))
    g.axes(r"\nu", r"B_\nu", "GHz", "MJy/sr", xticks=[0, 100, 200, 300, 400, 500, 600], yticks=[0, 200, 400, 600, 800])
    g.curve(lambda nu: rj_nu(nu * 1e9, T_CMB) / MJY, 0, NU_TOP, color="series2")
    c.label(g(NU_TOP, YMAX), r"\text{Rayleigh-Jeans},\ 2.725\ \mathrm{K}", pos="right", color="series2")
    g.errorbars([p[0] for p in PTS], [p[1] for p in PTS], [p[2] for p in PTS], color="series1", r=1.8)
    c.text(g(330, 300), "FIRAS", pos="right", color="series1")
