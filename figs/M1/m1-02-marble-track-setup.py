"""M1, Chapter 2, fig:marble-track-setup.

The home version of Galileo's test (not to scale): a ruler with a groove, propped on books, ends in a short flat
piece at the edge of a table. A marble released at the height h above the table leaves the edge horizontally and
falls the height H to a sheet of paper on the floor, where it lands at the distance d. A phone films the edge.
"""

import math

from phb.figlib import WIDE, figure

ALT = ("Not to scale. A ruler track slopes down from a pile of books onto a table and ends level at the table edge. "
       "A marble sits on the track at height h above the table. From the edge a dashed curve falls the height H to "
       "a sheet of paper on the floor, at the distance d from a plumb line under the edge. A phone on a stand faces "
       "the edge.")


@figure("m1-02-marble-track-setup", size=(WIDE, 2.5), alt=ALT)
def setup(c):
    Ht = 3.0
    c.segment((-6.5, 0), (5.5, 0), color="ink", width=0.8)
    c.polygon([(-6.0, Ht - 0.15), (0, Ht - 0.15), (0, Ht), (-6.0, Ht)], color="ink", width=0.6)
    for x in (-5.8, -0.2):
        c.segment((x, Ht - 0.15), (x, 0), color="ink", width=0.8)
    for k in range(3):
        c.polygon([(-5.9, Ht + 0.3 * k), (-4.7, Ht + 0.3 * k), (-4.7, Ht + 0.3 * (k + 1)), (-5.9, Ht + 0.3 * (k + 1))],
                  color="muted", width=0.5)
    top = (-4.8, Ht + 0.9)
    c.segment(top, (-1.0, Ht + 0.05), color="ink", width=1.0)
    c.segment((-1.0, Ht + 0.05), (0, Ht + 0.05), color="ink", width=1.0)
    slope = 0.85 / 3.8
    xm = -3.8                # the marble rests on the track: its centre is r / cos(alpha) above the track
    m = (xm, Ht + 0.9 - slope * (xm - top[0]) + 0.12 * math.hypot(1.0, slope))
    c.circle(m, 0.12, color="accent", width=0.6, fill="accent!45")
    c.helper((m[0], m[1] - 0.12), (m[0], Ht))
    c.arrow((m[0] - 0.55, Ht), (m[0] - 0.55, m[1] - 0.12), color="ink", width=0.5, both=True)
    c.label((m[0] - 0.55, (Ht + m[1] - 0.12) / 2), "h", pos="right")
    xs = [0.1 * k for k in range(0, 41)]
    d = 4.0
    c.curve([(x, Ht + 0.05 - (Ht + 0.05) * (x / d) ** 2) for x in xs], color="accent", dash="dashed")
    c.helper((0, Ht), (0, 0))
    c.polygon([(d - 0.6, 0), (d + 0.6, 0), (d + 0.6, 0.04), (d - 0.6, 0.04)], color="muted", width=0.5)
    c.arrow((0, -0.35), (d, -0.35), color="ink", width=0.5, both=True)
    c.label((d / 2, -0.35), "d", pos="below")
    c.arrow((0.25, 0), (0.25, Ht), color="ink", width=0.5, both=True)
    c.label((0.25, Ht * 0.45), "H", pos="right")
    c.rounded_rect(4.6, 2.6, 4.85, 3.4, 0.05, color="ink", width=0.7)
    c.segment((4.72, 2.6), (4.72, 0), color="muted", width=0.6)
    c.text((4.72, 3.4), "phone", pos="above", size="footnotesize")
