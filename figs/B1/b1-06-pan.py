"""B1, Chapter 6, fig:cok-pan, Section 1 (Fourier's law in a pan wall). The bottom of a pan in section: the hob
below, the food above, a wall of thickness d with its lower face at T_1 and its upper face at T_2. The flux q crosses
the wall upward. On the right the temperature in the wall against the height z falls along a straight line
(eq:cok-flux)."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("On the left, the bottom of a pan in section: a shaded horizontal layer of thickness d, with the word hob "
       "below it and the word food above it. The lower face is labelled T_1 and the upper face T_2, and an arrow q "
       "points up through the layer. On the right, a graph of the height z against the temperature T: a straight "
       "line falls from T_1 at the lower face, z = 0, to T_2 at the upper face, z = d.")


@figure("b1-06-pan", size=(4.2, 2.0), aspect="auto", alt=ALT)
def pan(c):
    d = 1.0
    c.region([(0, 0), (3.0, 0), (3.0, d), (0, d)], color="accent", k=0.6, edge="ink", width=0.8)
    c.text((1.5, -0.55), "hob")
    c.text((1.5, d + 0.55), "food")
    c.label((3.0, 0), "T_1", pos="right")
    c.label((3.0, d), "T_2", pos="right")
    c.arrow((1.5, 0.12), (1.5, d - 0.12), color="ink", width=1.0, label="q", pos="right")
    ph.dimension(c, (-0.15, 0), (-0.15, d), "d", offset=0.25)
    f = ph.Frame(c, (0, 1.2), (0, 1.0), box=(4.4, 0, 6.6, d))
    f.axes("T", "z", "", "", xticks=[0.3, 1.0], yticks=[0, 1.0], xticklabels=["T_2", "T_1"],
           yticklabels=["0", "d"], grid=False, over=0.2)
    c.segment(f(1.0, 0), f(0.3, 1.0), color="accent", width=1.2)
    c.segment(f(0, 1.0), f(1.2, 1.0), color="muted", width=0.4, dash="dashed")
    c.view(-0.9, 7.3, -0.95, 1.75)
