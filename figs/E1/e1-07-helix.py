"""E1, Chapter 7, fig:mag-helix. A helix round a field line.

B along +z. A positive charge with v_perp and v_par: its angular velocity is -qB/m z, so seen from +z it turns
with the clock. Drawn: radius r = 0.55, pitch d = 1.1, two and a half turns. The velocity at one point splits
into v_par along B and v_perp along the circle.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

R, D, TURNS = 0.55, 1.1, 2.5
T = np.linspace(0, TURNS * 2 * math.pi, 600)
PTS = np.stack([R * np.cos(-T), R * np.sin(-T), D * T / (2 * math.pi)], axis=1)
# turning with the clock seen from +z: the angle falls with time
assert PTS[1, 1] < 0

ALT = ("A drawing in space. A field B points up along a vertical axis. A charge moves on a helix round the axis. "
       "At one point its velocity is split into a part along B, v parallel, and a part round the circle, v "
       "perpendicular. The radius of the helix is r and the distance along B between two turns is the pitch d.")


@figure("e1-07-helix", size=(WIDE * 0.8, 3.0), view=(-62, 16), alt=ALT)
def helix(c):
    c.segment3((0, 0, -0.3), (0, 0, D * TURNS + 0.5), color="accent", width=style.VECTOR, arrow=True)
    c.label((0, 0, D * TURNS + 0.5), r"\mathbf{B}", pos="above", color="accent")
    c.curve(PTS, color="ink", width=style.CURVE)
    # the velocity at the point t = 3 pi / 2 of the first turn
    t = 1.5 * math.pi + 2 * math.pi
    p = np.array([R * math.cos(-t), R * math.sin(-t), D * t / (2 * math.pi)])
    vperp = 0.75 * np.array([-math.sin(-t), math.cos(-t), 0.0]) * -1
    vpar = np.array([0, 0, 0.75 * D / (2 * math.pi * R)])
    c.segment3(p, p + vperp, color="ink", width=style.VECTOR, arrow=True)
    c.segment3(p, p + vpar, color="ink", width=style.VECTOR, arrow=True)
    c.segment3(p, p + vperp + vpar, color="ink", width=1.1, arrow=True)
    c.label(p + vperp, r"\mathbf{v}_\perp", pos="below")
    c.label(p + vpar, r"\mathbf{v}_\parallel", pos="left")
    c.label(p + vperp + vpar, r"\mathbf{v}", pos="right")
    c.point(p, r=2.4, color="accent")
    # the radius at the start and the pitch beside the helix
    z0 = 0.0
    c.segment3((0, 0, z0), (R, 0, z0), color="muted", width=style.CTRL, dash="dashed")
    c.label((R / 2, 0, z0), "r", pos="below")
    x = R + 0.35
    c.segment3((R, 0, 0), (x, 0, 0), color="muted", width=style.CONSTR)
    c.segment3((R, 0, D), (x, 0, D), color="muted", width=style.CONSTR)
    c.segment3((x, 0, 0), (x, 0, D), color="muted", width=style.CONSTR, arrow=True)
    c.segment3((x, 0, D), (x, 0, 0), color="muted", width=style.CONSTR, arrow=True)
    c.label((x, 0, D / 2), "d", pos="right")
