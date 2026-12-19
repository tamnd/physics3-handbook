"""E1, Chapter 8, fig:bsv-thick-wire. A thick wire of radius a with the current I spread evenly over its cross-section.
(a) The cross-section with the current out of the page (dots on a grid), an Amperian circle of radius r < a, which
goes round the shaded part I r^2/a^2 of the current, and one of radius r > a, which goes round all of it. (b) The field
from Ampere's law in units of mu0 I/(2 pi a): r/a inside, a/r outside, largest (1) at the surface. A check by the
Biot-Savart sum: the wire is cut into 3000 thin parallel wires on a grid, and their summed field at r = 0.5a and 2a
agrees with the curve to 2 percent (assert)."""

import math

import numpy as np
from _e1_02 import Frame
from _e1_08 import wires_2d

from phb.figlib import FULL, figure, style


def bth(u):
    return np.where(u < 1, u, 1 / np.maximum(u, 1e-9))


g = np.linspace(-1, 1, 63)
GX, GY = np.meshgrid(g, g)
INSIDE = GX**2 + GY**2 < 1
SUBS = [(1.0 / INSIDE.sum(), (x, y)) for x, y in zip(GX[INSIDE], GY[INSIDE])]
for u in (0.5, 2.0):
    p = np.array([u, 0.013])
    got = float(np.linalg.norm(wires_2d(SUBS, p)))
    assert abs(got / float(bth(u)) - 1) < 0.02, (u, got)
U = np.linspace(0, 4, 401)

ALT = ("(a) A disc for the cross-section of a thick wire, filled with small dots for the current out of the page. A "
       "dashed circle of radius r inside the disc encloses a shaded part of it; a second dashed circle lies outside "
       "the disc. (b) A graph of the field against r over a: a straight line up from zero to 1 at the surface, then a "
       "curve that falls as one over r.")


@figure("e1-08-thick-wire", size=(FULL, 2.2), panels=2, ratios=(0.9, 1.3), share=False, alt=ALT)
def thick(a, b):
    a.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill="white")
    t = np.linspace(0, 2 * math.pi, 97)
    a.region(np.stack([0.55 * np.cos(t), 0.55 * np.sin(t)], axis=1), "accent")
    a.circle((0, 0), 0.55, color="accent", width=style.CTRL, dash="dashed")
    a.circle((0, 0), 1.45, color="accent", width=style.CTRL, dash="dashed")
    for x in np.arange(-0.875, 0.9, 0.25):
        for y in np.arange(-0.875, 0.9, 0.25):
            if x * x + y * y < 0.85:
                a.point((x, y), color="ink", r=0.9)
    a.segment((0, 0), (1.0 * math.cos(2.4), 1.0 * math.sin(2.4)), color="ink", width=style.CTRL)
    a.label((0.5 * math.cos(2.4), 0.5 * math.sin(2.4)), "a", pos="above right", gap=2)
    a.label((0.55 * math.cos(-0.6), 0.55 * math.sin(-0.6)), "r", pos="below right", color="accent", gap=3)
    a.label((1.45 * math.cos(0.5), 1.45 * math.sin(0.5)), "r", pos="above right", color="accent", gap=3)
    a.caption = "two Amperian loops"

    f = Frame(b, (0, 4), (0, 1.15), (0, 0, 3.6, 2.0))
    f.axes(r"r/a", r"B\,/\,(\mu_0 I/2\pi a)", xticks=(0, 1, 2, 3, 4), yticks=(0, 0.5, 1))
    f.curve(U, bth(U), color="accent")
    f.vline(1, color="muted", width=style.CTRL, dash="dashed")
    b.label(f(0.5, 0.5), r"\frac{\mu_0 I r}{2\pi a^2}", pos="above left", color="accent", gap=3)
    b.label(f(2.2, 1 / 2.2), r"\frac{\mu_0 I}{2\pi r}", pos="above right", color="accent", gap=3)
    b.text(f(1, 0), "surface", pos="below right", size="small", gap=12)
    b.caption = "the field against r"
