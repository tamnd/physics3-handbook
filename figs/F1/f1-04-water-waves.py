"""F1, Chapter 4, fig:dan-water-waves. The speed of waves on water against the wavelength from 1 mm to 100 m, on
log-log axes, for water at 20 degrees C with the values of the text. The dashed lines are the two terms of
eq:dan-water only, the ripples sqrt(2 pi gamma/(rho lambda)) and the gravity waves sqrt(g lambda/(2 pi)); the curve
is the square root of the sum of their squares. Its lowest point, at the wavelength where the terms are equal, is
marked.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_04 import LAM_X, V_MIN, gravity_term, ripple_term, wave_speed

XR, YR = (1e-3, 100), (0.1, 30)
LAMS = [10 ** (-3 + 5 * i / 200) for i in range(201)]

ALT = ("A graph on log axes of speed in metres per second, from 0.1 to 30 up, against wavelength, from 1 mm to "
       "100 m across. A grey dashed line falls from the upper left, marked ripples, slope minus 1/2, and a grey "
       "dashed line rises to the upper right, marked gravity waves, slope 1/2. The two lines cross near 2 cm. A curve "
       "in the accent follows the falling line at the left and the rising line at the right, and passes above the "
       "crossing. Its lowest point, marked with a dot, is a little above the crossing.")


@figure("f1-04-water-waves", size=(FULL, 2.8), alt=ALT)
def water_waves(c):
    f = Frame(c, XR, YR, (0, 0, 4.3, 2.2), logx=True, logy=True)
    xl = [rf"{n}\ \mathrm{{{u}}}" for n, u in ((1, "mm"), (1, "cm"), (10, "cm"), (1, "m"), (10, "m"), (100, "m"))]
    f.axes(xlabel="wavelength", ylabel="speed (m/s)", xticks=[1e-3, 1e-2, 1e-1, 1, 10, 100],
           yticks=[0.1, 0.3, 1, 3, 10, 30], xticklabels=xl,
           yticklabels=["0.1", "0.3", "1", "3", "10", "30"])
    rip = [lam for lam in LAMS if 0.1 <= ripple_term(lam) <= 30]
    grv = [lam for lam in LAMS if 0.1 <= gravity_term(lam) <= 30]
    c.path([f(lam, ripple_term(lam)) for lam in (rip[0], rip[-1])], color="muted", width=0.8, dash="dashed")
    c.path([f(lam, gravity_term(lam)) for lam in (grv[0], grv[-1])], color="muted", width=0.8, dash="dashed")
    c.path([f(lam, wave_speed(lam)) for lam in LAMS], color="accent", width=1.2)
    f.mark(LAM_X, V_MIN, color="accent", r=2.2)
    c.text(f(1e-3 * 2.2, ripple_term(2.2e-3)), "ripples, slope $-1/2$", pos="right", gap=8, color="mutedtext")
    c.text(f(3, gravity_term(3)), "gravity waves, slope $1/2$", pos="below right", gap=6, color="mutedtext")
