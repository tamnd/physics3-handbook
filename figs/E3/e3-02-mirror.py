"""E3, Chapter 2, fig:rfr-mirror. (a) The law of reflection at a plane mirror, for a ray at 40 degrees from the
normal. (b) The image of a point P in a plane mirror: two rays from P that reach the eye, and their lines drawn back
behind the mirror, which meet at P', as far behind the mirror as P is in front (asserted). Not to scale.
"""

import numpy as np

from _e3_02 import W, mark, ray, unit
from phb.figlib import figure, style
from phb.figlib import physics as ph

TI = 40.0
P = np.array([-1.5, 0.5])
PI = np.array([1.5, 0.5])
EYE = [np.array([-2.3, -1.05]), np.array([-2.3, -1.35])]

ALT = ("Two drawings. (a) A horizontal mirror with a dashed normal. A ray comes down to the mirror from the upper "
       "left and leaves to the upper right; the angle of incidence and the angle of reflection, both measured from the "
       "normal, are equal. (b) A vertical mirror. A point P in front of it sends two rays that reflect at the mirror "
       "and reach an eye below P. Dashed lines continue the reflected rays behind the mirror, where they meet at the "
       "point P', as far behind the mirror as P is in front.")


@figure("e3-02-mirror", size=(W(0.9), 1.9), panels=2, alt=ALT)
def mirror(a, b):
    a.view(-2.0, 2.0, -0.5, 2.2)
    ph.surface(a, (-1.8, 0.0), (1.8, 0.0))
    a.segment((0.0, 0.0), (0.0, 1.9), color="muted", width=style.CTRL, dash="dashed")
    pin = 2.0 * unit(90 + TI)
    pout = 2.0 * unit(90 - TI)
    ray(a, pin, (0.0, 0.0))
    ray(a, (0.0, 0.0), pout)
    mark(a, (0.0, 0.0), (0.0, 1.0), pin, r"\theta_\mathrm{i}", r=16)
    mark(a, (0.0, 0.0), (0.0, 1.0), pout, r"\theta_\mathrm{r}", r=16)
    a.text((0.0, 1.9), "normal", pos="above")
    a.text((1.8, 0.0), "mirror", pos="above left")
    a.caption = "the law of reflection"

    b.view(-2.8, 2.2, -1.8, 1.6)
    ph.surface(b, (0.0, -1.5), (0.0, 1.3))
    b.text((0.0, 1.3), "mirror", pos="above")
    for e in EYE:
        m = PI + (e - PI) * (0.0 - PI[0]) / (e[0] - PI[0])
        assert abs(m[0]) < 1e-12 and -1.5 < m[1] < 1.3
        ray(b, P, m, width=style.VECTOR)
        ray(b, m, e, width=style.VECTOR)
        b.segment(m, PI, color="muted", width=style.CTRL, dash="dashed")
    assert np.allclose(PI, P * (-1, 1))
    b.segment(P, PI, color="muted", width=style.CONSTR, dash="dotted")
    b.point(P, "P", pos="above")
    b.point(PI, "P'", pos="above", color="muted")
    b.circle((-2.42, -1.2), 0.14, color="ink", fill="white")
    b.text((-2.42, -1.34), "eye", pos="below")
    b.caption = "the image of a point"
