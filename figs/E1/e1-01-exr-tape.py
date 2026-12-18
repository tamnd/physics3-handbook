"""E1, Chapter 1, fig:chg-exr-tape. The tape problem: a strip X repels the T strip; what does it do near B and near a
finger? Three strips hang from a shelf: T and X bend away from each other; question marks between X and B, and
between X and a finger. T and B have the colours of fig:chg-tape-test; X is grey, since its sign is the question.
"""

from _e1_01 import strip

from phb.figlib import figure, style

ALT = ("Three strips of tape hang from a shelf: T, X and B. T and X bend away from each other. Question marks are "
       "drawn between X and B, and between X and a finger.")


@figure("e1-01-exr-tape", size=(3.6, 2.2), alt=ALT)
def exr_tape(c):
    c.segment((-0.6, 0), (6.4, 0), color="ink", width=style.CURVE)
    for i in range(28):
        x = -0.5 + i * 0.25
        c.segment((x, 0), (x + 0.16, 0.16), color="muted", width=style.CONSTR)
    strip(c, (0.6, 0), (0.0, -3.0), color="series2")
    strip(c, (1.6, 0), (2.2, -3.0), color="muted")    # X: its sign is the question
    strip(c, (5.0, 0), (5.0, -3.0), color="series4")
    for p, name in (((0.0, -3.0), "T"), ((2.2, -3.0), "X"), ((5.0, -3.0), "B")):
        c.text(p, name, pos="below", size="small")
    c.text((3.6, -1.6), "?", pos="center", size="large")
    # a finger from the right, below the shelf
    c.rounded_rect(3.0, -3.95, 5.6, -3.45, 0.25, color="ink", width=style.CTRL, fill="light")
    c.text((5.6, -3.7), "finger", pos="right", size="footnotesize")
    c.text((2.7, -3.7), "?", pos="center", size="large")
