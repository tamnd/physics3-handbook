"""Q1, Chapter 12, fig:wpk-microscope. Heisenberg's microscope of 1927, a sketch not to scale (inches). The electron
sits at the origin on a horizontal line; a photon comes from the left along the line, drawn as a wavy arrow. The lens
is a flat ellipse of half width 1.1 at the height 1.9, so its rims are seen from the electron at the half-angle
alpha = atan(1.1/1.9) = 30 degrees. Two arrows to the rims are two possible paths of the scattered photon. The recoil
p_in - p_out = (h/lambda)(1 -+ sin(alpha), -cos(alpha)) points down and to the right for both paths, so the recoil
arrow points to the lower right. The program checks the angle and the direction of the recoil.
"""

import math

from phb.figlib import WIDE, figure, style

ALT = ("A sketch of a microscope seen from the side. An electron, a small dot, sits on a horizontal line at the "
       "bottom. A photon arrives from the left along the line, drawn as a wavy arrow. Above the electron a lens is "
       "drawn as a flat ellipse; two lines from the electron to the rims of the lens make the half-angle alpha with "
       "the vertical. Two arrows from the electron to the two rims show two possible paths of the scattered photon. A "
       "small arrow labelled recoil points from the electron to the lower right.")

RX, LY, RY = 1.1, 1.9, 0.11
ALPHA = math.degrees(math.atan2(RX, LY))
assert round(ALPHA) == 30
for s in (1, -1):
    rec = (1 - s * math.sin(math.radians(ALPHA)), -math.cos(math.radians(ALPHA)))
    assert rec[0] > 0 and rec[1] < 0


@figure("q1-12-microscope", size=(WIDE, 2.6), alt=ALT)
def microscope(c):
    c.path([(-2.0, 0), (1.6, 0)], color="muted", width=style.CONSTR)
    n = 400
    xs = [-2.0 + i * 1.75 / n for i in range(n + 1)]
    wave = [(x, 0.06 * math.sin(2 * math.pi * (x + 2.0) / 0.18)) for x in xs]
    c.path(wave, color="accent", width=style.VECTOR)
    c.path([(-0.35, 0), (-0.12, 0)], color="accent", width=style.VECTOR, arrow="->")
    c.text((-1.6, 0.06), "photon", pos="above", size="footnotesize", gap=3)
    pts = [(RX * math.cos(t), LY + RY * math.sin(t)) for t in [2 * math.pi * i / 120 for i in range(121)]]
    c.path(pts, color="ink", width=style.VECTOR, fill="light", closed=True)
    c.text((-RX, LY), "lens", pos="left", size="footnotesize", gap=4)
    c.path([(0, 0), (0, LY - RY)], color="muted", width=style.CONSTR, dash="dashed")
    for s in (1, -1):
        c.path([(0, 0), (s * RX, LY)], color="muted", width=style.CONSTR)
        c.arrow((0, 0), (s * 0.9 * RX, 0.9 * LY), color="accent", width=style.VECTOR)
    c.angle((0, 0), (RX, LY), (0, LY), label=r"\alpha", r=30)
    c.path([(0, 0), (0.42, -0.5)], color="ink", width=style.VECTOR, arrow="->")
    c.text((0.42, -0.5), "recoil", pos="right", size="footnotesize", gap=3)
    c.point((0, 0), color="ink", r=2.6)
    c.text((-0.06, -0.12), "electron", pos="below left", size="footnotesize", gap=2)
