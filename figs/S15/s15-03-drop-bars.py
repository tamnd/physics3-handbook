"""S15, Chapter 3, fig:kpe-drop-bars (sec:kpe-bar-charts), the still of the moving figure kpe-bars at its three
marked moments. A ball falls from rest through 2.0 m to the floor, the level of zero, with no drag (DROP_* of
_s15_03b.py). Left: the ball at the top, halfway and at the floor. Right: the bars of K and U_g at the top, halfway
and at the floor, with no numbers, and a dashed line at their total, which stays the same.
"""

from _s15_03b import drop_chart

from phb.figlib import figure

ALT = ("Left: a ball drawn at three heights on a dashed vertical path above a hatched floor, marked level of zero, "
       "with a double arrow of 2.0 m from the floor to the top ball. Right: three groups of two bars, K and U_g, "
       "headed top, halfway and at the floor. At the top only U_g has a bar, as tall as the drop. Halfway the two "
       "bars are equal, each half as tall. At the floor only K has a bar, as tall as U_g was at the top. A dashed "
       "grey line marked K + U_g runs across at the height of the tallest bar.")


@figure("s15-03-drop-bars", size=(5.2, 2.5), alt=ALT)
def drop_bars(c):
    drop_chart(c, numbers=False)
