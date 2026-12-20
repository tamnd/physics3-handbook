"""M2, Chapter 10, fig:dsp-taylor. The deep-water relation omega = sqrt(g k) near k_0, in units g = 1, k_0 = 1, and
its Taylor polynomials at k_0: first order omega(k_0) + v_g (k - k_0) (the tangent), second order with the term
omega''(k_0) (k - k_0)^2/2, omega'' = -1/4. The band is k_0 +- 2/w for a packet with w k_0 = 4."""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A graph of the angular frequency against the wave number for deep water, a curve that rises and bends "
       "down. At the point k zero, a straight tangent line follows the curve only close to the point. A parabola, "
       "the second-order approximation, follows it over a wider range. A shaded band marks the wave numbers of a "
       "packet.")


@figure("m2-10-taylor", size=(0.7 * FULL, 2.5), alt=ALT)
def taylor(c):
    f = ph.Frame(c, (0, 3), (0, 2.0), box=(0, 0, 5.8, 3.7))
    f.axes("k", "\\omega", xticks=[1], xticklabels=["k_0"], yticks=[], grid=False, over=0.3)
    c.path([f(0.5, 0), f(1.5, 0), f(1.5, 2.0), f(0.5, 2.0)], closed=True, color=None, fill=tint("accent", 0.88),
           layer=0)
    f.curve(lambda k: math.sqrt(k), 0, 3, color="accent")
    f.curve(lambda k: 1 + (k - 1) / 2, 0, 3, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda k: 1 + (k - 1) / 2 - (k - 1) ** 2 / 8, 0.05, 3, color="ink", width=style.VECTOR, dash="dotted")
    f.point(1, 1, color="ink")
    c.label(f(3, 2.0), "\\text{first order}", pos="right", gap=3)
    c.label(f(3, math.sqrt(3)), "\\omega = \\sqrt{gk}", pos="right", color="accent", gap=3)
    c.label(f(3, 1.5), "\\text{second order}", pos="below right", gap=2)
