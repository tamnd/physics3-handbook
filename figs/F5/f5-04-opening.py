"""F5, Chapter 4, fig:drv-opening. The splits of Bolt in the 100 m final of Berlin 2009 and the speed from them.

(a) The marks 0, 10, ..., 100 m against the times from the gun of the data set berlin-2009-100m (SPLITS of _f5_04),
with the reaction time 0.146 s at 0 m. (b) The mean speed over each 10 m, 10 m divided by the difference of two
splits, at the middle of its interval, with bars of one standard uncertainty v^2 sqrt(2) (0.02 s)/(10 m), from the
uncertainty 0.02 s of each time. The hollow accent dot is the top speed 12.34 m/s at 67.9 m from the laser, given with
the data.
"""

from _f5_04 import MARKS, MID_U, MID_V, SPLITS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. Left: distance in metres, from 0 to 100, against time in seconds, from 0 to 10. Eleven dots, one "
       "for each 10 m mark, rise along a curve that starts flat near 0.15 s and becomes a straight line after about "
       "4 s, reaching 100 m at 9.58 s. Right: speed in metres per second, from 0 to 14, against distance, from 0 to "
       "100. Ten dots with vertical bars, one every 10 m from 5 to 95 m, rise from near 6 at 5 m to about 12.3 at 65 m "
       "and fall "
       "a little to about 11.9 at 95 m. The bars are about 0.4 long above and below each dot near the top. A hollow "
       "dot labelled laser sits at about 68 m and 12.3.")


@figure("f5-04-opening", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def opening(a, b):
    g = ph.Frame(a, (0, 10.4), (0, 108), box=(0, 0, 2.3, 1.7))
    g.axes("t", "x", "s", "m", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 20, 40, 60, 80, 100], grid=False)
    for t, x in zip(SPLITS, MARKS):
        g.point(t, x, r=1.8)
    a.caption = "the splits"
    h = ph.Frame(b, (0, 104), (0, 14.5), box=(0, 0, 2.3, 1.7))
    h.axes("x", "v", "m", "m/s", xticks=[0, 20, 40, 60, 80, 100], yticks=[0, 4, 8, 12], grid=False)
    for k, (v, u) in enumerate(zip(MID_V, MID_U)):
        x = 5 + 10 * k
        b.segment(h(x, v - u), h(x, v + u), color="ink", width=style.CTRL)
        h.point(x, v, r=1.8)
    h.point(67.9, 12.34, r=2.2, hollow=True, color="accent")
    b.text(h(67.9, 12.34), "laser", pos="above", color="accent")
    b.text(h(32, 8.5), "mean speed over 10 m", pos="right")
    b.caption = "the speed"
