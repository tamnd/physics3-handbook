"""Q1, Chapter 11, fig:dbw-dg-polar. A MODEL of the polar plots of Davisson and Germer (1927) in the azimuth of the
54 V beam, not their measured curves. Each plot gives the collector current as the distance from the centre along the
direction at the colatitude theta from the incoming beam, for theta from 20 to 90 degrees (the range of the
collector, data/Q1/davisson-germer1927). The model current is a smooth background 0.35 (1 + cos theta) plus a lobe
A(V) exp(-((theta - theta_g)/15 deg)^2), whose full width at half height is 25 degrees, the width given in the paper.
The lobe sits at the grating angle sin theta_g = K/(d sqrt V) of eq:dbw-sqrtv-sin with d = 0.215 nm and
K = h/sqrt(2 m e) = 1.2264 nm V^(1/2), and its height is A = 0.8 exp(-((V - 54 V)/8 V)^2). The program checks the
grating angles and the width.
"""

import math

from _q1_01 import E, H, M_E, rows

from phb.figlib import FULL, figure, style

ALT = ("Five small polar plots in a row, labelled 44, 48, 54, 60 and 64 eV. In each, an arrow for the incoming beam "
       "comes straight down to the centre, and a curve shows the scattered current against the angle from the beam, "
       "from 20 to 90 degrees, on the right of the beam. At 44 eV the curve is smooth with a small bump near 59 "
       "degrees. The bump grows into a clear lobe at 54 eV near 51 degrees, and shrinks again at 60 and 64 eV while "
       "it moves to smaller angles, near 45 degrees at 64 eV. A thin grey quarter circle in each plot marks one "
       "fixed current.")

K = H / math.sqrt(2 * M_E * E) * 1e9
D = 0.215
VS = (44, 48, 54, 60, 64)
SIG = 15.0
SETUP = {r["quantity"]: r["value"] for r in rows("davisson-germer1927", "setup")}
assert abs(2 * SIG * math.sqrt(math.log(2)) - float(SETUP["angular width of the 54 V beam"])) < 0.05


def theta_g(v):
    return math.degrees(math.asin(K / (D * math.sqrt(v))))


assert [round(theta_g(v)) for v in VS] == [59, 55, 51, 47, 45]


def current(th, v):
    lobe = 0.8 * math.exp(-((v - 54) / 8) ** 2) * math.exp(-((th - theta_g(v)) / SIG) ** 2)
    return 0.35 * (1 + math.cos(math.radians(th))) + lobe


def plot(c, v):
    c.arc((0, 0), 1.0, 0, 90, color="light", width=style.CONSTR)
    c.segment((0, 0), (1.45, 0), color="muted", width=style.CONSTR)
    c.arrow((0, 1.45), (0, 0.02), color="ink", width=style.CTRL)
    pts = []
    for i in range(141):
        th = 20 + 70 * i / 140
        r = current(th, v)
        pts.append((r * math.sin(math.radians(th)), r * math.cos(math.radians(th))))
    c.curve(pts, color="accent", width=style.CURVE)
    c.caption = f"{v} eV"


@figure("q1-11-dg-polar", size=(FULL, 1.5), panels=5, share=True, alt=ALT)
def dg_polar(a, b, c, d, e):
    for cv, v in zip((a, b, c, d, e), VS, strict=True):
        plot(cv, v)
    a.text((0, 1.45), "beam", pos="left", size="footnotesize", gap=2)
