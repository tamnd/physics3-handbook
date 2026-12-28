"""R1, Chapter 5, fig:std-ftl. Two signals faster than light, in years and light years.

The ship leaves the Earth at 0.6c (gamma = 1.25), along x = 0.6 ct. At ct = 5 the Earth sends a signal that arrives at
once in its frame, along the line ct = 5; it reaches the ship at S = (3, 5), where the clock of the ship reads
5/1.25 = 4. The ship answers with a signal that arrives at once in its frame, along its line of one time
ct - 0.6 x = 5 - 1.8 = 3.2. The answer reaches the Earth at A = (0, 3.2), 1.8 years before the first signal left.
"""

from _r1_05 import axes_st, ticks_st

from phb.figlib import FULL, figure, style

B = 0.6
T_SEND = 5.0
S = (B * T_SEND, T_SEND)
T_BACK = S[1] - B * S[0]
assert S == (3.0, 5.0) and abs(T_BACK - 3.2) < 1e-12 and abs(T_SEND / 1.25 - 4) < 1e-12

ALT = ("A spacetime diagram of the Earth, with x across from 0 to 4 light years and c t up from 0 to 6 years. The "
       "world line of the ship leaves the origin and leans to the right. A horizontal line at c t equal to 5, "
       "labelled signal of the Earth, runs from the c t axis to the world line of the ship at a dot at x equal to 3. "
       "From there a line labelled answer of the ship slopes down to the left and meets the c t axis at a dot at "
       "3.2 years, below the start of the first signal.")


@figure("r1-05-ftl", size=(0.8 * FULL, 3.0), alt=ALT)
def ftl(c):
    c.view(-1.0, 6.6, -0.8, 6.9)
    axes_st(c, -0.5, 4.2, -0.5, 6.3)
    ticks_st(c, xs=(1, 2, 3, 4), ys=(1, 2, 3, 4, 5, 6))
    c.path([(0.0, 0.0), (B * 6.3, 6.3)], color="accent", width=style.CURVE)
    c.text((B * 6.3, 6.3), "ship", pos="right", color="accent", gap=4)
    c.path([(0.0, T_SEND), S], color="ink", width=style.VECTOR, arrow="->")
    c.path([S, (0.0, T_BACK)], color="accent", width=style.VECTOR, arrow="->")
    c.point((0.0, T_SEND), color="ink", r=2.2)
    c.point(S, color="ink", r=2.2)
    c.point((0.0, T_BACK), color="accent", r=2.2)
    c.label((0.0, T_BACK), "3.2", pos="below right", color="accent", gap=3)
    c.text((1.5, T_SEND), "signal of the Earth", pos="above", gap=3)
    c.text((S[0], 0.5 * (S[1] + T_BACK)), "answer of the ship", pos="right", color="accent", gap=6)
