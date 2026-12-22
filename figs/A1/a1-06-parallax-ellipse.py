"""A1, Chapter 6, fig:dst-parallax-ellipse. The path of a near star on the far stars over a year, for three ecliptic
latitudes beta: 90 degrees (at the pole of the ecliptic), 30 degrees and 0 degrees (on the ecliptic).

The star moves towards the Sun by varpi times the part of the direction of the Sun across the line of sight
(_a1_06.parallax_shift): along the ecliptic by varpi sin(lambda_sun - lambda), and across it by
-varpi sin(beta) cos(lambda_sun - lambda). So the path is an ellipse with the semi-axes varpi along the ecliptic and
varpi sin(beta) across it: a circle at the pole, a line on the ecliptic. The star is at the ecliptic longitude
lambda = 270 degrees, which the Sun passes about 21 December; the dots are the places on the 21st day of each month
of 2027, from the longitude of the Sun on that day. East is on the left and the north pole of the ecliptic is up.
The unit is varpi, whatever the star.
"""

import math

import _a1_06 as k
from phb.figlib import FULL, figure, style

LAM = 270.0
BETAS = (90.0, 30.0, 0.0)
MONTHS = {3: "Mar", 6: "Jun", 9: "Sep", 12: "Dec"}
POS = {3: "left", 6: "above", 9: "right", 12: "below"}
SUN = {m: k.sun_longitude(k.day_of(2027, m, 21)) for m in range(1, 13)}
assert all(abs((SUN[m] - 90 * (m // 3 - 1) + 180) % 360 - 180) < 2.5 for m in MONTHS)    # the solstices and equinoxes

ALT = ("Three panels show the path of a near star against the far stars over a year, with east on the left and the "
       "pole of the ecliptic up, in units of the parallax varpi. At ecliptic latitude 90 degrees the path is a circle "
       "of radius varpi. At latitude 30 degrees it is an ellipse, varpi wide along the ecliptic and half as tall. On "
       "the ecliptic, at latitude 0, it is a straight line of half-length varpi. Twelve dots mark the 21st day of "
       "each month; March, June, September and December are named.")


def panel(c, beta: float):
    c.path([(-1.25, 0), (1.25, 0)], color="light", width=style.GRID)
    c.path([(0, -1.25), (0, 1.25)], color="light", width=style.GRID)
    pts = []
    for i in range(361):
        e, n = k.parallax_shift(i, LAM, beta, 1.0)
        pts.append((-e, n))                                  # east to the left
    c.curve(pts)
    for m, lam_sun in SUN.items():
        e, n = k.parallax_shift(lam_sun, LAM, beta, 1.0)
        c.point((-e, n), color="ink", r=1.5)
        if m in MONTHS and (beta or m in (3, 9)):
            pos = POS[m] if beta else "below"
            c.text((-e, n), MONTHS[m], pos="below right" if 0 < beta < 90 and m == 9 else pos, gap=4)
    if beta == 0:
        c.text((0.0, 0.0), "Jun, Dec", pos="below", gap=4)
    c.point((0, 0), color="muted", r=1.0)
    c.label((0, 1.75), rf"\beta = {beta:.0f}^\circ", pos="center")
    b = math.sin(math.radians(beta))
    c.brace((0.0, -1.42), (-1.0, -1.42), r"\varpi", amplitude=3)
    if 0 < beta < 90:
        c.brace((1.14, b), (1.14, 0.0), r"\varpi\sin\beta", amplitude=3)
        c.path([(0.0, b), (1.2, b)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(-1.0, -1.35), (-1.0, -0.05)], color="muted", width=style.CONSTR, dash="dashed")


@figure("a1-06-parallax-ellipse", size=(FULL, 1.95), panels=3, alt=ALT)
def parallax_ellipse(a, b, c):
    for cv, beta in zip((a, b, c), BETAS):
        panel(cv, beta)
    a.arrow((-0.75, 1.3), (-1.25, 1.3), color="muted", width=style.CONSTR)
    a.text((-1.25, 1.3), "east", pos="left", gap=2, color="muted")
