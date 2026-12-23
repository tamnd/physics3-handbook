"""A1, Chapter 11, fig:hub-pl-gaia. The law of Leavitt for the Cepheids of the Galaxy: the absolute magnitude M_V
against log10 P for the 230 stars of data/A1/cepheids-gaia whose Gaia DR3 parallax (vallenari2023), with the
correction of Cruz Reyes and Anderson (2023), is at least ten times its error. M_V = V - 3.1 E(B-V)
+ 5 log10(parallax / mas) - 10, with V and E(B-V) of Groenewegen (2018). The bars are the errors from the parallax
alone, (5 / ln 10)(error / parallax).

The solid line is the weighted fit of pl_fit (_a1_11), M_V = -3.96 - 2.42 (log10 P - 1), rms 0.32 mag. The dashed
line is the law of Cruz Reyes and Anderson (2023, Table 11), M_V = -4.377 - 2.553 (log10 P - 1). The program checks
the numbers of sec:hub-cepheids: 230 stars of 235, the coefficients, the rms and the median error of 0.09 mag.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_04 import legend
from _a1_11 import LAW, LAW_CRA, cepheids, pl_fit

ST = cepheids()
A, B, SA, SB, RMS, N = pl_fit()
assert N == 230 and (round(A, 2), round(B, 2)) == LAW and round(RMS, 2) == 0.32
assert round(float(np.median([s["s"] for s in ST])), 2) == 0.09
XR, YR = (-0.5, 1.0), (-1.5, -7.0)

ALT = ("A graph of absolute magnitude, minus 1.5 at the bottom and minus 7 at the top, so that brighter is "
       "higher, against the logarithm of the period from 0.5 to 2, that is from 3 to 100 days. About two hundred "
       "dots with short error bars form a band that rises from the lower left, near magnitude minus 2.5 at 4 "
       "days, to the upper right, near minus 6 at 50 days. A solid straight line runs through the middle of the "
       "band. A dashed line, the published law, runs parallel to it and about 0.4 magnitudes higher. A legend at "
       "the upper left names the two lines. Z Lacertae is marked near the middle, at 11 days.")


@figure("a1-11-pl-gaia", size=(4.25, 3.0), aspect="auto", alt=ALT)
def pl(c):
    f = ph.Frame(c, XR, YR, box=(0.0, 0.0, 3.5, 2.5))
    f.axes(r"\log_{10} P", r"M_V", "", "", xticks=[-0.5, 0.0, 0.5, 1.0], xticklabels=["0.5", "1", "1.5", "2"],
           yticks=[-2, -3, -4, -5, -6, -7], grid=False, over=(0.12, 0.1))
    for s in ST:
        f.errorbars([s["x"]], [s["M"]], yerr=[s["s"]], color="series1", r=0.9, cap=0.0)
    f.curve(lambda x: A + B * x, XR[0], XR[1], color="ink", width=style.CURVE)
    f.curve(lambda x: LAW_CRA[0] + LAW_CRA[1] * x, XR[0], XR[1], color="muted", width=style.CURVE, dash="dashed")
    z = [s for s in ST if s["name"] == "Z Lac"][0]
    p = f(z["x"], z["M"])
    c.point(p, color="ink", r=1.8, hollow=True)
    q = f(z["x"] - 0.22, z["M"] - 0.95)
    c.path([q, p], color="ink", width=style.CTRL)
    c.text(q, "Z Lac", pos="above", size="footnotesize", gap=1)
    legend(c, f(-0.45, -6.75), [("this fit", "ink", "solid", style.CURVE),
                                ("Cruz Reyes and Anderson", "muted", "dashed", style.CURVE)], step=0.2, length=0.3)
