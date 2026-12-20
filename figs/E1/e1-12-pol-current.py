"""E1, Chapter 12, fig:mxw-polarization-current. A slab of dielectric between the plates of a capacitor that charges,
seen from the side. (a) The molecules as small dipoles, negative end (ink) towards the positive plate (accent) and
positive end towards the negative plate; the faint outline is the same dipole a moment earlier, a little shorter.
(b) The bound charge on the two faces of the slab, and the moving positive charge inside that carries the
polarization current dP/dt across a plane (dashed) in the slab, in the same direction as the current I in the
wires."""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Two side views of a capacitor that charges, with a slab of dielectric that fills the gap. A current I flows "
       "in the wire to the positive plate on the left and out of the negative plate on the right. (a) The slab is "
       "full of small stretched molecules, each with its negative end towards the positive plate, and each a "
       "little longer than a faint outline of itself a moment earlier. (b) The left face of the slab carries "
       "negative bound charge and the right face positive bound charge. Small arrows inside point to the right, "
       "and an arrow across a dashed plane in the slab is labelled with the rate of change of P.")

XP = 1.0      # the plates are at x = -XP and x = +XP
H = 0.85      # half the height of the plates
XS = 0.82     # the slab fills -XS..XS


def frame(c):
    """The plates, the slab and the wires with the current I."""
    c.view(-1.75, 1.75, -1.05, 1.05)
    c.region([(-XS, -0.75), (XS, -0.75), (XS, 0.75), (-XS, 0.75)], color="muted", k=0.88, edge="muted")
    c.segment((-XP, -H), (-XP, H), color="accent", width=2.4)
    c.segment((XP, -H), (XP, H), color="ink", width=2.4)
    ph.wire(c, [(-1.7, 0), (-XP, 0)])
    ph.wire(c, [(XP, 0), (1.7, 0)])
    ph.current(c, (-1.7, 0), (-XP, 0), label="I", side=1, length=0.4)
    ph.current(c, (XP, 0), (1.7, 0), label="I", side=1, length=0.4)
    c.text((-XP, H), "+", pos="above", color="accent")
    c.text((XP, H), "−", pos="above")


def dipole(c, x, y, half, faint=False):
    """A molecule stretched along x: an oval with its negative end on the left and its positive end on the right."""
    if faint:
        ph.ellipse(c, (x, y), half, 0.07, color="muted", width=style.CTRL, dash="dashed")
        return
    ph.ellipse(c, (x, y), half, 0.08, color="ink", width=style.CTRL)
    c.point((x - 0.6 * half, y), color="ink", r=1.3)
    c.point((x + 0.6 * half, y), color="accent", r=1.3)


@figure("e1-12-pol-current", size=(FULL, 2.3), panels=2, cols=2, alt=ALT)
def pol_current(a, b):
    frame(a)
    for x in (-0.55, 0.0, 0.55):
        for y in (-0.5, -0.17, 0.17, 0.5):
            dipole(a, x, y, 0.13, faint=True)
            dipole(a, x, y, 0.18)
    a.caption = "the molecules stretch"

    frame(b)
    for y in (-0.6, -0.3, 0.0, 0.3, 0.6):
        b.text((-XS + 0.09, y), "−", size="footnotesize")
        b.text((XS - 0.09, y), "+", color="accent", size="footnotesize")
    for x in (-0.45, 0.25):
        for y in (-0.45, 0.45):
            b.arrow((x, y), (x + 0.22, y), color="accent")
    b.helper((-0.05, -0.75), (-0.05, 0.75))
    b.arrow((-0.25, 0.0), (0.2, 0.0), color="accent")
    b.label((0.2, 0.0), r"\partial\mathbf{P}/\partial t", pos="above", color="accent", size="footnotesize")
    b.caption = "bound charge and its current"
