"""S14, Chapter 7, fig:snd-exr-two-carts. The graph of exr:snd-two-carts (CARTS_* of _s14_07c, made up): the
acceleration against the net force for cart P (0.40 kg, 2.5 m/s^2 for each newton, accent) and cart Q (1.20 kg,
0.83 m/s^2 for each newton, ink, dashed), both lines through the origin, from 0 to 0.8 N. The dots are runs that lie
on the lines: P at 0.2, 0.4 and 0.6 N, Q at 0.3, 0.6 and 0.8 N. At 0.60 N, P reads 1.5 and Q reads 0.50 m/s^2.
"""

from _s14_07c import CARTS_K, CARTS_M

from phb.figlib import figure
from phb.figlib import physics as ph

P_F = [0.2, 0.4, 0.6]
Q_F = [0.3, 0.6, 0.8]
assert (round(CARTS_M["P"], 2), round(CARTS_M["Q"], 2)) == (0.40, 1.20)
assert round(CARTS_K["P"] * 0.8, 6) == 2.0

ALT = ("A graph of the acceleration a in metres per second squared, from 0 to 2.0, against the net force F in "
       "newtons, from 0 to 0.8. Two straight lines start at the origin. The steep solid line, marked cart P, "
       "passes through 0.5 at 0.2 N, 1.0 at 0.4 N and 1.5 at 0.6 N, with a dot at each. The shallow dashed line, "
       "marked cart Q, passes through 0.25 at 0.3 N and 0.5 at 0.6 N, with a dot at each and one more at 0.8 N.")


@figure("s14-07-exr-two-carts", size=(4.4, 2.2), aspect="auto", alt=ALT)
def two_carts(c):
    f = ph.Frame(c, (0, 0.85), (0, 2.1))
    xt = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]
    f.axes("F", "a", "N", "m/s^2", xticks=xt, xticklabels=["0"] + [f"{x:.1f}" for x in xt[1:]],
           yticks=[0, 0.5, 1.0, 1.5, 2.0], yticklabels=["0", "0.5", "1.0", "1.5", "2.0"], over=(0.04, 0.08))
    kp, kq = CARTS_K["P"], CARTS_K["Q"]
    f.curve(lambda x: kp * x, 0, 0.8, color="accent")
    f.curve(lambda x: kq * x, 0, 0.8, color="ink", dash="dashed")
    for x in P_F:
        f.point(x, kp * x, color="accent", r=2.0)
    for x in Q_F:
        f.point(x, kq * x, color="ink", r=2.0)
    c.text(f(0.8, kp * 0.8), "cart P", pos="right", gap=4, color="accent")
    c.text(f(0.8, kq * 0.8), "cart Q", pos="above", gap=5)
