"""Q1, Chapter 1, fig:cri-timeline. Some steps of classical physics from 1840 to 1905, in three rows."""

from phb.figlib import FULL, figure, style

ROWS = [
    ("Mechanics", [(1846, "Neptune found, 1846", "above")]),
    ("Electromagnetism", [(1856, "Weber and Kohlrausch, 1856", "above"), (1865, "Maxwell's equations, 1865", "below"),
                          (1888, "Hertz: radio waves, 1888", "above")]),
    ("Heat", [(1860, "Maxwell: speeds, 1860", "above"), (1877, "Boltzmann, 1877", "below"),
              (1900, "Kelvin's two clouds, 1900", "above")]),
]
assert all(1840 <= y <= 1905 for _, ev in ROWS for y, _, _ in ev)
X0, K = 0.0, 0.15          # the drawing x of the year 1840, and per year

ALT = ("A time line from 1840 to 1905 with three rows. The row for mechanics has the discovery of Neptune in "
       "1846. The row for electromagnetism has Weber and Kohlrausch measuring the ratio of the units in 1856, "
       "Maxwell's equations in 1865 and Hertz's radio waves in 1888. The row for heat has Maxwell's distribution"
       " of speeds in 1860, Boltzmann's work in 1877, and Kelvin's lecture on the two clouds in 1900.")


def x(year: float) -> float:
    return X0 + (year - 1840) * K


@figure("q1-01-timeline", size=(FULL, 2.4), alt=ALT)
def timeline(c):
    for i, (name, events) in enumerate(ROWS):
        y = 2.9 - 1.35 * i
        c.text((X0 - 0.2, y), name, pos="left", color="accent")
        c.segment((x(1840), y), (x(1905), y), color="light", width=style.CTRL)
        for year, what, side in events:
            c.point((x(year), y), color="accent", r=2.4)
            c.text((x(year), y + (0.1 if side == "above" else -0.1)), what, pos=side, size="footnotesize")
    c.path([(x(1840), -0.45), (x(1905), -0.45)], color="ink", width=style.AXIS, arrow="->")
    for year in range(1840, 1901, 10):
        c.tick((x(year), -0.45), (0, 1))
        c.label((x(year), -0.45), str(year), pos="below", size="footnotesize", tick=True)
