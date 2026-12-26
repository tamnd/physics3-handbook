"""Q2, Chapter 1, fig:wfn-ex-marks. Four marks on a line with the current at each, of exr:wfn-marks."""

from phb.figlib import WIDE, figure, style

ALT = ("A line with four upright marks A, B, C and D at equal distances. An arrow at each mark shows the "
       "current: at A to the right, 0.030, at B to the right, 0.050, at C to the right, 0.010, and at D to the "
       "left, minus 0.010.")
MARKS = [("A", "0.030"), ("B", "0.050"), ("C", "0.010"), ("D", "-0.010")]


@figure("q2-01-ex-marks", size=(WIDE, 1.2), alt=ALT)
def ex_marks(c):
    c.arrow((-0.8, 0), (9.4, 0), color="ink", width=style.AXIS)
    c.label((9.4, 0), "x", pos="right")
    for k, (name, j) in enumerate(MARKS):
        x = 2.7 * k + 0.2
        c.segment((x, -0.12), (x, 0.95), color="muted", dash="dashed", width=style.CTRL)
        c.label((x, -0.12), name, pos="below", gap=3)
        c.arrow((x, 0.62), (x + 34 * float(j), 0.62), color="series2")
        c.label((x + (0 if float(j) > 0 else -0.1), 0.95), j, pos="above", size="footnotesize", gap=3)
