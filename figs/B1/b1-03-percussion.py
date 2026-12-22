"""B1, Chapter 3, fig:bnc-percussion, Section 4 (bats and rackets). The impulse at the hand J_P/J against the point of
the hit q/L for a uniform rod held at one end, from eq:bnc-hand-impulse with I_P = m L^2/3 and d = L/2:
J_P/J = 3q/(2L) - 1. It is zero at the centre of percussion q = 2L/3. The dots are the hits of ex:bnc-rod-percussion,
at the middle (-0.25) and at the far end (+0.5)."""

from fractions import Fraction as Q

from phb.figlib import figure
from phb.figlib import physics as ph


def jp(q):
    return Q(3, 2) * q - 1


assert jp(Q(2, 3)) == 0 and jp(Q(1, 2)) == Q(-1, 4) and jp(Q(1)) == Q(1, 2) and jp(Q(0)) == -1
assert abs(2 / 3 * 0.90 - 0.60) < 1e-12

ALT = ("A graph of the impulse at the hand over the impulse of the ball, with ticks from minus 1 to 0.5, against "
       "the point of the hit over the length of the rod, from 0 to 1. A straight line rises from minus 1 at 0 to 0.5 "
       "at 1. It crosses the zero line at a dot marked q c over L equals two thirds. Dots on the line mark minus 0.25 "
       "at 0.5 and 0.5 at 1. Left of the crossing, below zero, the words read: the hand holds the rod back. Above "
       "the upper end of the line, they read: the handle pushes on the hand.")


@figure("b1-03-percussion", size=(4.2, 2.4), aspect="auto", alt=ALT)
def percussion(c):
    ph.plot_frame(c, 0, 1, -1, 0.75, x="q/L", y=r"J_\mathrm{P}/J", xticks=[0, 0.25, 0.5, 0.75, 1],
                  yticks=[-1, -0.5, 0, 0.5])
    c.segment((0, 0), (1, 0), color="muted", width=0.5)
    c.curve([(0, -1), (1, 0.5)], color="accent")
    c.point((2 / 3, 0), r"q_\mathrm{c}/L = \frac{2}{3}", pos="above left", color="accent", r=2.4)
    c.point((0.5, -0.25), color="accent", r=2.0)
    c.point((1.0, 0.5), color="accent", r=2.0)
    c.text((0.30, -0.12), "the hand holds the rod back", pos="center")
    c.text((0.99, 0.66), "the handle pushes on the hand", pos="left")
