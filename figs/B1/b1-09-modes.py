"""B1, Chapter 9, fig:mus-modes, Section 2 (the modes of a string). The first four modes of a string of length L fixed
at both ends, y = +-A sin(n pi x / L), each at its two extremes; mode n has n half wavelengths, n - 1 nodes between
the ends (dots), and the frequency n f_1 (eq:mus-string-modes). The amplitude is drawn far larger than on a real
string."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Four strings, one above the other, each fixed between two short posts. Each is drawn as two mirror curves, "
       "a solid one and a dashed one. The top string makes one hump, the second two humps, the third three and the "
       "bottom one four. Dots mark the points between the ends that stay still: none, one, two and three. On the "
       "right the rows are labelled n = 1, f_1; n = 2, 2 f_1; n = 3, 3 f_1; and n = 4, 4 f_1. A dimension line under "
       "the bottom string is labelled L.")

LEN = 4.0
A = 0.32
ROW = 1.0


@figure("b1-09-modes", size=(4.4, 3.2), alt=ALT)
def modes(c):
    for n in range(1, 5):
        y0 = (4 - n) * ROW
        up = [(LEN * k / 120, y0 + A * math.sin(n * math.pi * k / 120)) for k in range(121)]
        dn = [(x, 2 * y0 - y) for x, y in up]
        c.curve(up, color="accent", width=1.1)
        c.curve(dn, color="accent", width=0.9, dash="dashed")
        c.segment((0.0, y0), (LEN, y0), color="light", width=0.5)
        for x in (0.0, LEN):
            c.segment((x, y0 - 0.2), (x, y0 + 0.2), color="ink", width=1.4)
        for j in range(1, n):
            c.point((LEN * j / n, y0), color="ink", r=1.8)
        lab = "f_1" if n == 1 else "%d f_1" % n
        c.label((LEN + 0.25, y0), r"n = %d,\ %s" % (n, lab), pos="right")
    ph.dimension(c, (0.0, -0.55), (LEN, -0.55), label="L")
    c.view(-0.2, LEN + 1.6, -0.95, 3 * ROW + 0.45)
