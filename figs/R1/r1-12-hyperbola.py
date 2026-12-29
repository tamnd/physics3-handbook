"""R1, Chapter 12, fig:eqv-hyperbola. The world line of a rocket of constant proper acceleration g, and its horizon.

The frame of the Earth, with x and ct in light years. The rocket starts from rest at the Earth at t = 0, and its world
line is x = (c^2/g)(cosh(g tau/c) - 1), ct = (c^2/g) sinh(g tau/c) (eq:lrt-rocket), with c^2/g = 0.968 light
year. It nears the dashed line x = ct - c^2/g, the horizon. A flash sent from the Earth at 0.5 year reaches the
rocket at ct = 0.767 light year and x = 0.267 light year. A flash sent at c/g = 0.968 year runs along the horizon.
Dots mark each half year of the clock of the rocket: 0.523, 1.187, 2.176 and 3.758 years of the Earth.
"""

from _r1_12 import CG, T05, rocket_t, rocket_x

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

XM, TM = 3.0, 4.0
DOTS = [0.5, 1.0, 1.5, 2.0]
assert [round(rocket_t(s), 3) for s in DOTS] == [0.523, 1.187, 2.176, 3.758]
assert all(rocket_x(s) < XM and rocket_t(s) < TM for s in DOTS)
# the world line stays to the right of the horizon
assert all(rocket_x(s) > rocket_t(s) - CG for s in (0.5, 1, 2, 3))

ALT = ("A spacetime diagram with x across from 0 to 3 light years and c t up from 0 to 4 light years. The world "
       "line of the Earth is the vertical axis. The world line of the rocket starts upright at the origin and "
       "bends to the right, toward a dashed straight line at 45 degrees that starts on the time axis at 0.968, "
       "marked as the horizon. Four dots on the rocket's line mark each half year of its clock. A short line at "
       "45 degrees, the flash sent at 0.5 year, runs from the time axis to the rocket's line and meets it near "
       "c t equal to 0.77.")


@figure("r1-12-hyperbola", size=(WIDE, 3.0), aspect="auto", alt=ALT)
def hyperbola(c):
    f = ph.Frame(c, (0, XM), (0, TM), box=(0, 0, 2.4, 3.2))
    f.axes("x", "ct", "ly", "ly", xticks=[0, 1, 2, 3], yticks=[0, 1, 2, 3, 4],
           yticklabels=["0", "", "2", "3", "4"])
    c.path([f(0.0, CG), f(XM, XM + CG)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(1.75, 1.75 + CG), "horizon", pos="above left", gap=3)
    c.arrow(f(0.0, 0.5), f(T05 - 0.5, T05), color="ink", width=style.VECTOR)
    c.text(f(0.0, 0.5), "flash", pos="left", gap=5)
    taus = [2.25 * k / 300 for k in range(301)]
    pts = [(rocket_x(s), rocket_t(s)) for s in taus if rocket_t(s) <= TM and rocket_x(s) <= XM]
    f.curve(([p[0] for p in pts], [p[1] for p in pts]), color="accent", width=style.CURVE)
    for s in DOTS:
        f.point(rocket_x(s), rocket_t(s), color="accent", r=2.2)
    c.text(f(rocket_x(1.5), rocket_t(1.5)), "rocket", pos="right", gap=6, color="accent")
    c.text(f(0.0, 3.3), "Earth", pos="right", gap=4)
    c.tick(f(0.0, CG), (1, 0))
    c.label(f(0.0, CG), f"{CG:.3f}", pos="left", size="footnotesize", gap=2.6, tick=True)
