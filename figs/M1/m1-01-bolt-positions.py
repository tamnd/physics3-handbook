"""M1, Chapter 1, fig:bolt-positions. The position of Usain Bolt at each 10 m mark of the 2009 final, against time.

Data: Helene and Yamashita 2010, Table I (BOLT_T in _m1_01.py). The time runs from the gun; the reaction time of
0.146 s is marked. The uncertainty of each time, 0.02 s, is smaller than the dots and is drawn as bars.
"""

from _m1_01 import BOLT_REACTION, BOLT_SIGMA_T, BOLT_T, BOLT_X, Frame

from phb.figlib import WIDE, figure, style

assert len(BOLT_T) == len(BOLT_X) == 11 and BOLT_T[-1] == 9.58

ALT = ("A graph of position from 0 to 100 metres against time from 0 to 10 seconds. Eleven points: the first gaps in "
       "time are long, then the points fall on a nearly straight line from about 4 seconds on.")


@figure("m1-01-bolt-positions", size=(WIDE, 2.6), alt=ALT)
def bolt(c):
    f = Frame(c, (0, 10), (0, 100), (0, 0, 9.5, 5.5))
    f.axes(ylabel="x\\,(\\mathrm{m})", xticks=range(2, 11, 2), yticks=range(20, 101, 20))
    c.path(f.pts(BOLT_T, BOLT_X), color="muted", width=style.CONSTR)
    for t, x in zip(BOLT_T, BOLT_X):
        if x:
            f.errbar(t, x, sx=BOLT_SIGMA_T, color="accent")
        c.point(f(t, x), color="accent", r=1.8)
    c.arrow(f(3.0, 6), f(BOLT_REACTION + 0.05, 0.6), color="muted", width=style.CTRL)
    c.text(f(3.05, 6), "start of motion", pos="right", size="footnotesize")
