"""R1, Chapter 6, fig:twn-signals, ex:twn-signals and interactive/twn-signals. The signals of each year on the diagram
of the Earth, in years and light years on equal scales.

(a) The twin at home sends a signal at each year n of the clock at home. It runs along x = ct - n and reaches the
traveller (traveller of _r1_06) on the outbound leg if 5n <= 5, at the turn for n = 1, and on the inbound leg x = 8 -
0.8 ct at ct = (8 + n)/1.8 for n from 2 to 10. So the traveller receives 1 signal by the turn and 9 after it.
(b) The traveller sends a signal at each of its years k, from traveller(k). It runs along x = ct_k + x_k - ct and
reaches home at ct_k + x_k: 3, 6 and 9 years for k = 1, 2, 3, then 9.33, 9.67 and 10. So home receives 3 by 9 years
and 3 in the last year.
Both panels have one scale on both axes.
"""

from _r1_05 import axes_st, light, ticks_st
from _r1_06 import BETA, CT_MEET, CT_TURN, D, traveller

from phb.figlib import FULL, figure, style

TOP = CT_MEET + 0.6


def home_signal(n: int) -> tuple[float, float]:
    """The event at which the signal sent from home at the year n reaches the traveller."""
    ct = n / (1 - BETA)
    if ct <= CT_TURN + 1e-12:
        return BETA * ct, ct
    ct = (2 * D + n) / (1 + BETA)
    return 2 * D - BETA * ct, ct


def traveller_signal(k: int) -> float:
    """The time at home at which the signal sent by the traveller at its year k arrives."""
    x, ct = traveller(k)
    return ct + x


A = [home_signal(n) for n in range(1, 11)]
B = [traveller_signal(k) for k in range(1, 7)]
assert abs(A[0][0] - D) < 1e-12 and abs(A[0][1] - CT_TURN) < 1e-12
assert sum(1 for p in A if p[1] <= CT_TURN + 1e-12) == 1 and abs(A[-1][1] - CT_MEET) < 1e-12
assert [round(t, 2) for t in B] == [3.0, 6.0, 9.0, 9.33, 9.67, 10.0]

ALT = ("Two spacetime diagrams of the Earth side by side, with x across from 0 to 4 light years and c t up from 0 to "
       "10 years. In both, the world line of the twin at home runs up the time axis, and the world line of the "
       "traveller leans out to x equal to 4 at 5 years and back to the time axis at 10 years. In the first, dashed "
       "lines at 45 degrees leave the time axis at each year from 1 to 9 and run up to the right to the traveller. "
       "The first reaches the traveller at the turn; the other eight reach the inbound leg, close together. In the "
       "second, dashed lines leave the traveller at each of its years and run up to the left to the time axis. They "
       "arrive at 3, 6 and 9 years, and then at 9.33, 9.67 and 10 years.")


@figure("r1-06-signals", size=(FULL, 3.3), panels=2, alt=ALT)
def signals(a, b):
    for c in (a, b):
        c.view(-2.0, 8.6, -1.2, TOP + 1.0)
        axes_st(c, -0.4, 4.6, -0.4, TOP, xname="", yname="")
        c.text((4.85, 0.0), "$x$ (light years)", pos="right", gap=3)
        c.text((0.0, TOP + 0.25), "$ct$ (years)", pos="right", gap=4)
        ticks_st(c, xs=(2, 4), ys=(2, 4, 6, 8, 10))
    for n, p in zip(range(1, 10), A):
        light(a, (0.0, float(n)), p)
    for k, t in zip(range(1, 6), B):
        light(b, traveller(k), (0.0, t))
    for c in (a, b):
        c.path([(0.0, 0.0), (0.0, CT_MEET)], color="ink", width=style.VECTOR)
        c.path([traveller(0), traveller(3), traveller(6)], color="accent", width=style.VECTOR)
    for n, p in zip(range(1, 10), A):
        a.point((0.0, float(n)), color="ink", r=1.7)
        a.point(p, color="accent", r=2.0, hollow=True)
    for k, t in zip(range(1, 6), B):
        b.point(traveller(k), color="accent", r=1.7)
        b.point((0.0, t), color="ink", r=2.0, hollow=True)
    for c in (a, b):
        c.point((0.0, 0.0), color="ink", r=2.2)
        c.point((0.0, CT_MEET), color="ink", r=2.2)
        c.text((D, CT_TURN), "traveller", pos="right", color="accent", gap=5)
        c.text((0.0, 1.0), "Earth", pos="left", gap=4)
    a.caption = "signals from home"
    b.caption = "signals from the traveller"
