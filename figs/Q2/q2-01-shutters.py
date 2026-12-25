"""Q2, Chapter 1, fig:wfn-shutters. The eight ways to open three slits and the count at the centre for each: the square
of the number of open slits. The signs are those of eq:wfn-epsilon, with a minus for the case with all slits closed;
the sum is 9 - 12 + 3 - 0 = 0, asserted.
"""

from phb.figlib import FULL, figure, style

ALT = ("Eight bars in a row, each above a small picture of a wall with three slits A, B and C. With no slit open the"
       " count is 0. With one slit open it is 1, three times, marked plus. With two slits open it is 4, three times,"
       " marked minus. With all three open it is 9, marked plus.")
CASES = ["", "A", "B", "C", "AB", "BC", "AC", "ABC"]
SIGN = [-1, 1, 1, 1, -1, -1, -1, 1]
COUNT = [len(s) ** 2 for s in CASES]
assert COUNT == [0, 1, 1, 1, 4, 4, 4, 9] and sum(s * n for s, n in zip(SIGN, COUNT)) == 0


@figure("q2-01-shutters", size=(FULL, 2.7), alt=ALT)
def shutters(c):
    for k, (case, sign, n) in enumerate(zip(CASES, SIGN, COUNT)):
        x = 1.6 * k
        col = "series1" if sign > 0 else "series2"
        if n:
            c.polygon([(x - 0.42, 0), (x - 0.42, 0.36 * n), (x + 0.42, 0.36 * n), (x + 0.42, 0)], fill=col + "!30",
                      color=col)
        c.label((x, 0.36 * n), rf"{'+' if sign > 0 else '-'}{n}" if n else "0", pos="above", color=col if n else "ink")
        edges = [-0.66]
        for m, name in zip((-0.36, 0.0, 0.36), "ABC"):
            if name in case:
                edges += [m - 0.07, m + 0.07]
                c.label((x + m, -0.75), name, pos="below", size="footnotesize", gap=2)
        edges.append(0.66)
        for lo, hi in zip(edges[::2], edges[1::2]):
            c.polygon([(x + lo, -0.7), (x + hi, -0.7), (x + hi, -0.55), (x + lo, -0.55)], fill="ink", color=None)
    c.segment((-0.8, 0), (12.0, 0), color="ink", width=style.AXIS)
    c.text((0, -0.75), "closed", pos="below", size="footnotesize", gap=3)
