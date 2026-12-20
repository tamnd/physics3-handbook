"""M2, Chapter 10, fig:dsp-water-regimes. A map of water waves: the depth h against the wavelength lambda, both on log
axes. Shallow water where k h < 0.3 (lambda > 21 h), deep water where k h > pi (lambda < 2 h), between them the
intermediate band. Capillary waves to the left of lambda = 1.71 cm. Examples: a tsunami of period 20 min over 4000 m
(lambda = 238 km), a swell of 10 s over 4000 m (156 m) and the same swell over 5 m near a beach (shallow estimate
70 m, k h = 0.45), a ripple of 1 cm on a pond 0.5 m deep."""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _m2_10b import G, LAM_MIN, V_TSUNAMI

LAM_TS = V_TSUNAMI * 1200
assert round(LAM_TS / 1000) == 238 and round(2 * math.pi / 0.3) == 21

ALT = ("A map of water waves with the wavelength across, from 1 millimetre to 1000 kilometres, and the depth up, from "
       "1 millimetre to 10 kilometres, both on logarithmic scales. A band from the lower left to the upper right "
       "separates deep water, above and to the left, from shallow water, below and to the right. A vertical line at "
       "1.71 centimetres marks off capillary waves on the left. A tsunami over the ocean lies in the shallow region, "
       "a swell of 10 seconds over the ocean in the deep region, the same swell near a beach in the band between, "
       "and a ripple on a pond among the capillary waves.")


def lg(x):
    return math.log10(x)


@figure("m2-10-water-regimes", size=(FULL, 3.2), alt=ALT, aspect="auto")
def regimes(c):
    x0, x1, y0, y1 = -3, 6, -3, 4
    f = ph.Frame(c, (x0, x1), (y0, y1), box=(0, 0, 8.0, 4.4))
    f.axes("\\lambda", "h", "m", "m", xticks=(-3, -2, 0, 2, 4, 6), yticks=(-3, -2, 0, 2, 4),
           xticklabels=("10^{-3}", "10^{-2}", "1", "10^{2}", "10^{4}", "10^{6}"),
           yticklabels=("10^{-3}", "10^{-2}", "1", "10^{2}", "10^{4}"), over=0.3)
    # the band between deep (h > lambda/2) and shallow (h < lambda/21)
    deep = lambda x: x - lg(2)          # h = lambda/2
    shal = lambda x: x - lg(21)         # h = lambda/21
    c.region([f(y0 + lg(2), y0), f(y1 + lg(2), y1), f(y1 + lg(21), y1), f(y0 + lg(21), y0)], color="muted", k=0.88)
    f.curve(deep, y0 + lg(2), y1 + lg(2), color="ink", width=style.CTRL, dash="dashed")
    f.curve(shal, y0 + lg(21), y1 + lg(21), color="ink", width=style.CTRL, dash="dashed")
    xl = lg(LAM_MIN)
    c.path([f(xl, y0), f(xl, y1)], color="accent", width=style.VECTOR)
    c.label(f(-1.0, 3.3), "\\text{deep water}", pos="right", gap=0)
    c.label(f(3.6, -2.3), "\\text{shallow water}", pos="right", gap=0)
    c.label(f(xl, 3.6), "\\text{capillary}", pos="left", color="accent", gap=4)
    for lam, h, lab, pos in ((LAM_TS, 4000, "\\text{tsunami}", "below"), (156, 4000, "\\text{swell, ocean}", "below"),
                             (70, 5, "\\text{swell, beach}", "below right"), (0.01, 0.5, "\\text{ripple}", "right")):
        f.point(lg(lam), lg(h), color="accent", r=2.2)
        c.label(f(lg(lam), lg(h)), lab, pos=pos, gap=4)
