"""E4, Chapter 2, fig:mpl-exr-cube. A loop of current round six edges of a cube, and the three faces it bounds.

The cube has the side L = 1 and a corner at the origin. The loop runs (0,0,0) -> (L,0,0) -> (L,L,0) -> (L,L,L) ->
(0,L,L) -> (0,0,L) -> (0,0,0), accent, with an arrow at the middle of each edge. It is the edge of the three faces
x = L, y = 0 and z = L, which meet at the corner (L,0,L) and are shaded; the camera looks from the azimuth -35 deg
and the elevation 28 deg, so these three faces face it and the loop is the outline of the cube. The three edges
that meet at (0,L,0) are hidden and dashed. The ink arrows from the centres of the faces are their vector areas
L^2 x, -L^2 y and L^2 z, drawn 0.55 L long.
Asserted: the vector area of the loop, (1/2) sum r_i x r_(i+1), is L^2 (1, -1, 1), the sum of the three face areas
with the normals that the sense of the loop gives, and each of those normals points out of the cube.
"""

import numpy as np

from phb.figlib import figure, style

L = 1.0
LOOP = np.array([(0, 0, 0), (L, 0, 0), (L, L, 0), (L, L, L), (0, L, L), (0, 0, L)], float)
AREA = 0.5 * sum(np.cross(LOOP[i], LOOP[(i + 1) % 6]) for i in range(6))
FACES = {  # centre, the vector area (outward), the corners
    "x": ((L, L / 2, L / 2), (L * L, 0, 0), [(L, 0, 0), (L, L, 0), (L, L, L), (L, 0, L)]),
    "y": ((L / 2, 0, L / 2), (0, -L * L, 0), [(0, 0, 0), (L, 0, 0), (L, 0, L), (0, 0, L)]),
    "z": ((L / 2, L / 2, L), (0, 0, L * L), [(0, 0, L), (L, 0, L), (L, L, L), (0, L, L)]),
}
assert np.allclose(AREA, L * L * np.array([1, -1, 1]))
assert np.allclose(sum(np.array(a, float) for _, a, _ in FACES.values()), AREA)
for c, a, _ in FACES.values():
    assert np.dot(np.array(c) - L / 2, a) > 0
FAR = np.array([L, 0, L])
for _, _, pts in FACES.values():
    assert any(np.allclose(p, FAR) for p in np.array(pts, float))
AZ, EL = -35, 28
# where the y axis leaves the outline of the cube on the page: x_page(0, t, 0) = x_page(L, L, 0)
_A, _E = np.radians(AZ), np.radians(EL)
_RIGHT = np.array([-np.sin(_A), np.cos(_A), 0.0])
Y_OUT = 1.03 * (_RIGHT @ np.array([L, L, 0])) / _RIGHT[1]
assert 1.5 * L < Y_OUT < 2.0 * L
HIDDEN = [((0, L, 0), (L, L, 0)), ((0, L, 0), (0, 0, 0)), ((0, L, 0), (0, L, L))]
INNER = [(FAR, (0, 0, L)), (FAR, (L, L, L)), (FAR, (L, 0, 0))]

ALT = ("A cube drawn in space, seen from above and in front of one corner. The axes x and z run out from the "
       "corner O at the origin, at the lower left, and the y axis runs behind the cube and comes out at the "
       "right. Three faces of the cube face the reader and are shaded: the right face x = L, the front face y = 0"
       " and the top face z = L, which meet at the corner (L, 0, L) in the middle of the picture. An accent loop "
       "with arrows runs round the outline of the cube, along six of its twelve edges. From the centre of each "
       "shaded face an ink arrow points straight out of the face: L squared x hat, minus L squared y hat and L "
       "squared z hat.")


@figure("e4-02-exr-cube", size=(3.1, 2.7), view=(AZ, EL), alt=ALT)
def cube(c):
    for _, _, pts in FACES.values():
        c.polygon3(pts, fill="muted", k=0.82, opacity=0.8, edge=None)
    for p, q in HIDDEN:
        c.segment3(p, q, color="muted", width=style.CONSTR, dash="dashed")
    for p, q in INNER:
        c.segment3(p, q, color="muted", width=style.CTRL)
    # the axes, beyond the cube
    for e, name, pos in (((1.0, 0, 0), "x", "below"), ((0, 0, 1.0), "z", "above")):
        e = np.array(e)
        c.arrow3(L * e, 1.45 * L * e, color="muted", width=style.AXIS)
        c.label(1.45 * L * e, name, pos=pos, gap=1.5)
    # the y axis runs behind the cube from the hidden corner (0, L, 0) and comes out past the edge x = y = L
    c.segment3((0, L, 0), (0, Y_OUT, 0), color="light", width=style.AXIS, dash="dashed")
    c.arrow3((0, Y_OUT, 0), (0, Y_OUT + 0.3 * L, 0), color="muted", width=style.AXIS)
    c.label((0, Y_OUT + 0.3 * L, 0), "y", pos="right", gap=1.5)
    c.label(LOOP[0], "O", pos="left", gap=2.0)
    # the loop, with an arrow at the middle of each edge
    for i in range(6):
        p, q = LOOP[i], LOOP[(i + 1) % 6]
        m = (p + q) / 2
        c.segment3(p, m + 0.04 * (q - p), color="accent", width=style.CURVE, arrow=True)
        c.segment3(m, q, color="accent", width=style.CURVE)
    for k, (cen, a, _) in FACES.items():
        cen = np.array(cen, float)
        tip = cen + 0.55 * np.array(a, float) / (L * L)
        c.arrow3(cen, tip, color="ink", width=style.VECTOR)
        c.point(cen, color="ink", r=1.0)
    c.label(FACES["x"][0] + np.array([0.55, 0, 0]), "L^2\\hat{\\mathbf{x}}", pos="below left", gap=1.0)
    c.label(FACES["y"][0] + np.array([0, -0.55, 0]), "-L^2\\hat{\\mathbf{y}}", pos="below left", gap=1.0)
    c.label(FACES["z"][0] + np.array([0, 0, 0.55]), "L^2\\hat{\\mathbf{z}}", pos="above", gap=1.5)
    c.point(FAR, color="ink", r=1.4)
    c.label(FAR, "(L, 0, L)", pos="above left", gap=2.0, halo=True)
    c.label(LOOP[0] + np.array([L / 2, 0, 0]), "L", pos="below", gap=2.5)
    c.label(LOOP[5] + np.array([0, 0, -L / 2]), "I", pos="left", color="accent", gap=2.5)
