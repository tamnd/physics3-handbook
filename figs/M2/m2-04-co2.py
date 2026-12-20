"""M2, Chapter 4, fig:cpl-co2. The two stretch modes of the linear CO2 molecule, O-C-O, as in mod:cpl-co2. (a) The
symmetric stretch: the oxygen atoms move apart (or together) by equal amounts, and the carbon atom stays at rest.
(b) The antisymmetric stretch: both oxygen atoms move one way by u, and the carbon atom the other way by
2 m_O u/m_C = 2.67 u, so that the centre of mass stays at rest. The arrows are drawn above the atoms, with lengths in
these ratios; they are not to scale with the atoms."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two rows, each with three balls in a line joined by springs: an oxygen atom, a carbon atom in the middle, "
       "and an oxygen atom. Top row, symmetric stretch: arrows above the two oxygen atoms point outward, and the "
       "carbon atom has no arrow. Bottom row, antisymmetric stretch: arrows above both oxygen atoms point right, "
       "and a longer arrow above the carbon atom points left.")

RO, RC = 0.36, 0.3
U = 0.45
RATIO = 2 * 16.0 / 12.0


def molecule(c, y, arrows, name):
    xs = (2.0, 4.0, 6.0)
    ph.spring(c, (xs[0] + RO, y), (xs[1] - RC, y), coils=4, width=0.2)
    ph.spring(c, (xs[1] + RC, y), (xs[2] - RO, y), coils=4, width=0.2)
    for x, r, lab in zip(xs, (RO, RC, RO), ("O", "C", "O"), strict=True):
        ph.ball(c, (x, y), r, label=r"\mathrm{" + lab + "}")
    for x, d in zip(xs, arrows, strict=True):
        if d:
            c.arrow((x, y + 0.6), (x + d, y + 0.6), color="ink", width=0.9)
    c.text((7.3, y), name, pos="right")


@figure("m2-04-co2", size=(FULL, 2.0), alt=ALT)
def co2(c):
    c.view(0, 10.6, 0, 4.0)
    molecule(c, 2.9, (-U, 0, U), "(a) symmetric stretch")
    molecule(c, 0.6, (U, -RATIO * U, U), "(b) antisymmetric stretch")
