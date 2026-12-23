"""Q1, Chapter 9, fig:frh-tube. A sketch of a Franck-Hertz tube of today, not to scale: a heated cathode, a grid at
the distance L, and a collector plate just behind the grid, in a glass tube with a drop of mercury, inside an oven.
The source V_a makes the grid positive with respect to the cathode; the source V_r makes the collector a little
negative with respect to the grid. The meter in the line of the collector reads the current I. The dots in the tube
are mercury atoms.
"""

import random

from phb.figlib import FULL, figure, style

ALT = ("A sketch of a glass tube inside a dashed box labelled oven. At the left of the tube is a vertical plate with "
       "a zigzag heater behind it, labelled heated cathode. At the right are a dashed vertical line labelled grid and, "
       "just behind it, a solid plate labelled collector. A double arrow labelled L spans the distance from the "
       "cathode to the grid. Small dots, mercury atoms, fill the tube, and a drop labelled mercury lies at its bottom. "
       "Below the tube a source labelled V a joins the cathode and the grid, with its plus side towards the grid. A "
       "second source labelled V r joins the grid and the collector through a round meter labelled I, with its minus "
       "side towards the collector.")

RNG = random.Random(14)
ATOMS = [(RNG.uniform(1.3, 3.8), RNG.uniform(0.75, 2.25)) for _ in range(26)]


def cell(c, x, y, plus_right=True, label=""):
    """A source on a horizontal wire at (x, y): a long thin plate (plus) and a short thick plate (minus)."""
    xl, xs = (x + 0.06, x - 0.06) if plus_right else (x - 0.06, x + 0.06)
    c.segment((xl, y - 0.22), (xl, y + 0.22), color="ink", width=style.VECTOR)
    c.segment((xs, y - 0.12), (xs, y + 0.12), color="ink", width=2.2)
    c.label((x, y + 0.22), label, pos="above", size="footnotesize", gap=2)
    c.label((xl + (0.12 if plus_right else -0.12), y + 0.14), "+", size="footnotesize")


@figure("q1-09-tube", size=(FULL, 2.9), alt=ALT)
def tube(c):
    c.rounded_rect(0.1, -1.35, 6.3, 2.95, 0.15, color="muted", width=style.CTRL, dash="dashed")
    c.text((6.3, 2.95), "oven", pos="below left", size="footnotesize", gap=4)
    c.rounded_rect(0.5, 0.45, 5.0, 2.55, 0.35, color="ink", width=style.VECTOR)
    for x, y in ATOMS:
        c.point((x, y), color="accent", r=1.4)
    c.segment((1.0, 0.8), (1.0, 2.2), color="ink", width=2.4)
    c.path([(0.8, 0.85 + 0.1 * k) if k % 2 == 0 else (0.7, 0.85 + 0.1 * k) for k in range(14)], color="ink",
           width=style.CTRL)
    c.text((1.0, 2.55), "heated cathode", pos="above", size="footnotesize", gap=3)
    c.segment((4.0, 0.8), (4.0, 2.2), color="ink", width=style.VECTOR, dash="dashed")
    c.text((3.85, 2.55), "grid", pos="above", size="footnotesize", gap=3)
    c.segment((4.5, 0.8), (4.5, 2.2), color="ink", width=2.4)
    c.text((4.65, 2.55), "collector", pos="above", size="footnotesize", gap=3)
    c.path([(1.0, 2.35), (4.0, 2.35)], color="ink", width=style.CTRL, arrow="<->")
    c.label((2.5, 2.35), "L", pos="above", size="footnotesize", gap=1)
    c.polygon([(2.1, 0.45), (2.25, 0.58), (2.6, 0.62), (2.95, 0.58), (3.1, 0.45)], fill="muted", color="ink",
              width=style.CTRL)
    c.text((2.6, 0.45), "mercury", pos="below", size="footnotesize", gap=3)
    c.path([(1.0, 0.8), (1.0, -0.4), (2.35, -0.4)], color="ink", width=style.CTRL)
    c.path([(2.65, -0.4), (4.0, -0.4), (4.0, 0.8)], color="ink", width=style.CTRL)
    cell(c, 2.5, -0.4, True, r"V_\mathrm{a}")
    c.path([(4.0, -0.4), (4.0, -1.0), (4.65, -1.0)], color="ink", width=style.CTRL)
    c.path([(4.95, -1.0), (5.7, -1.0), (5.7, 0.08)], color="ink", width=style.CTRL)
    cell(c, 4.8, -1.0, False, r"V_\mathrm{r}")
    c.circle((5.7, 0.33), 0.25, color="ink", width=style.CTRL)
    c.label((5.7, 0.33), "I", size="footnotesize")
    c.path([(5.7, 0.58), (5.7, 1.5), (4.5, 1.5)], color="ink", width=style.CTRL)
