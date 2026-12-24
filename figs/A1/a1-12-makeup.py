"""A1, Chapter 12, fig:bbg-makeup. The make-up of the universe today as one bar: dark energy, dark matter and
ordinary matter, as fractions of the critical density.

The numbers are those of Planck 2018 results VI (planck2020, Table 2, TT,TE,EE+lowE+lensing): Omega_Lambda = 0.6847,
Omega_c h^2 = 0.1200 and Omega_b h^2 = 0.02237 with h = 0.6736, so that the dark matter is Omega_c = 0.2645 and the
ordinary matter (the nucleons and their electrons) Omega_b = 0.0493. The text rounds them to 68.5, 26.4 and 4.9
percent; the bar is drawn from these three numbers, so they fill it. Radiation and neutrinos, about 0.1 percent,
are too small to draw (a width of 0.4 pt).
"""

from phb.figlib import WIDE, figure, style

H = 0.6736
PARTS = [("dark energy", 68.5, 0.6847), ("dark matter", 26.4, 0.1200 / H ** 2), ("ordinary matter", 4.9,
                                                                                 0.02237 / H ** 2)]

assert all(round(100 * x, 1) == p for _, p, x in PARTS)
TOTAL = sum(p for _, p, _ in PARTS)
assert abs(TOTAL - 99.8) < 1e-9

L = 4.0                # the length of the bar, in the units of the canvas
BAR = 0.34             # its height

ALT = ("A single horizontal bar divided into three parts, the make-up of the universe today. Dark energy fills the "
       "left 68.5 percent of the bar, dark matter the next 26.4 percent, and ordinary matter, in colour, the last "
       "4.9 percent at the right end. Radiation and neutrinos are too small to show.")


@figure("a1-12-makeup", size=(WIDE, 0.95), aspect="auto", alt=ALT)
def makeup(c):
    x = 0.0
    fills = [("ink", 0.85), ("ink", 0.6), ("accent", 0.0)]
    mids = []
    for (name, pct, _), (col, k) in zip(PARTS, fills):
        w = L * pct / TOTAL
        c.region([(x, 0), (x + w, 0), (x + w, BAR), (x, BAR)], color=col, k=k, edge="ink", width=style.AXIS)
        mids.append(x + w / 2)
        x += w
    for j in range(2):
        name, pct, _ = PARTS[j]
        c.text((mids[j], BAR), name, pos="above", gap=3)
        c.text((mids[j], BAR / 2), f"{pct:.1f} percent", pos="center")
    name, pct, _ = PARTS[2]
    c.path([(mids[2], 0), (mids[2], -0.12)], color="ink", width=style.CONSTR)
    c.text((mids[2], -0.12), f"{name}, {pct:.1f} percent", pos="below left", gap=1)
