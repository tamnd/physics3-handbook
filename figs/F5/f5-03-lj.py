"""F5, Chapter 3, fig:rts-lj. Newton's method on the slope of the Lennard-Jones potential, from two starts.

V'(r) = 24(r^-7 - 2r^-13) (lj1 of _f5_03, as LJ1 in examples/F5/roots), r in units of sigma. The dotted line is the
inflection of V at (26/7)^(1/6) = 1.2445, where V' is largest; left of it V'' > 0, right of it V'' < 0. (a) From
r = 1, three tangent steps of eq:rts-newton-min: each dashed tangent runs from (r_n, V'(r_n)) to the axis at r_{n+1},
and a dotted line rises or falls from there to the curve (LJ_NEWTON of _f5_03). They close in on the zero of V' at
r_m = 2^(1/6), the accent dot. (b) The same from r = 1.3, where the guesses move out: 1.771881, 2.040942, 2.339795.
"""

from _f5_03 import LJ_AWAY, LJ_NEWTON, R_INFL, R_MIN, lj1

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert [f"{r:.4f}" for r in LJ_NEWTON[1:4]] == ["1.0526", "1.0935", "1.1161"]
assert [f"{r:.4f}" for r in LJ_AWAY[1:4]] == ["1.7719", "2.0409", "2.3398"]

ALT = ("Two panels, each with the graph of V' against r and a dotted vertical line near r = 1.24, where the curve "
       "has its highest point. The side right of the line is labelled V'' < 0, and in the left panel the side left "
       "of it is labelled V'' > 0. Left: r from 1 to 1.3. "
       "The curve rises from -24 at r = 1, crosses zero at a dot labelled r_m, near 1.12, and reaches about 2.4 at "
       "the dotted line. A dashed straight line runs from the curve at r = 1 up to the axis near 1.05, a dotted line "
       "goes down to the curve, a second dashed line runs up to the axis near 1.09, and a third near 1.12. Right: r "
       "from 1.1 to 2.6. The curve rises from below zero through the dot r_m to its highest point at the dotted line "
       "and then falls slowly toward zero. A dashed line runs from the curve at r = 1.3 down to the axis near 1.77, a "
       "dotted line rises to the curve, a second dashed line runs down to the axis near 2.04, and a third near 2.34.")


def steps(c, g, rs):
    for k in range(3):
        x, y = rs[k], lj1(rs[k])
        c.segment(g(x, 0), g(x, y), color="ink", width=style.CONSTR, dash="dotted")
        c.segment(g(x, y), g(rs[k + 1], 0), color="ink", width=style.CTRL, dash="dashed")
        g.point(x, y, r=1.8)
        g.point(rs[k + 1], 0, r=1.5, hollow=True)


def sides(c, g, x0, y, both=True):
    c.segment(g(R_INFL, x0[0]), g(R_INFL, x0[1]), color="ink", width=style.CONSTR, dash="dotted")
    if both:
        c.label(g(R_INFL, y), "V'' > 0", pos="left")
    c.label(g(R_INFL, y), "V'' < 0", pos="right")


@figure("f5-03-lj", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def lj(a, b):
    f = ph.Frame(a, (0.98, 1.31), (-26, 5), box=(0, 0, 2.3, 1.7))
    f.axes("r", "V'", "", "", xticks=[1, 1.1, 1.2, 1.3], yticks=[-20, -10, 0], grid=False, xat=-26, yat=0.98)
    a.segment(f(0.98, 0), f(1.31, 0), color="ink", width=style.CONSTR)
    f.curve(lj1, 1.0, 1.3, color="accent", width=style.CURVE)
    sides(a, f, (-26, 5), -12)
    steps(a, f, LJ_NEWTON)
    f.point(R_MIN, 0, r=2.2, color="accent")
    a.label(f(R_MIN, 0), "r_\\mathrm{m}", pos="below right")
    a.caption = "from r = 1"
    g = ph.Frame(b, (1.08, 2.62), (-1.9, 3.1), box=(0, 0, 2.3, 1.7))
    g.axes("r", "V'", "", "", xticks=[1.5, 2, 2.5], yticks=[-1, 0, 1, 2, 3], grid=False, xat=-1.9, yat=1.08)
    b.segment(g(1.08, 0), g(2.62, 0), color="ink", width=style.CONSTR)
    g.curve(lj1, 1.1, 2.6, color="accent", width=style.CURVE)
    sides(b, g, (-1.9, 3.1), 2.9, both=False)
    steps(b, g, LJ_AWAY)
    g.point(R_MIN, 0, r=2.2, color="accent")
    b.label(g(R_MIN, 0), "r_\\mathrm{m}", pos="below right")
    b.caption = "from r = 1.3"
