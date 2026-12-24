"""S15, Chapter 2, fig:wrk-exr-lab (exr:wrk-lab-sheet). SIMULATED readings (LAB_* of _s15_02c.py, the table of
sec:wrk-ramp-lab): the extra work W_board - W_lift against the height h of the mark, at the four heights. Dots for the
bare board (5.63 to 6.42 J), squares for the plastic sheet (2.23 to 2.58 J), each with an error bar of 0.18 J, the
share of a scatter of 0.15 N in one reading. No lines: the reader draws a level line through each set.
"""

from _s15_02c import LAB_EXTRA, LAB_EXTRA_ERR, LAB_H

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert [f"{e:.2f}" for e in LAB_EXTRA["board"]] == ["6.42", "5.95", "6.16", "5.63"]
assert [f"{e:.2f}" for e in LAB_EXTRA["sheet"]] == ["2.58", "2.23", "2.44", "2.39"]
assert f"{LAB_EXTRA_ERR:.2f}" == "0.18"

ALT = ("A graph of simulated readings: the extra work in joules, from 0 to 8, against the height h in metres, from 0 "
       "to 0.6. Four dots for the bare board, at heights from 0.2 to 0.5 metres, lie between about 5.6 and 6.4 "
       "joules. Four squares for the plastic sheet, at the same heights, lie between about 2.2 and 2.6 joules. Each "
       "point has a short error bar.")


def square(c, p, s=0.022, color="series2"):
    x, y = p
    c.path([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color=color, width=style.CTRL,
           closed=True, fill=color)


@figure("s15-02-exr-lab", size=(3.4, 2.1), aspect="auto", alt=ALT)
def lab(c):
    f = ph.Frame(c, (0, 0.6), (0, 8), box=(0, 0, 2.6, 1.6))
    f.axes("h", r"\text{extra work}", "m", "J", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], yticks=[0, 2, 4, 6, 8],
           over=(0.12, 0.1))
    err = [LAB_EXTRA_ERR] * len(LAB_H)
    f.errorbars(LAB_H, LAB_EXTRA["board"], yerr=err, color="series1", r=2.2)
    f.errorbars(LAB_H, LAB_EXTRA["sheet"], yerr=err, color="series2", r=0.4)
    for h, e in zip(LAB_H, LAB_EXTRA["sheet"], strict=True):
        square(c, f(h, e))
    c.text(f(0.35, 7.2), "bare board", pos="center", color="series1")
    c.text(f(0.35, 3.5), "plastic sheet", pos="center", color="series2")
