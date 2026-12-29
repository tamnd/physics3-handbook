"""E2, Chapter 6, fig:fbk-block. Any loop as two blocks and a node: the input x_in less the fed-back beta_f x_out is
the error e (eq:fbk-error), the forward block multiplies it by A, and the feedback block takes the fraction beta_f of
the output back round. Once round the loop a signal is multiplied by L = A beta_f (eq:fbk-loop).
"""

from _e2_05 import PART

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A loop drawn as two boxes and a circle. An arrow x in enters a circle from the left with a plus sign. What "
       "leaves the circle on the right is marked e, the error, and goes into a box A, the forward block, whose output "
       "is x out on the right. From x out a path goes down and back to the left through a box beta f, the feedback "
       "block, and returns up into the circle with a minus sign, carrying beta f times x out. Inside the loop is "
       "written L equals A times beta f.")


@figure("e2-06-block", size=(WIDE, 1.6), alt=ALT)
def block(c):
    s, y, r = (0.6, 1.1), 1.1, 0.13
    c.circle(s, r, color="ink", width=PART)
    c.arrow((0.0, y), (s[0] - r, y), width=style.VECTOR)
    c.label((0.05, y), r"x_\mathrm{in}", pos="above", size="footnotesize")
    c.label((s[0] - 0.2, y + 0.13), "+", pos="center", size="footnotesize")
    c.label((s[0] - 0.13, 0.85), "-", pos="center", size="footnotesize")
    c.path([(1.3, 0.85), (1.9, 0.85), (1.9, 1.35), (1.3, 1.35)], color="ink", width=PART, closed=True)
    c.label((1.6, 1.1), "A", pos="center")
    c.text((1.6, 1.42), "forward block", pos="above", size="footnotesize", color="muted")
    c.arrow((s[0] + r, y), (1.3, y), width=style.VECTOR)
    c.label((0.97, y), "e", pos="above", size="footnotesize", gap=3)
    ph.wire(c, [(1.9, y), (2.35, y)])
    c.arrow((2.35, y), (2.8, y), width=style.VECTOR)
    ph.junction(c, (2.35, y))
    c.label((2.8, y), r"x_\mathrm{out}", pos="right", size="footnotesize")
    c.path([(1.3, 0.05), (1.9, 0.05), (1.9, 0.55), (1.3, 0.55)], color="ink", width=PART, closed=True)
    c.label((1.6, 0.3), r"\beta_\mathrm{f}", pos="center")
    c.text((1.6, -0.02), "feedback block", pos="below", size="footnotesize", color="muted")
    c.path([(2.35, y), (2.35, 0.3), (1.9, 0.3)], color="ink", width=style.VECTOR, arrow="->")
    c.path([(1.3, 0.3), (s[0], 0.3), (s[0], y - r)], color="ink", width=style.VECTOR, arrow="->")
    c.label((0.95, 0.3), r"\beta_\mathrm{f}x_\mathrm{out}", pos="below", size="footnotesize")
    c.label((1.6, 0.7), r"L = A\beta_\mathrm{f}", pos="center", size="footnotesize", color="accent")
