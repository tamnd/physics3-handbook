"""R1, Chapter 2, fig:pst-metre. The three definitions of the metre since 1889 (CGPM 1983).

1889: the distance between two lines on a bar of platinum and iridium. 1960: 1 650 763.73 wavelengths of the orange
line of krypton-86, each 605.78 nm (the waves are drawn far too long, as a sketch). 1983: the path of light in empty
space in 1/299 792 458 of a second. The checks below test the numbers of the labels.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

N_KR = 1650763.73
LAMBDA_KR = 605.78e-9             # m
assert abs(N_KR * LAMBDA_KR - 1.0) < 1e-6
assert abs(299792458 * (1 / 299792458) - 1.0) < 1e-15

XA, XB = 1.6, 7.2                 # the ends of one metre in the drawing

ALT = ("Three rows, one for each definition of the metre. 1889: a metal bar with two fine lines one metre apart. "
       "1960: a wave of light between the same two ends, labelled 1 650 763.73 wavelengths of 605.78 nanometres. "
       "1983: an arrow of light between the two ends, labelled the path of light in 1 over 299 792 458 of a "
       "second.")


@figure("r1-02-metre", size=(FULL, 2.6), alt=ALT)
def metre(c):
    rows = (2.2, 1.1, 0.0)
    for y, year in zip(rows, ("1889", "1960", "1983")):
        c.text((0.2, y), year, pos="right")
        for x in (XA, XB):
            c.segment((x, y - 0.2), (x, y + 0.2), color="muted", width=style.CONSTR)
    # 1889, the bar
    y = rows[0]
    c.polygon([(XA - 0.5, y - 0.12), (XB + 0.5, y - 0.12), (XB + 0.5, y + 0.12), (XA - 0.5, y + 0.12)],
              color="ink", width=ph.PART, fill=tint("muted", 0.75))
    for x in (XA, XB):
        c.segment((x, y - 0.12), (x, y + 0.12), color="ink", width=style.VECTOR)
    c.text(((XA + XB) / 2, y - 0.12), "bar of platinum and iridium, two lines 1 m apart", pos="below", gap=4)
    # 1960, the waves of krypton
    y = rows[1]
    n = 24
    c.function(lambda x: y + 0.14 * math.sin(2 * math.pi * n * (x - XA) / (XB - XA)), XA, XB, n=600,
               color="accent", width=style.VECTOR)
    c.text(((XA + XB) / 2, y - 0.16), "1 650 763.73 wavelengths of 605.78 nm", pos="below", gap=4)
    # 1983, light
    y = rows[2]
    c.arrow((XA, y), (XB, y), color="accent", width=1.1)
    c.text(((XA + XB) / 2, y), "path of light in 1/299 792 458 s", pos="below", gap=6)
