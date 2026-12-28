"""F6, Chapter 4, fig:bay-marginal. A marginal against two slices, and the three centres of a posterior.

(a) The posterior of the offset delta from the 955 supernovae of DES-SN5YR below z = 0.5. The accent curve is the
marginal of the posterior of Section 4.3, with q0 integrated out: 0.0317 +- 0.0082. The solid thin curve is the slice
at the mode q0 = -0.449, 0.0317 +- 0.0045, and the dashed one the slice at q0 = -0.55, 0.0052 +- 0.0045. (b) The
posterior of 12 counts with a flat prior, the gamma density of shape 13, with its mode 12, median 12.668 and mean 13.
(c) The same posterior in tau = 1/mu, proportional to tau^-14 e^(-1/tau), with its mode 1/14, median 1/12.668 and
mean 1/12: the mode and the mean change places, and only the median follows the variable.
"""
import math

import numpy as np

from _f6_04 import MARG2, SLICE_MODE, SLICE_SM, SX2, XS2, gamma_pdf, moments

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MED = 12.668
assert abs(moments(XS2, MARG2, XS2[1] - XS2[0])[1] - 0.0082) < 0.0002 and abs(SX2 - 0.0082) < 0.0002


def tau_pdf(t):
    """The density of tau = 1/mu for the gamma density of shape 13 in mu."""
    return float(np.exp(-14 * math.log(t) - 1 / t - math.lgamma(13)))


ALT = ("Three small graphs. (a) Three bell-shaped curves of the offset delta from -0.01 to 0.065. A low wide accent "
       "curve and a tall narrow solid curve both peak at 0.032; a tall narrow dashed curve peaks at 0.005. (b) A "
       "skewed density of mu from 0 to 30 with three vertical marks close together at 12, 12.7 and 13. (c) A skewed "
       "density of tau from 0.03 to 0.16 with three vertical marks at 0.071, 0.079 and 0.083.")


def clip(x, p, lo=-0.01, hi=0.065):
    """The points of a grid posterior inside the range of panel (a)."""
    keep = (x >= lo) & (x <= hi)
    return x[keep], p[keep]


def marks(c, f, xs, dashes=("solid", "dashed", "dotted")):
    """Vertical lines from the axis to the curve at the mode, the median and the mean."""
    for (x, y), d in zip(xs, dashes):
        c.segment(f(x, 0), f(x, y), color="ink", width=style.CTRL, dash=d)


@figure("f6-04-marginal", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def marginal(a, b, c):
    f = ph.Frame(a, (-0.01, 0.065), (0, 100), box=(0, 0, 1.45, 1.2))
    f.axes("\\Delta", "", "", "", xticks=[0, 0.03, 0.06], yticks=[0, 50, 100], grid=False, over=0.1)
    f.curve(clip(*SLICE_SM[:2]), color="ink", width=style.CTRL, dash="dashed")
    f.curve(clip(*SLICE_MODE[:2]), color="ink", width=style.CTRL)
    f.curve(clip(XS2, MARG2), color="accent")
    a.label(f(0.045, 40), "\\text{marginal}", pos="right", size="footnotesize", color="accent")
    a.caption = "$\\Delta$"
    g = ph.Frame(b, (0, 30), (0, 0.12), box=(0, 0, 1.45, 1.2))
    g.axes("\\mu", "", "", "", xticks=[0, 10, 20, 30], yticks=[0, 0.05, 0.1], grid=False, over=0.1)
    g.curve(lambda m: float(gamma_pdf(m, 13)), 0.05, 30, color="accent", n=300)
    marks(b, g, [(x, float(gamma_pdf(x, 13))) for x in (12, MED, 13)])
    b.caption = "$\\mu$"
    h = ph.Frame(c, (0.03, 0.16), (0, 32), box=(0, 0, 1.45, 1.2))
    h.axes("\\tau", "", "", "", xticks=[0.05, 0.1, 0.15], yticks=[0, 15, 30], grid=False, over=0.1)
    h.curve(tau_pdf, 0.03, 0.16, color="accent", n=300)
    marks(c, h, [(x, tau_pdf(x)) for x in (1 / 14, 1 / MED, 1 / 12)])
    c.caption = "$\\tau = 1/\\mu$"
