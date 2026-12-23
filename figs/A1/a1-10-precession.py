"""A1, Chapter 10, fig:mwy-precession. The turning of the orbit of S2 in general relativity, drawn exaggerated.

A schematic, not to scale in its angle: three successive orbits of the shape of S2 (e = 0.884) about Sgr A* at the
focus, each turned in the sense of the motion from the one before by the angle of the precession of Schwarzschild,
Delta phi = 6 pi G M / (c^2 a (1 - e^2)) = 3 pi R_S / (a (1 - e^2)) per orbit. For S2, with R_S = 0.086 au (the mass
4.36 million suns of the chapter), a = 1037.5 au and e = 0.884, it is 3.6e-3 rad = 12.3 arcmin, which the figure
draws 100 times larger, as 20.5 degrees (the first orbit is lightest, the third in the accent). GRAVITY measured the
turn in 2020, 1.10 +- 0.19 times the value of relativity (gravity2020). The dashed lines run from Sgr A* through the
apocentres; the arc marks the angle between the first two.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

from _a1_10c import A_S2, AU, D_AU, E_S2, R_S, sgra

A = A_S2 * D_AU                                         # au
DPHI = 3 * math.pi * (R_S / AU) / (A * (1 - E_S2 ** 2))  # rad per orbit
ARCMIN = math.degrees(DPHI) * 60
SHOW = 100                                               # the factor of the exaggeration
TURN = math.degrees(DPHI) * SHOW
assert abs(ARCMIN - 12.3) < 0.05 and abs(TURN - 20.5) < 0.05, (ARCMIN, TURN)
APO0 = 66.0                                              # the direction of the first apocentre on the page, degrees

ALT = ("A schematic of three long thin ellipses, each with a focus at the same point, Sgr A*, marked by an "
       "asterisk, and each turned by about 20 degrees from the one before, like the blades of a fan opening "
       "counterclockwise. Dashed lines run from Sgr A* to the far end of each ellipse, and an arc between the first "
       "two is marked delta phi. A note says that for S2 the true turn is 12 arcminutes per orbit, and that the "
       "drawing makes it 100 times larger.")


def orbit(k: int) -> np.ndarray:
    nu = np.linspace(0, 2 * math.pi, 721)
    r = (1 - E_S2 ** 2) / (1 + E_S2 * np.cos(nu))
    th = nu + math.radians(APO0 + 180 + k * TURN)
    return np.stack([r * np.cos(th), r * np.sin(th)], 1)


@figure("a1-10-precession", size=(WIDE, 2.6), alt=ALT)
def precession(c):
    colors = (tint("ink", 0.3), "muted", "accent")
    for k in range(3):
        o = orbit(k)
        c.curve(o, color=colors[k], width=style.CURVE if k == 2 else style.VECTOR)
        a = math.radians(APO0 + k * TURN)
        apo = (1 + E_S2) * np.array([math.cos(a), math.sin(a)])
        c.segment((0, 0), 1.12 * apo, color="muted", width=style.CTRL, dash="dashed")
    # the motion, counterclockwise: an arrow on the third orbit
    o = orbit(2)
    c.arrow(o[300], o[316], color="accent", width=style.VECTOR)
    c.arc((0, 0), 1.35, APO0, APO0 + TURN, color="ink", width=style.CTRL)
    m = math.radians(APO0 + TURN / 2)
    c.label(1.35 * np.array([math.cos(m), math.sin(m)]), r"\Delta\varphi", pos=APO0 + TURN / 2, gap=2)
    sgra(c, (0, 0), 0.09)
    c.text((0.06, -0.08), "Sgr A*", pos="below right", gap=1)
    c.label((-1.55, -0.25), r"\Delta\varphi = \frac{6\pi G M}{c^2 a (1 - e^2)}", pos="right", gap=0)
    c.text((-1.55, -0.55), "S2: 12 arcmin per orbit,", pos="right", gap=0)
    c.text((-1.55, -0.72), "drawn 100 times larger", pos="right", gap=0)
