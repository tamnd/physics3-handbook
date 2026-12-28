"""F6, Chapter 3, fig:nlf-trap. The damped sine A exp(-t) cos(2 pi f t) fitted from two starts.

The 61 readings are simulated with A = 1, f = 2 Hz and u = 0.05. (a) The readings with the fit of LM from A = 0.5,
f = 1.5 Hz (solid: A = 1.040, f = 2.007 Hz, chi-square 64.1) and the fit from A = 0.5, f = 3.5 Hz (dashed:
A = 0.128, f = 3.469 Hz, chi-square 2419.2). (b) The profile of the chi-square: at each f the amplitude takes its
best value, which a line fit gives. It has a sharp minimum at 2.007 Hz. (c) The same profile near the false minima,
at 3.469 and 4.183 Hz, with humps at 3.180 and 3.824 Hz. The dashed level is the chi-square of A = 0, no signal at
all, 2455.2: the false minima are barely below it.
"""
import numpy as np

from _f6_03b import PB, PG, RING_T, RING_Y, profile, ring, ring_chi2

THIRD = (0.15251528, 4.18256553)

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FS = np.linspace(0.5, 4.5, 801)
PROF = np.array([profile(f)[1] for f in FS])
ZERO = ring_chi2(0, 1)
assert round(ZERO, 1) == 2455.2 and abs(FS[np.argmin(PROF)] - 2.0074) < 0.005

ALT = ("Three graphs of simulated readings. (a) Against time from 0 to 3 s, 61 dots swing up and down inside a "
       "shrinking envelope, from 1 at the start to near 0 at 3 s, with six peaks. A solid curve follows them. A "
       "dashed curve stays small, below 0.13, and swings faster, out of step with the dots. (b) The chi-square, "
       "from 0 to 2600, against the frequency from 0.5 to 4.5 Hz: the curve is high and flat at about 2400 almost "
       "everywhere, with one narrow dip to 64 at 2.0 Hz. (c) The same curve from 2.8 to 4.6 Hz, with the "
       "chi-square from 2380 to 2470: it falls from the top edge into a shallow dip at 3.47 Hz, rises over a low "
       "hump, and dips again at 4.18 Hz, slightly lower. A dashed level at 2455, labelled A = 0, runs above both "
       "dips.")


@figure("f6-03-trap", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def trap(a, b, c):
    f = ph.Frame(a, (0, 3), (-0.8, 1.1), box=(0, 0, 1.45, 1.25))
    f.axes("t", "y", "s", "", xticks=[0, 1, 2, 3], yticks=[-0.5, 0, 0.5, 1], grid=False, over=0.1)
    a.segment(f(0, 0), f(3, 0), color="light", width=style.GRID)
    ts = np.linspace(0, 3, 600)
    f.curve((ts, ring(ts, PB)), color="ink", dash="dashed", width=style.VECTOR)
    f.curve((ts, ring(ts, PG)), color="accent")
    for t, y in zip(RING_T, RING_Y):
        f.point(t, y, r=1.0, color="ink")
    a.caption = "two fits"
    g = ph.Frame(b, (0.5, 4.5), (0, 2600), box=(0, 0, 1.45, 1.25))
    g.axes("f", "\\chi^2", "Hz", "", xticks=[1, 2, 3, 4], yticks=[0, 1000, 2000], grid=False, over=0.1)
    g.curve((FS, PROF), color="accent")
    g.point(PG[1], ring_chi2(*PG), r=1.5, color="ink")
    b.caption = "the profile"
    h = ph.Frame(c, (2.8, 4.6), (2380, 2470), box=(0, 0, 1.45, 1.25))
    h.axes("f", "\\chi^2", "Hz", "", xticks=[3, 3.5, 4, 4.5], yticks=[2400, 2440], grid=False, over=0.1)
    c.segment(h(2.8, ZERO), h(4.6, ZERO), color="ink", width=style.VECTOR, dash="dashed")
    keep = (FS >= 2.8) & (PROF <= 2470) & (PROF >= 2380)
    h.curve((FS[keep], PROF[keep]), color="accent")
    for p in (PB, THIRD):
        h.point(p[1], ring_chi2(*p), r=1.5, color="ink")
    c.label(h(4.3, ZERO), "A = 0", pos="below")
    c.caption = "the false minima"
