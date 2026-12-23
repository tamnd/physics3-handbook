"""Q1, Chapter 7, fig:dcy-u238-series. The uranium-238 series on the chart of the nuclides, with the neutron number N
across and the charge number Z up, and the half-lives of NUBASE2020 (data/Q1/nubase2020). Protactinium-234 enters in
its excited state 234Pa^m, whose half-life of 1.159 min is in the full NUBASE2020 table (the extract holds ground
states only). Side branches below 0.1 percent are left out. The Z axis is drawn 1.3 times the N axis, so that each
box holds its symbol."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import rows  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402

ALT = ("A chart with the neutron number N, from 124 to 146, across and the charge number Z, from 82 to 92, up. "
       "Fifteen boxes mark the members of the uranium-238 series, each with its symbol and half-life. They run from "
       "U-238 at the top right, 4.46 billion years, to Pb-206 at the bottom left, marked stable. Long arrows that go "
       "two down and two to the left mark the 8 alpha decays. Short arrows that go one up and one to the left mark "
       "the 6 beta decays. The box of Rn-222, 3.82 days, is shaded and labelled gas. A legend at the upper left "
       "gives the alpha step as minus 2 in N and in Z. It gives the beta minus step as minus 1 in N and plus 1 in Z.")

HALF = {(int(r["Z"]), int(r["A"])): float(r["half_life_s"]) for r in rows("nubase2020", "nubase2020")}
HALF[(91, 234)] = 1.159 * 60          # 234Pa^m, NUBASE2020
Y_, D_ = 3.1557e7, 86400.0
# (symbol, A, Z, half-life label, the half-life in the unit of the label, the unit in s, the place of the label)
CHAIN = [("U", 238, 92, r"4.46\times 10^{9}\ \mathrm{yr}", 4.46, 1e9 * Y_, (0.0, 0.8)),
         ("Th", 234, 90, r"24.1\ \mathrm{d}", 24.1, D_, "right"),
         ("Pa", 234, 91, r"1.16\ \mathrm{min}", 1.16, 60, (-1.0, -0.85)),
         ("U", 234, 92, r"246\,000\ \mathrm{yr}", 246, 1e3 * Y_, "left"),
         ("Th", 230, 90, r"75\,400\ \mathrm{yr}", 75.4, 1e3 * Y_, "left"),
         ("Ra", 226, 88, r"1600\ \mathrm{yr}", 1600, Y_, "right"),
         ("Rn", 222, 86, r"3.82\ \mathrm{d}", 3.82, D_, "right"),
         ("Po", 218, 84, r"3.10\ \mathrm{min}", 3.10, 60, "right"),
         ("Pb", 214, 82, r"27.1\ \mathrm{min}", 27.1, 60, "right"),
         ("Bi", 214, 83, r"19.9\ \mathrm{min}", 19.9, 60, (-1.0, -0.85)),
         ("Po", 214, 84, r"164\ \mu\mathrm{s}", 164, 1e-6, (0.0, 0.8)),
         ("Pb", 210, 82, r"22.2\ \mathrm{yr}", 22.2, Y_, (0.0, -0.8)),
         ("Bi", 210, 83, r"5.01\ \mathrm{d}", 5.01, D_, (1.0, 0.85)),
         ("Po", 210, 84, r"138\ \mathrm{d}", 138, D_, "left"),
         ("Pb", 206, 82, "stable", None, None, (0.0, -0.8))]
for s, a, z, _, v, u, _ in CHAIN[:-1]:
    t = HALF[(z, a)] / u
    assert abs(t - v) <= 0.0051 * v, (s, a, t, v)
assert (82, 206) not in HALF
NZ = [(a - z, z) for _, a, z, *_ in CHAIN]
STEPS = [(n1 - n0, z1 - z0) for (n0, z0), (n1, z1) in zip(NZ, NZ[1:])]
assert STEPS.count((-2, -2)) == 8 and STEPS.count((-1, 1)) == 6 and len(STEPS) == 14
assert len({n for n, _ in NZ}) == len(NZ)          # one member in each column

K = 1.3                  # the height of one step in Z, in steps of N
BW, BH = 0.8, 0.38       # the half width and half height of a box


def xy(n, z):
    return (n, K * z)


def box(c, n, z, **kw):
    x, y = xy(n, z)
    c.region([(x - BW, y - BH), (x + BW, y - BH), (x + BW, y + BH), (x - BW, y + BH)], **kw)


def edge_arrow(c, p, q, color):
    """An arrow from the box at p to the box at q, from edge to edge."""
    (x0, y0), (x1, y1) = xy(*p), xy(*q)
    dx, dy = x1 - x0, y1 - y0
    t = min(BW / abs(dx), BH / abs(dy)) + 0.03
    c.arrow((x0 + t * dx, y0 + t * dy), (x1 - t * dx, y1 - t * dy), color=color, width=style.VECTOR)


@figure("q1-07-u238-series", size=(FULL, 3.6), alt=ALT)
def series(c):
    for n in range(124, 147, 2):
        c.label(xy(n, 80.9), str(n), pos="below", tick=True)
    for z in range(82, 93, 2):
        c.label((122.9, K * z), str(z), pos="left", tick=True)
    c.label((147.3, K * 80.9), "N", pos="right")
    c.label((123.0, K * 92.8), "Z", pos="above")
    c.segment((123.0, K * 80.9), (147.0, K * 80.9), color="ink", width=style.AXIS)
    c.segment((123.0, K * 80.9), (123.0, K * 92.8), color="ink", width=style.AXIS)
    for (s, a, z, lab, *_, where), (n, _) in zip(CHAIN, NZ, strict=True):
        gas = s == "Rn"
        box(c, n, z, color="series3" if gas else "ink", k=0.6 if gas else 0.82, edge="ink")
        x, y = xy(n, z)
        c.label((x, y), rf"{{}}^{{{a}}}\mathrm{{{s}}}" + (r"^{\mathrm{m}}" if s == "Pa" else ""), pos="center", gap=0)
        math = lab != "stable"
        if where == "right":
            c.label((x + BW, y), lab, pos="right", gap=2.0, math=math)
        elif where == "left":
            c.label((x - BW, y), lab, pos="left", gap=2.0, math=math)
        else:
            c.label((x + where[0], y + where[1]), lab, pos="center", gap=0, math=math)
        if gas:
            c.text((x - BW, y), "gas", pos="left", gap=2.0)
    for p, q in zip(NZ, NZ[1:]):
        alpha = q[1] - p[1] == -2
        edge_arrow(c, p, q, "series1" if alpha else "series2")
    c.label((123.6, K * 91.6), r"\alpha:\ \Delta N = -2,\ \Delta Z = -2", pos="right", color="series1")
    c.label((123.6, K * 90.6), r"\beta^-:\ \Delta N = -1,\ \Delta Z = +1", pos="right", color="series2")
