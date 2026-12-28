"""R1, Chapter 4, fig:lrt-rocket and ex:lrt-rocket-year. A rocket with the proper acceleration g = 9.81 m/s^2 for two
years of its own clock (eq:lrt-rocket).

(a) Its path in the frame of the Earth, ct against x, both in light years: the hyperbola x = (c^2/g)(cosh - 1),
ct = (c^2/g) sinh, with dots after one and two years of the crew (0.564 ly at 1.187 years; 2.91 ly at 3.76 years).
The dashed ray of light ct = x + 0.968 is its asymptote; the number 0.968 stands as a tick number on the ct axis,
which has ticks only at 0, 2 and 4 so that it stays clear of the dot at one year.
(b) Its speed beta = tanh(g tau/c) against the time tau of the crew in years, against the rule of Newton
beta = g tau/c (dashed), which passes 1 at tau = 0.968 year. A dot at one year, beta = 0.775.
"""

import math

from _r1_04b import CG, K_ROCKET, rocket_t, rocket_x

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NUM = {"x1": f"{rocket_x(1):.3f}", "t1": f"{rocket_t(1):.3f}", "b1": f"{math.tanh(K_ROCKET):.3f}",
       "cg": f"{CG:.3f}"}
assert NUM == {"x1": "0.564", "t1": "1.187", "b1": "0.775", "cg": "0.968"}

ALT = ("Two graphs side by side. The first shows the path of the rocket in the frame of the Earth, with x across "
       "and c t up, both in light years from 0 to 4, with ticks at 0, 2 and 4. The path starts upright at the "
       "origin and bends to the right, toward a dashed ray of light that starts at c t equal to 0.968 on the "
       "time axis, where the number 0.968 stands beside the axis. Dots mark the rocket after one year of its "
       "clock, at x equal to 0.564 and c t equal to 1.187, and after two years, at x equal to 2.91 and c t equal "
       "to 3.76. The second graph shows the speed beta of the rocket against the time of its clock from 0 to 2 "
       "years. The speed rises and levels off below 1; it is 0.775 after one year. The dashed straight line of "
       "Newton's rule passes 1 before the end of the first year.")


@figure("r1-04-rocket", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def rocket_fig(a, b):
    f = ph.Frame(a, (0, 4), (0, 4), box=(0, 0, 1.9, 1.9))
    f.axes(r"x", r"ct", xticks=[0, 2, 4], yticks=[0, 2, 4])
    a.path([f(0.0, CG), f(4.0 - CG, 4.0)], color="muted", width=style.CONSTR, dash="dashed")
    taus = [2 * k / 200 for k in range(201)]
    f.curve(([rocket_x(s) for s in taus], [rocket_t(s) for s in taus]), color="accent", width=style.CURVE)
    for tau in (1, 2):
        f.point(rocket_x(tau), rocket_t(tau), color="accent", r=2.2)
    a.text(f(rocket_x(1), rocket_t(1)), "1 year", pos="right", gap=4)
    a.text(f(rocket_x(2), rocket_t(2)), "2 years", pos="right", gap=4)
    a.tick(f(0.0, CG), (1, 0))
    a.label(f(0.0, CG), NUM["cg"], pos="left", size="footnotesize", gap=2.6, tick=True)
    a.caption = "the path"
    g = ph.Frame(b, (0, 2), (0, 1.4), box=(0, 0, 2.2, 1.8))
    g.axes(r"\tau", r"\beta", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 0.5, 1.0])
    b.path([g(0, 1), g(2, 1)], color="muted", width=style.CONSTR, dash="dashed")
    g.curve(lambda s: K_ROCKET * s, 0, 1.4 / K_ROCKET, color="ink", width=style.CURVE, dash="dashed")
    g.curve(lambda s: math.tanh(K_ROCKET * s), 0, 2, color="accent", n=200)
    g.point(1.0, math.tanh(K_ROCKET), color="accent", r=2.2)
    b.label(g(1.0, math.tanh(K_ROCKET)), NUM["b1"], pos="below right", gap=3)
    b.text(g(1.2, 1.24), "Newton", pos="right", gap=6)
    b.caption = "the speed"
