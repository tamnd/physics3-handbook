"""Q1, front matter, fig:q1-timeline. The experiments and the ideas of the book on a time line from 1880 to 2000, each
with the chapter that studies it.

The years are those of the papers that the chapters cite (docs/plan/volumes/Q1.md, sections 3.4 and 4). The axis has
a break after 1935: above the break 1 inch is 25 years, below it 1 inch is 50 years, half the scale. The labels on each side of the axis are spread apart by the least squares under the constraint of a least gap
(the pool-adjacent-violators method), so that each label stays as near its year as the gap allows. The program checks
that every chapter of the book has at least one entry, and that each label stays inside the drawing.
"""

from phb.figlib import FULL, figure

EVENTS = [
    (1885, "Balmer", 8), (1887, "Hertz", 4), (1895, "Röntgen", 5), (1896, "Becquerel", 7),
    (1897, "J. J. Thomson", 1), (1900, "Lummer, Pringsheim", 1), (1900, "Planck", 3), (1905, "Einstein", 4),
    (1910, "Rutherford, Geiger", 7), (1911, "Rutherford", 6), (1913, "Geiger, Marsden", 6),
    (1913, "Bohr", 8), (1913, "Moseley", 5), (1914, "Franck, Hertz", 9), (1916, "Millikan", 4),
    (1922, "Stern, Gerlach", 10), (1923, "Compton", 5), (1924, "de Broglie", 11), (1926, "Schrödinger", 13),
    (1927, "Davisson, Germer", 11), (1927, "Heisenberg", 12), (1932, "Chadwick", 6), (1932, "Urey", 8),
    (1964, "Bertozzi", 2), (1965, "Penzias, Wilson", 3), (1969, "Shull", 12), (1990, "COBE FIRAS", 3),
    (1999, "Arndt", 11),
]
assert [y for y, *_ in EVENTS] == sorted(y for y, *_ in EVENTS)
assert {ch for *_, ch in EVENTS} == set(range(1, 14))
assert len(EVENTS) == 28                    # the count of the alt text
assert sum(1910 <= y <= 1927 for y, *_ in EVENTS) == 13     # the caption: thirteen entries in eighteen years

WIDTH, HEIGHT = FULL - 0.12, 3.36           # inches inside the padding: one unit of the drawing is one inch
XA = WIDTH / 2                              # the axis
Y0, Y1, K1 = HEIGHT - 0.08, 1880, 1 / 25    # the top of the axis, its first year, inches per year above the break
BREAK = 1935
Y_BREAK = Y0 - (BREAK - Y1) * K1
Y2, K2 = 1960, K1 / 2                       # below the break: from 1960, half the scale
Y_LOW = Y_BREAK - 0.16
END = 2000
GAP = 0.17                                  # the least vertical distance of two labels on one side


def y_of(year):
    return Y0 - (year - Y1) * K1 if year <= BREAK else Y_LOW - (year - Y2) * K2


def spread(anchors):
    """Positions as near the anchors (which go down) as possible, with each one at least GAP below the one before:
    the isotonic fit of anchor + i*GAP, which must not increase, by pooling adjacent violators."""
    b = [a + i * GAP for i, a in enumerate(anchors)]
    blocks = []                             # [mean, count]
    for v in b:
        blocks.append([v, 1])
        while len(blocks) > 1 and blocks[-1][0] > blocks[-2][0]:
            m2, n2 = blocks.pop()
            m1, n1 = blocks.pop()
            blocks.append([(m1 * n1 + m2 * n2) / (n1 + n2), n1 + n2])
    r = [m for m, n in blocks for _ in range(n)]
    return [ri - i * GAP for i, ri in enumerate(r)]


SIDES = {}
for side in (-1, 1):
    evs = [e for i, e in enumerate(EVENTS) if (1 if i % 2 else -1) == side]
    ys = spread([y_of(y) for y, *_ in evs])
    assert all(a - b >= GAP - 1e-9 for a, b in zip(ys, ys[1:]))
    assert ys[0] <= HEIGHT - 0.06 and ys[-1] >= 0.06
    SIDES[side] = list(zip(evs, ys))

ALT = ("A vertical time line from 1880 at the top to 2000 at the bottom, with a break in the axis after 1935. "
       "Dots on the axis mark the years of 28 experiments and ideas, each labelled with its year, the names of the "
       "people and the chapter in brackets, on the left and the right of the axis in turn. They go from Balmer in 1885 "
       "to Chadwick and Urey in 1932 above the break, and from Bertozzi in 1964 to Arndt in 1999 below it. Most dots "
       "above the break fall between 1910 and 1927.")


@figure("q1-front-timeline", size=(FULL, HEIGHT + 0.12), alt=ALT)
def timeline(c):
    c.view(0, WIDTH, 0, HEIGHT)
    c.segment((XA, Y0 + 0.05), (XA, Y_BREAK - 0.04), color="ink", width=0.6)
    c.path([(XA, Y_LOW + 0.04), (XA, y_of(END + 4))], color="ink", width=0.6, arrow="->")
    for yb in (Y_BREAK - 0.04, Y_LOW + 0.04):       # the break: two short slanted strokes
        c.segment((XA - 0.07, yb - 0.025), (XA + 0.07, yb + 0.025), color="ink", width=0.6)
    for side, items in SIDES.items():
        for (year, names, ch), y in items:
            ya = y_of(year)
            c.point((XA, ya), color="accent", r=1.8)
            c.path([(XA + side * 0.04, ya), (XA + side * 0.16, ya), (XA + side * 0.34, y), (XA + side * 0.4, y)],
                   color="muted", width=0.35)
            c.text((XA + side * 0.42, y), f"{year} {names} ({ch})", pos="right" if side > 0 else "left")
