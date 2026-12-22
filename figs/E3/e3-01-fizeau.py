"""E3, Chapter 1, fig:lit-fizeau. Fizeau's toothed wheel, 1849.

Light from a lamp is turned by a glass plate along the axis, passes a gap between two teeth at the rim of the wheel, and
goes 8633 m to a mirror, which sends it back along the same line. If a tooth has moved into the line in the meantime, the
returning light is stopped; otherwise it goes through the gap and the plate to the eye. The rim of the wheel (720 teeth)
is drawn edge on, as a column of teeth. The long path is broken; the drawing is not to scale.
"""

from phb.figlib import FULL, figure, style

ALT = ("A lamp below a slanted glass plate sends light up; the plate turns it to the right along a straight line. The "
       "light passes a gap in the rim of a toothed wheel, drawn as a column of teeth, then a lens, then a long path "
       "marked 8633 metres and broken in the middle, and meets a flat mirror on the right, which sends it back along "
       "the same line. An eye on the left looks through the plate along the line.")


@figure("e3-01-fizeau", size=(FULL, 1.6), alt=ALT)
def fizeau(c):
    c.view(-1.2, 9.3, -1.5, 1.2)
    c.segment((0.6, -0.35), (1.2, 0.35), width=1.4)                    # the half-silvered plate
    c.text((1.2, 0.35), "glass plate", pos="above")
    c.circle((0.9, -1.15), 0.14, color="ink", fill="light")
    c.text((1.05, -1.15), "lamp", pos="right")
    c.arrow((0.9, -1.0), (0.9, -0.08), color="accent", width=style.VECTOR)
    for k in range(-3, 4):                                             # the teeth of the rim, edge on
        y = 0.24 * k
        if k != 0:
            c.rounded_rect(2.3, y - 0.06, 2.45, y + 0.06, 0.01, color="ink", width=style.CTRL, fill="ink")
    c.text((2.375, 0.8), "wheel", pos="above")
    c.segment((3.2, -0.45), (3.2, 0.45), width=1.2)
    c.text((3.2, -0.45), "lens", pos="below")
    c.segment((0.9, 0.0), (5.4, 0.0), color="accent", width=style.VECTOR)
    c.segment((5.8, 0.0), (8.6, 0.0), color="accent", width=style.VECTOR)
    c.segment((5.3, -0.2), (5.5, 0.2), width=style.CTRL)
    c.segment((5.7, -0.2), (5.9, 0.2), width=style.CTRL)
    c.arrow((3.8, 0.12), (4.8, 0.12), color="accent", width=style.VECTOR)
    c.arrow((7.4, -0.12), (6.4, -0.12), color="accent", width=style.VECTOR)
    c.segment((8.65, -0.5), (8.65, 0.5), width=2.2)
    c.text((8.65, -0.5), "mirror", pos="below")
    c.label((5.6, -0.25), r"L = 8633\ \mathrm{m}", pos="below")
    c.arrow((0.75, 0.0), (-0.6, 0.0), color="accent", width=style.VECTOR)
    c.text((-0.65, 0.0), "eye", pos="left")
