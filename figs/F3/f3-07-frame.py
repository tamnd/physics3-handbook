"""F3, Chapter 7, fig:lsi-frame. Water through a frame, face on and tilted.

A uniform flow of water with the velocity v along x passes a rectangular frame of the sides a = 0.5 and b = 0.3 (in the
units of the drawing). In a time Delta t the water that crosses the frame fills a box of the length v Delta t = 0.6
behind it. (a) The frame face on, its normal along v: the box has the volume A v Delta t. (b) The frame turned by
theta = 50 degrees about the vertical: the box leans, with the same length v Delta t along x but a cross-section
A cos(theta) at a right angle to v, so its volume is A v Delta t cos(theta) = 0.643 A v Delta t (asserted, as the volume
of the leaning box by the triple product).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

A_, B_, L = 0.5, 0.3, 0.6
TH = math.radians(50)


def frame(theta):
    """The corners of the frame turned by theta about z (normal (cos, sin, 0))."""
    u = np.array([-math.sin(theta), math.cos(theta), 0.0])
    w = np.array([0.0, 0.0, 1.0])
    return [s * A_ / 2 * u + t * B_ / 2 * w for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def box_volume(theta):
    c = frame(theta)
    e1, e2, e3 = c[1] - c[0], c[3] - c[0], np.array([L, 0, 0])
    return abs(float(np.dot(np.cross(e1, e2), e3)))


assert abs(box_volume(0) - A_ * B_ * L) < 1e-15
assert round(box_volume(TH) / (A_ * B_ * L), 3) == 0.643 == round(math.cos(TH), 3)

ALT = ("Two drawings in space of water flowing to the right through a rectangular frame. Arrows of the flow come from "
       "the left. (a) The frame stands across the flow, face on, with its normal along the flow. Behind it a light "
       "box of length v delta t holds the water that crossed the frame in the time delta t. (b) The frame is turned "
       "about the vertical, so its normal makes the angle theta with the flow. The box behind it leans and is "
       "thinner across the flow; it holds less water.")


def draw(c, theta, cap):
    cor = frame(theta)
    back = [p + np.array([L, 0, 0]) for p in cor]
    for i in range(4):
        j = (i + 1) % 4
        c.polygon3([cor[i], cor[j], back[j], back[i]], fill="accent", k=0.88, opacity=0.5, edge=None)
        c.segment3(back[i], back[j], color="muted", width=style.CONSTR, dash="dashed")
        c.segment3(cor[i], back[i], color="muted", width=style.CONSTR, dash="dashed")
    c.polygon3(cor, fill="ink", k=0.85, opacity=0.6, edge="ink", width=style.CURVE)
    for y in (-0.25, 0.0, 0.25):
        for z in (-0.1, 0.1):
            c.arrow3((-0.75, y, z), (-0.45, y, z), color="ink", width=style.VECTOR)
    n = np.array([math.cos(theta), math.sin(theta), 0.0])
    c.arrow3(np.zeros(3), 0.35 * n, color="accent", width=style.VECTOR)
    c.label(0.35 * n, r"\hat{\mathbf{n}}", pos="above", color="accent", gap=2)
    c.label((-0.6, 0.25, 0.1), r"\mathbf{v}", pos="above", gap=2)
    c.label((L / 2, -0.25, -B_ / 2) if theta == 0 else back[0] / 2 + cor[0] / 2, r"v\,\Delta t", pos="below", gap=3)
    c.caption = cap


@figure("f3-07-frame", size=(FULL, 1.9), panels=2, view=(-62, 20), alt=ALT)
def frame_fig(a, b):
    draw(a, 0.0, "face on")
    draw(b, TH, r"turned by $\theta$")
