"""R1, Chapter 9, fig:cld-decay. A neutral pion decays into two photons, drawn as momenta times c in MeV, on one
scale in both panels (eq:cld-flight, eq:cld-ellipse).

(a) The rest frame of the pion: each photon has p* c = 134.977/2 = 67.49 MeV [navas2024], here at theta* = 45 and
225 degrees. Every direction ends on the circle of radius 67.49.
(b) The laboratory, in which the pion moves at 0.8c (gamma = 5/3): the photons become (169.52, 47.72) with
E = 176.11 MeV at 15.7 degrees, and (10.45, -47.72) with E = 48.85 MeV at -77.6 degrees. The momenta end on an
ellipse with its centre at gamma beta p* = 89.98, semi-axes gamma p* = 112.48 and p* = 67.49, and a focus at the
origin.
"""

import math

from phb.figlib import FULL, figure, style

M_PI0 = 134.9768                  # MeV [navas2024]
PS = M_PI0 / 2
B = 0.8
G = 1 / math.sqrt(1 - B * B)
TH = math.radians(45.0)


def lab(px, py):
    """A photon momentum (times c) from the rest frame to the laboratory, eq:cld-flight with E* = p* c."""
    e = math.hypot(px, py)
    return G * (px + B * e), py


REST = [(PS * math.cos(TH), PS * math.sin(TH)), (-PS * math.cos(TH), -PS * math.sin(TH))]
LAB = [lab(*q) for q in REST]
E_LAB = [math.hypot(*q) for q in LAB]
assert [round(v, 2) for v in LAB[0]] == [169.52, 47.72] and [round(v, 2) for v in LAB[1]] == [10.45, -47.72]
assert [round(v, 2) for v in E_LAB] == [176.11, 48.85]
assert round(math.degrees(math.atan2(LAB[0][1], LAB[0][0])), 1) == 15.7
assert round(math.degrees(math.atan2(LAB[1][1], LAB[1][0])), 1) == -77.6
CX, A_, B_ = G * B * PS, G * PS, PS
assert round(CX, 2) == 89.98 and round(A_, 2) == 112.48
assert abs(math.sqrt(A_ ** 2 - B_ ** 2) - CX) < 1e-9          # the origin is a focus

SPAN, Y0, Y1 = 360.0, -95.0, 100.0
ALT = ("Two graphs side by side, on one scale, with the momentum along x times c across and the momentum along y "
       "times c up, both in MeV. In the first, the rest frame of the pion, a circle of radius 67 is centred on the "
       "origin, and two arrows from the origin end on it in opposite directions, one up and to the right at 45 "
       "degrees and one down and to the left. In the second, the laboratory, the circle has become an ellipse, "
       "stretched along x and shifted to the right, with the origin at its left focus. One arrow runs from the "
       "origin to 170 and 48, a little above the x axis, and the other runs to 10 and minus 48, steeply down.")


def frame(c, x0, xticks):
    """The two axes through the origin, with ticks and names; the view starts a little left of x0. The name of the
    x axis stands right of its arrow, where neither the circle nor the ellipse reaches."""
    c.view(x0, x0 + SPAN, Y0, Y1)
    x1 = x0 + SPAN - 100.0
    c.path([(x0 + 10.0, 0.0), (x1, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0.0, Y0 + 5.0), (0.0, Y1 - 15.0)], color="ink", width=style.AXIS, arrow="->")
    for x in xticks:
        c.tick((x, 0.0), (0, 1))
        c.label((x, 0.0), f"{x:g}".replace("-", "\u2212"), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text((x1, 0.0), "$p_x c$ (MeV)", pos="right", gap=4)
    c.text((0.0, Y1 - 15.0), "$p_y c$ (MeV)", pos="right", gap=5)


def photons(c, pts):
    for (x, y) in pts:
        c.path([(0.0, 0.0), (x, y)], color="accent", width=style.VECTOR, arrow="->")
    c.point((0.0, 0.0), color="ink", r=2.0)


@figure("r1-09-decay", size=(FULL, 2.6), panels=2, alt=ALT)
def decay(a, b):
    frame(a, -140.0, (-100, 100))
    frame(b, -45.0, (50, 100, 150))
    n = 120
    a.path([(PS * math.cos(2 * math.pi * k / n), PS * math.sin(2 * math.pi * k / n)) for k in range(n)],
           color="ink", width=style.CURVE, closed=True)
    photons(a, REST)
    a.angle((0.0, 0.0), (50.0, 0.0), REST[0], label="\\theta^*", r=16.0)
    a.text((0.55 * REST[0][0], 0.55 * REST[0][1]), "$\\gamma_1$", pos="above left", gap=3)
    a.text((0.55 * REST[1][0], 0.55 * REST[1][1]), "$\\gamma_2$", pos="below right", gap=3)
    b.path([(CX + A_ * math.cos(2 * math.pi * k / n), B_ * math.sin(2 * math.pi * k / n)) for k in range(n)],
           color="ink", width=style.CURVE, closed=True)
    photons(b, LAB)
    b.text((0.55 * LAB[0][0], 0.55 * LAB[0][1]), "$\\gamma_1$", pos="above", gap=3)
    b.text((0.55 * LAB[1][0], 0.55 * LAB[1][1]), "$\\gamma_2$", pos="right", gap=3)
    a.caption = "the rest frame of the pion"
    b.caption = "the laboratory, pion at $0.8c$"
