"""F2, Chapter 1, fig:msr-result-interval. The result m = 500(3) g drawn on a line of mass.

The dot is the value, 500 g. The dark bar reaches one standard uncertainty, 3 g, on each side; the light bar twice as
far, 6 g. The shading under the line has the shape of a normal curve of standard deviation 3 g: its tint at a mass m
is 1 - 0.35 exp(-(m - 500)^2 / (2 * 3^2)), so it is darkest at the dot and fades away from it (asserted at the ends).
"""

import math

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

V, U = 500.0, 3.0
M0, M1, W = 486.0, 514.0, 3.6          # the line: 486 g to 514 g over 3.6 in
STRIP = 0.5                            # the width of a strip of shading, grams


def X(m):
    return (m - M0) * W / (M1 - M0)


def shade(m):
    return 1 - 0.35 * math.exp(-((m - V) ** 2) / (2 * U ** 2))


assert abs(shade(V) - 0.65) < 1e-12 and shade(M0) > 0.99 and shade(M1) > 0.99

ALT = ("A line of mass from 490 g to 510 g. A dot at 500 g sits on two bars: a dark bar from 497 g to 503 g, one "
       "standard uncertainty of 3 g on each side, and a light bar from 494 g to 506 g, twice as far. Two arrows above "
       "the bars, from the dot to the left, are labelled u = 3 g and 2u = 6 g. Behind the bars a grey shading is "
       "darkest at the dot and fades away on both sides.")


@figure("f2-01-result-interval", size=(4.45, 1.8), alt=ALT)
def result_interval(c):
    y = 0.0
    m = M0
    while m < M1 - 1e-9:
        mid = m + STRIP / 2
        c.region([(X(m), y - 0.35), (X(m + STRIP), y - 0.35), (X(m + STRIP), y + 0.75), (X(m), y + 0.75)],
                 color="muted", k=shade(mid))
        m += STRIP
    c.path([(X(M0), y - 0.35), (X(M1) + 0.15, y - 0.35)], color="ink", width=style.AXIS, arrow="->")
    for t in range(490, 511, 5):
        c.tick((X(t), y - 0.35), (0, 1))
        c.label((X(t), y - 0.35), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X(M1) + 0.15, y - 0.35), ph.quantity("m", "g"), pos="right", gap=3)
    c.segment((X(V - 2 * U), y), (X(V + 2 * U), y), color="light", width=4.0)
    c.segment((X(V - U), y), (X(V + U), y), color="mutedtext", width=4.0)
    c.point((X(V), y), color="ink", r=3.2)
    c.label((X(V), y - 0.06), "500\\ \\mathrm{g}", pos="below", gap=3.0)
    c.arrow((X(V), y + 0.15), (X(V - U), y + 0.15), color="ink", width=style.CTRL, both=True)
    c.label((X(V - U / 2), y + 0.15), "u = 3\\ \\mathrm{g}", pos="above", gap=1.5)
    c.arrow((X(V), y + 0.45), (X(V - 2 * U), y + 0.45), color="ink", width=style.CTRL, both=True)
    c.label((X(V - U), y + 0.45), "2u = 6\\ \\mathrm{g}", pos="above", gap=1.5)
    c.helper((X(V), y + 0.05), (X(V), y + 0.5))
