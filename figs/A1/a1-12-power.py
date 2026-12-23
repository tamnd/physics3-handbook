"""A1, Chapter 12, fig:bbg-power. The angular power spectrum of the temperature of the cosmic microwave background
measured by Planck: D_l = l (l + 1) C_l / (2 pi) in uK^2 against the multipole l, the number of ripples around the
sky; a pattern of multipole l has spots about 180 degrees / l across (the top axis).

Data: data/A1/planck-tt, the binned TT spectrum of Planck 2018 (planck2020v, Figure 1; the file
COM_PowerSpect_CMB-TT-binned_R3.01.txt of the Planck Legacy Archive): 83 bins of about 30 multipoles from l = 48 to
2499, each with its 1-sigma error, and the best-fit LCDM model of Planck 2018 (planck2020) at the same l, drawn as a
line through the bins. Credit: ESA, Planck Collaboration. The archive is under CC BY-NC 3.0 IGO
(data/A1/planck-tt/LICENSE.md); a commercial edition needs the leave of ESA.

Numbers checked below: 83 bins; the highest bin at l = 225 (5793 +- 87 uK^2); the vertex of the parabola through
the three highest neighbouring bins at l = 223 (data) and l = 221 (best fit), which the figure marks as l of about
220, spots about 180 / 220 = 0.8 degree across, "about 1 degree" in the text.
"""

import os

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

D = ph.read_table(os.path.join(s.DATA, "planck-tt", "extract", "planck-tt-binned.csv"))
L, DL, SIG, FIT = D["ell"], D["Dl_uK2"], D["sigma_uK2"], D["bestfit_uK2"]
assert len(L) == 83 and 47 < L[0] < 48 and 2498 < L[-1] < 2500


def vertex(y) -> float:
    k = int(np.argmax(y))
    a, b, c = np.polyfit(L[k - 1:k + 2], y[k - 1:k + 2], 2)
    return -b / (2 * a)


K = int(np.argmax(DL))
assert abs(L[K] - 225.16) < 0.01 and abs(DL[K] - 5793.4) < 0.1 and abs(SIG[K] - 87.13) < 0.01
V_DATA, V_FIT = vertex(DL), vertex(FIT)
assert abs(V_DATA - 223.3) < 0.2 and abs(V_FIT - 220.8) < 0.2, (V_DATA, V_FIT)
assert abs(180 / 220 - 0.82) < 0.01

XR, YR = (0.0, 2550.0), (0.0, 6600.0)
# no tick at l = 180 (1 degree): its label would sit on the title of the y axis; the first peak says "about 1"
ANGLES = [(360.0, r"0.5^{\circ}"), (900.0, r"0.2^{\circ}"), (1800.0, r"0.1^{\circ}")]

ALT = ("A graph of the strength of the ripples of the cosmic microwave background against their multipole, from 0 to "
       "2500, with the angular size of the spots along the top, from half a degree to a tenth of a degree. The "
       "83 points of Planck, with small error bars, follow a smooth line, the best-fitting model. They rise to a "
       "tall first peak of about 5800 square microkelvin at a multipole of about 220, marked as spots about 1 "
       "degree across, then show a row of smaller peaks, near 540, 810, 1130 and 1440, that die away toward 2500. "
       "A note credits the data to ESA and the Planck Collaboration.")


@figure("a1-12-power", size=(FULL + 0.05, 2.9), aspect="auto", alt=ALT)
def power(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.4, 4.3))
    f.axes(r"\ell", r"D_\ell\;(\mu\mathrm{K}^{2})", "", "", xticks=[0, 500, 1000, 1500, 2000, 2500],
           yticks=[0, 2000, 4000, 6000])
    for ell, lab in ANGLES:
        c.tick(f(ell, YR[1]), (0, 1))
        c.label(f(ell, YR[1]), lab, pos="above", size="footnotesize", gap=2.6, tick=True)
    c.path([f(XR[0], YR[1]), f(XR[1], YR[1])], color="ink", width=style.AXIS)
    c.label(f(XR[1], YR[1]) + (0.15, 0), r"\theta", pos="right")
    f.curve(lambda x: float(np.interp(x, L, FIT)), L[0], L[-1], color="accent", n=600)
    f.errorbars(L, DL, SIG, color="ink", r=1.2, cap=1.8)
    c.path([f(220, 0), f(220, 5800)], color="muted", width=style.CONSTR, dash="dotted")
    c.text(f(300, 5900), "first peak", pos="right", size="footnotesize")
    c.label(f(300, 5350), r"\ell\approx 220,\ \text{about}\ 1^{\circ}", pos="right", size="footnotesize")
    c.text(f(XR[1], 4800), "Planck 2018: ESA, Planck Collaboration", pos="left", size="footnotesize",
           color="muted")
