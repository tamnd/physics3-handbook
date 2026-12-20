"""F3, Chapter 1, fig:vec-methane. The methane molecule in a cube (ex:vec-methane).

The cube has its corners at (+-1, +-1, +-1), in units of half the edge, and the carbon atom at the centre. The four
hydrogen atoms are at the corners with an even number of minus signs, no two of them on one edge, so a diagonal of a
face joins each pair. The bonds b1 = (1, 1, 1) and b2 = (1, -1, -1) are in the accent, with the angle between them,
109.47 degrees (asserted, cos = -1/3).
"""

import itertools
import math

import numpy as np

from phb.figlib import figure, style

H = [np.array(p, float) for p in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
B1, B2 = H[0], H[1]
COS = B1 @ B2 / (np.linalg.norm(B1) * np.linalg.norm(B2))
TH = math.degrees(math.acos(COS))
assert abs(COS + 1 / 3) < 1e-12 and abs(TH - 109.47) < 0.005
for p, q in itertools.combinations(H, 2):
    assert np.count_nonzero(p != q) == 2                  # each pair: a diagonal of a face

ALT = ("A cube drawn in perspective, with a dot C at its centre. Four of its eight corners, no two on one edge, "
       "carry dots H, and dashed lines along the diagonals of the faces join each pair of them. A line goes from C to "
       "each H: the four bonds. Two of the bonds are shaded, and an arc between them is marked 109.47 degrees.")


@figure("f3-01-methane", size=(3.4, 2.7), view=(-58, 18), alt=ALT)
def methane(c):
    corners = list(itertools.product((-1, 1), repeat=3))
    for p, q in itertools.combinations(corners, 2):
        if np.count_nonzero(np.array(p) != np.array(q)) == 1:
            c.segment3(p, q, color="muted", width=style.CONSTR)
    for p, q in itertools.combinations(H, 2):
        c.segment3(p, q, color="muted", width=style.CTRL, dash="dashed")
    for k, h in enumerate(H):
        c.segment3((0, 0, 0), h, color="accent" if k < 2 else "ink", width=style.CURVE if k < 2 else style.VECTOR)
    u1 = B1 / np.linalg.norm(B1)
    w = B2 / np.linalg.norm(B2) - COS * u1
    w /= np.linalg.norm(w)
    t = np.radians(np.linspace(0, TH, 40))
    r = 0.55
    c.path([r * (math.cos(a) * u1 + math.sin(a) * w) for a in t], color="accent", width=style.CTRL)
    mid = math.radians(TH / 2)
    c.label(0.62 * (math.cos(mid) * u1 + math.sin(mid) * w), f"{TH:.2f}^\\circ", pos="right", color="accent")
    for h, pos in zip(H, ("above right", "right", "left", "above left"), strict=True):
        c.point(h, "\\mathrm{H}", pos=pos, r=3.2)
    c.point((0, 0, 0), "\\mathrm{C}", pos="below left", r=3.6)
