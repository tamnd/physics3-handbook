"""M1, Chapter 4, fig:normal-adjusts. The normal force takes the value that the motion needs.

A book of mass 1.0 kg (weight 9.81 N) rests on a table in three cases: alone, pressed down by a hand with 5.0 N, and
pulled up by a string with 5.0 N. The book stays at rest each time, so F_N = 9.81 N, 14.81 N and 4.81 N. The arrows
are drawn to scale, 0.12 units of the drawing for each newton.
"""

from _m1_04 import NORMAL, PUSH, TENSION, WEIGHT, block, force, ground

from phb.figlib import FULL, figure, tint

S = 0.12
W = 9.81
CASES = [("alone", 0.0), ("pressed", 5.0), ("pulled", -5.0)]
assert [round(W + p, 2) for _, p in CASES] == [9.81, 14.81, 4.81]

ALT = ("Three panels, each with a book on a table and the forces on it drawn to scale. Left: the book alone, the "
       "weight of 9.81 newtons down and the normal force of 9.81 newtons up. Middle: a hand presses down with 5 "
       "newtons; the normal force grows to 14.81 newtons. Right: a string pulls up with 5 newtons; the normal force "
       "falls to 4.81 newtons.")


@figure("m1-04-normal-adjusts", size=(FULL, 2.4), panels=3, alt=ALT)
def normal_adjusts(*cs):
    for c, (name, push) in zip(cs, CASES):
        ground(c, -1.4, 1.4, 0)
        block(c, (0, 0.3), 1.0, 0.6, fill=tint("series1", 0.8))
        force(c, (-0.18, 0.3), (0, -S * W), "\\mathbf{F}_g", color=WEIGHT, pos="left")
        force(c, (0.18, 0.3), (0, S * (W + push)), "\\mathbf{F}_N", color=NORMAL, pos="right")
        if push > 0:
            force(c, (-0.3, 0.6 + S * push), (0, -S * push), "\\mathbf{F}_\\text{hand}", color=PUSH, pos="left",
                  at=0.0)
        elif push < 0:
            c.segment((-0.3, 0.6), (-0.3, 1.6), color="muted", width=0.5)
            force(c, (-0.3, 0.6), (0, -S * push), "\\mathbf{F}_T", color=TENSION, pos="left")
        c.label((0, -1.5), f"F_N = {W + push:.2f}\\,\\mathrm{{N}}", pos="center", size="footnotesize")
