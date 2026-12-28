"""S15, Chapter 7, fig:mom-two-carts (ex:mom-two-carts), the positive direction to the right. A cart of 0.50 kg at
0.60 m/s hits a cart of 1.0 kg at rest and moves back at 0.20 m/s; the second cart moves off at 0.40 m/s. (a) Three
rows: before, after, and the changes of momentum, delta p_1 = -0.40 kg m/s and delta p_2 = +0.40 kg m/s, as arrows
with hollow heads of the same length and opposite directions. The velocities are open arrows at 1.2 units for each
m/s, the momenta at 1.5 units for each kg m/s. (b) Bars of momentum: before p_1 = 0.30, p_2 = 0; after
p_1' = -0.10 (below the axis), p_2' = 0.40 kg m/s; the dashed line is p_total = 0.30 kg m/s, the same before and
after.
"""

from _s15_03a import open_arrow
from _s15_06a import mom_arrow, positive
from _s15_07a import DP1, DP2, M1, M2, P1, P1P, P2, P2P, PT, V1, V1P, V2P, trolley

from phb.figlib import figure
from phb.figlib import physics as ph

KV, KP, KB = 1.2, 1.5, 1.6      # units for each m/s (velocities), kg m/s (arrows) and kg m/s (bars)
XA, XB = 0.6, 2.25              # the two carts
YB, YA, YD = 1.72, 0.75, 0.0     # the rows
assert (M1, M2, V1, V1P) == (0.50, 1.0, 0.60, -0.20) and abs(PT - 0.30) < 1e-12 and abs(DP1 + DP2) < 1e-12

ALT = ("Two panels. (a) Three rows. In the top row a small cart, marked m 1, moves to the right with an open arrow "
       "v 1 = 0.60 m/s, toward a larger cart, marked m 2 and v 2 = 0. In the middle row the small cart moves to the "
       "left with a short open arrow v 1 prime = -0.20 m/s, and the large cart moves to the right with an open "
       "arrow v 2 prime = 0.40 m/s. In the bottom row two arrows with hollow heads have the same length: delta p 1 "
       "points to the left and delta p 2 points to the right. A thin arrow, marked positive, points to the right. "
       "(b) A bar chart in two groups, before and after. Before: a bar p 1 above the axis and no bar for p 2. "
       "After: a short bar p 1 prime below the axis and a tall bar p 2 prime above it. A dashed line marked "
       "p total runs across both groups at the height of the bar p 1.")


def row(c, y, v1, v2, l1, l2):
    for x in (XA, XB):
        c.path([(x - 0.55, y), (x + 0.55, y)], color="ink", width=0.6)
    trolley(c, XA, y, w=0.5, h=0.16, label="m_1")
    trolley(c, XB, y, w=0.7, h=0.2, label="m_2")
    ya = y + 0.45
    for x, v, lab in ((XA, v1, l1), (XB, v2, l2)):
        if v == 0:
            c.label((x, ya - 0.06), lab, pos="above", gap=0)
            continue
        x0 = x - KV * v / 2
        open_arrow(c, (x0, ya), (x0 + KV * v, ya))
        c.label((x, ya + 0.08), lab, pos="above", gap=3)


def rows(a):
    row(a, YB, V1, 0.0, r"v_1 = 0.60\,\mathrm{m/s}", "v_2 = 0")
    row(a, YA, V1P, V2P, r"v_1' = -0.20\,\mathrm{m/s}", r"v_2' = 0.40\,\mathrm{m/s}")
    for x, dp, lab in ((XA, DP1, r"\Delta p_1"), (XB, DP2, r"\Delta p_2")):
        x0 = x - KP * dp / 2
        mom_arrow(a, (x0, YD), (x0 + KP * dp, YD))
        a.label((x, YD + 0.06), lab, pos="above", gap=3, color="accent")
    positive(a, (1.15, YD - 0.05), 0.5)


def bars(b):
    y0 = 0.62
    x = ph.energy_bars(b, (0.15, y0), [P1, P2], labels=["p_1", "p_2"], scale=KB, w=0.24, gap=0.12, total=PT)
    b.text((0.15 + 0.3, y0 + KB * 0.4 + 0.2), "before", pos="center")
    x2 = x + 0.25
    x3 = ph.energy_bars(b, (x2, y0), [P1P, P2P], labels=["p_1'", "p_2'"], scale=KB, w=0.24, gap=0.12, total=PT)
    b.text((x2 + 0.3, y0 + KB * 0.4 + 0.2), "after", pos="center")
    b.label((x3, y0 + KB * PT), r"p_\text{total}", pos="right", gap=3, color="muted")


@figure("s15-07-two-carts", size=(5.2, 2.4), panels=2, ratios=(1.45, 1.0), alt=ALT)
def fig(a, b):
    a.caption = "the carts"
    b.caption = "momentum"
    rows(a)
    bars(b)
