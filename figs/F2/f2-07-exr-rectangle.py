"""F2, Chapter 7, fig:cov-exr-rectangle (exr:cov-rectangle). A table top seen from above, a rectangle with the sides
a and b, drawn in the ratio of the exercise (0.600 m by 0.400 m). One tape is laid along the bottom side and, in a
second reading, along the right side: a strip with ticks and a case at one end (the left end and the top end). The sides are labelled a and b
outside the tapes. No numbers are printed; the assert checks the ratio.
"""

from _f2_07 import EA, EB

from phb.figlib import WIDE, figure, style, tint

K = 0.0042  # units of the drawing per mm
W, H = K * EA, K * EB
assert abs(W / H - 1.5) < 1e-12
T = 0.13  # the width of the tape


def tape(c, p0, p1, horizontal):
    if horizontal:
        (x0, y), (x1, _) = p0, p1
        c.polygon([(x0, y - T), (x1, y - T), (x1, y), (x0, y)], color="ink", width=style.CTRL,
                  fill=tint("series2", 0.7))
        for k in range(1, 24):
            x = x0 + (x1 - x0) * k / 24
            c.segment((x, y), (x, y - (0.07 if k % 4 == 0 else 0.04)), color="ink", width=0.4)
        c.rounded_rect(x0 - 0.38, y - 0.25, x0, y + 0.08, 0.04, color="ink", width=style.CURVE,
                       fill=tint("muted", 0.7))
    else:
        (x, y0), (_, y1) = p0, p1
        c.polygon([(x, y0), (x + T, y0), (x + T, y1), (x, y1)], color="ink", width=style.CTRL,
                  fill=tint("series2", 0.7))
        for k in range(1, 16):
            y = y0 + (y1 - y0) * k / 16
            c.segment((x, y), (x + (0.07 if k % 4 == 0 else 0.04), y), color="ink", width=0.4)
        c.rounded_rect(x - 0.08, y1, x + 0.25, y1 + 0.38, 0.04, color="ink", width=style.CURVE,
                       fill=tint("muted", 0.7))


ALT = ("A rectangle seen from above, wider than it is tall, the top of a table. A measuring tape with ticks lies "
       "along its bottom side, with its case at the left end, and the same tape lies along its right side, with "
       "its case at the top end. The bottom side is labelled a below the tape, and the right side is labelled b "
       "to the right of the tape.")


@figure("f2-07-exr-rectangle", size=(WIDE, 2.4), alt=ALT)
def exr_rectangle(c):
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=style.CURVE, fill=tint("muted", 0.9))
    tape(c, (0, 0), (W, 0), True)
    tape(c, (W, 0), (W, H), False)
    c.label((W / 2, -T), "a", pos="below", gap=5)
    c.label((W + T, H / 2), "b", pos="right", gap=5)
