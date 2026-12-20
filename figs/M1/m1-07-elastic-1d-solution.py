"""M1, Chapter 7, fig:elastic-1d-solution. eq:elastic-at-rest: v1f/v1i = (1 - r)/(1 + r) and v2f/v1i = 2/(1 + r) with
r = m2/m1, from r = 0.01 to 100 on a log scale. Marked: equal masses (0 and 1)."""

from _m1_07 import Frame

from phb.figlib import FULL, figure


def v1(r):
    return (1 - r) / (1 + r)


def v2(r):
    return 2 / (1 + r)


assert v1(1) == 0 and v2(1) == 1 and abs(v1(0.01) - 0.9802) < 1e-4 and abs(v2(100) - 0.0198) < 1e-4

ALT = ("A graph of the velocities after an elastic collision, in units of the first velocity of body 1, against the "
       "mass ratio m2 over m1 on a log scale from 0.01 to 100. The curve for body 2 falls from 2 on the left to 0 on "
       "the right and passes 1 at equal masses. The curve for body 1 falls from 1 on the left to minus 1 on the "
       "right and crosses zero at equal masses. Words under the curve of body 1 say that it goes on, stops and "
       "bounces back.")


@figure("m1-07-elastic-1d-solution", size=(FULL, 2.7), alt=ALT)
def solution(c):
    # the vertical axis stands a little left of 0.01, so that the number 0.01 does not sit on it; the words lie
    # between the grid lines
    f = Frame(c, (-2.3, 2), (-1.2, 2.2), (0, 0, 7.6, 4.0))
    f.axes(xlabel=r"m_2/m_1", ylabel=r"v_\mathrm{f}/v_{1\mathrm{i}}", xticks=(-2, -1, 0, 1, 2),
           xticklabels=["0.01", "0.1", "1", "10", "100"], yticks=(-1, -0.5, 0.5, 1, 1.5, 2), xat=0, yat=-2.3, over=0.3)
    c.curve(f.fn(lambda u: v2(10 ** u), -2.3, 2), color="series1")
    c.curve(f.fn(lambda u: v1(10 ** u), -2.3, 2), color="series2")
    c.label(f(-0.6, v2(10 ** -0.6)), r"\text{body }2", pos="above right", color="series1")
    c.label(f(1.6, v1(10 ** 1.6)), r"\text{body }1", pos="above", color="series2")
    c.point(f(0, 0), r=2.2)
    c.point(f(0, 1), r=2.2)
    c.text(f(-1.5, 0.3), "body 1 goes on", pos="center")
    c.text(f(-0.1, -0.25), "stops", pos="left")
    c.text(f(1.45, -0.3), "bounces back", pos="center")
