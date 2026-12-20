"""M2, Chapter 10, fig:dsp-packet-sum. A packet as a sum of waves. (a) The amplitudes of nine waves with the wave
numbers k_0 + j dk, j = -4..4, from the Gaussian weights exp(-(k - k_0)^2 w^2/4), with dk w = 0.8. (b) The nine
waves at t = 0, each drawn with its amplitude, and their sum (bottom, divided by the sum of the weights), with the
envelope exp(-x^2/w^2) of the packet made of all wave numbers (dashed). Units: w = 1, lambda_0 = 2 pi/k_0 = 0.5."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W, K0, DKW = 1.0, 2 * math.pi / 0.5, 0.8
JS = list(range(-4, 5))
WTS = [math.exp(-(j * DKW) ** 2 / 4) for j in JS]
XS = np.linspace(-3, 3, 901)
SUM = sum(wt * np.cos((K0 + j * DKW / W) * XS) for j, wt in zip(JS, WTS)) / sum(WTS)
assert abs(SUM[450] - 1) < 1e-9
# the sum of nine waves is close to the Gaussian packet in |x| < 3 w
assert np.max(np.abs(np.abs(SUM) - np.exp(-XS ** 2)) * (np.abs(np.cos(K0 * XS)) > 0.99)) < 0.02

ALT = ("Left: a bar chart of the amplitudes of nine waves against their wave numbers. The amplitudes follow a bell "
       "curve centred on k zero. Right: the nine waves drawn one above the other, each with its own amplitude. "
       "At the bottom, their sum: a short packet of waves in the middle, flat at both sides, inside a dashed "
       "bell-shaped envelope.")


@figure("m2-10-packet-sum", size=(FULL, 3.2), panels=2, ratios=(1, 2.4), share=False, alt=ALT)
def packet_sum(a, b):
    f = ph.Frame(a, (-4.8, 4.8), (0, 1.15), box=(0, 0, 3.4, 4.5))
    f.axes("k", "", xticks=[0], xticklabels=["k_0"], yticks=[], grid=False, yat=-4.8, over=0.3)
    for j, wt in zip(JS, WTS):
        a.path([f(j, 0), f(j, wt)], color="accent", width=1.6)
        f.point(j, wt, color="accent", r=1.6)
    xs = np.linspace(-4.6, 4.6, 200)
    f.curve((xs, np.exp(-(xs * DKW) ** 2 / 4)), color="ink", width=style.CONSTR, dash="dashed")
    a.label(f(-4.8, 1.0), "A", pos="above left", gap=2)
    a.caption = "the amplitudes"
    g = ph.Frame(b, (-3, 3), (-12.5, 10.2), box=(0, 0, 8.0, 4.8))
    for i, (j, wt) in enumerate(zip(JS, WTS)):
        y0 = 9.0 - 1.15 * i
        g.curve((XS, y0 + 0.55 * wt * np.cos((K0 + j * DKW / W) * XS)), color="ink", width=style.CONSTR)
    b.path([g(-3, -2.2), g(3, -2.2)], color="mutedtext", width=style.CONSTR)
    g.curve((XS, -8.0 + 3.2 * SUM), color="accent", width=style.VECTOR)
    for s in (1, -1):
        g.curve((XS, -8.0 + s * 3.2 * np.exp(-XS ** 2)), color="ink", width=style.CTRL, dash="dashed")
    b.text(g(3, 4.4), "nine waves", pos="right", gap=4)
    b.text(g(3, -8.0), "their sum", pos="right", gap=4)
    b.caption = "the waves and their sum"
