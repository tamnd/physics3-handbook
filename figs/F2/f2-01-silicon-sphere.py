"""F2, Chapter 1, fig:msr-silicon-sphere. The X-ray crystal density method as a schematic.

(a) A sphere of silicon-28 of diameter about 93.6 mm, with six of the many directions in which its diameter is
measured. (b) One cubic cell of the diamond lattice of silicon, of edge a about 0.543 nm, in an oblique view: 8 atoms
at the corners (each shared by 8 cells), 6 at the centres of the faces (each shared by 2) and 4 inside, so the cell
holds 8 atoms (asserted). The program also checks the count the caption implies: about 8 (pi/6) d^3 / a^3 = 2.1e25
atoms in the sphere, which with the molar mass of silicon-28 gives about 1 kg (asserted within 1 percent).
"""

import itertools
import math

import numpy as np

from phb.figlib import figure, style, tint

D, A = 93.6e-3, 0.543e-9
CORNERS = [np.array(p, float) for p in itertools.product((0, 1), repeat=3)]
FACES = [np.array(p, float) for p in ((0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5),
                                      (1, 0.5, 0.5))]
INSIDE = [np.array(p) for p in ((0.25, 0.25, 0.25), (0.75, 0.75, 0.25), (0.75, 0.25, 0.75), (0.25, 0.75, 0.75))]
assert len(CORNERS) / 8 + len(FACES) / 2 + len(INSIDE) == 8
N = 8 * (math.pi / 6) * D ** 3 / A ** 3
assert abs(N / 2.145e25 - 1) < 0.01
assert abs(N * 27.977e-3 / 6.02214076e23 - 1.0) < 0.01

S = 1.3                                  # the edge of the cell on the page, inches
OBL = np.array([0.42, 0.3])              # the oblique shift of the depth axis


def P(p):
    p = np.asarray(p, float)
    return S * (np.array([p[0], p[1]]) + p[2] * OBL)


ALT = ("Two panels. (a) A sphere drawn as a shaded circle crossed by six diameters in different directions, one of "
       "them labelled d about 93.6 mm. (b) A cube in an oblique view with an edge labelled a about 0.543 nm, with "
       "atoms at its eight corners and at the centres of its six faces, and four more atoms inside, each joined by "
       "short bonds to a corner and to three face centres.")


@figure("f2-01-silicon-sphere", size=(4.7, 2.1), panels=2, share=False, alt=ALT)
def silicon_sphere(a, b):
    r = 0.85
    a.circle((0, 0), r, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    for k in range(6):
        t = math.radians(15 + 30 * k)
        p, q = (r * math.cos(t), r * math.sin(t)), (-r * math.cos(t), -r * math.sin(t))
        if k == 5:
            a.segment(q, p, color="accent", width=style.VECTOR)
        else:
            a.segment(q, p, color="muted", width=style.CONSTR, dash="dashed")
    t = math.radians(165)
    a.label((r * math.cos(t), r * math.sin(t)), r"d \approx 93.6\ \mathrm{mm}", pos="above left", color="accent")
    a.caption = "a sphere of silicon-28"
    # (b) the cell
    edges = [(i, j) for i, j in itertools.combinations(range(8), 2) if np.sum(np.abs(CORNERS[i] - CORNERS[j])) == 1]
    for i, j in edges:
        back = (CORNERS[i] == (0, 0, 1)).all() or (CORNERS[j] == (0, 0, 1)).all()
        b.segment(P(CORNERS[i]), P(CORNERS[j]), color="muted", width=style.CONSTR,
                  dash="dashed" if back else "solid")
    for p in INSIDE:
        for q in CORNERS + FACES:
            if abs(np.linalg.norm(p - q) - math.sqrt(3) / 4) < 1e-9:
                b.segment(P(p), P(q), color="ink", width=style.AXIS)
    for p in CORNERS + FACES:
        b.point(P(p), color="ink", r=2.2)
    for p in INSIDE:
        b.point(P(p), color="accent", r=2.4)
    b.label((P((0, 0, 0)) + P((1, 0, 0))) / 2, r"a \approx 0.543\ \mathrm{nm}", pos="below", gap=3.0)
    b.caption = "one cell, 8 atoms"
