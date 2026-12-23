"""S14, Chapter 13, fig:nla-predict (index). The predict question of the chapter: two Atwood machines, a light smooth
pulley under a beam with a bottle on each end of the string. (a) Equal masses. (b) One mass much larger than the
other. The reader predicts the acceleration of each before 03-nla-atwood gives it.
"""

from _s14_13a import bottle

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A pulley hangs from a beam, with a string over it. Two bottles of the same size hang at the "
       "same height, one on each end, marked m 1 and m 2. (b) The same pulley and string. On the left hangs a "
       "small bottle, marked m 1. On the right hangs a much larger bottle, marked m 2.")

R = 0.22                 # the radius of the pulley
TOP = 2.0                # the beam


def machine(c, w1, h1, w2, h2):
    ph.ceiling(c, -0.35, 0.35, TOP)
    pul = ph.pulley(c, (0.0, TOP - 0.35), r=R, support=(0.0, TOP))
    t1, t2 = (-R, 1.0), (R, 1.0)
    ph.rope_over(c, pul, t1, t2)
    _, b1 = bottle(c, t1, w=w1, h=h1, fill="muted!35")
    _, b2 = bottle(c, t2, w=w2, h=h2, fill="muted!35")
    c.label(tuple(b1), "m_1", pos="below", gap=4)
    c.label(tuple(b2), "m_2", pos="below", gap=4)
    c.view(-0.85, 0.85, 0.0, TOP + 0.05)


@figure("s14-13-predict", size=(3.8, 2.3), panels=2, alt=ALT)
def predict(a, b):
    machine(a, 0.24, 0.46, 0.24, 0.46)
    a.caption = "equal masses"
    machine(b, 0.12, 0.24, 0.36, 0.7)
    b.caption = "one much larger"
