"""B1, Chapter 9, fig:mus-end-correction, Section 3 (the end correction). A pipe of length L and inner radius r, open
at both ends, and above it the size of the change of pressure in its lowest mode, |sin(pi (x + e) / L_eff)| with
e = 0.6 r and L_eff = L + 2e (eq:mus-end-correction). The curve is solid inside the pipe and dashed outside, and it
reaches zero e beyond each rim. The radius is drawn far larger than in a real flute, r / L = 0.09."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A long pipe open at both ends, drawn as two horizontal lines with a dashed axis between them, and its radius r "
       "marked at the right end. "
       "Above it a curve rises from the left, is highest over the middle of the pipe and falls to the right. It is "
       "solid over the pipe and dashed outside, and it reaches zero a little beyond each open end. At the right end "
       "two dotted vertical lines mark the rim and the zero of the curve, and the gap between them is labelled "
       "0.6 r. Under the pipe two dimension lines are labelled L, the length of the pipe, and L_eff, from one zero "
       "of the curve to the other.")

LEN, R = 4.0, 0.36
E = 0.6 * R
LEFF = LEN + 2 * E
YB, P = 0.75, 1.0        # the base line of the curve and its height


def p(x):
    return YB + P * abs(math.sin(math.pi * (x + E) / LEFF))


@figure("b1-09-end-correction", size=(4.4, 2.6), alt=ALT)
def end_correction(c):
    for s in (-1, 1):
        c.segment((0.0, s * R), (LEN, s * R), color="ink", width=1.4)
    c.segment((-E - 0.15, YB), (LEN + E + 0.15, YB), color="muted", width=0.6)
    c.segment((-0.1, 0.0), (LEN + 0.4, 0.0), color="light", width=0.5, dash="dashed")
    c.curve([(LEN * k / 160, p(LEN * k / 160)) for k in range(161)], color="accent", width=1.3)
    for a, b in ((-E, 0.0), (LEN, LEN + E)):
        c.curve([(a + (b - a) * k / 20, p(a + (b - a) * k / 20)) for k in range(21)], color="accent", width=1.3,
                dash="dashed")
    for x in (LEN, LEN + E):
        c.segment((x, R), (x, YB + 0.5), color="muted", width=0.6, dash="dotted")
    ph.dimension(c, (LEN, YB + 0.62), (LEN + E, YB + 0.62))
    c.label((LEN + E, YB + 0.62), "0.6r", pos="right")
    ph.dimension(c, (LEN + 0.28, -R), (LEN + 0.28, 0.0))
    c.label((LEN + 0.28, -R / 2), "r", pos="right")
    ph.dimension(c, (0.0, -R - 0.3), (LEN, -R - 0.3), label="L")
    ph.dimension(c, (-E, -R - 0.75), (LEN + E, -R - 0.75), label=r"L_\mathrm{eff}")
    c.view(-0.4, LEN + 0.9, -R - 0.98, YB + P + 0.15)
