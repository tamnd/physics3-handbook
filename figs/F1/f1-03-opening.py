"""F1, Chapter 3, fig:dim-opening. The typical stopping distances of a car at 30 mph and at 70 mph from the Highway
Code (data/S14/highway-code-stopping), drawn as two bars to one scale in metres: the thinking distance in grey and the
braking distance in the accent, with a car at the start of each bar.
"""

from phb.figlib import FULL, figure, style, tint

from _f1_03 import ROWS

SCALE = 0.045                 # inches per metre
X0 = 0.75
ROW = {r[0]: r for r in ROWS}
assert ROW[30][1:4] == (9, 14, 23) and ROW[70][1:4] == (21, 75, 96)

ALT = ("Two horizontal bars on one scale of metres from 0 to 100. The upper bar, marked 30 mph, has a grey part of "
       "9 m marked thinking and an accent part of 14 m marked braking, 23 m in all. The lower bar, marked 70 mph, has "
       "a grey part of 21 m and an accent part of 75 m, 96 m in all. A small car stands at the left end of each bar.")


def car(c, x, y):
    """A small car seen from the side, its front at x, its wheels on the line y."""
    body = [(x - 0.42, y + 0.05), (x, y + 0.05), (x, y + 0.13), (x - 0.08, y + 0.15), (x - 0.13, y + 0.24),
            (x - 0.32, y + 0.24), (x - 0.38, y + 0.15), (x - 0.42, y + 0.14)]
    c.path(body, color="ink", width=0.7, closed=True, fill="white")
    for wx in (x - 0.32, x - 0.1):
        c.circle((wx, y + 0.05), 0.045, color="ink", width=0.7, fill="white")


@figure("f1-03-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    for y, mph in ((1.05, 30), (0.35, 70)):
        _, t, b, d, _ = ROW[mph]
        h = 0.2
        xt, xb = X0 + t * SCALE, X0 + d * SCALE
        c.path([(X0, y), (xt, y), (xt, y + h), (X0, y + h)], color="ink", width=0.5, closed=True,
               fill=tint("ink", 0.8))
        c.path([(xt, y), (xb, y), (xb, y + h), (xt, y + h)], color="accent", width=0.5, closed=True,
               fill=tint("accent", 0.7))
        car(c, X0 - 0.02, y + 0.0)
        c.text((X0 - 0.5, y + h / 2), f"{mph} mph", pos="left")
        c.text(((X0 + xt) / 2, y + h), f"{t:.0f} m", pos="above", gap=2)
        c.text(((xt + xb) / 2, y + h), f"{b:.0f} m", pos="above", gap=2, color="accent")
        c.text((xb, y + h / 2), f"{d:.0f} m in all", pos="right", gap=4)
    c.text((X0 + 4.5 * SCALE, 1.55), "thinking", pos="above", gap=2)
    c.text((X0 + 16 * SCALE, 1.55), "braking", pos="above", gap=2, color="accent")
    c.path([(X0, 0.0), (X0 + 100 * SCALE + 0.1, 0.0)], color="ink", width=style.AXIS, arrow="->")
    for m in range(0, 101, 20):
        c.tick((X0 + m * SCALE, 0.0), (0, 1))
        c.label((X0 + m * SCALE, 0.0), str(m), pos="below", gap=2.6, tick=True)
    c.text((X0 + 100 * SCALE + 0.12, 0.0), "m", pos="right")
