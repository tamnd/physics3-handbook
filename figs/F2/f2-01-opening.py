"""F2, Chapter 1, fig:msr-three-scales. One bag of flour on three kitchen scales, and the three readings on a line of mass.

The readings are those of the opening of the chapter: 497 g, 500 g and 503 g, each with the standard uncertainty 3 g.
The program checks that the three bars overlap: the largest lower end, 500 g, is below the smallest upper end, 500 g
(the bars of 497 g and 503 g just meet at 500 g, and the bar of 500 g covers both of them).
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

READINGS = (497, 500, 503)
U = 3
assert max(r - U for r in READINGS) <= min(r + U for r in READINGS)

M0, M1, A, B = 488.0, 512.0, 0.0, 2.4          # the line of mass: 488 g to 512 g over 2.4 in


def X(m):
    return A + (m - M0) * (B - A) / (M1 - M0)


ALT = ("Two panels. (a) Three kitchen scales side by side, each with the same bag of flour on its pan; their displays "
       "read 497 g, 500 g and 503 g. (b) A line of mass from 490 g to 510 g with the three readings as dots, one above "
       "the other, each with a bar of 3 g on each side; the three bars overlap.")


@figure("f2-01-opening", size=(FULL, 2.0), panels=2, ratios=(1.15, 1), share=False, alt=ALT)
def opening(a, b):
    # (a) three scales with one bag
    for k, r in enumerate(READINGS):
        x = k * 0.85
        a.rounded_rect(x, 0.0, x + 0.7, 0.32, 0.05, color="ink", width=style.VECTOR)          # the body
        a.rounded_rect(x + 0.12, 0.08, x + 0.58, 0.25, 0.02, color="ink", width=style.AXIS,
                       fill=tint("muted", 0.9))                                            # the display
        a.text((x + 0.35, 0.165), f"{r} g")
        a.segment((x + 0.03, 0.38), (x + 0.67, 0.38), color="ink", width=style.CURVE)          # the pan
        a.segment((x + 0.35, 0.32), (x + 0.35, 0.38), color="ink", width=style.AXIS)
        a.rounded_rect(x + 0.14, 0.39, x + 0.56, 0.86, 0.07, color="ink", width=style.VECTOR,
                       fill=tint("accent", 0.85))                                          # the bag
        a.segment((x + 0.2, 0.78), (x + 0.5, 0.78), color="ink", width=style.AXIS)
        a.text((x + 0.35, 0.6), "flour")
    a.caption = "one bag on three scales"
    # (b) the readings on a line of mass
    y0 = 0.0
    b.path([(A, y0), (B + 0.15, y0)], color="ink", width=style.AXIS, arrow="->")
    for m in range(490, 511, 5):
        b.tick((X(m), y0), (0, 1))
        b.label((X(m), y0), str(m), pos="below", size="footnotesize", gap=2.6, tick=True)
    b.label((B + 0.15, y0), ph.quantity("m", "g"), pos="right", gap=3)
    for k, r in enumerate(READINGS):
        y = 0.35 + 0.3 * k
        ph.errorbars(b, [X(r)], [y], xerr=U * (B - A) / (M1 - M0))
        b.text((X(r + U) + 0.08, y), f"{r} g", pos="right")
    b.caption = "the readings with their bars"
