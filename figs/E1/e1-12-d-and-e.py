"""E1, Chapter 12, fig:mxw-d-and-e. A charged capacitor, seen from the side, with a slab of paper (kappa = 2.69) in
the middle of the gap and air on both sides of it. (a) Arrows of D: the same length in the air and in the paper,
because D is set by the free charge on the plates. (b) Arrows of E: the same length as D in the air (in units of
eps0), and 1/2.69 of it in the paper, where the bound charge on the faces of the slab (minus on the left face, plus
on the right face) weakens the field."""

from phb.figlib import FULL, figure

ALT = ("Two side views of a charged capacitor, positive plate on the left and negative plate on the right, with a "
       "slab of paper in the middle of the gap and air on both sides. (a) Arrows of D point to the right and have "
       "the same length in the air and in the paper. (b) Arrows of E point to the right; they are as long as the "
       "arrows of D in the air, and less than half as long in the paper. Minus signs mark bound charge on the "
       "left face of the slab, and plus signs on the right face.")

KAPPA = 2.69
XP = 1.0      # the plates are at x = -XP and x = +XP
H = 0.8       # half the height of the plates
XS = 0.42     # the slab fills -XS..XS
L = 0.3       # the length of an arrow in the air
XS_AIR = (-0.71, 0.71)
XS_SLAB = (-0.2, 0.2)
YS = (-0.45, 0.0, 0.45)


def frame(c):
    """The plates with their free charge and the slab of paper."""
    c.view(-1.45, 1.45, -1.05, 1.05)
    c.region([(-XS, -0.7), (XS, -0.7), (XS, 0.7), (-XS, 0.7)], color="muted", k=0.88, edge="muted")
    c.segment((-XP, -H), (-XP, H), color="accent", width=2.4)
    c.segment((XP, -H), (XP, H), color="ink", width=2.4)
    for y in (-0.6, -0.3, 0.0, 0.3, 0.6):
        c.text((-XP, y), "+", pos="left", color="accent", size="footnotesize")
        c.text((XP, y), "−", pos="right", size="footnotesize")
    c.text((0, -0.7), "paper", pos="below", size="footnotesize")
    c.text((-0.71, -0.7), "air", pos="below", size="footnotesize")
    c.text((0.71, -0.7), "air", pos="below", size="footnotesize")


def arrows(c, xs, length):
    for x in xs:
        for y in YS:
            c.arrow((x - length / 2, y), (x + length / 2, y), color="ink")


@figure("e1-12-d-and-e", size=(FULL, 2.2), panels=2, cols=2, alt=ALT)
def d_and_e(a, b):
    frame(a)
    arrows(a, XS_AIR + XS_SLAB, L)
    a.label((0, 0.7), r"\mathbf{D}", pos="above")
    a.caption = "D: set by the free charge"

    frame(b)
    arrows(b, XS_AIR, L)
    arrows(b, XS_SLAB, L / KAPPA)
    for y in (-0.6, -0.3, 0.0, 0.3, 0.6):
        b.text((-XS + 0.07, y), "−", color="accent", size="footnotesize")
        b.text((XS - 0.07, y), "+", color="accent", size="footnotesize")
    b.label((0, 0.7), r"\varepsilon_0\mathbf{E}", pos="above")
    b.caption = "E: weaker in the paper"
