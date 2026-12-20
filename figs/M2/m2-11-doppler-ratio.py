"""M2, Chapter 11, fig:wsp-doppler-ratio. The ratio f'/f against the speed u over the speed of sound v, for a source
that moves at u (observer at rest), f'/f = v/(v - u), and for an observer that moves at u (source at rest),
f'/f = (v + u)/v. A positive u is toward the other one, a negative u away. At u = v/2 the moving source gives 2 and the
moving observer 1.5. The two curves touch at u = 0 with the same slope 1/v. The car of the worked example has
u/v = 30/343 = 0.0875."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_11e import V, V_CAR

ALT = ("A graph of f prime over f against u over v from minus 1 to 1. The curve for a moving source rises "
       "slowly on the left and steeply on the right, toward infinity at u equal to v, and passes 2 at one half. "
       "The straight line for a moving observer passes 1.5 at one half and 0 at minus 1. Both pass through 1 "
       "at zero with the same slope. A key at the top left names the two lines. A thin vertical line marks the "
       "car of the worked example at 0.0875.")


@figure("m2-11-doppler-ratio", size=(FULL, 2.8), aspect="auto", alt=ALT)
def ratio(c):
    f = ph.Frame(c, (-1, 1), (0, 4), box=(0, 0, 6.4, 3.4))
    f.axes("u/v", "f'/f", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0, 1, 2, 3, 4],
           xticklabels=["-1", "-0.5", "0", "0.5", "1"])
    c.path([f(0, 0), f(0, 4)], color="muted", width=style.CONSTR)
    c.path([f(-1, 1), f(1, 1)], color="muted", width=style.CONSTR)
    c.path([f(1, 0), f(1, 4)], color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda x: 1 / (1 - x), -1, 0.75, n=300)
    f.curve(lambda x: 1 + x, -1, 1, color="ink", width=style.VECTOR, dash="dashed")
    f.point(0.5, 2, color="accent", r=2.2)
    f.point(0.5, 1.5, color="ink", r=2.2)
    c.label(f(0.5, 2), "2", pos="left")
    c.label(f(0.5, 1.5), "1.5", pos="below right")
    uc = V_CAR / V
    assert abs(uc - 0.0875) < 5e-5
    c.path([f(uc, 0), f(uc, 1.2)], color="muted", width=style.CTRL)
    c.text(f(uc, 0.25), "car", pos="right", color="mutedtext")
    # a key under the words "moving apart", where no curve passes
    c.path([f(-0.95, 2.95), f(-0.8, 2.95)], color="accent", width=style.CURVE)
    c.text(f(-0.78, 2.95), "moving source", pos="right", color="accent")
    c.path([f(-0.95, 2.5), f(-0.8, 2.5)], color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(-0.78, 2.5), "moving observer", pos="right")
    c.text(f(-0.97, 3.55), "moving apart", pos="right", color="mutedtext")
    c.text(f(0.97, 0.35), "moving closer", pos="left", color="mutedtext")
