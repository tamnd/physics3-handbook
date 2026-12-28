"""F5, Chapter 5, fig:qdr-opening. A simulated accelerometer at rest for one hour, integrated twice.

The readings are simulated as in Example_drift of examples/F5/quad: one every 0.01 s, the offset b = 0.0163 m/s^2 and
a random error of standard deviation 0.0314 m/s^2 from SplitMix with the seed 2026. (a) The position error b t^2/2 in
km for b = 0.0163 m/s^2 (ink) and for the residual 0.0017 m/s^2 left after the offset is subtracted (accent).
(b) The position from the random errors by themselves, the running trapezoid rule applied twice to the readings of
Example_drift less b, drawn every 6 s, with the band of one standard deviation +-sigma sqrt(dt t^3/3) shaded.
"""

import math

from _f5_05 import SplitMix, running

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DT, B, RES, SIGMA = 0.01, 0.0163, 0.0017, 0.0314
_g = SplitMix(2026)
E = [SIGMA * _g.gauss() for _ in range(360001)]
XN = running(running(E, DT), DT)
STEP = 600
TS = [i * DT / 60 for i in range(0, 360001, STEP)]
XS = [XN[i] for i in range(0, 360001, STEP)]


def band(t):
    return SIGMA * math.sqrt(DT * t ** 3 / 3)


assert round(XN[-1]) == 206 and round(band(3600)) == 392
assert round(B * 3600 ** 2 / 2 / 1000, 1) == 105.6 and round(RES * 3600 ** 2 / 2 / 1000) == 11

ALT = ("Two graphs against time in minutes, from 0 to 60. Left: position error in kilometres, from 0 to 110. A black "
       "curve rises from 0 like a parabola to about 106 at 60 minutes and is labelled with the offset 0.0163 metres "
       "per second squared. An accent curve rises the same way to about 11 and is labelled with the residual 0.0017 "
       "metres per second squared. Right: position error in metres, from -600 to 600. A shaded band opens from 0 "
       "to about plus and minus 390 at 60 minutes. A black wiggly curve starts at 0, stays inside the band and ends "
       "near 200.")


@figure("f5-05-opening", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def opening(a, b):
    g = ph.Frame(a, (0, 62), (0, 115), box=(0, 0, 2.3, 1.7))
    g.axes("t", "x", "min", "km", xticks=[0, 20, 40, 60], yticks=[0, 50, 100], grid=False)
    g.curve(lambda t: B * (60 * t) ** 2 / 2000, 0, 60, color="ink", width=style.CURVE)
    g.curve(lambda t: RES * (60 * t) ** 2 / 2000, 0, 60, color="accent")
    a.label(g(42, 72), "b = 0.0163\\ \\mathrm{m/s^2}", pos="left")
    a.label(g(60, 11), "0.0017\\ \\mathrm{m/s^2}", pos="above left", color="accent")
    a.caption = "the offset"
    h = ph.Frame(b, (0, 62), (-600, 600), box=(0, 0, 2.3, 1.7))
    h.axes("t", "x", "min", "m", xticks=[0, 20, 40, 60], yticks=[-400, 0, 400], grid=False, xat=-600)
    up = h.fn(lambda t: band(60 * t), 0, 60)
    lo = h.fn(lambda t: -band(60 * t), 0, 60)
    b.region(list(up) + list(lo[::-1]), color="accent")
    h.curve((TS, XS), color="ink", width=style.VECTOR)
    b.label(h(30, band(1800)), "\\pm\\sigma_x", pos="above left", color="accent")
    b.caption = "the random error"
