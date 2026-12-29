"""F5, Chapter 10, fig:fft-butterfly. The in-place FFT of 8 samples, as Transform of fft.go.

The samples enter at column 0 in the order of reversed bits, 0 4 2 6 1 5 3 7; columns 1, 2 and 3 hold the array after
levels 1, 2 and 3, and column 3 is X_0 to X_7 in the natural order. Level s joins the places s0 + k and s0 + k + h,
h = 2^(s-1), for every group start s0 and k < h, with the twiddle factor exp(-2 pi i k/2^s) = W^(k 8/2^s),
W = exp(-2 pi i/8), written on the lower input. The order of reversed bits is checked against the loop of Transform.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 8


def reversed_order(n):
    order, j = list(range(n)), 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            order[i], order[j] = order[j], order[i]
    return order


ORDER = reversed_order(N)
assert ORDER == [0, 4, 2, 6, 1, 5, 3, 7]
LEVELS = []
for s in (1, 2, 3):
    size, half = 2 ** s, 2 ** (s - 1)
    LEVELS.append([(s0 + k, s0 + k + half, k * N // size) for s0 in range(0, N, size) for k in range(half)])
assert all(len(lv) == N // 2 for lv in LEVELS)

ALT = ("A diagram of four columns of eight dots. On the left the inputs x_0, x_4, x_2, x_6, x_1, x_5, x_3, x_7 from "
       "top to bottom; on the right the outputs X_0 to X_7. Between each pair of columns, lines join each dot to "
       "the dot straight across and to its partner, so that pairs of lines cross like the wings of a butterfly. In "
       "the first gap the partners are neighbours, in the second they are two rows apart, in the third four rows "
       "apart. Small labels W^0, W^1, W^2, W^3 sit on the lower input of each butterfly.")


def row(p):
    return N - 1 - p


@figure("f5-10-butterfly", size=(FULL, 2.7), panels=1, alt=ALT)
def butterfly_fig(a):
    g = ph.Frame(a, (-0.5, 3.5), (-0.5, 7.5), box=(0, 0, 4.4, 2.3))
    for s, lv in enumerate(LEVELS):
        for p, q, m in lv:
            for u in (p, q):
                for v in (p, q):
                    a.segment(g(s, row(u)), g(s + 1, row(v)), color="ink", width=style.CTRL)
            a.label(g(s + 0.12, row(q)), f"W^{m}", pos="below right", size="footnotesize")
    for c in range(4):
        for p in range(N):
            g.point(c, row(p), r=1.8)
    for p in range(N):
        a.label(g(0, row(p)), f"x_{ORDER[p]}", pos="left")
        a.label(g(3, row(p)), f"X_{p}", pos="right")
    for s in range(3):
        a.text(g(s + 0.5, 7.45), f"level {s + 1}", pos="above")
