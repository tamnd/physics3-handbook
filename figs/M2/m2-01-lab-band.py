"""M2, Chapter 1, fig:sho-lab-band. Simulated readings of the second part of the lab, the rubber band, with the
spring of the first part for comparison (_m2_01_lab). Not a measurement.

(a) The force F = m g on the band and on the spring against the stretch x at rest. The spring points lie on the
straight line F = k x with k = 24.1 N/m, the value of the dynamic fit. The band points lie on the stiffening model
curve F = 15 x + 400 x^3 (N, x in m) of _m2_01_lab. (b) The period against the hanging mass. The spring points follow
T = 2 pi sqrt((m + m_eff)/k) with k = 24.1 N/m and m_eff = 16.8 g, which rises by about 45 per cent from the lightest
to the heaviest load. The band points rise by about 12 per cent and lie on no curve of that form, because the band is
stiffer at each larger load.
"""

import math

from _m2_01_lab import BAND_T, BAND_X, G, K_FIT, M, MEFF_FIT, T, X, band_force

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SPRING, BAND = "series1", "series3"
assert 1.40 < T[-1] / T[0] < 1.50 and 1.10 < BAND_T[-1] / BAND_T[0] < 1.14

ALT = ("Simulated readings, not a measurement. (a) A graph of the force in newtons, from 0 to 5, against the stretch in centimetres, from 0 to 20. The spring "
       "points lie on a straight line through the origin, from 8.4 centimetres at 2 newtons to 18.4 centimetres at 4.5 "
       "newtons. The band points lie on a curve through the origin that bends upward, from 10.3 centimetres at 2 "
       "newtons to only 17 centimetres at 4.5 newtons. (b) A graph of the period in seconds, from 0.5 to 0.9, against "
       "the hanging mass in kilograms, from 0.2 to 0.46. The spring points rise along a curve from 0.60 to 0.88 "
       "seconds. The band points rise much less, from 0.54 to 0.61 seconds.")


@figure("m2-01-lab-band", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def band(a, b):
    f = ph.Frame(a, (0, 20), (0, 5), box=(0, 0, 3.1, 2.1))
    f.axes("x", "F", "cm", "N", xticks=[0, 5, 10, 15, 20], yticks=[0, 1, 2, 3, 4, 5])
    f.curve(lambda x: K_FIT * x / 100, 0, 20, color=SPRING, width=style.CTRL)
    f.curve(lambda x: band_force(x / 100), 0, 18.3, color=BAND, width=style.CTRL, dash="dashed")
    for x, m in zip(X, M):
        f.point(float(x), float(m * G), r=1.8, color=SPRING)
    for x, m in zip(BAND_X, M):
        f.point(float(x), float(m * G), r=1.8, color=BAND, hollow=True)
    a.text(f(19.0, K_FIT * 0.19), "spring", pos="below right", size="small", color=SPRING, gap=3)
    a.text(f(12.0, band_force(0.12)), "band", pos="below right", size="small", color=BAND, gap=4)
    a.caption = "force and stretch"

    g = ph.Frame(b, (0.18, 0.48), (0.5, 0.9), box=(0, 0, 3.1, 2.1))
    g.axes("m", "T", "kg", "s", xticks=[0.2, 0.3, 0.4], yticks=[0.5, 0.6, 0.7, 0.8, 0.9])
    g.curve(lambda m: 2 * math.pi * math.sqrt((m + MEFF_FIT) / K_FIT), 0.19, 0.47, color=SPRING, width=style.CTRL)
    for m, t in zip(M, T):
        g.point(float(m), float(t), r=1.8, color=SPRING)
    for m, t in zip(M, BAND_T):
        g.point(float(m), float(t), r=1.8, color=BAND, hollow=True)
    b.text(g(0.47, 0.875), "spring", pos="below", size="small", color=SPRING, gap=6)
    b.text(g(0.47, 0.605), "band", pos="above", size="small", color=BAND, gap=6)
    b.caption = "the period"
