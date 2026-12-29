"""M3, Chapter 7, fig:rgd-disc. A thin disc on a shaft, seen from the side, its axis drawn 12 degrees off the shaft
(1.0 degree in ex:rgd-crooked-disc). With omega along the shaft, the parts of omega along the axis of the disc and
across it are omega cos(alpha) and omega sin(alpha); the moments are I_a = M R^2/2 and I_d = M R^2/4, so L is
I_a omega cos(alpha) along the axis plus I_d omega sin(alpha) across it. For the drawn angle L is 5.9 degrees from
the shaft and 6.1 degrees from the axis of the disc (exactly halfway only for small angles). Its tip sweeps round a
circle about the shaft, drawn as a dashed ellipse. Bearings hold the shaft at both ends."""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

ALPHA = math.radians(12.0)
R, T = 1.0, 0.07
N = np.array([math.cos(ALPHA), math.sin(ALPHA)])            # the axis of the disc
Q = np.array([math.sin(ALPHA), -math.cos(ALPHA)])           # across it, in the page
_l = 0.5 * math.cos(ALPHA) * N + 0.25 * math.sin(ALPHA) * Q  # L / (M R^2 omega)
BETA = math.degrees(math.atan2(_l[1], _l[0]))
assert round(BETA, 1) == 5.9 and round(math.degrees(ALPHA) - BETA, 1) == 6.1
_a1 = math.radians(1.0)
assert round(math.degrees(math.atan(0.5 * math.tan(_a1))), 2) == 0.50    # the 1.0 degree disc of the example
LL = 1.45                                                    # the drawn length of L
ALT = ("A shaft lies across the picture, held by a bearing at each end. A thin disc sits on the middle of the shaft, "
       "tilted so that its axis, a dashed line, is a little off the shaft. An arrow omega runs along the shaft. A "
       "highlighted arrow L lies between the shaft and the axis of the disc, about halfway. A dashed ellipse round "
       "the shaft at the tip of L, with an arrow on it, shows the path of the tip as the disc turns.")


def bearing(c, x):
    c.rounded_rect(x - 0.16, -0.22, x + 0.16, 0.22, 0.04, color="ink", width=style.CTRL, fill=tint("ink", 0.8))
    c.path([(x - 0.3, -0.42), (x + 0.3, -0.42)], color="ink", width=style.CTRL)
    c.path([(x - 0.1, -0.22), (x - 0.18, -0.42)], color="ink", width=style.CONSTR)
    c.path([(x + 0.1, -0.22), (x + 0.18, -0.42)], color="ink", width=style.CONSTR)


@figure("m3-07-disc", size=(WIDE, 2.3), alt=ALT)
def disc(c):
    c.path([(-2.4, 0.03), (2.4, 0.03)], color="ink", width=style.CTRL)
    c.path([(-2.4, -0.03), (2.4, -0.03)], color="ink", width=style.CTRL)
    for x in (-2.0, 2.0):
        bearing(c, x)
    corners = [R * Q + T * N, R * Q - T * N, -R * Q - T * N, -R * Q + T * N]
    c.path([tuple(p) for p in corners], color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.7))
    c.path([tuple(-1.15 * N), tuple(2.25 * N)], color="ink", width=style.CTRL, dash="dashed")
    c.label(tuple(2.25 * N), "axis of the disc", pos="right", math=False, gap=2, size="small")
    c.arrow((0, 0), (1.15, 0), color="ink", width=style.VECTOR)
    c.label((1.15, 0), r"\boldsymbol\omega", pos="below", gap=3)
    b = math.radians(BETA)
    tip = LL * np.array([math.cos(b), math.sin(b)])
    c.arrow((0, 0), tuple(tip), color="accent", width=style.CURVE)
    c.label(tuple(tip), r"\mathbf{L}", pos="above", color="accent", gap=3)
    t = np.radians(np.linspace(0, 360, 145))
    ring = np.stack([np.full_like(t, tip[0]) + 0.07 * np.sin(t), tip[1] * np.cos(t)], axis=1)
    c.path(ring, color="accent", width=style.CTRL, dash="dashed", closed=True)
    arc = ring[100:118]
    c.path(arc, color="accent", width=style.CTRL, arrow="->")
    c.arc((0, 0), 0.8, 180, 180 + math.degrees(ALPHA), color="ink", width=style.CTRL)
    m = math.pi + ALPHA / 2
    c.label(0.8 * np.array([math.cos(m), math.sin(m)]), r"\alpha", pos="left", gap=2)
