"""F5, Chapter 1, fig:gop-table-test. The four cases of TestLandTable, each error as a fraction of its tolerance.

For each case (name, h, dt) of the table, the error of Land against FallTime divided by the tolerance dt
(_f5_01): 0.500007, 0.500002, 0.500004 and 0.500962. The dashed line at 1 is where a case would fail.
"""

from _f5_01 import CASE_FRAC, CASES

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

LABELS = ["table, 0.8 m, 1 ms", "window, 5 m, 10 ms", "tower, 56 m, 10 ms", "long step, 20 m, 0.1 s"]
assert [c[0] for c in CASES] == ["table", "window", "tower", "long step"]

ALT = ("A bar chart with four vertical bars over the labels: table, 0.8 m, 1 ms; window, 5 m, 10 ms; tower, 56 m, "
       "10 ms; long step, 20 m, 0.1 s. Each bar reaches half way up, to 0.500 or 0.501, marked above it. A dashed "
       "horizontal line at 1 is labelled fails above.")


@figure("f5-01-table-test", size=(FULL, 2.2), aspect="auto", alt=ALT)
def table_test(c):
    f = ph.Frame(c, (0, 4), (0, 1.25), box=(0, 0, 5.0, 1.6))
    f.axes("", "|e|/\\Delta t", "", "", xticks=[], yticks=[0, 0.5, 1], grid=False)
    c.segment(f(0, 1), f(4, 1), color="ink", width=style.CONSTR, dash="dashed")
    c.text(f(4, 1), "fails above", pos="above left")
    for k, (frac, lab) in enumerate(zip(CASE_FRAC, LABELS)):
        x0, x1 = k + 0.3, k + 0.7
        c.polygon([f(x0, 0), f(x1, 0), f(x1, frac), f(x0, frac)], fill=tint("accent", 0.75), color="ink",
                  width=style.VECTOR)
        c.label(f(k + 0.5, frac), f"{frac:.3f}", pos="above")
        c.text(f(k + 0.5, 0), lab, pos="below")
