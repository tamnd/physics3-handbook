"""F2, Chapter 13, fig:rpt-shapes. The coverage probability of +- k u against k for four distributions.

The rectangle, p = k/sqrt(3) up to k = sqrt(3); the symmetric triangle, p = 1 - (1 - k/sqrt(6))^2 up to sqrt(6); the
normal, p = erf(k/sqrt(2)); and the Student t with four degrees of freedom. All four have the same standard
deviation u. Dashed lines mark p = 0.95 and k = 2.
"""

import math

from _f2_13 import P2_T4, P2_TRI, p_rect, p_tri, t_cover

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert f"{P2_T4:.3f}" == "0.884" and f"{P2_TRI:.3f}" == "0.966"

ALT = ("Four rising curves of the coverage probability p, marked 0, 0.5 and 0.95, against the coverage factor k, "
       "marked 0 to 3. A dotted line near the top marks p = 1. The curve labelled rectangle is a straight line "
       "from the origin that reaches 1 at k = 1.73 and stays there. The curve labelled triangle reaches 1 at "
       "k = 2.45. The curve labelled normal passes 0.95 a little before k = 2. "
       "The dashed curve labelled t with nu = 4 lies lowest at large k and is near 0.88 at k = 2. A dashed horizontal "
       "line marks p = 0.95 and a dashed vertical line marks k = 2.")


@figure("f2-13-shapes", size=(FULL, 2.5), aspect="auto", alt=ALT)
def shapes(c):
    f = ph.Frame(c, (0, 3.5), (0, 1.05), box=(0, 0, 4.2, 2.1))
    f.axes("k", "p", "", "", xticks=(0, 1, 2, 3), yticks=(0, 0.5, 0.95, 1), yticklabels=("0", "0.5", "0.95", ""),
           grid=False, over=0.1)
    c.segment(f(0, 0.95), f(3.5, 0.95), color="muted", width=style.CTRL, dash="dashed")
    c.segment(f(2, 0), f(2, 1.05), color="muted", width=style.CTRL, dash="dashed")
    c.segment(f(0, 1.0), f(3.5, 1.0), color="muted", width=style.CTRL, dash="dotted")
    f.curve(p_rect, 0, 3.5, color="ink", width=style.CURVE, n=400)
    f.curve(p_tri, 0, 3.5, color="muted", width=style.CURVE, n=400)
    f.curve(lambda k: math.erf(k / math.sqrt(2)), 0, 3.5, color="accent", width=style.CURVE)
    f.curve(lambda k: t_cover(k, 4), 0, 3.5, color="accent", width=style.CURVE, dash="dashed")
    c.label(f(1.0, p_rect(1.0)), r"\text{rectangle}", pos="below right")
    c.label(f(math.sqrt(6), 1.0), r"\text{triangle}", pos="above right")
    c.label(f(0.55, math.erf(0.55 / math.sqrt(2))), r"\text{normal}", pos="above left", color="accent")
    c.label(f(3.3, t_cover(3.3, 4)), r"t,\ \nu = 4", pos="below", color="accent")
