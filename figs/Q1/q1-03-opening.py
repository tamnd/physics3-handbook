"""Q1, Chapter 3, fig:bbr-opening. The spectrum of the cosmic microwave background from FIRAS (data/Q1/cobe-firas),
with the error bars drawn 400 times longer than they are, and the spectrum of a black body at 2.725 K, the
temperature of the file.

The program checks the numbers of the alt text: 43 points from 68 to 640 GHz, the peak near 384 MJy/sr near
160 GHz, the error bar at the peak after the factor 400 (about 7 MJy/sr), the longest one at 640 GHz (about
113 MJy/sr), and that the curve passes within three true standard uncertainties of every point.
"""

from _q1_03 import MJY, b_nu, firas

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

PTS = firas()
K = 400
assert len(PTS) == 43 and 67 < PTS[0][0] < 69 and 635 < PTS[-1][0] < 645
PEAK = max(PTS, key=lambda p: p[1])
assert 150 < PEAK[0] < 170 and 380 < PEAK[1] < 390
T = 2.725
assert 6 < K * PEAK[2] < 8 and 110 < K * PTS[-1][2] < 115
assert all(abs(b_nu(nu * 1e9, T) / MJY - i) < 3 * s for nu, i, s in PTS)

ALT = ("A plot of brightness in MJy per steradian, from 0 to 400, against frequency from 0 to 700 GHz. 43 points "
       "from 68 to 640 GHz rise to a peak of about 384 near 160 GHz and fall to near zero. Each point has a "
       "vertical error bar drawn 400 times longer than the measured uncertainty. Near the peak the bars are a few "
       "units long; the last few points, above 600 GHz, have the longest bars, up to about 110. A smooth curve for a black body at 2.725 K passes through every error bar.")


@figure("q1-03-opening", size=(FULL, 2.5), alt=ALT)
def opening(c):
    g = ph.Frame(c, (0, 700), (0, 420), box=(0, 0, 9.0, 3.2))
    g.axes(r"\nu", r"B_\nu", "GHz", "MJy/sr", xticks=[0, 100, 200, 300, 400, 500, 600, 700],
           yticks=[0, 100, 200, 300, 400])
    g.curve(lambda nu: b_nu(max(nu, 1e-3) * 1e9, T) / MJY, 1, 700, color="series2")
    c.text(g(330, 230), r"black body, $T = 2.725\ \mathrm{K}$", pos="right", color="series2", size="footnotesize")
    g.errorbars([p[0] for p in PTS], [p[1] for p in PTS], [K * p[2] for p in PTS], color="series1", r=1.6)
    c.text(g(330, 330), r"FIRAS, error bars $\times 400$", pos="right", color="series1", size="footnotesize")
