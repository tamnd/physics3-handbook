"""F4, Chapter 10, fig:bsl-aperture. Light through a round opening, face on and from the side.

(a) The opening of radius 1 face on, with a point at rho = 0.85 and phi = 30 deg from the direction of tilt (the
dashed line to the right). (b) The cut through the direction of tilt: the screen with the opening between heights -1
and 1, a plane wave coming in from the left (three wave fronts and an arrow), and two rays leaving at theta = 35 deg,
one from the centre O and one from the point at the height h = rho cos phi = 0.74, where the angle is marked. The
wave front through the point, normal to the rays, meets the ray from O at the distance h sin theta from O: that
piece is the difference of the paths (accent).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

RHO, PHI, TH = 0.85, math.radians(30), math.radians(35)
H = RHO * math.cos(PHI)
D = np.array([math.cos(TH), math.sin(TH)])
N = np.array([-math.sin(TH), math.cos(TH)])
Q = H * math.sin(TH) * D
assert abs(H - 0.736) < 1e-3 and abs(np.dot(Q - np.array([0, H]), D)) < 1e-12

ALT = ("(a) A circle, the opening seen face on, with a dashed line from its centre to the right and a point inside "
       "it; a line from the centre to the point has the length rho and makes the angle phi with the dashed line. "
       "(b) The opening seen from the side as a gap in a wall, with plane waves coming in from the left. Two "
       "parallel rays leave at the angle theta, one from the centre and one from a point higher up. A dashed line "
       "across the rays shows the wave front; the ray from the centre has an extra piece, highlighted, of length "
       "rho sin theta cos phi.")


@figure("f4-10-aperture", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def aperture(a, b):
    a.view(-1.3, 1.8, -1.3, 1.3)
    a.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    a.path([(0, 0), (1.3, 0)], color="muted", width=style.CTRL, dash="dashed")
    p = (RHO * math.cos(PHI), RHO * math.sin(PHI))
    a.path([(0, 0), p], color="ink", width=style.VECTOR)
    a.arc((0, 0), 0.22, 0, math.degrees(PHI), color="ink", width=style.CTRL)
    a.label((0.22 * math.cos(PHI / 2), 0.22 * math.sin(PHI / 2)), "\\varphi", pos="right", size="small", gap=2)
    a.label((p[0] / 2, p[1] / 2), "\\rho", pos="above left", size="small", gap=1.5)
    a.point((0, 0), color="ink", r=1.4)
    a.label((0, 0), "\\mathrm{O}", pos="below left", size="small", gap=2)
    a.point(p, color="accent", r=1.8)
    a.text((1.3, 0), "tilt", pos="right", size="small")
    a.caption = "face on"

    b.view(-1.9, 2.6, -1.8, 1.9)
    for y0, y1 in ((1.0, 1.5), (-1.5, -1.0)):
        b.path([(0, y0), (0, y1)], color="ink", width=style.CURVE * 2)
    for x in (-1.75, -1.45, -1.15):
        b.path([(x, -0.9), (x, 0.9)], color="muted", width=style.CONSTR)
    b.arrow((-1.8, -1.3), (-0.6, -1.3), color="ink", width=style.CTRL)
    b.text((-1.2, -1.3), "light", pos="below", size="small")
    b.path([(0, -1.0), (0, 1.0)], color="light", width=style.GRID)
    b.path([(0, 0), tuple(2.0 * D)], color="ink", width=style.VECTOR)
    b.path([(0, H), tuple(np.array([0, H]) + 1.8 * D)], color="ink", width=style.VECTOR)
    b.path([tuple(np.array([0, H]) - 0.75 * N), tuple(np.array([0, H]) + 0.3 * N)], color="muted",
           width=style.CTRL, dash="dashed")
    b.path([(0, 0), tuple(Q)], color="accent", width=style.CURVE * 1.6)
    b.path([(0, H), (0.6, H)], color="muted", width=style.CONSTR)
    b.arc((0, H), 0.42, 0, math.degrees(TH), color="ink", width=style.CTRL)
    b.label((0.42 * math.cos(TH / 2), H + 0.42 * math.sin(TH / 2)), "\\theta", pos="right", size="small", gap=2)
    b.point((0, 0), color="ink", r=1.4)
    b.label((0, 0), "\\mathrm{O}", pos="left", size="small", gap=2.5)
    b.point((0, H), color="accent", r=1.8)
    b.label((0, H / 2), "\\rho\\cos\\varphi", pos="left", size="small", gap=3)
    b.label(tuple(Q), "\\rho\\sin\\theta\\cos\\varphi", pos="below right", size="small", gap=3, color="accent")
    b.caption = "from the side"
