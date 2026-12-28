"""Q1, Chapter 11, fig:dbw-biprism. An electron biprism, a schematic, not to scale. Electrons from the source at the
origin pass on either side of a fine wire at x = 2, held at a positive potential between two earthed plates that
run along the beam. The wire turns every path that passes it towards the axis by the same angle alpha = 0.25 rad,
drawn here for the paths that leave the source at 0.05 to 0.2 rad on each side. Behind the wire the two halves
overlap (shaded) as if they came from two virtual sources at (0, +-2 tan alpha), and fringes form on the screen at
x = 6 where they overlap. The program checks that the traced-back paths meet near the virtual sources.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("A schematic, not to scale, seen from above. A source at the left sends electron paths to the right. A small "
       "dot in the middle of the beam, labelled wire, has two horizontal lines above and below it labelled earthed "
       "plates. Paths above the wire bend down and paths below bend up, so that they cross in a shaded region on the "
       "right. Dashed lines traced back from the bent paths meet at two points above and below the source, labelled "
       "virtual sources. At the right, a screen shows short dark fringes in the shaded region.")

ALPHA = 0.25
BETAS = (0.05, 0.2)
XW, XS = 2.0, 6.0


def ray(beta, x):
    """The height of the upper path that leaves the source at beta, at the distance x."""
    if x <= XW:
        return x * math.tan(beta)
    return XW * math.tan(beta) + (x - XW) * math.tan(beta - ALPHA)


YV = 2 * math.tan(ALPHA)
for b0 in BETAS:
    assert abs(ray(b0, XW) - XW * math.tan(b0 - ALPHA) - YV) < 0.03
XS_GRID = [XW + (XS - XW) * i / 80 for i in range(81)]


def overlap():
    top, bot = [], []
    for x in XS_GRID:
        lo, hi = max(ray(BETAS[0], x), -ray(BETAS[1], x)), min(ray(BETAS[1], x), -ray(BETAS[0], x))
        if hi > lo:
            top.append((x, hi))
            bot.append((x, lo))
    return top + bot[::-1], top[-1][1]


@figure("q1-11-biprism", size=(FULL, 2.2), alt=ALT)
def biprism(c):
    region, half = overlap()
    c.region(region, color="accent", k=0.85)
    c.point((0, 0), color="ink", r=2.4)
    c.text((0, 0), "source", pos="left", size="footnotesize", gap=4)
    for s in (1, -1):
        for b0 in BETAS:
            pts = [(x, s * ray(b0, x)) for x in (0, XW, XS)]
            c.path(pts, color="accent", width=style.CTRL)
            c.segment((XW, s * ray(b0, XW)), (0, s * (ray(b0, XW) - XW * math.tan(b0 - ALPHA))), color="muted",
                      width=style.CONSTR, dash="dashed")
        c.point((0, s * YV), color="muted", r=2.0, hollow=True)
        c.segment((XW - 0.5, s * 0.75), (XW + 0.5, s * 0.75), color="ink", width=1.6)
    c.text((-0.05, YV), "virtual sources", pos="above left", size="footnotesize", gap=3)
    c.text((XW + 0.5, 0.75), "earthed plates", pos="right", size="footnotesize", gap=3)
    c.point((XW, 0), color="ink", r=2.0)
    c.text((XW, 0), "wire", pos="below", size="footnotesize", gap=4)
    c.segment((XS, -0.9), (XS, 0.9), color="ink", width=1.6)
    c.text((XS, 0.9), "screen", pos="above", size="footnotesize", gap=3)
    for k in range(-2, 3):
        y = k * 0.4 * half
        c.segment((XS + 0.06, y), (XS + 0.3, y), color="ink", width=1.8)
    c.text((XS + 0.3, 0), "fringes", pos="right", size="footnotesize", gap=3)
