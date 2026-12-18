"""M1, Chapter 8, fig:rod-end-axis. A thin rod of mass M and length L. About the axis through its centre C,
I_cm = M L^2 / 12. The axis through its end A is parallel to it at d = L/2, so the parallel-axis theorem gives
I_A = M L^2 / 12 + M (L/2)^2 = M L^2 / 3, four times as much."""

from fractions import Fraction

from phb.figlib import WIDE, figure, style, tint

ALT = ("A thin horizontal rod of length L. A dashed vertical axis passes through its centre C, and a second dashed "
       "vertical axis, in the accent colour, passes through its left end A. A brace marks the distance L over 2 "
       "between the two axes. The labels give one twelfth M L squared about C and one third M L squared about A.")

assert Fraction(1, 12) + Fraction(1, 4) == Fraction(1, 3)


@figure("m1-08-rod-end-axis", size=(WIDE, 1.6), alt=ALT)
def rod(c):
    L, h = 4.0, 0.14
    c.polygon([(-L / 2, -h / 2), (L / 2, -h / 2), (L / 2, h / 2), (-L / 2, h / 2)], fill=tint("muted", 0.8),
              color="ink", width=style.VECTOR)
    c.segment((0, -0.8), (0, 0.8), color="ink", width=style.CTRL, dash="dashed")
    c.segment((-L / 2, -0.8), (-L / 2, 0.8), color="accent", width=style.VECTOR, dash="dashed")
    c.point((0, 0), "C", pos="below right")
    c.point((-L / 2, 0), "A", pos="below left", color="accent")
    c.brace((-L / 2, h / 2 + 0.1), (0, h / 2 + 0.1), r"\tfrac{L}{2}")
    c.label((0, 0.8), r"I_{\mathrm{cm}} = \tfrac1{12} ML^2", pos="above")
    c.label((-L / 2, 0.8), r"I_A = \tfrac13 ML^2", pos="above", color="accent")
    c.brace((L / 2, -h / 2 - 0.1), (-L / 2, -h / 2 - 0.1), "L")
