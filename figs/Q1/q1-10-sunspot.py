"""Q1, Chapter 10, fig:stg-sunspot. A sketch, not to scale, of what Hale saw in 1908 (hale1908). (a) The slit of the
spectrograph crosses a sunspot: a dark umbra, radius 0.5, inside a grey penumbra, radius 0.9. (b) The spectrum along
the slit, wavelength to the right and position along the slit upwards. Outside the spot the absorption line is
single; where the slit crosses the spot the light is fainter and the line splits into the two circularly polarized
outer lines of the triplet, seen along the field, whose gap 2 Delta lambda follows the field, strongest at the centre
of the spot: half the gap is 0.35 cos(pi y/1.8), zero at the edge of the penumbra. The program checks that the two
lines meet the single line at the edge of the spot.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: a dark round sunspot with a grey ring around it on a light background, crossed by a thin "
       "vertical line labelled slit. Panel b: a strip of spectrum with wavelength increasing to the right and position "
       "along the slit upwards. A dark vertical absorption line runs from top to bottom. Where the slit crosses the "
       "spot, in the middle of the strip, the line splits into two dark lines that bow apart, and the gap is marked 2 "
       "Delta lambda.")

R_U, R_P, Y = 0.5, 0.9, 1.4


def half_gap(y):
    return 0.35 * math.cos(math.pi * y / (2 * R_P)) if abs(y) <= R_P else 0.0


assert abs(half_gap(R_P)) < 1e-12 and abs(half_gap(0) - 0.35) < 1e-12


@figure("q1-10-sunspot", size=(FULL, 2.4), panels=2, alt=ALT)
def sunspot(a, b):
    a.polygon([(-Y, -Y), (Y, -Y), (Y, Y), (-Y, Y)], fill="light", color=None)
    a.circle((0, 0), R_P, fill="muted", color=None)
    a.circle((0, 0), R_U, fill="ink", color=None)
    a.segment((0, -Y), (0, Y), color="accent", width=style.VECTOR)
    a.text((0, Y), "slit", pos="above", size="footnotesize", gap=2)
    a.caption = "sunspot"
    b.polygon([(-1.2, -Y), (1.2, -Y), (1.2, Y), (-1.2, Y)], fill="light", color=None)
    b.polygon([(-1.2, -R_P), (1.2, -R_P), (1.2, R_P), (-1.2, R_P)], fill="muted", color=None)
    b.segment((0, R_P), (0, Y), color="ink", width=1.6)
    b.segment((0, -R_P), (0, -Y), color="ink", width=1.6)
    ys = [-R_P + 2 * R_P * k / 60 for k in range(61)]
    for s in (-1, 1):
        b.path([(s * half_gap(y), y) for y in ys], color="ink", width=1.6)
    b.arrow((-0.35, 0), (0.35, 0), color="white", width=style.CTRL, both=True)
    b.label((0, 0.05), r"2\Delta\lambda", pos="above", size="footnotesize", gap=2, color="white")
    b.arrow((-1.2, -Y - 0.25), (1.35, -Y - 0.25), color="ink", width=style.AXIS)
    b.label((1.35, -Y - 0.25), r"\lambda", pos="right", size="footnotesize", gap=3)
    b.arrow((-1.4, -Y), (-1.4, Y + 0.15), color="ink", width=style.AXIS)
    b.text((-1.4, Y + 0.15), "along the slit", pos="above right", size="footnotesize", gap=2)
    b.caption = "spectrum"
