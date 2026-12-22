"""F1, Chapter 7, fig:scl-exr-flour. One cube of flour and the same mass of flour as many small grains, for
exr:scl-flour. Not to scale: the real grains are far smaller and far more.
"""

import math
import random

from phb.figlib import FULL, figure, tint

S = 1.1                                    # the side of the cube on the page
K, TH = 0.5, math.radians(30)
X0, Y0 = 0.5, 0.55                         # the front lower left corner of the cube
GX, GY, GW, GH = 3.0, 0.55, 1.9, 1.35      # the box of the cloud of grains
RG = 0.03                                  # the radius of a grain on the page

ALT = ("On the left, one cube marked one cube, with 1.0 kg under it. An arrow points to the right, to a cloud of many "
       "small round grains marked grains, also with 1.0 kg under it.")


def P(x, y, z):
    return (X0 + x + K * z * math.cos(TH), Y0 + y + K * z * math.sin(TH))


@figure("f1-07-exr-flour", size=(FULL, 2.4), alt=ALT)
def flour(c):
    front = [P(0, 0, 0), P(S, 0, 0), P(S, S, 0), P(0, S, 0)]
    top = [P(0, S, 0), P(S, S, 0), P(S, S, S), P(0, S, S)]
    side = [P(S, 0, 0), P(S, 0, S), P(S, S, S), P(S, S, 0)]
    for face, k in ((front, 0.85), (top, 0.92), (side, 0.75)):
        c.path(face, color="ink", width=0.8, closed=True, fill=tint("ink", k))
    xm = X0 + (S + K * S * math.cos(TH)) / 2
    c.text((xm, Y0 + S + K * S * math.sin(TH)), "one cube", pos="above", gap=4)
    c.text((X0 + S / 2, Y0), "1.0 kg", pos="below", gap=4)
    rng = random.Random(7)
    pts = []
    while len(pts) < 160:
        p = (GX + rng.uniform(RG, GW - RG), GY + rng.uniform(RG, GH - RG))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (2.6 * RG) ** 2 for q in pts):
            pts.append(p)
    for p in pts:
        c.circle(p, RG, color="ink", width=0.4, fill=tint("ink", 0.85))
    c.text((GX + GW / 2, GY + GH), "grains", pos="above", gap=4)
    c.text((GX + GW / 2, GY), "1.0 kg", pos="below", gap=4)
    c.arrow((2.25, GY + GH / 2), (2.8, GY + GH / 2), width=0.8)
