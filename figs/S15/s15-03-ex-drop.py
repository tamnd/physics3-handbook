"""S15, Chapter 3, fig:kpe-ex-drop (ex:kpe-drop, sec:kpe-bar-charts). The chart of fig:kpe-drop-bars with numbers:
a ball of 0.50 kg falls from rest through 2.0 m with no drag, the level of zero at the floor (DROP_* of
_s15_03b.py). U_g = 9.81 J and K = 0 at the top; 4.905 J each after 1.0 m; K = 9.81 J at the floor. The total
stays at 9.81 J.
"""

from _s15_03b import DR_K, DR_UG, drop_chart

from phb.figlib import figure

assert [f"{u:g}" for u in DR_UG] == ["9.81", "4.905", "0"] and [f"{k:g}" for k in DR_K] == ["0", "4.905", "9.81"]

ALT = ("Left: a ball drawn at three heights on a dashed vertical path above a hatched floor, marked level of zero, "
       "with a double arrow of 2.0 m from the floor to the top ball. Right: three groups of two bars, K and U_g, "
       "headed top, halfway and at the floor. At the top U_g is 9.81 J and K has no bar. Halfway K and U_g are "
       "4.905 J each. At the floor K is 9.81 J and U_g has no bar. A dashed grey line marked K + U_g runs across "
       "at the height of 9.81 J.")


@figure("s15-03-ex-drop", size=(5.2, 2.5), alt=ALT)
def ex_drop(c):
    drop_chart(c, numbers=True)
