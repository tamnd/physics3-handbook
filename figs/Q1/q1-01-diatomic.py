"""Q1, Chapter 1, fig:cri-diatomic. The degrees of freedom of a molecule of two atoms: (a) translation, (b) rotation,
(c) vibration. The program checks the counts of the caption: 3 + 2 + 2 quadratic terms give C_V = 7/2 R, and 5/2 R
without the vibration.
"""

from fractions import Fraction

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TERMS = {"translation": 3, "rotation": 2, "vibration": 2}
assert Fraction(sum(TERMS.values()), 2) == Fraction(7, 2)
assert Fraction(TERMS["translation"] + TERMS["rotation"], 2) == Fraction(5, 2)

ALT = ("Three panels of a molecule of two atoms joined by a spring. Panel a, translation: arrows along x, y and "
       "z from the centre of the molecule, three degrees of freedom. Panel b, rotation: curved arrows for "
       "rotation about two axes at right angles to the bond, two degrees of freedom; the axis along the bond is "
       "drawn dashed with no arrow. Panel c, vibration: the two atoms move apart and together along the bond, "
       "one degree of freedom with two quadratic terms.")


def molecule(c, gap: float = 1.0):
    ph.spring(c, (-gap / 2 + 0.22, 0), (gap / 2 - 0.22, 0), coils=4, width=0.14, lead=0.04)
    ph.ball(c, (-gap / 2, 0), r=0.22, color="ink")
    ph.ball(c, (gap / 2, 0), r=0.22, color="ink")


@figure("q1-01-diatomic", size=(FULL, 1.9), panels=3, alt=ALT)
def diatomic(a, b, cc):
    molecule(a)
    a.arrow((0, 0.3), (0.9, 0.3), color="accent", label="x", pos="right")
    a.arrow((0, 0.3), (0, 1.1), color="accent", label="y", pos="above")
    a.arrow((0, 0.3), (-0.55, 0.85), color="accent", label="z", pos="left")
    a.text((0, -0.45), "3 terms", pos="below", size="footnotesize")
    a.caption = "translation"

    molecule(b)
    b.segment((-1.1, 0), (1.1, 0), color="muted", width=style.CTRL, dash="dashed")
    b.segment((0, -0.75), (0, 0.75), color="ink", width=style.CTRL)
    b.arc((0, 0.55), 0.22, 200, 520, color="accent", width=style.VECTOR, arrow="->")
    b.segment((-0.6, -0.6), (0.6, 0.6), color="ink", width=style.CTRL)
    b.arc((-0.55, -0.55), 0.18, 320, 610, color="accent", width=style.VECTOR, arrow="->")
    b.text((0, -0.85), "2 terms", pos="below", size="footnotesize")
    b.caption = "rotation"

    molecule(cc)
    cc.arrow((-0.5, 0.35), (-0.95, 0.35), color="accent")
    cc.arrow((0.5, 0.35), (0.95, 0.35), color="accent")
    cc.arrow((-0.5, -0.35), (-0.15, -0.35), color="accent", dash="dashed")
    cc.arrow((0.5, -0.35), (0.15, -0.35), color="accent", dash="dashed")
    cc.text((0, -0.6), "2 terms: kinetic, potential", pos="below", size="footnotesize")
    cc.caption = "vibration"
