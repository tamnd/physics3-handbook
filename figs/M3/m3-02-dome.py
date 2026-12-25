"""M3, Chapter 2, fig:lag-dome. A block of ice and a marble start at rest at the top of a dome of radius R and leave
it where the push of @ex:lag-dome falls to zero: the ice slides and leaves at cos phi = 2/3 with v^2 = (2/3) g R, the
marble rolls and leaves at cos phi = 10/17 with v^2 = (10/17) g R, for a marble small next to the dome (rho = R).
After that each flies as a thrown body until it reaches the level of the floor. The flights are drawn to scale: the
ice lands 1.12 R and the marble 1.09 R from the middle of the dome. The ice is the series colour 1 and the marble the
series colour 2, so the figure draws nothing in the accent."""

import math

import numpy as np

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def flight(cos_phi, v2):
    """The leaving point, and the flight from it to the floor y = 0, with R = g = 1."""
    phi = math.acos(cos_phi)
    p = np.array([math.sin(phi), cos_phi])
    v = math.sqrt(v2) * np.array([cos_phi, -math.sin(phi)])
    t1 = (v[1] + math.sqrt(v[1] ** 2 + 2 * p[1])) / 1.0
    ts = np.linspace(0, t1, 80)
    return phi, p, np.stack([p[0] + v[0] * ts, p[1] + v[1] * ts - 0.5 * ts * ts], axis=1)


ICE = flight(2 / 3, 2 / 3)
MARBLE = flight(10 / 17, 10 / 17)
assert abs(math.degrees(ICE[0]) - 48.19) < 0.01 and abs(math.degrees(MARBLE[0]) - 53.97) < 0.01
assert abs(ICE[2][-1, 0] - 1.12) < 0.01 and abs(MARBLE[2][-1, 0] - 1.09) < 0.01
ALT = ("A dome, half a circle of radius R standing on a floor, with a dashed vertical line up to its top. Two paths "
       "leave its right side. The ice leaves at 48.2 degrees from the top and flies off in a curve that lands "
       "a little beyond the foot of the dome. The marble leaves lower, at 54.0 degrees, and its curve lies "
       "inside that of the ice and lands a little nearer the dome. A radius R is drawn to the upper left.")


@figure("m3-02-dome", size=(0.65 * FULL, 2.4), alt=ALT)
def dome(c):
    c.view(-1.15, 1.45, -0.15, 1.35)
    ph.ground(c, -1.15, 1.4, 0.0)
    th = np.linspace(0, math.pi, 120)
    c.polygon(np.stack([np.cos(th), np.sin(th)], axis=1), fill=k.BODY, color="ink", width=ph.PART)
    c.segment((0, 0), (0, 1.25), color="muted", width=style.CTRL, dash="dashed")
    c.point((0, 0), r=1.2)
    for (phi, p, path), col, dash in ((ICE, "series1", "solid"), (MARBLE, "series2", "dashed")):
        c.segment((0, 0), p, color="muted", width=style.CONSTR)
        c.path(path, color=col, width=style.VECTOR, dash=dash)
        c.point(p, color=col, r=2.0)
    c.angle((0, 0), ICE[1], (0, 1), r"48.2^\circ", r=30)
    c.angle((0, 0), MARBLE[1], (0, 1), r"54.0^\circ", r=52)
    c.text(ICE[2][30], "ice", pos="above right", gap=3, color="series1")
    c.text(MARBLE[2][45], "marble", pos="below left", gap=3, color="series2")
    q = np.array([-math.sqrt(0.5), math.sqrt(0.5)])
    c.segment((0, 0), q, color="ink", width=style.CTRL)
    c.label(q / 2, "R", pos="above right", gap=2)
