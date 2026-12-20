"""F3, Chapter 1, fig:vec-exr-cell. A cube of the copper lattice and its smallest cell (@exr:vec-copper-cell).

The cube has the edge a = 1 in the drawing. The atoms sit at its 8 corners and at the centres of its 6 faces. From the
corner O the edges of the cell are e1 = (a/2)(0, 1, 1), e2 = (a/2)(1, 0, 1) and e3 = (a/2)(1, 1, 0), which end at the
centres of the faces x = 0, y = 0 and z = 0; their box, the smallest cell that repeats, ends at the far corner (1, 1,
1). The triple product e1 . (e2 x e3) = a^3/4, a quarter of the cube (asserted), is what the exercise asks for, and the
figure does not mark it.
"""

import itertools

import numpy as np

from phb.figlib import figure, style

E = np.array([[0, 0.5, 0.5], [0.5, 0, 0.5], [0.5, 0.5, 0]])
assert abs(E[0] @ np.cross(E[1], E[2]) - 0.25) < 1e-12
assert np.allclose(E.sum(axis=0), (1, 1, 1))
VIEW = (-60.0, 20.0)

ALT = ("A cube drawn in perspective, with dots for the atoms at its eight corners and at the centres of its six "
       "faces; the edges at the back are dashed. Its edge is labelled a. From the front lower left corner, three "
       "arrows e 1, e 2 and e 3 go to the centres of the three faces that meet at that corner: the left face, the "
       "front face and the bottom face. Thin dashed lines complete the slanted box that the three arrows make, which "
       "ends at the opposite corner of the cube.")


def _eye():
    a, e = np.radians(VIEW[0]), np.radians(VIEW[1])
    return np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])


@figure("f3-01-exr-cell", size=(3.0, 2.6), view=VIEW, target=(0.5, 0.5, 0.5), alt=ALT)
def cell(c):
    corners = [np.array(p, float) for p in itertools.product((0, 1), repeat=3)]
    back = min(corners, key=lambda p: p @ _eye())                 # the one corner hidden behind the cube
    for p, q in itertools.combinations(corners, 2):
        if np.sum(p != q) == 1:
            hidden = np.array_equal(p, back) or np.array_equal(q, back)
            c.segment3(p, q, color="ink" if not hidden else "muted", width=style.CTRL,
                       dash="dashed" if hidden else "solid")
    faces = []
    for k in range(3):
        for s in (0.0, 1.0):
            f = np.full(3, 0.5)
            f[k] = s
            faces.append(f)
    for p in corners + faces:
        c.point(p, r=1.9, hollow=np.array_equal(p, back))
    tips = list(E)
    others = [E[0] + E[1], E[0] + E[2], E[1] + E[2], E.sum(axis=0)]
    for p, q in ((E[0], others[0]), (E[0], others[1]), (E[1], others[0]), (E[1], others[2]), (E[2], others[1]),
                 (E[2], others[2]), (others[0], others[3]), (others[1], others[3]), (others[2], others[3])):
        c.segment3(p, q, color="accent", width=style.CTRL, dash="dashed")
    o = np.zeros(3)
    for k, (t, pos) in enumerate(zip(tips, ("above left", "above", "below right"), strict=True)):
        c.arrow3(o, t, color="accent", width=style.CURVE)
        c.label(t, f"\\mathbf{{e}}_{k + 1}", pos=pos, color="accent", halo=True)
    c.label((0, 0, 0), "O", pos="below left")
    c.label((0.5, 0, 0), "a", pos="below")
