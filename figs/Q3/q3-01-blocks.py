"""Q3, Chapter 1, fig:sym-blocks. The table of H for a box with a square bump in its middle, before and after the basis is sorted by parity.
Unit: the lowest energy of the empty box. The bump is 0.2 of the box wide and 60 units high.
"""

import math

from phb.figlib import FULL, figure, style

N, V, WIDE = 8, 60.0, 0.2


def part(k):
    """The integral of cos(k pi x) over the bump."""
    if k == 0:
        return WIDE
    return (math.sin(k * math.pi * (0.5 + WIDE / 2)) - math.sin(k * math.pi * (0.5 - WIDE / 2))) / (k * math.pi)


def entry(n, m):
    return (n * n if n == m else 0.0) + V * (part(n - m) - part(n + m))


H = {(n, m): entry(n, m) for n in range(1, N + 1) for m in range(1, N + 1)}
assert all(abs(H[n, m]) < 1e-12 for n, m in H if (n + m) % 2) and all(abs(H[n, m]) > 0.5 for n, m in H if (n + m) % 2 == 0)
assert H[1, 3] < 0 < H[1, 5]
R0 = 0.47 / math.sqrt(max(abs(v) for v in H.values()))
ALT = ("Two square tables with 8 rows and 8 columns of circles. Picture a: the numbers 1 to 8 stand above and on the left. Red and grey circles fill every other place, like a "
       "chess board, and the largest red ones lie on the diagonal. Picture b: the order is 1, 3, 5, 7, 2, 4, 6, 8. All circles lie in "
       "two square blocks with a frame, one at the upper left and one at the lower right. The two other corners are empty.")


@figure("q3-01-blocks", size=(FULL, 2.9), panels=2, share=True, alt=ALT)
def blocks(a, b):
    for c, order, words in ((a, range(1, 9), "by energy"), (b, (1, 3, 5, 7, 2, 4, 6, 8), "by parity")):
        for i in range(N + 1):
            c.segment((i, 0), (i, -N), color="muted", width=0.5 * style.AXIS)
            c.segment((0, -i), (N, -i), color="muted", width=0.5 * style.AXIS)
        for i, n in enumerate(order):
            c.label((i + 0.5, 0.45), str(n), pos="center", size="footnotesize")
            c.label((-0.45, -i - 0.5), str(n), pos="center", size="footnotesize")
            for j, m in enumerate(order):
                v = H[n, m]
                if abs(v) > 1e-9:
                    c.circle((j + 0.5, -i - 0.5), R0 * math.sqrt(abs(v)), color="ink", width=0.5 * style.AXIS, fill="accent" if v > 0 else "muted")
        if c is b:
            for x in (0, 4):
                c.polygon([(x, -x), (x + 4, -x), (x + 4, -x - 4), (x, -x - 4)], color="ink", width=style.CURVE)
        c.view(-0.9, 8.2, -8.2, 0.9)
        c.caption = words
