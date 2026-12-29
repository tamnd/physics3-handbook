"""E4, Chapter 2, fig:mpl-exr-ion. A positive ion and a molecule of carbon dioxide, end on and side on.

To scale in pm. The point-charge model of ex:mpl-co2: C at the centre with +2 delta, O at +-b with -delta each,
b = 116.0 pm; the quadrupole moment Theta = sum q z^2 = -2 delta b^2 = -14.31e-40 C m^2 gives delta = 0.332 e
(asserted). The ion, charge +e, is at R = 0.5 nm = 500 pm from the carbon atom. (a) End on: the ion on the axis of
the molecule. (b) Side on: the molecule turned upright, the ion on the line through C at right angles to the axis.
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

E = 1.602176634e-19
B = 116.0                    # pm
THETA = -14.31e-40
DELTA = -THETA / (2 * (B * 1e-12) ** 2) / E
assert abs(DELTA - 0.332) < 0.0005
R = 500.0

ALT = ("Two drawings to scale. (a) A molecule of carbon dioxide lies along a horizontal line: a carbon atom marked "
       "plus 2 delta in the middle and an oxygen atom marked minus delta on each side, joined by double bonds. To "
       "the right, on the same line, a small accent ion marked plus e; an arrow from the carbon atom to the ion is "
       "marked R. (b) The same molecule stands upright, and the ion sits to the right of the carbon atom at the "
       "same distance R, on the line at right angles to the molecule.")


def molecule(c, u):
    """The molecule along the unit vector u through the origin."""
    n = (-u[1], u[0])
    for s in (1, -1):
        for off in (5.5, -5.5):
            c.segment((s * 36 * u[0] + off * n[0], s * 36 * u[1] + off * n[1]),
                      (s * (B - 42) * u[0] + off * n[0], s * (B - 42) * u[1] + off * n[1]),
                      color="muted", width=style.VECTOR)
    for s in (1, -1):
        p = (s * B * u[0], s * B * u[1])
        c.circle(p, 40, color="ink", width=style.VECTOR, fill=tint("muted", 0.55))
        c.text(p, "O", size="footnotesize")
    c.circle((0, 0), 34, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    c.text((0, 0), "C", size="footnotesize")


def ion(c, p):
    ph.charge(c, p, 1, r=16)
    c.label((p[0] + 18, p[1]), "+e", pos="right", size="footnotesize", color="accent")


@figure("e4-02-exr-ion", size=(WIDE, 2.5), panels=2, cols=1, share=True, alt=ALT)
def exr_ion(a, b):
    a.view(-175, 560, -105, 85)
    b.view(-175, 560, -175, 175)
    molecule(a, (1.0, 0.0))
    a.label((-B, 40), "-\\delta", pos="above", size="footnotesize")
    a.label((B, 40), "-\\delta", pos="above", size="footnotesize")
    a.label((0, 34), "+2\\delta", pos="above", size="footnotesize")
    ion(a, (R, 0))
    a.arrow((0, -66), (R, -66), color="ink", width=style.CTRL, both=True)
    a.label((R / 2, -66), "R", pos="below", size="footnotesize")
    for x in (0, R):
        a.segment((x, -36 if x == 0 else -20), (x, -74), color="muted", width=style.CONSTR)
    a.caption = "end on"

    molecule(b, (0.0, 1.0))
    b.label((-42, B), "-\\delta", pos="left", size="footnotesize")
    b.label((-42, -B), "-\\delta", pos="left", size="footnotesize")
    b.label((-36, 0), "+2\\delta", pos="left", size="footnotesize")
    ion(b, (R, 0))
    b.arrow((37, 0), (R - 18, 0), color="ink", width=style.CTRL, both=True)
    b.label((R / 2, 0), "R", pos="above", size="footnotesize")
    b.caption = "side on"
