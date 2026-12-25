"""E3, Chapter 8, fig:coh-finite-source. How a wide source washes out the fringes of two pinholes. The moving twin is
the interactive coh-source-size; these are its exact formulas.

A point of the source seen at the angle alpha from the two pinholes (spacing d) gives on the screen
I / I1 = 1 + cos(2 pi (y/s + d alpha / lambda)), y the place on the screen and s the fringe spacing, I1 the mean
irradiance of one point (der:coh-strip). A strip source of angular width theta_s stands for five points, the centres
of five equal parts of the strip, at alpha = theta_s (k - 2) / 5 for k = 0..4, so their fringes shift by
d alpha / lambda = (k - 2) / 5 times d theta_s / lambda. The points send light with unrelated phases, so their
irradiances add, and the sum is 5 + A cos(2 pi y / s) with A = sum of cos(2 pi d alpha_k / lambda) (the sine parts
cancel in pairs), a visibility V = A / 5.

(a) d theta_s / lambda = 0.25: shifts of 0, +-0.05 and +-0.10 of a fringe, V = 0.904 (asserted), close to the
    |sin u / u| = 0.900 of the whole strip (eq:coh-strip, u = pi/4; asserted to 0.01).
(b) d theta_s / lambda = 1.0, the strip four times wider: shifts of 0, +-0.2 and +-0.4 of a fringe, five sets of
    fringes evenly spread over a whole fringe; their sum is flat at 5 (V < 1e-12, asserted), as for the whole strip,
    whose |sin u / u| is zero at u = pi.
y/s from 0 to 3; I / I1 from 0 to 10. The five thin curves in ink (0.5 pt), their sum thick in the accent.
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

YM = 3.0
NPT = 5
SPREADS = (0.25, 1.0)                       # d theta_s / lambda in (a) and (b)
YS = np.linspace(0, YM, 601)


def shifts(spread):
    """d alpha / lambda of the five points: the centres of five equal parts of the strip."""
    return spread * (np.arange(NPT) - (NPT - 1) / 2) / NPT


def one(y, sh):
    return 1 + np.cos(2 * math.pi * (y + sh))


def vis(spread):
    return abs(float(np.cos(2 * math.pi * shifts(spread)).sum())) / NPT


assert [round(float(v), 2) for v in shifts(0.25)] == [-0.1, -0.05, 0.0, 0.05, 0.1]
assert round(vis(0.25), 3) == 0.904 and abs(vis(0.25) - math.sin(math.pi / 4) / (math.pi / 4)) < 0.01
assert vis(1.0) < 1e-12
for _sp in SPREADS:
    _sum = sum(one(YS, s) for s in shifts(_sp))
    assert abs((_sum.max() - _sum.min()) / (_sum.max() + _sum.min()) - vis(_sp)) < 1e-4

ALT = ("Two graphs of the irradiance on the screen, in units of the mean irradiance of one point, from 0 to 10, "
       "against the place on the screen in fringe spacings, from 0 to 3. Thin curves show the fringes of five points "
       "across a strip source, each swinging between 0 and 2 and shifted by its own amount; a thick curve shows their "
       "sum. (a) For a strip with d theta s over lambda equal to 0.25 the five thin curves lie close together, shifted "
       "by up to a tenth of a fringe, and their sum swings between about 0.5 and 9.5: fringes with a visibility of "
       "0.90. (b) For a strip four times wider the five thin curves are spread evenly over a whole fringe, and their "
       "sum is a flat line at 5.")


@figure("e3-08-finite-source", size=(W(1.0), 2.1), panels=2, share=True, alt=ALT)
def finite_source(a, b):
    for c, sp in zip((a, b), SPREADS):
        f = ph.Frame(c, (0, YM), (0, 10), box=(0, 0, 3.0, 2.0))
        f.axes(r"y/s", r"I/I_1", xticks=[0, 1, 2, 3], yticks=[0, 2, 4, 6, 8, 10], grid=False)
        total = np.zeros_like(YS)
        for s in shifts(sp):
            f.curve((YS, one(YS, s)), color="ink", width=style.CTRL)
            total += one(YS, s)
        f.curve((YS, total), color="accent", width=1.6)
        if sp < 0.5:
            c.text(f(YM, 2.0), "five points", pos="right", gap=3)
            c.text(f(2.0, float(total.max())), "sum", pos="above", color="accent", gap=3)
        else:
            c.text(f(1.5, 5.0), "sum", pos="above", color="accent", gap=3)
    a.caption = r"strip, $d\theta_\mathrm{s}/\lambda = 0.25$"
    b.caption = r"four times wider, $d\theta_\mathrm{s}/\lambda = 1$"
