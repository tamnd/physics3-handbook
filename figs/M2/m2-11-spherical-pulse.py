"""M2, Chapter 11, fig:wsp-spherical-pulse. A spherical pulse psi = f(r - v t)/r with f(s) = exp(-(s/w)^2), w = 0.25,
at three times when the peak is at r = 1, 2 and 4 (units of length; v t = 1, 2, 4). (a) psi against r: the pulse keeps
its width and its height falls as 1/r. (b) r psi against r: the same three pulses have the same shape and height.
r psi obeys the wave equation of a string, so it moves without change."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs against r. Left: three bumps of the same width with their peaks at r equal to 1, 2 and 4; the "
       "heights are 1, one half and one quarter, on a dashed grey curve one over r. Right: r times psi for the same "
       "three moments; the three bumps are the same, all of height 1.")

W = 0.25
TIMES = [(1.0, "t_1"), (2.0, "t_2"), (4.0, "t_3")]


def f(s):
    return math.exp(-(s / W) ** 2)


@figure("m2-11-spherical-pulse", size=(FULL, 2.2), panels=2, share=True, alt=ALT)
def pulse(a, b):
    for c, name, mult in ((a, "\\psi", False), (b, "r\\psi", True)):
        fr = ph.Frame(c, (0, 5), (0, 1.2), box=(0, 0, 4.0, 2.4))
        fr.axes("r", name, xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1], grid=False)
        for i, (r0, lab) in enumerate(TIMES):
            col = "accent" if i == len(TIMES) - 1 else "muted"
            g = (lambda r, r0=r0: f(r - r0)) if mult else (lambda r, r0=r0: f(r - r0) / r)
            pts = fr.curve(g, max(0.3, r0 - 1.0), min(5, r0 + 1.0), color=col, width=style.CURVE, n=300)
            top = (1.0 if mult else 1.0 / r0)
            c.label(fr(r0, top), lab, pos="above" if mult else "above right", color="ink")
            assert abs(g(r0) - top) < 1e-12
        if not mult:
            fr.curve(lambda r: 1 / r, 0.85, 5, color="muted", width=style.CTRL, dash="dashed")
    a.caption = "the pulse"
    b.caption = "r times the pulse"
