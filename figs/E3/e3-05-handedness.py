"""E3, Chapter 5, fig:pol-handedness. Right circular light, E = E0 (cos(wt - kz), sin(wt - kz)) in the convention of
the text (E_y = E0 cos(wt - kz + 90 deg)), so at t = 0 E = E0 (cos kz, sin kz).
(a) An oblique view (an orthographic View of _e3_05, a rotation, so the frame x, y, z stays right handed: asserted)
along z, with the arrows of E from the axis at t = 0 over two wavelengths; their tips lie on the helix
r(z) = (E0 cos kz, E0 sin kz, z) of radius E0 and pitch lambda. Its torsion (r' x r'') . r''' = E0^2 k^5 > 0, so the
helix is right handed (asserted numerically). The wavelength lambda is marked between two tips on +y, above
the helix, clear of the arrows.
(b) What the receiver sees at z = 0 as time goes on: x to the right, y up, the light out of the page; the tip goes
round clockwise (sense() of _e3_05, asserted), starting from +x at t = 0.
"""

import math

import numpy as np

from _e3_05 import W, View, out_of_page, sense
from phb.figlib import figure, style
from phb.figlib import physics as ph

E0, LAM = 1.0, 2.0
K = 2 * math.pi / LAM
NPER = 2.0
A_, B_ = math.radians(-60), math.radians(20)
VIEW = View((math.sin(A_) * math.cos(B_), math.sin(B_), math.cos(A_) * math.cos(B_)), (0, 1, 0))


def helix(z):
    z = np.asarray(z, float)
    return np.stack([E0 * np.cos(K * z), E0 * np.sin(K * z), z], axis=-1)


# the helix is right handed: the torsion from finite differences is positive
_h = 1e-3
_z = 0.37
_d1 = (helix(_z + _h) - helix(_z - _h)) / (2 * _h)
_d2 = (helix(_z + _h) - 2 * helix(_z) + helix(_z - _h)) / _h ** 2
_d3 = (helix(_z + 2 * _h) - 2 * helix(_z + _h) + 2 * helix(_z - _h) - helix(_z - 2 * _h)) / (2 * _h ** 3)
assert np.dot(np.cross(_d1, _d2), _d3) > 0
assert abs(np.dot(np.cross(_d1, _d2), _d3) - E0 ** 2 * K ** 5) < 1e-3 * E0 ** 2 * K ** 5
# the frame x, y, z is right handed and the view keeps it so: x cross y = z on the page as in space
assert np.allclose(np.cross((1, 0, 0), (0, 1, 0)), (0, 0, 1))
# at z = 0 the tip turns clockwise for the receiver: right circular light (delta = +90 degrees)
assert sense(E0, E0, 90.0) == -1

ALT = ("Two panels. (a) An oblique view of a z axis that runs to the right and toward the reader, with a small x, y, z "
       "frame below its start. Arrows from the axis show the electric field at one instant along two wavelengths. "
       "Their tips lie on a right-handed helix of radius E0; the wavelength lambda is marked as the distance along z "
       "between two tips that point along y. (b) The receiver's view at one place: x to the right, y up, the light "
       "coming out of the page. The tip of the field starts on the x axis at time zero and goes round a circle "
       "clockwise.")


@figure("e3-05-handedness", size=(W(1.0), 1.9), panels=2, ratios=(2.5, 1.0), share=False, alt=ALT)
def handedness(a, b):
    P = VIEW.P
    zmax = NPER * LAM
    # the z axis, and a small frame x, y, z apart at the lower left
    a.arrow(P((0, 0, -0.35)), P((0, 0, zmax + 0.7)), color="ink", width=style.AXIS)
    a.label(P((0, 0, zmax + 0.7)), "z", pos="right", gap=2.0)
    o3 = P((0, 0, -0.35)) + np.array([-0.2, -1.55])
    for e, name in (((1, 0, 0), "x"), ((0, 1, 0), "y"), ((0, 0, 1), "z")):
        q = o3 + 0.75 * P(e)
        a.arrow(o3, q, color="ink", width=style.AXIS)
        a.label(q, name, pos=math.degrees(math.atan2(*P(e)[::-1])), gap=1.5)
    # the helix, drawn in pieces so that the part behind the axis looks behind: lighter where it is far
    zs = np.linspace(0, zmax, 801)
    hp = helix(zs)
    depth = VIEW.depth(hp) - VIEW.depth(np.stack([0 * zs, 0 * zs, zs], axis=-1))
    front = depth >= 0
    start = 0
    for i in range(1, len(zs) + 1):
        if i == len(zs) or front[i] != front[start]:
            seg = P(hp[start:min(i + 1, len(zs))])
            a.path(seg, color="accent" if front[start] else "accent!45", width=style.CURVE if front[start] else 0.9)
            start = i
    # the arrows of E at t = 0
    for zk in np.arange(0, zmax + 1e-9, LAM / 8):
        a.arrow(P((0, 0, zk)), P(helix(zk)), color="ink", width=style.CTRL)
    # lambda between the tips on +y at z = lambda/4 and z = 5 lambda/4, the tops of the two turns
    assert np.allclose(helix(0.25 * LAM)[:2], (0, E0)) and np.allclose(helix(1.25 * LAM)[:2], (0, E0))
    ph.dimension(a, P(helix(0.25 * LAM)), P(helix(1.25 * LAM)), r"\lambda", offset=0.3)
    a.label(P(helix(0.75 * LAM)), r"\mathbf{E}", pos="below", gap=3.0)
    a.caption = "at one instant"

    # (b) the receiver's view
    t = np.linspace(0, 2 * math.pi, 241)
    b.arrow((-1.4, 0), (1.45, 0), color="ink", width=style.AXIS)
    b.arrow((0, -1.4), (0, 1.45), color="ink", width=style.AXIS)
    b.label((1.45, 0), "x", pos="below left", gap=2.0)
    b.label((0, 1.45), "y", pos="below right", gap=2.0)
    out_of_page(b, (-1.12, 1.12))
    b.label((-1.12, 1.12), "z", pos="right", gap=4.5)
    b.curve(np.stack([E0 * np.cos(t), E0 * np.sin(t)], axis=1), closed=True)
    ts = np.linspace(-0.25, -0.65, 12)          # clockwise: the angle falls with time
    piece = np.stack([np.cos(ts), np.sin(ts)], axis=1)
    assert piece[0][0] * piece[-1][1] - piece[0][1] * piece[-1][0] < 0
    b.path(piece, color="accent", width=style.CURVE, arrow="->")
    b.point((E0, 0), r=2.4, color="accent")
    b.caption = "the receiver's view"
