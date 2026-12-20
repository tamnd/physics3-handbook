"""E1, Chapter 11, fig:lac-solenoid. (a) A solenoid of N turns, length l and diameter d, in side view: the near
half of each turn is solid, the far half dashed. (b) The factor of Nagaoka [@nagaoka1909], the inductance of a
solenoid of finite length divided by the inductance mu0 N^2 A / l of the long solenoid, against d/l on a log scale.
The dot is the coil of ex:lac-solenoid, d/l = 0.2, where the factor is 0.920."""

import math

import numpy as np
from _e1_11 import nagaoka

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XS = [0.01, 0.1, 1, 10]
assert round(nagaoka(0.2), 3) == 0.920 and round(nagaoka(1.0), 2) == 0.69 and round(nagaoka(0.1), 2) == 0.96
assert nagaoka(0.01) > 0.995 and nagaoka(10) < 0.21

ALT = ("Two panels. The first shows a coil of wire wound along a tube, with its length l and its diameter d marked. "
       "The second is a graph of the Nagaoka factor against the ratio d over l on a log scale from 0.01 to 10. The "
       "factor is close to 1 for a long thin coil and falls toward zero for a short wide coil. A dot marks the coil "
       "of the example at d over l equal to 0.2, where the factor is 0.920.")


@figure("e1-11-solenoid", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.25), alt=ALT)
def solenoid(a, b):
    R, L, n = 0.55, 2.6, 12
    w = L / n
    for k in range(n):
        x = k * w
        ts = np.linspace(0, math.pi, 30)
        a.path([(x + 0.25 * w * (1 + math.cos(t)), R * math.cos(t)) for t in ts], color="ink", width=style.VECTOR)
        a.path([(x + w * 0.5 + 0.25 * w * (1 - math.cos(t)), -R * math.cos(t)) for t in ts], color="muted",
               width=style.CONSTR, dash="dashed")
    a.segment((-0.3, 0), (L + 0.3, 0), color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(a, (0, -R - 0.35), (L, -R - 0.35), r"\ell")
    ph.dimension(a, (L + 0.35, -R), (L + 0.35, R), "d")
    a.label((-0.05, R), "N", pos="above left")
    a.caption = "the coil"

    f = ph.Frame(b, (-2, 1), (0, 1.1), box=(0, 0, 3.2, 2.3))
    f.axes("d/\\ell", "", xticks=[math.log10(x) for x in XS], yticks=[0, 0.5, 1],
           xticklabels=["0.01", "0.1", "1", "10"])
    b.text(f(-2, 1.1), "Nagaoka factor", pos="above right", size="small")
    f.curve(lambda u: nagaoka(10 ** u), color="accent", n=200)
    f.point(math.log10(0.2), nagaoka(0.2), r"0.920", pos="below left", color="ink", r=2.2)
    b.caption = "the factor for a short coil"
