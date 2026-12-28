"""Q2, Chapter 2, fig:sst-gallery. The three lowest states of an electron in four wells, by _q2_02.level: a box of 1 nm;
the spring 8 x^2; a box of 1 nm with a step of 2 eV at 0.5 nm; a wall at 0 with the slope 3.2 eV/nm.
"""

import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import grid, level  # noqa: E402

ALT = ("Four panels, each with a potential and three waves at the heights of their energies, with one, two and three "
       "bumps. Panel a: straight walls, and the levels move apart upwards. Panel b: a round valley, with levels at "
       "equal distances. Panel c: straight walls and a floor that is higher in the right half. The lowest wave "
       "stands almost wholly over the low left half. Panel d: a wall on the left and a straight slope on the right. "
       "The waves reach farther to the right as the energy grows, and their last bump is the highest.")
WELLS = [
    ("hard walls", lambda x: 0.0, (0, 1), 0.33, 4.4),
    ("a spring", lambda x: 8 * x * x, (-1.1, 1.1), 0.33, 4.4),
    ("a step", lambda x: 2.0 if x > 0.5 else 0.0, (0, 1), 0.33, 5.4),
    ("a slope", lambda x: 3.2 * x, (0, 2.2), 0.33, 5.0),
]
STATES = [[level(u, n, grid(*r, 1000)) for n in (1, 2, 3)] for _, u, r, _, _ in WELLS]
assert [[f"{e:.2f}" for e, _ in s] for s in STATES] == [["0.38", "1.50", "3.38"], ["0.55", "1.66", "2.76"],
                                                       ["0.89", "2.79", "4.35"], ["1.71", "2.99", "4.03"]]


@figure("q2-02-gallery", size=(FULL, 2.0), panels=4, share=True, alt=ALT)
def gallery(*panels):
    for c, (name, u, (a, b), amp, top), states in zip(panels, WELLS, STATES):
        g = ph.Frame(c, (a, b), (0, top), box=(0, 0, 2.7, 3.4))
        xs = grid(a, b, 1000)
        valley = name == "a spring"
        if name == "a step":
            c.region([g(0.5, 0), g(1, 0), g(1, 2), g(0.5, 2)], color="muted", k=0.75)
        c.path([g(x, u(x)) for x in xs[::4] if u(x) <= top], color="ink", width=style.VECTOR)
        if not valley:
            c.segment(g(a, 0), g(a, top), color="ink", width=style.VECTOR)
        if name in ("hard walls", "a step"):
            c.segment(g(b, 0), g(b, top), color="ink", width=style.VECTOR)
        for e, ys in states:
            sign = 1 if ys[30] > 0 else -1
            pts = [(x, y) for x, y in zip(xs, ys) if abs(y) > 0.004 or u(x) < e]
            c.segment(g(pts[0][0], e), g(pts[-1][0], e), color="muted", width=style.CTRL, dash="dashed")
            c.curve([g(x, e + sign * amp * y) for x, y in pts[::4] + pts[-1:]], color="accent")
        c.caption = name
