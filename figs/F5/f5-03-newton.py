"""F5, Chapter 3, fig:rts-newton. The first four steps of Newton's method on Kepler's equation.

f(E) = E - e sin E - M for Encke on 1 January 2027 (f of _f5_03). From E0 = -pi each dashed tangent runs from the
point (E_n, f(E_n)) of the curve to the axis at E_{n+1}, and a dotted line rises from there to the curve again: the
guesses of Newton in examples/F5/roots (newton_steps of _f5_03). The fourth guess is within 5e-4 of the root.
"""

from _f5_03 import NEWTON, ROOT, f

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G = NEWTON[:5]
assert [f"{x:.3f}" for x in G[1:4]] == ["-1.554", "-1.050", "-0.868"] and abs(G[4] - ROOT) < 5e-4

ALT = ("The graph of f against E from -3.3 to 0.3, a curve rising from about -2.9 at E = -pi to about 0.2 at "
       "E = 0, with a dot where it crosses the line f = 0, near -0.84. A dotted vertical line goes down from E0 = -pi "
       "on the line f = 0 to the curve. From there a dashed straight line runs up to the line f = 0 at E1, near "
       "-1.55. A dotted vertical line goes down from there to the curve, and a second dashed line runs from the curve "
       "up to E2, near -1.05. A third reaches E3, near -0.87, and a fourth reaches E4, next to the root. The marks E0 "
       "to E3 are labelled.")


@figure("f5-03-newton", size=(FULL, 2.5), aspect="auto", alt=ALT)
def newton(c):
    g = ph.Frame(c, (-3.4, 0.4), (-3.2, 0.6), box=(0, 0, 3.8, 2.0))
    g.axes("E", "f", "", "", xticks=[-3, -2, -1, 0], yticks=[-3, -2, -1, 0], grid=False, xat=-3.2)
    c.segment(g(-3.4, 0), g(0.4, 0), color="ink", width=style.CONSTR)
    g.curve(f, -3.3, 0.3, color="accent", width=style.CURVE)
    for k in range(4):
        x, y = G[k], f(G[k])
        c.segment(g(x, 0), g(x, y), color="ink", width=style.CONSTR, dash="dotted")
        c.segment(g(x, y), g(G[k + 1], 0), color="ink", width=style.CTRL, dash="dashed")
        g.point(x, y, r=1.8)
        g.point(G[k + 1], 0, r=1.5, hollow=True)
    g.point(G[0], 0, r=1.5, hollow=True)
    g.point(ROOT, 0, r=2.2, color="accent")
    c.label(g(G[0], 0), "E_0", pos="above")
    for k, pos in [(1, "above left"), (2, "above left"), (3, "above left")]:
        c.label(g(G[k], 0), f"E_{k}", pos=pos)
