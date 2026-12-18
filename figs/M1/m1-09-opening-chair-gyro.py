"""M1, Chapter 9, fig:opening-chair-gyro. A person on a swivel chair pulls two bottles of water in, and the gyroscope
of a phone records the spin rate. The record is run B2 of the model of lab:swivel-chair (_m1_09.py): omega goes from
1.88 to 4.44 rad/s during the pull from t = 4.0 s to 4.4 s."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_09 import RUNS, T_MOVE, T_PULL, Frame, chair_front, chair_record, ratio

RUN = RUNS[4]
assert RUN["run"] == "B" and RUN["n"] == 2
T, W = chair_record(RUN["mb"], RUN["omega0"], RUN["seed"], q=RUN["q"], r_out=RUN["r_out"], r_in=RUN["r_in"])
W1, W2, K = ratio(T, W)
assert round(W1, 2) == 1.88 and round(W2, 2) == 4.43

ALT = ("Three panels. Left: a person on a swivel chair, seen from the front, holds a bottle of water in each hand "
       "with the arms straight out; a curved arrow shows the slow turn. Middle: the same person with the bottles "
       "pulled in to the chest; the curved arrow is drawn thicker for a fast turn. Right: a graph of the spin rate "
       "from the gyroscope against time, 0 to 7 seconds. The rate falls slowly from 2.0 to 1.9 radians per second, "
       "jumps to 4.4 radians per second between 4.0 and 4.4 seconds, and then falls slowly again.")


def spin(c, fast):
    """A flat curved arrow round the axis above the head: the turn, counterclockwise seen from above."""
    th = [-2.0 + 4.6 * k / 40 for k in range(41)]
    pts = [(0.34 * math.sin(t), 1.62 - 0.08 * math.cos(t)) for t in th]
    c.path(pts, color="accent", width=2.2 if fast else style.VECTOR, arrow="->")
    c.label((0.36, 1.66), r"\omega", pos="right", color="accent")


@figure("m1-09-opening-chair-gyro", size=(FULL, 2.3), panels=3, ratios=(1, 1, 1.7), share=False, alt=ALT)
def opening(a, b, g):
    for c, arms in ((a, "out"), (b, "in")):
        chair_front(c, 0.0, arms=arms)
        spin(c, arms == "in")
        c.segment((-0.9, 0.0), (0.9, 0.0), color="ink", width=style.AXIS)
    a.caption = "arms out"
    b.caption = "arms in"
    f = Frame(g, (0, 7), (0, 5), (0, 0, 4.2, 3.0))
    f.axes(xlabel=r"t\ (\mathrm{s})", ylabel=r"\omega_z\ (\mathrm{rad/s})", xticks=[0, 2, 4, 6],
           yticks=[0, 1, 2, 3, 4, 5])
    g.path([f(T_PULL, 0), f(T_PULL + T_MOVE, 0), f(T_PULL + T_MOVE, 5), f(T_PULL, 5)], color=None, closed=True,
           fill=tint("muted", 0.85), layer=0)
    g.curve(f.pts(T, W), color="accent", width=style.CTRL)
    g.label(f(1.8, W[180]), r"1.9", pos="below", size="footnotesize")
    g.label(f(5.5, W[550]), r"4.4", pos="above", size="footnotesize")
    g.caption = "the record of the gyroscope"
