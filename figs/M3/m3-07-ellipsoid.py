"""M3, Chapter 7, fig:rgd-ellipsoid. The energy ellipsoid of the book of ex:rgd-book in the space of L, drawn in
space with 2K = 1: L1^2/I1 + L2^2/I2 + L3^2/I3 = 1, with the moments in units of 1e-3 kg m^2, so its half axes are
sqrt(I_i) = 1.41, 1.97 and 2.40. On it, the curves where it meets the sphere |L| = L for four sizes of L, two
between sqrt(I1) and sqrt(I2) (loops round axis 1) and two between sqrt(I2) and sqrt(I3) (loops round axis 3), and
the two curves through the ends of axis 2, in the planes L3 = +-1.72 L1 (59.9 degrees from axis 1, asserted in
_m3_07). On the far side only the two crossing curves are drawn, dashed and light."""

import math

import numpy as np

import _m3_07 as k
from phb.figlib import WIDE, figure, style, tint

AX = np.sqrt(1e3 * np.array([k.B1, k.B2, k.B3]))
assert [round(x, 2) for x in AX] == [1.41, 1.97, 2.4]
FRACS = (0.35, 0.75)
ALT = ("An egg-shaped surface in space with three axes, L 1, L 2 and L 3 (L 3 the longest, upright). Small closed "
       "loops ring the ends of axis 1 and of axis 3, smaller the nearer they are to the axis. Two highlighted "
       "curves cross each other at the end of axis 2; they divide the loops round axis 1 from the loops round axis "
       "3. On the far side the two highlighted curves go on, dashed.")


def normal(p):
    return p / AX**2


def loops1(f, n=400):
    """The two loops round the ends of axis 1 for L^2 = I1 + f (I2 - I1), in units where 2K = 1."""
    i1, i2, i3 = AX**2
    l2 = i1 + f * (i2 - i1)
    rhs = l2 / i1 - 1
    a2, a3 = math.sqrt(rhs / (1 / i1 - 1 / i2)), math.sqrt(rhs / (1 / i1 - 1 / i3))
    t = np.linspace(0, 2 * math.pi, n)
    y, z = a2 * np.cos(t), a3 * np.sin(t)
    x = np.sqrt(np.maximum(l2 - y**2 - z**2, 0))
    return [np.stack([s * x, y, z], axis=1) for s in (1, -1)]


def loops3(f, n=400):
    """The two loops round the ends of axis 3 for L^2 = I3 - f (I3 - I2)."""
    i1, i2, i3 = AX**2
    l2 = i3 - f * (i3 - i2)
    rhs = 1 - l2 / i3
    a1, a2 = math.sqrt(rhs / (1 / i1 - 1 / i3)), math.sqrt(rhs / (1 / i2 - 1 / i3))
    t = np.linspace(0, 2 * math.pi, n)
    x, y = a1 * np.cos(t), a2 * np.sin(t)
    z = np.sqrt(np.maximum(l2 - x**2 - y**2, 0))
    return [np.stack([x, y, s * z], axis=1) for s in (1, -1)]


def crossing(n=600):
    """The two curves through the ends of axis 2: the ellipsoid cut by the planes L3 = +-k L1."""
    out = []
    for s in (1, -1):
        d = np.array([1.0, 0.0, s * k.KSEP]) / math.hypot(1, k.KSEP)
        r = 1 / math.sqrt(d[0] ** 2 / AX[0] ** 2 + d[2] ** 2 / AX[2] ** 2)
        t = np.linspace(0, 2 * math.pi, n)
        out.append(np.outer(r * np.cos(t), d) + np.outer(AX[1] * np.sin(t), [0.0, 1.0, 0.0]))
    return out


for _f in FRACS:
    for _p in loops1(_f) + loops3(_f):
        assert np.allclose(np.sum(_p**2 / AX**2, axis=1), 1)
for _p in crossing():
    assert np.allclose(np.sum(_p**2 / AX**2, axis=1), 1)
    assert np.allclose(np.sum(_p**2, axis=1), AX[1] ** 2)


def draw(c, pts, color, width, back=True):
    """A curve on the ellipsoid: solid where it faces the eye, dashed and light where it is behind (if back)."""
    front = (normal(pts) @ c.camera.eye) > 0
    start = 0
    for i in range(1, len(pts) + 1):
        if i == len(pts) or front[i] != front[start]:
            seg = pts[start:min(i + 1, len(pts))]
            if front[start]:
                c.path(c.P(seg), color=color, width=width)
            elif back:
                c.path(c.P(seg), color=color, width=style.CONSTR, dash="dashed")
            start = i


@figure("m3-07-ellipsoid", size=(WIDE, 2.7), view=(32, 20), alt=ALT)
def ellipsoid(c):
    u, v = np.meshgrid(np.linspace(0, math.pi, 61), np.linspace(0, 2 * math.pi, 121))
    surf = np.stack([AX[0] * np.sin(u) * np.cos(v), AX[1] * np.sin(u) * np.sin(v), AX[2] * np.cos(u)], axis=-1)
    edge = k.hull(c.P(surf.reshape(-1, 3)))
    c.path(edge, color="ink", width=style.CTRL, closed=True, fill=tint("accent", 0.94))
    for f in FRACS:
        for p in loops1(f) + loops3(f):
            draw(c, p, "ink", style.VECTOR, back=False)
    for p in crossing():
        draw(c, p, "accent", style.CURVE)
    # L_1 goes beside the dot of axis 1, inside the smallest loop, since its arrow points at the eye
    for i, name, pos, at in ((0, "L_1", "above right", 0.0), (1, "L_2", "right", 0.7), (2, "L_3", "above", 0.7)):
        e = np.zeros(3)
        e[i] = 1.0
        c.path(c.P(np.array([AX[i] * e, (AX[i] + 0.7) * e])), color="ink", width=style.AXIS, arrow="->")
        c.label(c.P((AX[i] + at) * e), name, pos=pos, gap=3 if at == 0 else 2)
        c.point(c.P(AX[i] * e), r=1.3)
