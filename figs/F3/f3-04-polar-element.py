"""F3, Chapter 4, fig:mul-polar-element. The polar element r dr dphi, between two circles and two rays.

A polar grid of circles every 0.1 and rays every 15 degrees in the first quadrant. The element between r = 0.8 and r +
dr = 0.9 and between phi = 30 and phi + dphi = 45 degrees is in the accent, with its sides dr along the ray and r dphi
along the arc. A second element with the same dr and dphi at r = 0.4 (grey) has half the area by the formula r dr dphi
(asserted); the exact curved pieces, 1/2 ((r + dr)^2 - r^2) dphi = (r + dr/2) dr dphi, are 0.0223 and 0.0118 (asserted).
The angle phi is marked from the x axis and dphi between the two rays. The moving figure interactive/polar-element
moves the element and reads out both areas.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

R1, R2, DR = 0.8, 0.4, 0.1
PHI, DPHI = 30.0, 15.0


def approx(r: float) -> float:
    return r * DR * math.radians(DPHI)


def exact(r: float) -> float:
    return 0.5 * ((r + DR) ** 2 - r ** 2) * math.radians(DPHI)


assert abs(approx(R2) / approx(R1) - 0.5) < 1e-12
assert round(exact(R1), 4) == 0.0223 and round(exact(R2), 4) == 0.0118
assert abs(exact(R1) - (R1 + DR / 2) * DR * math.radians(DPHI)) < 1e-12


def pol(r: float, deg: float) -> np.ndarray:
    t = math.radians(deg)
    return np.array([r * math.cos(t), r * math.sin(t)])


def piece(r: float) -> np.ndarray:
    """The curved piece between r and r + dr and between PHI and PHI + DPHI."""
    a = np.linspace(PHI, PHI + DPHI, 25)
    return np.array([pol(r, t) for t in a] + [pol(r + DR, t) for t in a[::-1]])


ALT = ("A quarter of a polar grid: circles about the origin every tenth of a unit, and rays from the origin every 15 "
       "degrees. Between the rays at phi and phi plus d phi, the piece of the grid between the radii 0.8 and 0.9 is "
       "highlighted; its side along the ray is marked d r and its side along the arc is marked r d phi. Lower in the "
       "same wedge, a grey piece between the radii 0.4 and 0.5 has the same d r and d phi but half the arc, so half "
       "the area. The angle phi is marked from the x axis.")


@figure("f3-04-polar-element", size=(3.8, 3.2), alt=ALT)
def polar_element(c):
    c.axes(0, 1.08, 0, 1.08, xticks=(), yticks=(), zero="", over=0.12)
    for k in range(1, 11):
        c.arc((0, 0), k / 10, 0, 90, color="light", width=style.GRID)
    for d in range(15, 90, 15):
        c.segment((0, 0), pol(1.0, d), color="light", width=style.GRID)
    c.polygon(piece(R2), fill=tint("ink", 0.6), color="ink", width=style.CTRL)
    c.polygon(piece(R1), fill=tint("accent", 0.45), color="accent", width=style.VECTOR)
    c.segment((0, 0), pol(R1, PHI), color="ink", width=style.CTRL)
    c.segment((0, 0), pol(R1, PHI + DPHI), color="ink", width=style.CTRL, dash="dashed")
    c.label(pol(0.62, PHI), "r", pos=PHI - 90, gap=3, halo=True)
    c.angle((0, 0), (1, 0), pol(1, PHI), label="\\varphi", r=26)
    c.angle((0, 0), pol(1, PHI), pol(1, PHI + DPHI), label="\\mathrm{d}\\varphi", r=46)
    c.label(pol(R1 + DR / 2, PHI), "\\mathrm{d}r", pos=PHI - 90, color="accent", gap=3, halo=True)
    c.label(pol(R1, PHI + DPHI / 2), "r\\,\\mathrm{d}\\varphi", pos=PHI + DPHI / 2 + 180, color="accent", gap=3,
            halo=True)
