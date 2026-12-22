"""F1, Chapter 7, fig:scl-cubes. Cubes of side 1, 2 and 3 in an oblique view, each drawn as a stack of cubes of side
1 (the grid of the unit cubes on the three faces that show). Under each cube: its area, its volume and the area over
the volume, from CUBES.
"""

import math

from phb.figlib import FULL, figure, tint

from _f1_07 import CUBES

U = 0.45                                   # one unit of length on the page
K, TH = 0.5, math.radians(30)              # the oblique projection of the depth
XS = (0.1, 1.35, 3.0)                      # the front lower left corners of the three cubes
Y0 = 0.75

ALT = ("Three cubes in a view from the front, the top and the right, side by side. They have the sides 1, 2 and 3, "
       "and each is divided into small cubes of side 1 by a grid on its faces. Under the cubes are the values A = 6, "
       "24 and 54, V = 1, 8 and 27, and A/V = 6, 3 and 2.")


def P(x0, x, y, z):
    return (x0 + U * (x + K * z * math.cos(TH)), Y0 + U * (y + K * z * math.sin(TH)))


def cube(c, x0, s):
    front = [P(x0, 0, 0, 0), P(x0, s, 0, 0), P(x0, s, s, 0), P(x0, 0, s, 0)]
    top = [P(x0, 0, s, 0), P(x0, s, s, 0), P(x0, s, s, s), P(x0, 0, s, s)]
    side = [P(x0, s, 0, 0), P(x0, s, 0, s), P(x0, s, s, s), P(x0, s, s, 0)]
    for face, k in ((front, 0.82), (top, 0.9), (side, 0.7)):
        c.path(face, color="ink", width=0.8, closed=True, fill=tint("accent", k))
    for i in range(1, s):
        c.path([P(x0, i, 0, 0), P(x0, i, s, 0), P(x0, i, s, s)], color="ink", width=0.4)
        c.path([P(x0, 0, i, 0), P(x0, s, i, 0), P(x0, s, i, s)], color="ink", width=0.4)
        c.path([P(x0, 0, s, i), P(x0, s, s, i), P(x0, s, 0, i)], color="ink", width=0.4)


@figure("f1-07-cubes", size=(FULL, 2.7), alt=ALT)
def cubes(c):
    for x0, (s, area, vol, ratio) in zip(XS, CUBES):
        cube(c, x0, s)
        xm = x0 + U * s / 2
        for k, t in enumerate((rf"A = {area}", rf"V = {vol}", rf"A/V = {ratio:g}")):
            c.label((xm, Y0 - 0.2 - 0.2 * k), t, pos="center", gap=0)
