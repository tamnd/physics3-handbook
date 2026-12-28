"""Q1, Chapter 11, fig:dbw-lab-mesh. The SIMULATED pattern of the mesh of lab:dbw-hair-mesh, not measured with a
real kit. Model: a square mesh of pitch g = 0.40 mm in the beam of a red pointer, lambda = 650 nm, with the wall at
L = 2.000 m, so that the spots form a square grid of the spacing b = lambda L/g = 3.25 mm (small angles). The spot
(h, k) has the weight sinc^2(h a/g) sinc^2(k a/g) for open squares of the side a = 0.25 mm, drawn as the area of the
dot. (a) One mesh. (b) Twelve meshes turned by 7.5 degrees each about the beam: the spots fall on circles of the radii
b sqrt(h^2 + k^2), 3.25, 4.60, 6.50, 7.27 mm and so on, the start of the rings of a powder.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two square panels with axes in mm from minus 10 to 10. Panel a: a square grid of dots 3.25 mm apart, "
       "with the largest dot at the centre and smaller dots further out. Panel b: the same grid repeated at "
       "twelve angles about the centre. The dots line up on circles, and thin grey circles of radius 3.25, "
       "4.60, 6.50 and 7.27 mm are drawn through them.")

LAM, L, G, A = 650e-9, 2.000, 0.40e-3, 0.25e-3
B = LAM * L / G * 1e3
assert round(B, 2) == 3.25
RADII = sorted({round(B * math.sqrt(h * h + k * k), 2) for h in range(4) for k in range(4) if 0 < h * h + k * k <= 5})
assert RADII == [3.25, 4.6, 6.5, 7.27]


def sinc2(z):
    return 1.0 if z == 0 else (math.sin(math.pi * z) / (math.pi * z)) ** 2


SPOTS = [(h * B, k * B, sinc2(h * A / G) * sinc2(k * A / G)) for h in range(-3, 4) for k in range(-3, 4)
         if math.hypot(h, k) * B < 10.5]


def frame(c):
    g = ph.Frame(c, (-11, 11), (-11, 11), box=(0, 0, 2.1, 2.1))
    g.axes("x", "y", "mm", "mm", xticks=(-10, 0, 10), yticks=(-10, 0, 10), grid=False)
    return g


@figure("q1-11-lab-mesh", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def lab_mesh(a, b):
    g = frame(a)
    for x, y, w in SPOTS:
        g.point(x, y, color="accent", r=0.6 + 2.4 * math.sqrt(w))
    a.caption = "one mesh"
    h = frame(b)
    for r in RADII:
        h.curve(([r * math.cos(2 * math.pi * i / 120) for i in range(121)],
                 [r * math.sin(2 * math.pi * i / 120) for i in range(121)]), color="muted", width=style.CONSTR)
    for j in range(12):
        t = math.radians(7.5 * j)
        for x, y, w in SPOTS:
            if math.hypot(x, y) > 0:
                h.point(x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t), color="accent",
                        r=0.5 + 1.6 * math.sqrt(w))
    h.point(0, 0, color="accent", r=3.0)
    b.caption = "twelve meshes, turned"
