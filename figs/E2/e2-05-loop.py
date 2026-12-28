"""E2, Chapter 5, fig:opa-loop. (a) The non-inverting amplifier of fig:opa-predict: the divider of R_f and R_g feeds
the fraction beta_f = R_g / (R_f + R_g) of the output back to the inverting input. (b) The same circuit as a loop: the
op-amp amplifies v_in - beta_f v_out by A_0, and the divider takes beta_f of the output back round (eq:opa-loop).
"""

from _e2_01 import ground, terminal
from _e2_05 import PART, opamp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two drawings. The first is a circuit. The input, v in, goes to the plus input of an op-amp. The output, v out, "
       "leaves on the right. From the output a resistor R f runs back to the left, under the op-amp, to a point that "
       "joins the minus input; from that point a resistor R g goes down to the ground. The second drawing is the same "
       "circuit as a loop. An arrow v in enters a circle with a plus sign, where the fed-back voltage is taken away. "
       "The difference goes into a box A zero, whose output is v out. From v out a path goes down and back to the left "
       "through a box beta f, and returns into the circle with a minus sign, carrying beta f times v out.")


@figure("e2-05-loop", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.1), alt=ALT)
def loop(a, b):
    p = opamp(a, (0.9, 1.1), minus_top=False)
    terminal(a, (0.25, p["+"][1]), r"v_\mathrm{in}", pos="left")
    ph.wire(a, [(0.25, p["+"][1]), p["+"]])
    xj, yj = 0.55, 0.35
    ph.wire(a, [p["-"], (xj, p["-"][1]), (xj, yj)])
    ph.junction(a, (xj, yj))
    ph.wire(a, [(xj, yj), (0.8, yj)])
    ph.resistor(a, (0.8, yj), (1.7, yj), r"R_\mathrm{f}", size=0.55, side=-1)
    xo = 1.95
    ph.wire(a, [(1.7, yj), (xo, yj), (xo, 1.1)])
    ph.wire(a, [p["out"], (2.3, 1.1)])
    ph.junction(a, (xo, 1.1))
    terminal(a, (2.3, 1.1), r"v_\mathrm{out}", pos="right")
    ph.resistor(a, (xj, yj), (xj, -0.3), r"R_\mathrm{g}", size=0.45, side=-1)
    ground(a, (xj, -0.3))
    a.label((xj + 0.05, 0.62), r"v_-", pos="right", size="footnotesize", color="accent")
    a.caption = "the circuit"
    # the loop: a node that subtracts, the gain A_0, and the divider beta_f
    s, y = (0.55, 1.1), 1.1
    b.circle(s, 0.13, color="ink", width=PART)
    b.arrow((0.0, y), (s[0] - 0.13, y), width=style.VECTOR)
    b.label((0.05, y), r"v_\mathrm{in}", pos="above", size="footnotesize")
    b.label((s[0] - 0.2, y + 0.13), "+", pos="center", size="footnotesize")
    b.label((s[0] - 0.13, 0.85), "-", pos="center", size="footnotesize")
    b.path([(1.05, 0.85), (1.65, 0.85), (1.65, 1.35), (1.05, 1.35)], color="ink", width=PART, closed=True)
    b.label((1.35, 1.1), "A_0", pos="center")
    b.arrow((s[0] + 0.13, y), (1.05, y), width=style.VECTOR)
    b.label((0.86, y + 0.12), r"v_+ - v_-", pos="above", size="footnotesize")
    ph.wire(b, [(1.65, y), (2.05, y)])
    b.arrow((2.05, y), (2.45, y), width=style.VECTOR)
    ph.junction(b, (2.05, y))
    b.label((2.45, y), r"v_\mathrm{out}", pos="right", size="footnotesize")
    b.path([(1.05, 0.05), (1.65, 0.05), (1.65, 0.55), (1.05, 0.55)], color="ink", width=PART, closed=True)
    b.label((1.35, 0.3), r"\beta_\mathrm{f}", pos="center")
    b.path([(2.05, y), (2.05, 0.3), (1.65, 0.3)], color="ink", width=style.VECTOR, arrow="->")
    b.path([(1.05, 0.3), (s[0], 0.3), (s[0], y - 0.13)], color="ink", width=style.VECTOR, arrow="->")
    b.label((0.8, 0.3), r"\beta_\mathrm{f}v_\mathrm{out}", pos="below", size="footnotesize")
    b.caption = "the loop"
