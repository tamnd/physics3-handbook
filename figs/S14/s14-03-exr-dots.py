"""S14, Chapter 3, fig:acc-exr-dots. Four motion diagrams for exr:acc-motion-diagrams (made up).

Each row shows the places of one object on a line at 0, 1, 2, 3 and 4 s, with the time written over each dot. The
axis x points right. A: x = 0.5 + 0.25 t^2 (v > 0, a > 0). B: x = 0.5 + 2 t - 0.25 t^2 (v > 0, a < 0, at rest at
4 s). C: x = 5 - 0.25 t^2 (v < 0, a < 0). D: x = 5 - 2 t + 0.25 t^2 (v < 0, a > 0, at rest at 4 s).
"""

from phb.figlib import figure, style

TS = [0, 1, 2, 3, 4]
ROWS = {
    "A": lambda t: 0.5 + 0.25 * t * t,
    "B": lambda t: 0.5 + 2 * t - 0.25 * t * t,
    "C": lambda t: 5 - 0.25 * t * t,
    "D": lambda t: 5 - 2 * t + 0.25 * t * t,
}
assert [ROWS["B"](t) for t in TS] == [0.5, 2.25, 3.5, 4.25, 4.5]
assert [ROWS["D"](t) for t in TS] == [5.0, 3.25, 2.0, 1.25, 1.0]
K = 0.72

ALT = ("Four rows of five dots, marked A, B, C and D, with an axis x that points right under them. Over each dot is "
       "its time, 0 to 4. Row A: the dots go to the right from 0 to 4 and the gaps between them grow. Row B: the "
       "dots go to the right and the gaps shrink. Row C: the dots go to the left from 0 to 4 and the gaps grow. "
       "Row D: the dots go to the left and the gaps shrink.")


@figure("s14-03-exr-dots", size=(4.6, 2.3), alt=ALT)
def dots(c):
    for i, (name, f) in enumerate(ROWS.items()):
        y = -0.55 * i
        c.path([(0.2, y), (5.3 * K, y)], color="light", width=style.GRID)
        c.text((0.0, y), name, pos="left")
        for t in TS:
            c.point((K * f(t), y), r=2.4, color="accent")
            c.label((K * f(t), y), str(t), pos="above", size="footnotesize", tick=True, gap=3)
    y = -2.05
    c.path([(0.2, y), (5.4 * K, y)], color="ink", width=style.AXIS, arrow="->")
    c.label((5.4 * K, y), "x", pos="right", gap=2)
