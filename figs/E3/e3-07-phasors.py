"""E3, Chapter 7, fig:ifr-phasors. Two waves of the same frequency added as phasors, tip to tail.

(a) E_1 of length 1 and E_2 of length 0.6 at a phase difference delta = 60 degrees: the sum E has the length
sqrt(1 + 0.36 + 2 (0.6) cos 60) = 1.4 (asserted). delta is marked between the line of E_1, carried on past its tip,
and E_2.

(b) delta = 180 degrees: E_2 turns back along E_1 and the sum is E_1 - E_2 = 0.4. E_2 is drawn a little below the line
of E_1 so that both show, and the sum below them both.
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style

E1, E2 = 1.0, 0.6
assert round(math.sqrt(E1 ** 2 + E2 ** 2 + 2 * E1 * E2 * math.cos(math.radians(60))), 6) == 1.4

ALT = ("Two panels of arrows. (a) An arrow E 1 of length 1 points to the right. From its tip a shorter arrow E 2, of "
       "length 0.6, points up and to the right at 60 degrees to the line of E 1, the angle delta marked between them. "
       "The sum E runs from the tail of E 1 to the tip of E 2 and is longer than either. (b) The phase difference is "
       "180 degrees: E 2 points back along E 1 from its tip, and the sum E, from the tail of E 1 to the tip of E 2, "
       "is short, of length 1 minus 0.6.")


@figure("e3-07-phasors", size=(W(0.8), 1.7), panels=2, ratios=(1.0, 1.0), share=True, alt=ALT)
def phasors(a, b):
    # ------------------------------------------------------------------------------------- (a) delta = 60 degrees
    o = np.array([0.0, 0.0])
    t1 = o + (E1, 0.0)
    d = math.radians(60)
    t2 = t1 + E2 * np.array([math.cos(d), math.sin(d)])
    a.segment(t1, t1 + (0.55, 0.0), color="muted", width=style.CTRL, dash="dashed")
    a.arrow(o, t1, color="ink", width=style.VECTOR)
    a.arrow(t1, t2, color="ink", width=style.VECTOR)
    a.arrow(o, t2, color="accent", width=style.CURVE)
    a.angle(t1, t1 + (0.5, 0.0), t2, r"\delta", r=13)
    a.label(o + 0.5 * (t1 - o), "E_1", pos="below", gap=3)
    a.label(t1 + 0.5 * (t2 - t1), "E_2", pos="left", gap=3)
    a.label(o + 0.5 * (t2 - o), "E", pos="above left", color="accent", gap=2)
    a.point(o, r=1.4)
    a.caption = r"$\delta = 60^\circ$"
    # ------------------------------------------------------------------------------------- (b) delta = 180 degrees
    dy = 0.13                                    # E_2 is drawn this far below the line of E_1
    t1 = o + (E1, 0.0)
    b.segment(t1, t1 + (0.45, 0.0), color="muted", width=style.CTRL, dash="dashed")
    b.arrow(o, t1, color="ink", width=style.VECTOR)
    b.segment(t1, t1 + (0, -dy), color="muted", width=style.CONSTR, dash="dotted")
    b.arrow(t1 + (0, -dy), t1 + (-E2, -dy), color="ink", width=style.VECTOR)
    b.segment(t1 + (-E2, -dy), (E1 - E2, -3 * dy), color="muted", width=style.CONSTR, dash="dotted")
    b.arrow((0.0, -3 * dy), (E1 - E2, -3 * dy), color="accent", width=style.CURVE)
    b.segment(o, (0.0, -3 * dy), color="muted", width=style.CONSTR, dash="dotted")
    b.arc(t1, 0.2, 0, 180, color="ink", width=style.CTRL)
    b.label(t1 + (0.0, 0.2), r"\delta", pos="above", gap=2)
    b.label((0.5 * E1, 0.0), "E_1", pos="above", gap=3)
    b.label(t1 + (-0.5 * E2, -dy), "E_2", pos="below", gap=2)
    b.label((0.5 * (E1 - E2), -3 * dy), "E", pos="below", color="accent", gap=3)
    b.point(o, r=1.4)
    b.caption = r"$\delta = 180^\circ$"
