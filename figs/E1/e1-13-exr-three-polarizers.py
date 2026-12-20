"""E1, Chapter 13, fig:emw-exr-three-polarizers. Three polarizers in a row, axes at 0, 45 and 90 deg.

The light comes from the left along z, unpolarized (a star of arrows). Each sheet carries short lines along its
axis, measured from x (up). No answer is drawn: the intensities are in solutions.md.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style


def P(z, x, y):
    """z to the right, x up, y toward the viewer: (x, y, z) -> (z, -y, x), a rotation."""
    return (z, -y, x)


ALT = ("A drawing in space of light moving to the right along an axis. On the left, a star of arrows shows "
       "unpolarized light. Three square sheets stand across the axis. The lines on the first sheet are vertical, on "
       "the second turned by 45 degrees, and on the third horizontal. The sheets carry the labels 0 degrees, 45 "
       "degrees and 90 degrees.")


def sheet(c, z0, deg):
    s = 1.0
    ang = math.radians(deg)
    c.polygon3([P(z0, -s, -s), P(z0, s, -s), P(z0, s, s), P(z0, -s, s)], fill="muted", k=0.9, opacity=0.6)
    u = np.array([math.cos(ang), math.sin(ang)])
    n = np.array([-u[1], u[0]])
    for t in np.linspace(-0.7, 0.7, 5):
        half = math.sqrt(max(0.0, 0.95 ** 2 - t * t)) if deg % 90 else 0.85
        p, q = t * n - half * u, t * n + half * u
        c.segment3(P(z0, p[0], p[1]), P(z0, q[0], q[1]), color="muted", width=style.CONSTR)
    c.text(P(z0, -s, s), f"${deg}°$", pos="below", size="small")


@figure("e1-13-exr-three-polarizers", size=(FULL * 0.85, 2.0), view=(-62, 16), alt=ALT)
def three(c):
    c.segment3(P(-1.4, 0, 0), P(7.4, 0, 0), color="muted", width=style.AXIS, arrow=True)
    c.label(P(7.4, 0, 0), "z", pos="right")
    for k in range(6):
        a = k * math.pi / 6
        u = 0.7 * np.array([math.cos(a), math.sin(a)])
        c.segment3(P(-0.8, 0, 0), P(-0.8, u[0], u[1]), color="ink", width=style.CTRL, arrow=True)
        c.segment3(P(-0.8, 0, 0), P(-0.8, -u[0], -u[1]), color="ink", width=style.CTRL, arrow=True)
    c.label(P(-0.8, 0.7, 0), "I_\\mathrm{u}", pos="above")
    for z0, deg in ((1.0, 0), (3.4, 45), (5.8, 90)):
        sheet(c, z0, deg)
