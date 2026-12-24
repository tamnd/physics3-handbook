"""S15, Chapter 2, fig:wrk-lab-plot (lab:wrk-ramp). SIMULATED readings (LAB_* of _s15_02a.py). The work to drag the
bag up the board, F L, against the work to lift it to the same height, F_lift h, at four heights: dots for the bare
board, squares for the plastic sheet, and a dashed line of equal works. The board points lie 5.6 to 6.4 J above the
line (mean 6.04 J), the sheet points 2.2 to 2.6 J above it (mean 2.41 J).
"""

from _s15_02a import LAB_EXTRA, LAB_WBOARD, LAB_WLIFT

from phb.figlib import figure, style
from phb.figlib import physics as ph


assert [f"{w:.2f}" for w in LAB_WLIFT] == ["3.54", "5.33", "7.04", "8.89"]
assert [f"{w:.2f}" for w in LAB_WBOARD["board"]] == ["9.96", "11.28", "13.20", "14.52"]
assert [f"{w:.2f}" for w in LAB_WBOARD["sheet"]] == ["6.12", "7.56", "9.48", "11.28"]
assert f"{sum(LAB_EXTRA['board']) / 4:.2f}" == "6.04" and f"{sum(LAB_EXTRA['sheet']) / 4:.2f}" == "2.41"

ALT = ("A graph of simulated readings. The work up the board in joules, from 0 to 16, against the work to lift in "
       "joules, from 0 to 10. A dashed line through the origin marks equal works. Four dots for the bare board rise "
       "from about 10 to 14.5 joules, about 6 joules above the dashed line. Four squares for the plastic sheet rise "
       "from about 6 to 11 joules, about 2.4 joules above the dashed line.")


def square(c, p, s=0.055, color="series2"):
    x, y = p
    c.path([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color=color, width=style.CTRL,
           closed=True, fill=color)


@figure("s15-02-lab-plot", size=(4.8, 2.6), alt=ALT)
def lab_plot(c):
    f = ph.Frame(c, (0, 10), (0, 16), box=(0, 0, 6.0, 3.6))
    f.axes(r"W_\text{lift}", r"W_\text{board}", "J", "J", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 4, 8, 12, 16],
           over=(0.25, 0.25))
    c.path([f(0, 0), f(10, 10)], color="muted", width=style.CTRL, dash="dashed")
    c.text(f(7.5, 7.5), "equal works", pos="below right", color="muted")
    for x, y in zip(LAB_WLIFT, LAB_WBOARD["board"], strict=True):
        f.point(x, y, color="series1", r=2.2)
    for x, y in zip(LAB_WLIFT, LAB_WBOARD["sheet"], strict=True):
        square(c, f(x, y))
    c.text(f(2.9, 9.96), "bare board", pos="left", color="series1")
    c.text(f(9.25, 11.28), "plastic sheet", pos="right", color="series2")
