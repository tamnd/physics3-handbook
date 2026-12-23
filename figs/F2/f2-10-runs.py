"""F2, Chapter 10, fig:gof-runs. The signs of the residuals of the two sets of the opening (sec:gof-residual-patterns).

Each row draws one mark per load in OP_M: a plus for a positive residual and a minus for a negative one, as short
strokes; the mark of a residual within 0.01 mm of zero is drawn at about half size. A box outlines each run of
equal signs. (a) The spring, OP_SIGNS1. (b) The rubber cord, OP_SIGNS2. The asserts check the numbers of the caption.
"""

from _f2_10 import OP_F1, OP_F2, OP_M, OP_NMINUS2, OP_NPLUS2, OP_RUNS1, OP_RUNS2, OP_SIGNS1, OP_SIGNS2, runs

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert OP_SIGNS1 == [-1, 1, 1, 1, -1, -1, 1, 1, 1, -1] and OP_SIGNS2 == [-1, 1, 1, 1, 1, 1, 1, 1, -1, -1]
assert (OP_RUNS1, OP_SIGNS1.count(1), OP_SIGNS1.count(-1)) == (5, 6, 4)
assert (OP_RUNS2, OP_NPLUS2, OP_NMINUS2) == (3, 7, 3) and runs(OP_SIGNS2) == 3
assert f"{OP_F1.res[8]:+.3f}" == "+0.003" and [k for k, d in enumerate(OP_F1.res) if abs(d) < 0.01] == [8]
assert all(abs(d) > 0.2 for d in OP_F2.res)


def blocks(signs):
    """The runs as pairs (first, last) of indices."""
    out, k = [], 0
    for i in range(1, len(signs) + 1):
        if i == len(signs) or signs[i] != signs[k]:
            out.append((k, i - 1))
            k = i
    return out


assert blocks(OP_SIGNS1) == [(0, 0), (1, 3), (4, 5), (6, 8), (9, 9)] and blocks(OP_SIGNS2) == [(0, 0), (1, 7), (8, 9)]

ALT = ("Two rows, each a line of ten marks, plus or minus, against the load m in kg from 0 to 0.55, at m = 0.05 to "
       "0.50 kg, with a box around each run of equal marks. (a) The spring: minus, plus, plus, plus, minus, minus, "
       "plus, plus, plus, minus, in five boxes, labelled 5 runs and n+ = 6, n- = 4; the ninth mark, a plus, is about "
       "half the size of the others. (b) The cord: minus, then seven plus, then two minus, in three boxes, labelled 3 "
       "runs and n+ = 7, n- = 3.")

S = 0.075       # half the length of a stroke of a mark, in units of the drawing
G = 0.018       # kg, the gap between the box of a run and the half-way point to the next load


def row(c, signs, res, nruns):
    f = ph.Frame(c, (0, 0.55), (-1, 1), box=(0, 0, 4.0, 0.7))
    c.segment(f(0, -1), f(0.55, -1), color="ink", width=style.AXIS)
    for t in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
        c.tick(f(t, -1), (0, 1))
        c.label(f(t, -1), f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(0.55, -1), r"m\;(\mathrm{kg})", pos="right", gap=4)
    for m, s, d in zip(OP_M, signs, res):
        p, h = f(m, 0.15), (S if abs(d) >= 0.01 else 0.55 * S)
        col = "accent" if s > 0 else "ink"
        c.segment(p + (-h, 0), p + (h, 0), color=col, width=style.CURVE)
        if s > 0:
            c.segment(p + (0, -h), p + (0, h), color=col, width=style.CURVE)
    for i, j in blocks(signs):
        x0, x1 = OP_M[i] - 0.025 + G / 2, OP_M[j] + 0.025 - G / 2
        c.polygon([f(x0, -0.55), f(x1, -0.55), f(x1, 0.85), f(x0, 0.85)], color="muted", width=style.CTRL)
    c.label(f(0.555, 0.7), rf"{nruns}\ \text{{runs}}", pos="right", gap=4)
    c.label(f(0.555, 0.0), rf"n_+ = {signs.count(1)},\ n_- = {signs.count(-1)}", pos="right", gap=4)


@figure("f2-10-runs", size=(5.3, 3.0), panels=2, cols=1, share=True, alt=ALT)
def runs_fig(a, b):
    row(a, OP_SIGNS1, OP_F1.res, OP_RUNS1)
    row(b, OP_SIGNS2, OP_F2.res, OP_RUNS2)
