"""E1, Chapter 1, fig:chg-tape-test. The tape experiments: like strips repel, unlike strips attract.

Three panels of two strips hanging from a shelf: two T strips swing apart, two B strips swing apart, a T strip and a
B strip swing together. The arrow on each strip is the electric force on it from the other strip, equal in size and
opposite in direction on the two strips.
"""

from _e1_01 import strip

from phb.figlib import FULL, figure, style, tint

TOP, L = 0.0, 2.2
COL = {"T": "series2", "B": "series4"}
CASES = [("T", "T", 1), ("B", "B", 1), ("T", "B", -1)]   # +1 repel, -1 attract

ALT = ("Three panels of hanging tape strips. In the first panel two T strips bend away from each other. In the second "
       "panel two B strips bend away from each other. In the third panel a T strip and a B strip bend towards each "
       "other. Arrows show the force on each strip.")


def panel(c, left, right, rep):
    c.polygon([(-1.25, TOP), (1.25, TOP), (1.25, TOP + 0.18), (-1.25, TOP + 0.18)], color="ink",
              width=style.CTRL, fill=tint("muted", 0.75))
    for side, name in ((-1, left), (1, right)):
        x0 = 0.32 * side
        x1 = x0 + (0.42 if rep > 0 else -0.1) * side
        bottom = (x1, TOP - L)
        strip(c, (x0, TOP), bottom, w=0.2, color=COL[name])
        c.text((x1, TOP - L), name, pos="below", size="small")
        y = TOP - L + 0.45
        xs = x0 + (x1 - x0) * (L - 0.45) / L
        if rep > 0:   # pushed away: the arrow starts at the strip and points outwards
            c.arrow((xs + 0.13 * side, y), (xs + 0.63 * side, y), color="series3", width=style.VECTOR)
        else:         # pulled in: the arrow points inwards and ends at the strip
            c.arrow((xs + 0.63 * side, y), (xs + 0.13 * side, y), color="series3", width=style.VECTOR)
    c.caption = "repel" if rep > 0 else "attract"


@figure("e1-01-tape-test", size=(FULL, 1.9), panels=3, alt=ALT)
def tape(a, b, c):
    for cv, (l, r, rep) in zip((a, b, c), CASES):
        panel(cv, l, r, rep)
