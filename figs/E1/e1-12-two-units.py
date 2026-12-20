"""E1, Chapter 12, fig:mxw-two-units. One charge, two units (der:mxw-units-ratio). (a) The electrostatic unit: two
equal charges at rest at the distance r repel with F = q_s^2/r^2 (no constant; r = 1 mm for the unit charge). (b)
The magnetic unit: two long parallel wires with the current I_m at the distance d attract with the force per length
2 I_m^2/d, and the charge that the current carries in the time t is q_m = I_m t. The ratio q_s/q_m of the two
numbers for one charge is 1/sqrt(mu0 eps0), a speed."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) Two small balls with equal charges, a distance r apart, push each other away; the force F "
       "is q s squared over r squared. (b) Two long parallel wires a distance d apart carry equal currents I m in "
       "the same direction and pull on each other; the force per length is 2 I m squared over d. A note says that "
       "the charge carried in the time t is q m equal to I m times t.")


@figure("e1-12-two-units", size=(FULL, 1.9), panels=2, cols=2, alt=ALT)
def two_units(a, b):
    a.view(-1.6, 1.6, -0.9, 0.9)
    for x in (-0.5, 0.5):
        ph.charge(a, (x, 0.1), 1, r=0.13)
        a.label((x, 0.1), "q", pos="above", gap=10)
    a.arrow((-0.65, 0.1), (-1.25, 0.1), color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="above")
    a.arrow((0.65, 0.1), (1.25, 0.1), color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="above")
    ph.dimension(a, (0.5, -0.3), (-0.5, -0.3), "r")
    a.label((0, -0.7), r"F = q_\mathrm{s}^2/r^2", pos="center")
    a.caption = "at rest: the electrostatic unit"

    b.view(-1.6, 1.6, -0.9, 0.9)
    for y in (0.45, -0.05):
        b.segment((-1.3, y), (1.3, y), color="ink", width=2.0)
        ph.current(b, (-1.1, y), (-0.6, y), label=r"I_\mathrm{m}", color="ink", side=1 if y > 0 else -1)
    b.arrow((0.6, 0.4), (0.6, 0.2), color="accent", width=style.CURVE)
    b.arrow((0.6, 0.0), (0.6, 0.2), color="accent", width=style.CURVE)
    ph.dimension(b, (1.1, 0.45), (1.1, -0.05), "d")
    b.label((0, -0.5), r"F/L = 2I_\mathrm{m}^2/d", pos="center")
    b.label((0, -0.78), r"q_\mathrm{m} = I_\mathrm{m}\,t", pos="center")
    b.caption = "in motion: the magnetic unit"
