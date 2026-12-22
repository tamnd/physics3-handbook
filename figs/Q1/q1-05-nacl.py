"""Q1, Chapter 5, fig:xry-nacl. The cubic cell of rock salt in an oblique view: 3 x 3 x 3 sites at the corners, the
middles of the edges, the centres of the faces and the centre, with ions of chlorine (large) and sodium (small) in
turn along every line; the side a and the spacing d = a/2 of the planes parallel to a face."""

from phb.figlib import figure, style

ALT = ("A drawing of a cube with three by three by three balls at the corners, the middles of the edges, the centres "
       "of the faces and the centre. Large balls and small balls alternate along each edge, labelled Cl minus and Na "
       "plus. The edge of the cube is labelled a. Three horizontal layers of balls are visible, and the vertical "
       "distance between two neighbouring layers is labelled d equal to a over 2.")

A = 2.0                     # the side of the cube in the drawing
KX, KY = 0.45, 0.32         # the oblique projection of the depth axis


def p(x: float, y: float, z: float) -> tuple[float, float]:
    """The point (x, y, z) of the cell, x to the right, y up, z into the page, in the drawing."""
    return x + KX * z, y + KY * z


@figure("q1-05-nacl", size=(3.2, 2.6), alt=ALT)
def nacl(c):
    h = A / 2
    for (x0, y0, z0), (x1, y1, z1) in (
            ((0, 0, 0), (A, 0, 0)), ((0, A, 0), (A, A, 0)), ((0, 0, A), (A, 0, A)), ((0, A, A), (A, A, A)),
            ((0, 0, 0), (0, A, 0)), ((A, 0, 0), (A, A, 0)), ((0, 0, A), (0, A, A)), ((A, 0, A), (A, A, A)),
            ((0, 0, 0), (0, 0, A)), ((A, 0, 0), (A, 0, A)), ((0, A, 0), (0, A, A)), ((A, A, 0), (A, A, A))):
        c.segment(p(x0, y0, z0), p(x1, y1, z1), color="ink", width=style.CTRL)
    sites = [(i, j, k) for i in range(3) for j in range(3) for k in range(3)]
    for i, j, k in sorted(sites, key=lambda s: (-s[2], s[1])):
        q = p(i * h, j * h, k * h)
        if (i + j + k) % 2 == 0:
            c.point(q, color="accent", r=6.0)
        else:
            c.point(q, color="ink", r=3.2)
    c.label(p(0, A, 0), r"\mathrm{Cl}^-", pos="left", gap=7)
    c.label(p(0, h, 0), r"\mathrm{Na}^+", pos="left", gap=5)
    c.label(p(h, 0, 0), "a", pos="below", gap=8)
    for y in (0.0, h):
        c.helper(p(A, y + h, A), (p(A, y + h, A)[0] + 0.55, p(A, y + h, A)[1]))
    x = p(A, 0, A)[0] + 0.45
    c.arrow((x, p(A, h, A)[1]), (x, p(A, A, A)[1]), both=True, width=style.CTRL)
    c.label((x, (p(A, h, A)[1] + p(A, A, A)[1]) / 2), r"d = a/2", pos="right")
