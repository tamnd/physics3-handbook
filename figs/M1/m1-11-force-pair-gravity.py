"""M1, Chapter 11, fig:force-pair-gravity. The law of gravitation for two point masses: the force of 1 on 2 points
from 2 toward 1, against the unit vector r-hat from 1 to 2; the force of 2 on 1 is equal and opposite."""

from _m1_11 import ball, force

from phb.figlib import WIDE, figure, style

ALT = ("Two balls, mass m1 on the left and the larger mass m2 on the right, a distance r apart. A unit vector r-hat "
       "points from 1 toward 2. The force of 1 on 2 acts on ball 2 and points to the left, toward ball 1. The force "
       "of 2 on 1 acts on ball 1 and points to the right, toward ball 2. The two arrows have the same length.")


@figure("m1-11-force-pair-gravity", size=(WIDE, 1.45), alt=ALT)
def pair(c):
    P1, P2 = (0.0, 0.0), (3.4, 0.0)
    ball(c, P1, 0.22, color="muted", k=0.5)
    ball(c, P2, 0.32, color="muted", k=0.5)
    c.label((P1[0], -0.22), "m_1", pos="below", gap=3)
    c.label((P2[0], -0.32), "m_2", pos="below", gap=3)
    force(c, (P1[0] + 0.22, 0.0), (0.9, 0.0), label=r"\mathbf{F}_{\text{2 on 1}}", pos="above")
    force(c, (P2[0] - 0.32, 0.0), (-0.9, 0.0), label=r"\mathbf{F}_{\text{1 on 2}}", pos="above")
    c.arrow((1.3, -0.55), (2.0, -0.55), color="ink", width=style.VECTOR, label=r"\hat{\mathbf{r}}", pos="right")
    c.helper((0, -0.95), (0, -0.5))
    c.helper((3.4, -0.95), (3.4, -0.5))
    c.arrow((0, -0.85), (3.4, -0.85), color="ink", width=style.CTRL, both=True)
    c.label((1.7, -0.85), "r", pos="below")
