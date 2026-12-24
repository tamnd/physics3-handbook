"""T1, Chapter 14, fig:stt-miller-kusch. The points of Miller and Kusch and the law of the beam.

data/T1/miller-kusch-1955/extract/points.csv: 82 points of potassium in the runs 57, 60 and 31, and 52 of thallium in
the runs 99 and 97, asserted. The solid curve is eq:stt-beam with its peak at 20. The dashed and the dotted curve have
v^3 and v^2 in place of v^4, with their peaks at the same place.
"""

from _t1_14b import beam, kusch

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = [(57, "series1", False), (60, "series2", False), (31, "series5", True)]
B = [(99, "series1", False), (97, "series2", False)]
assert [sum(len(kusch(r)) for r, *_ in s) for s in (A, B)] == [82, 52]

ALT = ("Two charts of the intensity from 0 to 20 against the speed over the speed at the peak, from 0 to 1.8. (a) "
       "Potassium: the points of runs 57 and 60 lie on a solid hill with its top at 1. The open points of run 31 "
       "lie a little to the right of it. (b) Thallium: the points of runs 99 and 97 lie on the same solid hill. In "
       "both charts a dashed and a dotted hill are wider, and the points miss them on both sides.")


@figure("t1-14-miller-kusch", size=(FULL, 2.9), panels=2, share=False, alt=ALT)
def miller_kusch(a, b):
    for c, runs, cap in ((a, A, "potassium"), (b, B, "thallium")):
        f = ph.Frame(c, (0, 1.9), (0, 21.5), box=(0, 0, 2.3, 2.1))
        f.axes(r"v/v_\mathrm{m}", "I", "", "", xticks=[0, 0.5, 1, 1.5], yticks=[0, 5, 10, 15, 20], over=(0.1, 0.12))
        f.curve(lambda y: beam(y, 2), 0, 1.9, color="muted", width=style.VECTOR, dash="dotted")
        f.curve(lambda y: beam(y, 3), 0, 1.9, color="muted", width=style.VECTOR, dash="dashed")
        f.curve(beam, 0, 1.9, color="ink", width=style.VECTOR)
        for k, (run, col, hollow) in enumerate(runs):
            for y, i in kusch(run):
                c.point(f(y, i), color=col, hollow=hollow, r=1.5)
            y = 20 - 2.1 * k
            c.point(f(0.07, y), color=col, hollow=hollow, r=1.5)
            c.text(f(0.07, y), "run %d" % run, pos="right", gap=4, color=col, size="footnotesize")
        c.label(f(1.7, beam(1.7, 2)), "v^2", pos="above right", gap=1, color="muted")
        c.caption = cap
