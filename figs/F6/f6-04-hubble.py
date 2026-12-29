"""F6, Chapter 4, fig:bay-hubble. The posterior of the Hubble constant from DES-SN5YR, and five values of it.

(a) The posterior of H0 from the 955 supernovae below z = 0.5, with q0 and the absolute magnitude M integrated out:
the marginal of the offset from Section 4.3, M = -19.253 +- 0.027 of SH0ES, and a flat prior on H0, as PostH0 of
examples/F6/posterior. It is 71.27 +- 0.93 km/s/Mpc; the shaded band is its interval of highest density at 68
percent, 70.33 to 72.17. The bars give Planck, 67.4 +- 0.5, and SH0ES, 73.04 +- 1.04. (b) Five values with their
standard deviations: Planck; the slice at q0 = -0.55, 72.13; the 197 supernovae below z = 0.1 with q0 = -0.449,
71.01; the marginal of panel (a); SH0ES. The three values from DES use the same M, so their sds hold its 0.89.
"""
import numpy as np

from _f6_04 import DH, H0_FIVE, HS, PH, at, hpd

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LO, HI = hpd(HS, PH, DH, 0.68)
assert (round(LO, 2), round(HI, 2)) in {(70.33, 72.17), (70.32, 72.18), (70.33, 72.18), (70.32, 72.17)}
NAMES = ["\\text{Planck}", "q_0 = -0.55", "z < 0.1", "\\text{marginal}", "\\text{SH0ES}"]

ALT = ("Two graphs of the Hubble constant from 66 to 76 km/s/Mpc. (a) A bell-shaped density that peaks at 71.3 with "
       "a height of 0.43; a shaded band under it runs from 70.3 to 72.2. Above the curve, a short bar at 67.4 marks "
       "Planck and a longer bar from 72.0 to 74.1 marks SH0ES. (b) Five dots with horizontal error bars, one per "
       "row: Planck at 67.4 with a short bar, then three values from DES at 72.1, 71.0 and 71.3 with bars of about "
       "0.9, and SH0ES at 73.0 with a bar of 1.0.")


def bar(c, f, x, sd, y, color, cap):
    """A horizontal bar from x - sd to x + sd at the height y, with short end marks."""
    c.segment(f(x - sd, y), f(x + sd, y), color=color, width=style.CTRL)
    for v in (x - sd, x + sd):
        c.segment(f(v, y - cap), f(v, y + cap), color=color, width=style.CTRL)


@figure("f6-04-hubble", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def hubble(a, b):
    f = ph.Frame(a, (66, 76), (0, 0.6), box=(0, 0, 2.3, 1.7))
    f.axes("H_0", "\\text{density}", "km/s/Mpc", "", xticks=[66, 68, 70, 72, 74, 76], yticks=[0, 0.2, 0.4, 0.6],
           grid=False, over=0.1)
    xs = np.linspace(LO, HI, 80)
    a.region([f(LO, 0)] + [f(x, float(at(HS, PH, DH, x))) for x in xs] + [f(HI, 0)], color="accent")
    keep = (HS >= 66) & (HS <= 76)
    f.curve((HS[keep], PH[keep]), color="accent")
    for (x, sd), name in ((H0_FIVE[0], NAMES[0]), (H0_FIVE[4], NAMES[4])):
        bar(a, f, x, sd, 0.5, "ink", 0.015)
    a.label(f(67.9, 0.5), NAMES[0], pos="right", size="footnotesize")
    a.label(f(73.04, 0.515), NAMES[4], pos="above", size="footnotesize")
    a.caption = "DES-SN5YR"
    g = ph.Frame(b, (66, 76), (0.4, 5.6), box=(0, 0, 2.3, 1.7))
    g.axes("H_0", "", "km/s/Mpc", "", xticks=[66, 68, 70, 72, 74, 76], yticks=[1, 2, 3, 4, 5],
           yticklabels=[""] * 5, grid=False, over=0.1)
    for i, ((x, sd), name) in enumerate(zip(H0_FIVE, NAMES)):
        y = 5 - i
        color = "accent" if i == 3 else "ink"
        bar(b, g, x, sd, y, color, 0.1)
        g.point(x, y, color=color)
        if i == 0:
            b.label(g(x + sd, y), name, pos="right", size="footnotesize", color=color)
        else:
            b.label(g(x - sd, y), name, pos="left", size="footnotesize", color=color)
    b.caption = "five values"
