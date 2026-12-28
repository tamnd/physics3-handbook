"""F5, Chapter 3, fig:rts-bisection. The first four halvings of bisection on Kepler's equation.

f(E) = E - e sin E - M for Encke on 1 January 2027 (f of _f5_03, as kepler2027 of examples/F5/roots), with its
root. The bars below the graph are the brackets of Bisect before each of the first four halvings and after the
fourth (bisect_steps of _f5_03); the tick on each bar is its midpoint, where f is evaluated next. The hollow dots on
the curve are f at the first four midpoints.
"""

from _f5_03 import BIS, ROOT, f

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BARS = [(a, b) for a, b, _ in BIS[:5]]
assert [f"{a:.4f}" for a, _ in BARS] == ["-3.1416", "-1.5708", "-1.5708", "-1.1781", "-0.9817"]
assert f"{BARS[4][1]:.4f}" == "-0.7854"

ALT = ("Above, the graph of f against E from -3.3 to 0.3, a curve rising from about -2.9 at E = -pi to about 0.2 at "
       "E = 0. It crosses a thin line at f = 0 at a dot near -0.84. Hollow dots on the curve mark four values of f, "
       "at -1.57, -0.79, -1.18 and -0.98. Below, five horizontal bars, each shorter than the one above: from -pi to "
       "0, from -1.57 to 0, from -1.57 to -0.79, from -1.18 to -0.79 and from -0.98 to -0.79. A short tick crosses "
       "each bar at its middle. The bars are numbered 0 to 4 at the left.")


@figure("f5-03-bisection", size=(FULL, 2.9), aspect="auto", alt=ALT)
def bisection(c):
    xr = (-3.4, 0.4)
    g = ph.Frame(c, xr, (-3.2, 0.6), box=(0, 1.6, 3.8, 3.2))
    g.axes("E", "f", "", "", xticks=[-3, -2, -1, 0], yticks=[-3, -2, -1, 0], grid=False, xat=-3.2)
    c.segment(g(-3.4, 0), g(0.4, 0), color="ink", width=style.CONSTR)
    g.curve(f, -3.3, 0.3, color="accent", width=style.CURVE)
    for _, _, m in BIS[:4]:
        g.point(m, f(m), r=1.8, hollow=True)
    g.point(ROOT, 0, r=2.2, color="accent")
    h = ph.Frame(c, xr, (-0.6, 4.6), box=(0, 0, 3.8, 1.05))
    for k, (a, b) in enumerate(BARS):
        y = 4 - k
        c.segment(h(a, y), h(b, y), color="accent", width=style.VECTOR * 2.5)
        m = a + (b - a) / 2
        c.segment(h(m, y - 0.4), h(m, y + 0.4), color="ink", width=style.VECTOR)
        c.label(h(-3.4, y), f"{k}", pos="left")
