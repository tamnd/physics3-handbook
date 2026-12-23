"""F4, Chapter 5, fig:lpl-two-ways. The charge of a capacitor solved in time and by algebra.

A square of four boxes. Top left: the equation tau v' + v = 5 V for t > 0 with v(0) = 1 V. Top right: the answer
v = 5 - 4 e^(-t/tau) volts. Bottom left: its transform tau (sV - 1) + V = 5/s. Bottom right: V = 5/s - 4/(s + 1/tau).
The arrows: down on the left, the transform; across the bottom, the algebra; up on the right, back by the table;
across the top, dashed, the way of F3 (solve, then fit the start). No numbers are computed.
"""

from phb.figlib import FULL, figure, style

ALT = ("A diagram of four boxes in a square. Top left, the equation of the charging capacitor with its start of 1 "
       "volt; top right, the answer, 5 minus 4 times a decaying exponential. Bottom left, the same equation after "
       "the transform, with the start inside it; bottom right, V solved as two simple fractions. Arrows run down "
       "from the equation to its transform, across the bottom by algebra, and up from the fractions to the answer "
       "by the table. A dashed arrow across the top marks the longer way of solving in time and fitting the start.")


def box(c, x, y, w, h, text):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color="ink", width=style.VECTOR)
    c.label((x, y), text, pos="center", gap=0)


@figure("f4-05-two-ways", size=(FULL, 1.9), alt=ALT)
def two_ways(c):
    c.view(-0.4, 6.6, -0.55, 2.6)
    XL, XR, YT, YB, W, H = 1.0, 5.2, 2.0, 0.0, 2.1, 0.62
    box(c, XL, YT, W, H, "\\tau v' + v = 5,\\; v(0) = 1")
    box(c, XR, YT, W, H, "v = 5 - 4e^{-t/\\tau}")
    box(c, XL, YB, W, H, "\\tau(sV - 1) + V = 5/s")
    box(c, XR, YB, W, H, "V = \\dfrac{5}{s} - \\dfrac{4}{s + 1/\\tau}")
    c.arrow((XL + W / 2 + 0.05, YT), (XR - W / 2 - 0.05, YT), dash="dashed")
    c.text(((XL + XR) / 2, YT + 0.1), "solve and fit (F3)", pos="above", size="small")
    c.arrow((XL, YT - H / 2 - 0.05), (XL, YB + H / 2 + 0.05), color="accent")
    c.text((XL + 0.08, YT / 2), "transform", pos="right", size="small", color="accent")
    c.arrow((XL + W / 2 + 0.05, YB), (XR - W / 2 - 0.05, YB), color="accent")
    c.text(((XL + XR) / 2, YB - 0.1), "algebra", pos="below", size="small", color="accent")
    c.arrow((XR, YB + H / 2 + 0.05), (XR, YT - H / 2 - 0.05), color="accent")
    c.text((XR - 0.08, YT / 2), "table", pos="left", size="small", color="accent")
