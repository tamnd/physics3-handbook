"""M2, Chapter 10, fig:dsp-water-relation. omega(k) of water waves on log axes, for a depth h = 10 m (accent),
omega^2 = (g k + gamma_s k^3/rho) tanh(k h). Dashed: deep water, omega^2 = g k + gamma_s k^3/rho. Dotted: the shallow
line omega = sqrt(g h) k. Three slopes: 1 (shallow, no dispersion), 1/2 (gravity waves), 3/2 (capillary waves). The
gravity and the surface terms are equal at k = sqrt(rho g/gamma_s) = 367 rad/m (lambda = 1.71 cm). The web page has a
slider for the depth."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10b import G, K_MIN, omega_w

H = 10.0
assert round(K_MIN) == 367

ALT = ("The angular frequency of water waves against the wave number, both on logarithmic scales, for water 10 metres "
       "deep. At small wave numbers the curve is a straight line of slope 1: long waves feel the bottom and all move "
       "at the same speed. Past a wave number of about one over the depth the curve bends to a slope of one half: "
       "these are gravity waves in deep water. Past 367 radians per metre, a wavelength of 1.71 centimetres, it bends "
       "up to a slope of three halves: these are capillary waves.")


def lg(x):
    return math.log10(x)


@figure("m2-10-water-relation", size=(FULL, 3.0), alt=ALT, aspect="auto")
def relation(c):
    f = ph.Frame(c, (-4, 4), (-3, 4.5), box=(0, 0, 8.0, 4.2))
    xt = (-4, -2, 0, 2, 4)
    yt = (-2, 0, 2, 4)
    f.axes("k", "\\omega", "rad/m", "rad/s", xticks=xt, yticks=yt,
           xticklabels=("10^{-4}", "10^{-2}", "1", "10^{2}", "10^{4}"),
           yticklabels=("10^{-2}", "1", "10^{2}", "10^{4}"), over=0.3)
    f.curve(lambda x: lg(math.sqrt(G * H) * 10 ** x), -4, 0.3, color="mutedtext", width=style.VECTOR, dash="dotted")
    f.curve(lambda x: lg(omega_w(10 ** x)), -2.6, 4, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda x: lg(omega_w(10 ** x, H)), -4, 4, n=400)
    for x, lab in ((-3.0, "\\text{shallow: } \\omega \\propto k"), (0.6, "\\text{gravity: } \\omega \\propto k^{1/2}"),
                   (3.35, "\\text{capillary: } \\omega \\propto k^{3/2}")):
        c.label(f(x, lg(omega_w(10 ** x, H))), lab, pos="above left" if x > 3 else "below right", gap=4)
    for x, lab in ((lg(1 / H), "k = 1/h"), (lg(K_MIN), "\\lambda = 1.71\\ \\mathrm{cm}")):
        c.path([f(x, -3), f(x, lg(omega_w(10 ** x, H)))], color="mutedtext", width=style.CONSTR, dash="dotted")
        f.point(x, lg(omega_w(10 ** x, H)), color="accent")
        c.label(f(x, lg(omega_w(10 ** x, H))), lab, pos="below right", gap=4)
    c.label(f(-2.2, lg(omega_w(10 ** -2.2))), "\\text{deep}", pos="above left", gap=4)
