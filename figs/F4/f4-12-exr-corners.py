"""F4, Chapter 12, fig:tns-exr-corners. The phone of exr:tns-other-corner hung from two corners in turn.

Units of 10 cm, drawn by hung() of _f4_12. (a) The corner A, at +x and +y: the upright line through it and the centre
is 25.9 degrees from the long edge (the axis y) toward +x. (b) The corner B, at -x and +y: 25.9 degrees toward -x.
The angle is marked below the centre, between the axis y carried on down and the upright line.
"""

from _f4_12 import DIAG, hung, tilt

from phb.figlib import WIDE, figure

ALT = ("Two drawings of the phone hanging from a short straw by two threads. (a) It hangs from its top right corner "
       "A, the upright line through the corner dashed, and the arrows x and y of the gyroscope at its centre; the "
       "angle between y, along the long edge, and the upright line is 25.9 degrees. (b) It hangs from its top left "
       "corner B, tilted the other way by the same 25.9 degrees.")


def corner(c, side, name):
    o = hung(c, side, 0.45)
    c.label((0, 0), name, pos="above", gap=3)
    tilt(c, o, side, f"{DIAG:.1f}^\\circ")


@figure("f4-12-exr-corners", size=(WIDE, 2.5), panels=2, alt=ALT)
def corners(a, b):
    corner(a, 1, "A")
    a.caption = "from the corner A"
    corner(b, -1, "B")
    b.caption = "from the corner B"
