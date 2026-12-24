"""B1, Chapter 11, fig:wth-parcel, Section 3 (rising air). A sketch of a parcel of air rising from warm ground: the
same air drawn at three heights as a dashed circle that grows as the pressure around it falls, and a cumulus cloud
where it reaches its dew point. Not to scale."""

import math

from phb.figlib import figure

ALT = ("A sketch, not to scale. Warm ground at the bottom, with wavy lines rising from it. Above it, three dashed "
       "circles one above the other, each larger than the one below, joined by upward arrows. A last arrow leads up "
       "to a puffy cloud with a flat base at the top. Labels on the right read, from the bottom: "
       "warm ground heats the air; the parcel "
       "rises; the pressure falls, so it expands and cools; at its dew point the vapour condenses: a cloud.")


@figure("b1-11-parcel", size=(4.4, 3.0), alt=ALT)
def parcel(c):
    c.region([(-0.4, -0.25), (4.6, -0.25), (4.6, 0.0), (-0.4, 0.0)], color="accent", k=0.6)
    for x in (0.5, 1.0, 1.5):
        c.curve([(x + 0.06 * math.sin(6 * y), y) for y in [0.05 + 0.45 * k / 20 for k in range(21)]],
                color="accent", width=0.6)
    for y, r in ((0.9, 0.28), (2.0, 0.36), (3.15, 0.44)):
        c.circle((1.0, y), r, dash="dashed", color="ink", width=0.8)
    c.arrow((1.0, 1.22), (1.0, 1.6), color="ink", width=0.8)
    c.arrow((1.0, 2.40), (1.0, 2.67), color="ink", width=0.8)
    c.arrow((1.0, 3.6), (1.0, 3.83), color="ink", width=0.8)
    base, top = 3.85, []
    for k in range(61):
        x = 0.1 + 1.8 * k / 60
        y = base
        for cx, r in ((0.45, 0.3), (1.0, 0.5), (1.55, 0.32)):
            if abs(x - cx) < r:
                y = max(y, base + math.sqrt(r * r - (x - cx) ** 2))
        top.append((x, y))
    c.region([(0.1, base), (1.9, base)] + top[::-1], color="muted", k=0.85, edge="ink", width=0.6)
    for y, words in ((0.25, "warm ground heats the air"), (0.9, "the parcel rises"),
                     (2.0, "the pressure falls, so it expands and cools"),
                     (3.15, "at its dew point the vapour condenses"), (4.05, "a cloud")):
        c.text((2.0, y), words, pos="right")
    c.view(-0.4, 6.4, -0.3, 4.4)
