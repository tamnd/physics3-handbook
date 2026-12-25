"""Q2, Chapter 1, fig:wfn-ex-unequal. Two amplitudes of the lengths 3 and 1: the circle of all directions of the second
arrow, and the case of a right angle, where the square of the sum is 10 (asserted).
"""

from phb.figlib import WIDE, figure, style

ALT = ("Two panels. In panel a an arrow of the length 3 points to the right, and a short arrow of the length 1 "
       "starts at its tip. A dashed circle of the radius 1 around this tip shows where the short arrow can end. In "
       "panel b the short arrow stands at a right angle on the tip of the long one, and a thick arrow from the start"
       " to its end is the sum.")
assert 3 ** 2 + 1 ** 2 == 10


@figure("q2-01-ex-unequal", size=(WIDE, 1.6), panels=2, share=True, alt=ALT)
def ex_unequal(a, b):
    a.circle((3, 0), 1.0, color="muted", width=style.CTRL, dash="dashed")
    a.arrow((0, 0), (3, 0), color="series1", width=1.0)
    a.arrow((3, 0), (3.643, 0.766), color="series2", width=1.0)
    a.label((1.4, 0), r"\Psi_1", pos="above", color="series1")
    a.label((3.3, 0.38), r"\Psi_2", pos="above left", color="series2", gap=1)
    b.view(-0.1, 4.0, -1.0, 1.1)
    b.arrow((0, 0), (3, 0), color="series1", width=1.0)
    b.arrow((3, 0), (3, 1), color="series2", width=1.0)
    b.arrow((0, 0), (3, 1), color="ink", width=1.8)
    b.label((1.5, 0), r"\Psi_1", pos="below", color="series1")
    b.label((3, 0.5), r"\Psi_2", pos="right", color="series2")
    b.label((1.4, 0.47), r"\Psi_1 + \Psi_2", pos="above left", gap=2)
