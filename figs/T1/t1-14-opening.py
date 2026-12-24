"""T1, Chapter 14, fig:stt-opening. Boltzmann's gravestone in Vienna, and the six ways of two heads with four coins.

(a) A sketch, not to scale: the stone with S = k log W at its top, the bust below it and the name on the base. (b) The
six microstates of four coins with two heads, one row for each.
"""

from itertools import combinations

from _t1_14 import coin

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ROWS = list(combinations(range(4), 2))
assert len(ROWS) == 6

ALT = ("(a) A sketch of a tall gravestone. At its top is carved S = k log W. Below stands the bust of a man with a "
       "full beard, and on the base is the name Ludwig Boltzmann with the years 1844 and 1906. (b) Six rows of four"
       " circles. In each row two circles are filled and two are open, and no two rows are the same.")


@figure("t1-14-opening", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def opening(a, b):
    ph.ground(a, -1.35, 1.35, 0)
    stone = tint("muted", 0.72)
    a.polygon([(-1.0, 0.0), (1.0, 0.0), (1.0, 0.62), (-1.0, 0.62)], fill=tint("muted", 0.6), color="ink")
    a.polygon([(-0.8, 0.62), (0.8, 0.62), (0.8, 3.0), (-0.8, 3.0)], fill=stone, color="ink")
    a.polygon([(-0.9, 3.0), (0.9, 3.0), (0.9, 3.12), (-0.9, 3.12)], fill=tint("muted", 0.6), color="ink")
    a.label((0, 2.76), r"S = k\,\log W", pos="center", size="normalsize")
    # the bust: chest, neck, head, hair and beard
    skin, hair = tint("muted", 0.9), tint("muted", 0.45)
    a.path([(-0.55, 0.62), (-0.56, 0.98), (-0.42, 1.2), (-0.16, 1.32), (0.16, 1.32), (0.42, 1.2), (0.56, 0.98),
            (0.55, 0.62)], closed=True, fill=skin, color="ink")
    ph.ellipse(a, (0, 1.87), 0.3, 0.4, fill=hair, color="ink", width=style.CTRL)
    ph.ellipse(a, (0, 1.83), 0.235, 0.33, fill=skin, color="ink", width=style.CONSTR)
    a.path([(-0.25, 1.76), (-0.14, 1.70), (0, 1.735), (0.14, 1.70), (0.25, 1.76), (0.27, 1.5), (0.16, 1.27),
            (0, 1.2), (-0.16, 1.27), (-0.27, 1.5)], closed=True, fill=hair, color="ink", width=style.CTRL)
    a.path([(-0.07, 1.63), (0, 1.645), (0.07, 1.63)], color="ink", width=style.CTRL)
    for s in (-1, 1):
        a.circle((0.095 * s, 1.9), 0.05, color="ink", width=style.CONSTR)
        a.path([(0.05 * s, 1.99), (0.15 * s, 1.985)], color="ink", width=style.CTRL)
    a.path([(-0.045, 1.9), (0.045, 1.9)], color="ink", width=style.CONSTR)
    a.path([(0.0, 1.88), (0.035, 1.78), (0.0, 1.77)], color="ink", width=style.CONSTR)
    a.text((0, 0.4), "Ludwig Boltzmann", pos="center", size="footnotesize")
    a.label((0, 0.17), r"1844\,\text{--}\,1906", pos="center", size="footnotesize")
    a.caption = "the gravestone in Vienna"
    for i, heads in enumerate(ROWS):
        y = 2.95 - 0.5 * i
        b.label((-0.45, y), str(i + 1), pos="center", color="muted")
        for k in range(4):
            coin(b, (0.5 * k, y), 0.19, k in heads)
    b.caption = "two heads, six ways"
