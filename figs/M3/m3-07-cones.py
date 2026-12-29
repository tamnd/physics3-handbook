"""M3, Chapter 7, fig:rgd-cones. The free symmetric top drawn in space, with L fixed and upright and the axis of
symmetry e3 at theta = 30 degrees from it. omega lies in the plane of the two, at the angle theta_omega from e3 with
tan theta_omega = (I3/I) tan theta (eq:rgd-omega-split). The space cone round L and the body cone round e3 touch
along omega. (a) A long body, I3 = I/2: theta_omega = 16.1 degrees, omega lies between e3 and L, the space cone has
the half angle 13.9 degrees and the body cone rolls on its outside. (b) A flat body, I3 = 2I: theta_omega = 49.1
degrees, L lies between e3 and omega, the space cone has the half angle 19.1 degrees and lies inside the body cone.
The angles are asserted."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

TH = math.radians(30)
S = 1.5                     # the length of the cones along their sides
UP = np.array([0.0, 0.0, 1.0])
E3 = np.array([math.sin(TH), 0.0, math.cos(TH)])


def geometry(ratio):
    """omega (unit), the half angle of the space cone and of the body cone (radians), for I3/I = ratio."""
    tw = math.atan(ratio * math.tan(TH))
    a = TH - tw                         # the angle of omega from L, toward e3 if positive
    w = np.array([math.sin(a), 0.0, math.cos(a)])
    return w, abs(a), tw


for _r, _tw, _sp in ((0.5, 16.1, 13.9), (2.0, 49.1, 19.1)):
    _w, _a, _b = geometry(_r)
    assert round(math.degrees(_b), 1) == _tw and round(math.degrees(_a), 1) == _sp
    # omega, L and e3 in one plane, and L = I omega + (I3 - I) omega_3 e3 along UP (eq:rgd-omega-split)
    _L = _w + (_r - 1) * (_w @ E3) * E3
    assert abs(_L[0]) < 1e-12 and abs(_L[1]) < 1e-12 and _L[2] > 0
ALT = ("Two drawings in space of a spinning symmetric body. In each an upright arrow L is fixed, the axis e 3 of "
       "the body leans 30 degrees from it, and an arrow omega lies in their plane. A narrow cone round L, the space "
       "cone, and a cone round e 3, the body cone, touch along omega. (a) For a long body omega lies between e 3 "
       "and L, and the body cone rests against the outside of the space cone. (b) For a flat body L lies between e 3 "
       "and omega, and the wide body cone holds the narrow space cone inside it.")


def cone(c, axis, half, fill, n=48):
    axis = axis / np.linalg.norm(axis)
    p = np.cross(axis, [0.0, 1.0, 0.0])
    p = p / np.linalg.norm(p) if np.linalg.norm(p) > 1e-9 else np.array([1.0, 0.0, 0.0])
    q = np.cross(axis, p)
    phi = np.linspace(0, 2 * math.pi, n + 1)
    rim = S * (math.cos(half) * axis + math.sin(half) * (np.outer(np.cos(phi), p) + np.outer(np.sin(phi), q)))
    for i in range(n):
        c.polygon3([(0, 0, 0), tuple(rim[i]), tuple(rim[i + 1])], fill=fill, k=0.55, opacity=0.45, edge=None)
    for i in range(n):
        c.segment3(rim[i], rim[i + 1], color=fill, width=style.CTRL)


def panel(c, ratio, title):
    w, a, b = geometry(ratio)
    cone(c, UP, a, "ink")
    cone(c, E3, b, "accent")
    c.segment3((0, 0, 0), 1.9 * UP, color="ink", width=style.VECTOR, arrow=True)
    c.label(1.9 * UP, r"\mathbf{L}", pos="above", gap=2)
    c.segment3((0, 0, 0), 1.9 * E3, color="ink", width=style.VECTOR, arrow=True)
    c.label(1.9 * E3, r"\mathbf{e}_3", pos="above right", gap=2)
    c.segment3((0, 0, 0), 1.9 * w, color="accent", width=style.VECTOR, arrow=True)
    c.label(1.9 * w, r"\boldsymbol\omega", pos="above left" if w[0] < 0 else "above", color="accent", gap=2)
    c.caption = title


@figure("m3-07-cones", size=(FULL, 2.6), panels=2, view=(-75, 14), alt=ALT)
def cones(a, b):
    panel(a, 0.5, r"a long body, $I_3 = I/2$")
    panel(b, 2.0, r"a flat body, $I_3 = 2I$")
