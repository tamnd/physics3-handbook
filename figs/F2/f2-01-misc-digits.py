"""F2, Chapter 1, fig:msr-misc-digits. More digits are not more accuracy: two scales and one mass of 500.0 g.

Scale A shows 503.0 g with one decimal: it reads 0.6 percent high (asserted), and its bar is half its last digit,
0.05 g, on each side. Scale B shows 500 g with no decimal and was checked to 0.5 g: its bar is 0.5 g on each side.
On the line of mass the bar of A is far from 500.0 g and the bar of B covers it (asserted).
"""

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

TRUE = 500.0
A, UA = 503.0, 0.05
B, UB = 500.0, 0.5
assert round((A / TRUE - 1) * 100, 1) == 0.6
assert abs(A - TRUE) > 10 * UA and abs(B - TRUE) <= UB

M0, M1, W = 498.0, 505.0, 3.5        # the line of mass, grams, over 3.5 in

ALT = ("Two kitchen scales with one mass of 500.0 g on each pan. The display of scale A reads 503.0 g, the display of "
       "scale B reads 500 g. Below, a line of mass from 498 g to 505 g with a dashed vertical line at 500.0 g. Scale A "
       "is a dot at 503.0 g with a very short bar; scale B is a dot at 500 g with a bar of 0.5 g on each side, which "
       "covers the dashed line.")


def X(m):
    return (m - M0) * W / (M1 - M0)


def scale(c, x, reading, name):
    c.rounded_rect(x, 1.0, x + 1.1, 1.32, 0.05, color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    c.rounded_rect(x + 0.2, 1.07, x + 0.9, 1.25, 0.02, color="ink", width=style.AXIS, fill="white")
    c.text((x + 0.55, 1.16), reading)
    c.segment((x + 0.05, 1.38), (x + 1.05, 1.38), color="ink", width=style.CURVE)
    c.segment((x + 0.55, 1.32), (x + 0.55, 1.38), color="ink", width=style.AXIS)
    c.rounded_rect(x + 0.35, 1.39, x + 0.75, 1.62, 0.03, color="ink", width=style.VECTOR, fill=tint("accent", 0.8))
    c.text((x + 0.55, 1.505), "500.0 g", size="small")
    c.text((x - 0.08, 1.16), name, pos="left")


@figure("f2-01-misc-digits", size=(4.7, 2.2), alt=ALT)
def misc_digits(c):
    scale(c, 0.6, "503.0 g", "A")
    scale(c, 2.3, "500 g", "B")
    c.path([(X(M0), 0.0), (X(M1) + 0.12, 0.0)], color="ink", width=style.AXIS, arrow="->")
    for t in range(498, 506):
        c.tick((X(t), 0.0), (0, 1))
        c.label((X(t), 0.0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X(M1) + 0.12, 0.0), ph.quantity("m", "g"), pos="right", gap=3)
    c.segment((X(TRUE), 0.0), (X(TRUE), 0.75), color="ink", width=style.CTRL, dash="dashed")
    c.label((X(TRUE), 0.75), r"500.0\ \mathrm{g}", pos="above", gap=1.5)
    k = W / (M1 - M0)
    ph.errorbars(c, [X(A)], [0.5], xerr=UA * k, r=1.2)
    c.text((X(A) + 0.1, 0.5), "A", pos="right")
    ph.errorbars(c, [X(B)], [0.25], xerr=UB * k)
    c.text((X(B + UB) + 0.08, 0.25), "B", pos="right")
