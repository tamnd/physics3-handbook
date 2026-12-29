"""F7, Chapter 1, fig:exr-rdp-cube, exercise exr:rdp-cubic-foot. A cubic foot and a cubic decimetre drawn to the same
scale, in an oblique view. The foot is 144 lines, or 324.839 mm (Delambre 1810, pp. 433 and 445; tbl:rdp-units), and
the decimetre is 100 mm. The commission's kilogram is a cubic decimetre of water (p. 579)."""

from phb.figlib import figure

FOOT = 144 * 1000 / 443.296        # mm
assert round(FOOT, 3) == 324.839
S = 1.5 / FOOT                     # inches for a millimetre: the foot is 1.5 inches wide
A, B = 0.45, 0.32                  # the oblique view: depth goes up and to the right

ALT = ("Two cubes in an oblique view, drawn to the same scale. The large cube at the left has its edge marked one "
       "foot. The small cube at the right, a little more than three times smaller in each edge, has its edge marked "
       "one decimetre, and its faces are shaded.")


def P(x, y, z):
    return (x + A * z, y + B * z)


def cube(c, x0, edge, shade):
    e = edge
    front = [P(x0, 0, 0), P(x0 + e, 0, 0), P(x0 + e, e, 0), P(x0, e, 0)]
    top = [P(x0, e, 0), P(x0 + e, e, 0), P(x0 + e, e, e), P(x0, e, e)]
    side = [P(x0 + e, 0, 0), P(x0 + e, 0, e), P(x0 + e, e, e), P(x0 + e, e, 0)]
    for face, k in ((front, 0.8), (top, 0.9), (side, 0.7)):
        if shade:
            c.region(face, color="accent", k=k)
        c.polygon(face, color="ink", width=0.7)


@figure("f7-01-exr-cube", size=(3.6, 2.0), alt=ALT)
def cubes(c):
    big, small = FOOT * S, 100 * S
    cube(c, 0.0, big, False)
    x1 = big + A * big + 0.35
    cube(c, x1, small, True)
    c.text((big / 2, -0.06), "one foot", pos="below", gap=1)
    c.text((x1 + small / 2, -0.06), "one decimetre", pos="below", gap=1)
    c.view(-0.15, x1 + small + A * small + 0.45, -0.35, big + B * big + 0.12)
