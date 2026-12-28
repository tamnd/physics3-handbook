"""B1, Chapter 12, fig:saf-landing, Section 4 (falls). The jump of ex:saf-jump: 70 kg, the centre of mass falls 1.0 m
before the touch, then stops in 0.10 m (stiff legs) or 0.40 m (bent knees) under a constant floor force. By
eq:saf-landing the force is mg (1 + h / s), 11 and 3.5 times the weight, for T = 2 s / v, 45 ms and 181 ms. The
shaded areas above the weight, (F / mg - 1) T = v / g, are equal."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import G

H = 1.0
V = math.sqrt(2 * G * H)
STOPS = [(0.10, "stiff legs"), (0.40, "bent knees")]
PARTS = [(1 + H / s, 2 * s / V * 1000, name) for s, name in STOPS]
assert [round(n, 1) for n, _, _ in PARTS] == [11.0, 3.5]
assert round(PARTS[0][1]) == 45 and round(PARTS[1][1]) == 181
assert abs((PARTS[0][0] - 1) * PARTS[0][1] - (PARTS[1][0] - 1) * PARTS[1][1]) < 1e-9

ALT = ("Two graphs of the force of the floor in units of the weight, 0 to 12, against the time in "
       "milliseconds, 0 to 300. A dashed horizontal line at 1 marks the weight in both; it is labelled "
       "weight on the left. Left, stiff legs: the force jumps to 11 and stays there for 45 ms, then drops to "
       "zero; the part of the rectangle above the weight is shaded. Right, bent knees: the force jumps to "
       "3.5 and stays there for 181 ms, then drops to zero; the part above the weight is shaded.")


def panel(c, n, t, caption, label, weight):
    ph.plot_frame(c, 0, 300, 0, 12, x="t", y="F/mg", xunit="ms", xticks=[0, 100, 200, 300],
                  yticks=[0, 3, 6, 9, 12], grid=False)
    c.region([(0, 1), (0, n), (t, n), (t, 1)], color="accent", k=0.7)
    c.path([(0, 0), (0, n), (t, n), (t, 0)], color="accent", width=1.2)
    c.segment((0, 1), (300, 1), color="muted", width=0.6, dash="dashed")
    if weight:
        c.text((298, 1), "weight", pos="above left", halo=True)
    c.text((t + 4, n), label, pos="right", halo=True)
    c.caption = caption


@figure("b1-12-landing", size=(4.7, 2.1), panels=2, cols=2, share=False, aspect="auto", alt=ALT)
def landing(a, b):
    (n1, t1, c1), (n2, t2, c2) = PARTS
    panel(a, n1, t1, c1, "45 ms", True)
    panel(b, n2, t2, c2, "181 ms", False)
