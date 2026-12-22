"""B1, Chapter 2, fig:jmp-exr-contact-factor, for exr:jmp-contact-approx. The contact time of a hop on a spring leg
over the half period pi sqrt(m/k), against the peak force per weight n = F_max/(mg): the exact factor of
eq:jmp-contact-exact, 1 + (2/pi) arcsin(1/(n - 1)), and the first-order form 1 + 2/(pi (n - 1)). The asserts check
the values at n = 3 and n = 5 that the solution prints."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph


def exact(n):
    return 1 + 2 / math.pi * math.asin(1 / (n - 1))


def first(n):
    return 1 + 2 / (math.pi * (n - 1))


assert abs(exact(3) - 1.333) < 5e-4 and abs(first(3) - 1.318) < 5e-4
assert abs(exact(5) - 1.161) < 5e-4 and abs(first(5) - 1.159) < 5e-4
assert abs(exact(2) - 2.0) < 1e-12

ALT = ("A graph of the ratio of the contact time to the half period, from 1 to 2, against n, the peak force per "
       "weight, from 2 to 10. A solid curve starts at 2 at n equal to 2, falls steeply and then slowly, and reaches "
       "about 1.07 at n equal to 10. A dashed curve starts lower, near 1.64 at n equal to 2, and joins the solid "
       "curve from n near 4 on. A dashed level line marks 1.")


@figure("b1-02-exr-contact-factor", size=(3.8, 2.2), aspect="auto", alt=ALT)
def contact_factor(c):
    ph.plot_frame(c, 2, 10, 1, 2, x="n", y="t_\\mathrm{c}/(\\pi\\sqrt{m/k})", xticks=[2, 4, 6, 8, 10],
                  yticks=[1, 1.25, 1.5, 1.75, 2])
    c.segment((2, 1), (10, 1), color="muted", dash="dashed")
    ns = [2 + 8 * k / 400 for k in range(401)]
    c.curve([(n, exact(n)) for n in ns], color="series1")
    c.curve([(n, first(n)) for n in ns], color="series2", dash="dashed")
    c.text((2.12, 1.86), "exact", pos="right", color="series1")
    c.text((2.5, 1.17), "first order", pos="below right", color="series2")
