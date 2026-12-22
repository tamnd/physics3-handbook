"""F3, Chapter 9, fig:crv-turning. The unit vectors turn as the point moves round the origin.

(a) The point on the circle of radius 2.2 at phi = 30 degrees and again at phi + d phi = 55 degrees (d phi = 25
degrees, drawn large), with r-hat (accent) and phi-hat (ink) of length 0.55 at both; the angle d phi is marked at the
origin. (b) The two r-hat of (a) drawn from one point, on the unit circle: the difference d r-hat joins their tips. Its
length is 2 sin(d phi/2) = 0.433, close to d phi = 0.436 rad (asserted to 1 percent), and it points along the
phi-hat of the middle direction (asserted), drawn dashed.
"""

import math

import numpy as np
from _f3_09 import phat, polar, rhat

from phb.figlib import FULL, figure, style

P0, DP, RA, UA = 30.0, 25.0, 2.2, 0.55
d = rhat(P0 + DP) - rhat(P0)
assert abs(np.linalg.norm(d) - math.radians(DP)) / math.radians(DP) < 0.01
assert abs(d / np.linalg.norm(d) @ phat(P0 + DP / 2) - 1) < 1e-12

ALT = ("(a) A circle round the origin with a point on it at two places a small angle d phi apart, marked at the "
       "origin. At each place two arrows start: r hat pointing away from the origin and phi hat along the circle. The "
       "pair at the second place is turned by the same angle d phi. (b) The two r hat arrows drawn from one point, "
       "each of length one, with the angle d phi between them. A short arrow d r hat joins the tip of the first to "
       "the tip of the second; it is at right angles to r hat, along the dashed direction of phi hat.")


@figure("f3-09-turning", size=(FULL, 2.3), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def turning(a, b):
    a.view(-0.6, 3.1, -0.35, 3.1)
    t = np.linspace(-5, 100, 106)
    a.path(np.array([polar(RA, x) for x in t]), color="muted", width=style.CONSTR)
    a.point((0, 0), r=1.5)
    for i, p in enumerate((P0, P0 + DP)):
        q = polar(RA, p)
        a.segment((0, 0), q, color="muted", width=style.CONSTR, dash="dashed")
        a.arrow(q, q + UA * rhat(p), color="accent", width=style.CURVE)
        a.arrow(q, q + UA * phat(p), color="ink", width=style.VECTOR)
        a.point(q, r=1.5)
        if i == 0:
            a.label(q + UA * rhat(p), "\\hat{\\mathbf{r}}", pos="right", color="accent", gap=2)
            a.label(q + UA * phat(p), "\\hat{\\boldsymbol{\\varphi}}", pos="left", gap=2)
    a.arc((0, 0), 0.7, P0, P0 + DP, color="ink", width=style.CTRL)
    a.label(polar(0.95, P0 + DP / 2), "\\mathrm{d}\\varphi", pos="center")
    a.caption = "the point moves"

    b.view(-0.35, 1.45, -0.3, 1.25)
    t = np.linspace(10, 75, 66)
    b.path(np.array([polar(1.0, x) for x in t]), color="muted", width=style.CONSTR, dash="dotted")
    o = np.zeros(2)
    r1, r2 = rhat(P0), rhat(P0 + DP)
    b.arrow(o, r1, color="accent", width=style.CURVE)
    b.arrow(o, r2, color="accent", width=style.CURVE)
    b.arrow(r1, r2, color="ink", width=style.CURVE)
    m = (r1 + r2) / 2
    u = phat(P0 + DP / 2)
    b.segment(m - 0.45 * u, m + 0.45 * u, color="muted", width=style.CONSTR, dash="dashed")
    b.arc(o, 0.32, P0, P0 + DP, color="ink", width=style.CTRL)
    b.label(polar(0.46, P0 + DP / 2), "\\mathrm{d}\\varphi", pos="center")
    b.label(r1, "\\hat{\\mathbf{r}}(\\varphi)", pos="right", color="accent", gap=2)
    b.label(r2, "\\hat{\\mathbf{r}}(\\varphi + \\mathrm{d}\\varphi)", pos="above", color="accent", gap=2)
    b.label(m, "\\mathrm{d}\\hat{\\mathbf{r}}", pos="right", gap=3)
    b.caption = "the change of $\\hat{\\mathbf{r}}$"
