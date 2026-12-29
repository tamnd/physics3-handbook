"""E3, Chapter 13, fig:lim-ionosphere. Radio and the ionosphere.

(a) A model layer: a Chapman layer N_e(z) = N_m exp((1 - u - e^-u)/2), u = (z - z_m)/H, with N_m = 1e12 m^-3 at
z_m = 300 km and H = 60 km (a shape for the drawing). The height from 0 to 600 km up, N_e (units of 1e12 m^-3) from
0 to 1.8 along the lower axis, and on the upper axis the plasma frequency f_p = 8.98 Hz sqrt(N_e) (eq:lim-fp,
FP_COEF of _e3_13c) at 3, 6, 8 and 9 MHz. Asserted: f_p = 9.0 MHz at the top of the layer, and 2.8 MHz for
1e11 m^-3 (the text). A wave of 5 MHz turns back at the height where f_p = 5 MHz on the lower side of the layer
(asserted near 200 km): a dotted line from the curve, an arrow up to that height and one back down. A
wave of 10 MHz, above the top f_p, goes straight through. Both arrows stand at the right of the layer.
(b) The extra path Delta L = 40.3 TEC/f^2 (eq:lim-tec) against f from 100 MHz to 10 GHz, both axes logarithmic,
for TEC = 1e16, 1e17 and 1e18 m^-2. The line for 1e17 is in the accent. Asserted: 1.62 m at 1575.42 MHz and
2.67 m at 1227.60 MHz for 1e17; these two points are marked with dots and dotted lines.
"""

import math

import numpy as np

from _e3_13 import W
from _e3_13c import FP_COEF, TEC_COEF
from phb.figlib import figure, style
from phb.figlib import physics as ph

NM, ZM, H = 1e12, 300.0, 60.0
ZS = np.linspace(0, 600, 1201)


def chapman(z):
    u = (np.asarray(z, float) - ZM) / H
    return NM * np.exp(0.5 * (1 - u - np.exp(-u)))


def fp(N):
    return FP_COEF * math.sqrt(N) / 1e6       # MHz


def n_of(f_mhz):
    return (f_mhz * 1e6 / FP_COEF) ** 2


NS = chapman(ZS) / 1e12
assert round(fp(NM), 1) == 9.0 and round(fp(1e11), 1) == 2.8
lo = ZS < ZM
Z5 = float(np.interp(n_of(5.0) / 1e12, NS[lo], ZS[lo]))
assert round(Z5, -1) == 200
L1, L2 = 1575.42, 1227.60
DL = [TEC_COEF * 1e17 / (f * 1e6) ** 2 for f in (L1, L2)]
assert [round(d, 2) for d in DL] == [1.62, 2.67]
BOXA = (0.0, 0.0, 2.1, 2.0)
BOXB = (0.0, 0.0, 2.2, 2.0)

ALT = ("Two graphs. (a) The number of free electrons per cubic metre against the height, from the ground to 600 "
       "kilometres, for a model layer that peaks at 10 to the 12 per cubic metre at 300 kilometres; the upper axis "
       "gives the plasma frequency, 9.0 megahertz at the peak. An arrow for a wave of 5 megahertz goes up to about "
       "200 kilometres, where the plasma frequency is 5 megahertz, and comes back down; an arrow for 10 megahertz "
       "goes straight through. (b) The extra path of a signal against its frequency from 100 megahertz to 10 "
       "gigahertz, on logarithmic axes, as three falling straight lines for total electron contents of 10 to the "
       "16, 17 and 18 per square metre. On the middle line the two navigation frequencies are marked, with 1.62 "
       "metres at 1575 megahertz and 2.67 metres at 1228 megahertz.")


@figure("e3-13-ionosphere", size=(W(1.0), 2.6), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def ionosphere(a, b):
    f = ph.Frame(a, (0, 1.8), (0, 600), box=BOXA)
    f.axes(r"N_\mathrm{e}\;(10^{12}\ \mathrm{m^{-3}})", "", xticks=[0, 0.5, 1.0, 1.5], yticks=[0, 200, 400, 600],
           grid=False, over=(0.12, 0.0))
    a.segment(f(0, 600), f(1.8, 600), color="ink", width=style.AXIS)
    for m in (3, 6, 8, 9):
        x = n_of(m) / 1e12
        a.tick(f(x, 600), (0, -1))
        a.label(f(x, 600), f"{m}", pos="above", size="footnotesize", gap=2.6)
    a.label(f(1.8, 600), r"f_\mathrm{p}\;(\mathrm{MHz})", pos="right", gap=3)
    a.label(f(0, 600) + (0, 0.42), r"z\;(\mathrm{km})", pos="center")
    f.curve((NS, ZS), color="accent", width=style.CURVE)
    x5 = n_of(5.0) / 1e12
    xa, xb = 1.18, 1.45
    a.segment(f(x5, Z5), f(xa + 0.03, Z5), color="muted", width=style.CONSTR, dash="dotted")
    a.arrow(f(xa - 0.03, 0), f(xa - 0.03, Z5), color="ink", width=style.CTRL)
    a.arrow(f(xa + 0.03, Z5), f(xa + 0.03, 0), color="ink", width=style.CTRL)
    a.arrow(f(xb, 0), f(xb, 580), color="ink", width=style.CTRL)
    a.label(f(xa - 0.03, 100), r"5\ \mathrm{MHz}", pos="left", gap=2)
    a.label(f(xb, 450), r"10\ \mathrm{MHz}", pos="right", gap=2)
    # (b) log-log
    g = ph.Frame(b, (2, 4), (-2, 4), box=BOXB)
    g.axes(r"f", r"\Delta L\;(\mathrm{m})", xticks=[2, 3, 4],
           xticklabels=[r"100\ \mathrm{MHz}", r"1\ \mathrm{GHz}", r"10\ \mathrm{GHz}"],
           yticks=[-2, 0, 2, 4], yticklabels=[r"0.01", r"1", r"100", r"10^{4}"], grid=False, over=(0.12, 0.1))
    xs = np.linspace(2, 4, 201)
    for p, col, wd, lab_x in ((16, "ink", style.VECTOR, 3.62), (17, "accent", style.CURVE, 3.62),
                              (18, "ink", style.VECTOR, 3.62)):
        ys = np.log10(TEC_COEF * 10.0 ** p / (10 ** xs * 1e6) ** 2)
        keep = (ys >= -2) & (ys <= 4)
        g.curve((xs[keep], ys[keep]), color=col, width=wd)
        yl = math.log10(TEC_COEF * 10.0 ** p / (10 ** lab_x * 1e6) ** 2)
        b.label(g(lab_x, yl), rf"10^{{{p}}}", pos="above right", gap=1)
    b.label(g(3.5, 1.8), r"\mathrm{TEC}\;(\mathrm{m^{-2}})", pos="center")
    for fr, d in zip((L1, L2), DL, strict=True):
        x, y = math.log10(fr), math.log10(d)
        b.segment(g(x, -2), g(x, y), color="muted", width=style.CONSTR, dash="dotted")
        g.point(x, y)
    b.label(g(math.log10(L1), math.log10(DL[0])), r"1.62\ \mathrm{m}", pos="right", gap=3)
    b.label(g(math.log10(L2), math.log10(DL[1])), r"2.67\ \mathrm{m}", pos="left", gap=3)
