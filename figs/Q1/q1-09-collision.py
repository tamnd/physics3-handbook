"""Q1, Chapter 9, fig:frh-collision. A sketch of the two kinds of collision of an electron with a mercury atom at
rest, before (upper row) and after (lower row). (a) Elastic: the electron comes back with almost all its speed; the
atom moves off with a speed about 2/(1 + M/m_e) of the electron's, too small to draw. (b) Inelastic: the electron
keeps less speed and the atom is left excited, drawn with a ring. The arrows of the electron have lengths in
proportion to its speed for a 6 eV electron that gives 4.89 eV to the atom: sqrt(1.11/6) = 0.43 of the first arrow.
The sizes are not to scale.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("Two panels, each with an upper row labelled before and a lower row labelled after. In each upper row a small "
       "dark dot, the electron, moves right towards a large shaded circle, the mercury atom, with a long arrow. Panel "
       "a, elastic: in the lower row the electron moves left with an arrow as long as before, and the atom has a "
       "tiny arrow to the right. Panel b, inelastic: in the lower row the electron moves on to the right with an arrow "
       "less than half as long, and the atom has a ring around it labelled excited, 4.89 eV.")

K0, EX = 6.0, 4.886                         # eV, the kinetic energy before and the energy that the atom takes
SHORT = math.sqrt((K0 - EX) / K0)
assert f"{SHORT:.2f}" == "0.43"
LONG = 1.3                                  # length of the first arrow, in units of the drawing


def row(c, y, e_x, arrow, atom_arrow=0.0, ring=False):
    c.circle((3.0, y), 0.32, fill="accent", color="accent", width=style.CTRL)
    if ring:
        c.circle((3.0, y), 0.46, color="accent", width=style.VECTOR, dash="dashed")
    if atom_arrow:
        c.arrow((3.0 + 0.36, y + 0.42), (3.0 + 0.36 + atom_arrow, y + 0.42), color="ink", width=style.CTRL)
    c.point((e_x, y), color="ink", r=2.2)
    c.arrow((e_x, y), (e_x + arrow, y), color="ink", width=style.VECTOR)


@figure("q1-09-collision", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def collision(a, b):
    for p, kind in ((a, "elastic"), (b, "inelastic")):
        p.text((0.0, 1.7), "before", pos="right", size="footnotesize")
        p.text((0.0, 0.5), "after", pos="right", size="footnotesize")
        row(p, 1.3, 0.4, LONG)
        p.text((0.4, 1.3), "electron", pos="below", size="footnotesize", gap=4)
        p.text((3.0, 1.3), "mercury atom", pos="above", size="footnotesize", gap=12)
        p.caption = kind
    row(a, 0.1, 2.25, -LONG, atom_arrow=0.12)
    row(b, 0.1, 3.75, LONG * SHORT, ring=True)
    b.text((3.0, 0.1), "excited, 4.89 eV", pos="below", size="footnotesize", gap=22)
