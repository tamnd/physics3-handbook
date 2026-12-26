"""Q1, Chapter 11, fig:dbw-dg-apparatus. The apparatus of Davisson and Germer (Phys. Rev. 30, 705, 1927), redrawn as
a schematic, not to scale: the electron gun above the nickel crystal sends the beam straight down; the collector sits
on an arc about the spot where the beam hits, at the colatitude theta from the incoming beam (20 to 90 degrees in
the paper, data/Q1/davisson-germer1927); the crystal turns about the beam (the azimuth); a wire takes the current of
the collector to a galvanometer. The collector is drawn at theta = 50 degrees, the angle of the 54 V beam. The program
checks the angle of the drawing against the data set.
"""

import math

from _q1_01 import rows

from phb.figlib import FULL, figure, style

ALT = ("A schematic, not to scale. An electron gun at the top sends a vertical beam down onto a block labelled "
       "nickel crystal. A collector box sits on a dashed arc around the spot where the beam hits, at the angle theta "
       "from the incoming beam. A curved double arrow along the arc shows that the collector turns, and a curved "
       "arrow around the beam just above the crystal shows that the crystal turns about the beam. A wire from the "
       "collector goes to a circle labelled G, the galvanometer.")

SETUP = {r["quantity"]: r["value"] for r in rows("davisson-germer1927", "setup")}
TH = float(SETUP["54 V beam colatitude"])
assert TH == 50.0 and SETUP["colatitude range"] == "20 to 90"
R = 1.5


def rot(p, ang):
    a = math.radians(ang)
    return (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a))


@figure("q1-11-dg-apparatus", size=(FULL, 2.5), alt=ALT)
def dg_apparatus(c):
    c.polygon([(-0.7, -0.35), (0.7, -0.35), (0.7, 0), (-0.7, 0)], fill="light", color="ink", width=style.CTRL)
    c.text((0, -0.35), "nickel crystal", pos="below", size="footnotesize", gap=3)
    c.polygon([(-0.22, 1.9), (0.22, 1.9), (0.22, 2.6), (-0.22, 2.6)], fill="light", color="ink", width=style.CTRL)
    c.text((-0.22, 2.25), "electron gun", pos="left", size="footnotesize", gap=4)
    c.arrow((0, 1.9), (0, 0.02), color="accent", width=style.VECTOR)
    c.label((0, 1.3), "eV", pos="right", size="footnotesize", gap=3)
    c.arc((0, 0), R, 0, 90, color="muted", width=style.CONSTR, dash="dashed")
    phi = 90 - TH
    u = (math.cos(math.radians(phi)), math.sin(math.radians(phi)))
    cc = (R * u[0], R * u[1])
    box = [rot(p, phi) for p in ((-0.14, -0.16), (0.2, -0.16), (0.2, 0.16), (-0.14, 0.16))]
    c.polygon([(cc[0] + x, cc[1] + y) for x, y in box], fill="light", color="ink", width=style.CTRL)
    c.segment((0, 0), (cc[0] - 0.14 * u[0], cc[1] - 0.14 * u[1]), color="accent", width=style.CTRL, dash="dashed")
    c.angle((0, 0), cc, (0, 1), label=r"\theta", r=20)
    c.arc((0, 0), R + 0.35, phi - 14, phi + 14, color="ink", width=style.CTRL, arrow="<->")
    pts = [(0.35 * math.cos(math.radians(t)), 0.55 + 0.1 * math.sin(math.radians(t))) for t in range(200, 520, 10)]
    c.path(pts, color="ink", width=style.CTRL, arrow="->")
    g = (2.6, 0.5)
    c.circle(g, 0.22, color="ink", width=style.CTRL)
    c.label(g, r"\mathrm{G}", pos="center", size="footnotesize")
    c.text((g[0], g[1] - 0.22), "galvanometer", pos="below", size="footnotesize", gap=3)
    far = (cc[0] + 0.2 * u[0], cc[1] + 0.2 * u[1])
    c.text((2.05, far[1]), "collector", pos="above", size="footnotesize", gap=3)
    c.path([far, (far[0] + 0.3, far[1]), (g[0], far[1]), (g[0], g[1] + 0.22)], color="ink", width=style.CTRL)
