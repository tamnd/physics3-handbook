"""A1, Chapter 9, fig:die-cygx1. Cygnus X-1 seen from above its orbit: a blue supergiant and a black hole of 21
solar masses that pulls gas off it into a hot disk.

Every number is from millerjones2021 (Miller-Jones and others, Science 371, 1046, 2021), Table 1 of the arXiv
version 2102.09091 (medians): black hole 21.2 solar masses (18.9 to 23.4), O supergiant donor 40.6 solar masses
(33.5 to 48.3) and radius 22.3 solar radii, semi-major axis of the whole orbit 0.244 au, of the star's orbit
0.0838 au and of the black hole's orbit 0.160 au; eccentricity 0.019, so the orbits are drawn as circles. The text
says "a black hole in a 5.6-day orbit"; the period, 5.599829 days, is from the ephemeris they use. The donor fills
96 percent of its Roche lobe (f_1 = 0.960), so it spills gas toward the black hole.

The star, the two orbits and the scale bar are to scale (1 au = 215.03 solar radii). The black hole and its disk
are not: the horizon of a 21 solar mass black hole has a radius of 63 km, 1e-4 solar radii, and the disk is
thinner than drawn. The stream of gas is a sketch. The centre of mass lies inside the supergiant, 18 solar radii from its
centre, so it is not marked.
"""

import math

from phb.figlib import WIDE, figure, style

AU = 215.03                 # solar radii in an au
M_BH, M_STAR = 21.2, 40.6   # solar masses
R_STAR = 22.3               # solar radii
A_STAR = 0.0838 * AU        # radius of the orbit of the star about the centre of mass, solar radii
A_BH = 0.160 * AU           # radius of the orbit of the black hole

ALT = ("A view of Cygnus X-1 from above its orbit. On the left a large blue ball, the supergiant star of 40.6 solar "
       "masses and 22 solar radii. On the right a small black dot, the black hole of 21.2 solar masses, inside an "
       "orange disk of hot gas. A stream of gas runs from the near side of the star into the disk, and wavy arrows mark the "
       "X-rays from the hot disk. A dashed circle, the orbit of the black hole about the centre of mass, takes 5.6 "
       "days. The star, the orbits and a scale bar of 20 solar radii are to scale; the black hole and the disk are "
       "not.")


def ring(cx: float, cy: float, rx: float, ry: float, n: int = 144):
    return [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]


def wave(x0: float, y0: float, x1: float, y1: float, n: int = 60, amp: float = 0.9, turns: float = 3.0):
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    return [(x0 + dx * t - uy * amp * math.sin(2 * math.pi * turns * t),
             y0 + dy * t + ux * amp * math.sin(2 * math.pi * turns * t)) for t in (k / n for k in range(n + 1))]


@figure("a1-09-cygx1", size=(WIDE, 2.6), alt=ALT)
def cygx1(c):
    # the masses fix the centre of mass: the star's orbit is M_BH/M_STAR of the black hole's
    assert abs(A_STAR / A_BH - M_BH / M_STAR) < 0.02
    assert abs(A_STAR + A_BH - 0.244 * AU) < 0.2
    xs, xb = -A_STAR, A_BH
    c.view(-46, 76, -40, 40)
    # the orbit of the black hole about the centre of mass, counterclockwise as drawn
    c.path(ring(0, 0, A_BH, A_BH), color="muted", width=style.CONSTR, dash="dashed")
    c.path([(0, A_BH)] + [(A_BH * math.cos(t), A_BH * math.sin(t)) for t in
                          (math.pi / 2 + k * 0.02 for k in range(1, 16))], color="muted", width=style.CTRL, arrow="->")
    c.text((0, A_BH), "5.6 days", pos="above", gap=2, color="muted")
    # the supergiant, to scale
    c.polygon(ring(xs, 0, R_STAR, R_STAR), fill="series1!30", color="series1", width=style.CTRL)
    c.text((xs, 4), "blue supergiant", pos="center")
    c.text((xs, -4), r"$40.6\,M_\odot$", pos="center")
    # gas from the side of the star that faces the black hole; it lags the orbital motion (up on the right)
    l1 = xs + R_STAR
    c.path([(l1 + t * (xb - 5.5 - l1), -3.5 * math.sin(0.8 * math.pi * t)) for t in (k / 30 for k in range(31))],
           color="series2", width=1.4 * style.CURVE)
    # the disk and the black hole, not to scale
    c.polygon(ring(xb, 0, 6.0, 6.0), fill="series2!45", color="series2", width=style.CTRL)
    c.point((xb, 0), color="ink", r=2.0)
    for ang in (50, 90, 130):
        a = math.radians(ang)
        c.path(wave(xb + 7 * math.cos(a), 7 * math.sin(a), xb + 16 * math.cos(a), 16 * math.sin(a)),
               color="series2", width=style.CTRL, arrow="->")
    c.text((xb, 17.5), "X-rays", pos="above", gap=1)
    c.text((xb + 8, 2.2), "black hole", pos="right", gap=0)
    c.text((xb + 8, -4.2), r"$21.2\,M_\odot$", pos="right", gap=0)
    # scale bar of 20 solar radii
    c.path([(-40, -34), (-20, -34)], color="ink", width=style.CTRL)
    for x in (-40, -20):
        c.path([(x, -35.2), (x, -32.8)], color="ink", width=style.CTRL)
    c.text((-30, -34), r"$20\,R_\odot$", pos="below", gap=2)
    c.text((76, -34), "black hole and disk not to scale", pos="left", gap=0, color="muted")
