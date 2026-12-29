"""F6, Chapter 5, fig:mcm-balance. Detailed balance on three states.

The target is pi = (0.5, 0.3, 0.2), and from each state the proposal picks one of the other two with probability 1/2.
(a) The three states with the target probabilities, and on each arrow the flow pi_i P_ij from i to j in one step of the
Metropolis-Hastings kernel: 0.15 each way between 1 and 2, and 0.1 each way between 1 and 3 and between 2 and 3. (b) A
chain that starts in state 3: the probability of each state after n steps, from Step with the kernel, reaches the
target (dashed lines) to within 1e-4 in 10 steps.
"""
import numpy as np

from _f6_05 import P3, PI3

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FLOW = PI3[:, None] * P3
F = [np.array([0.0, 0.0, 1.0])]
for _ in range(10):
    F.append(F[-1] @ P3)
F = np.array(F)
assert np.allclose([FLOW[0, 1], FLOW[0, 2], FLOW[1, 2]], [0.15, 0.1, 0.1])
assert np.allclose(F[1], [0.5, 0.5, 0]) and abs(F[2, 1] - 0.23333) < 1e-5 and np.abs(F[10] - PI3).max() < 1e-4

ALT = ("Two parts. (a) Three circles in a triangle, labelled 1 with 0.5, 2 with 0.3 and 3 with 0.2. Each pair is "
       "joined by two arrows, one each way, with the same number on both: 0.15 between 1 and 2, 0.1 between 1 and 3,"
       " 0.1 between 2 and 3. (b) The probability of each state, from 0 to 1, against the number of steps from 0 to "
       "10. Three lines start at 0, 0 and 1, swing for a few steps and settle on dashed lines at 0.5, 0.3 and 0.2.")

POS = {0: np.array([0.3, 0.3]), 1: np.array([2.1, 0.3]), 2: np.array([1.2, 1.75])}
R = 0.27


def pair(c, i, j, text):
    p, q = POS[i], POS[j]
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]]) * 0.07
    c.arrow(p + u * (R + 0.04) + n, q - u * (R + 0.04) + n, width=style.CTRL)
    c.arrow(q - u * (R + 0.04) - n, p + u * (R + 0.04) - n, width=style.CTRL)
    c.text((p + q) / 2 + n * 3.2, text, pos="center", size="footnotesize")


@figure("f6-05-balance", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def balance(a, b):
    for k, p in POS.items():
        a.circle(p, R, color="ink", width=style.VECTOR)
        a.label(p + (0, 0.06), str(k + 1), pos="center")
        a.label(p - (0, 0.1), f"{PI3[k]:g}", pos="center", size="footnotesize", color="accent")
    pair(a, 0, 1, "0.15")
    pair(a, 1, 2, "0.1")
    pair(a, 2, 0, "0.1")
    a.caption = "the flows $\\pi_i P_{ij}$"
    g = ph.Frame(b, (0, 10), (0, 1), box=(0, 0, 2.3, 1.6))
    g.axes("n", "\\text{probability}", "", "", xticks=[0, 5, 10], yticks=[0, 0.5, 1], grid=False, over=0.1)
    for k, (color, dash) in enumerate((("accent", "solid"), ("ink", "solid"), ("ink", "dotted"))):
        b.segment(g(0, PI3[k]), g(10, PI3[k]), color="muted", width=style.GRID, dash="dashed")
        g.curve((np.arange(11), F[:, k]), color=color, width=style.VECTOR, dash=dash)
        for n in range(11):
            g.point(n, F[n, k], r=1.1, color=color)
        g.c.text(g(10, PI3[k]) + (0.08, 0), f"state {k + 1}", pos="right", size="footnotesize")
    b.caption = "from state 3"
