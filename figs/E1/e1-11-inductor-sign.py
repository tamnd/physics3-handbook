"""E1, Chapter 11, fig:lac-inductor-sign. The sign of the voltage across an inductor, with the passive sign
convention: the current I goes from a to b, and V_ab = V_a - V_b = L dI/dt. (a) I grows: a is at the higher
potential, and the coil pushes back against the growth. (b) I falls: b is at the higher potential, and the coil
pushes the current on."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two panels, each with an inductor between a point a on the left and a point b on the right, and an arrow of "
       "the current I from a to b. In the first panel the current grows, a plus sign is at a and a minus sign at b. In "
       "the second panel the current falls, and the signs are the other way round.")


def panel(c, grow: bool):
    ph.inductor(c, (0, 0), (2.4, 0), None, size=1.2, loops=5)
    c.point((0, 0), "a", pos="left")
    c.point((2.4, 0), "b", pos="right")
    ph.current(c, (0, 0), (0.6, 0), "I", t=0.5, side=-1, off=0.16)
    c.label((0.35, 0.35), "+" if grow else "-", pos="center", size="large", color="accent")
    c.label((2.05, 0.35), "-" if grow else "+", pos="center", size="large", color="accent")
    c.label((1.2, -0.45), r"\mathrm{d}I/\mathrm{d}t > 0" if grow else r"\mathrm{d}I/\mathrm{d}t < 0", pos="below")


@figure("e1-11-inductor-sign", size=(FULL, 1.5), panels=2, alt=ALT)
def inductor_sign(a, b):
    panel(a, True)
    a.caption = "the current grows"
    panel(b, False)
    b.caption = "the current falls"
