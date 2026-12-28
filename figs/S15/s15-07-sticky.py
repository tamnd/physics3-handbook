"""S15, Chapter 7, fig:mom-sticky (ex:mom-sticky), the positive direction to the right. A cart of 2.0 kg at 3.0 m/s
sticks to a cart of 1.0 kg at rest (Velcro pads on the faces that meet), and the two move on at v' = 2.0 m/s. (a) Two
rows, before and after, with open arrows for the velocities (0.25 units for each m/s) and an arrow with a hollow head
for the total momentum, 6.0 kg m/s in both rows (0.15 units for each kg m/s). (b) Bars of the total kinetic energy:
K = 9.0 J before, K' = 6.0 J after; the dashed outline on the bar K' is the 3.0 J that goes. The bars are in the
accent, as the momentum arrows: the figure uses no series colour.
"""

from _s15_03a import open_arrow
from _s15_06a import mom_arrow, positive
from _s15_07a import S_K, S_KP, S_M1, S_M2, S_PT, S_V1, S_VP, trolley

from phb.figlib import figure, style
from phb.figlib import physics as ph

KV, KP, KK = 0.25, 0.15, 0.1        # units for each m/s, each kg m/s and each J
W1, W2, H1, H2 = 0.75, 0.58, 0.22, 0.2
YB, YA = 1.05, 0.0
XP = 2.45                           # the start of the momentum arrows
assert (S_M1, S_M2, S_V1, S_VP, S_PT, S_K, S_KP) == (2.0, 1.0, 3.0, 2.0, 6.0, 9.0, 6.0)

ALT = ("Two panels. (a) Two rows. In the top row a cart marked 2.0 kg moves to the right with an open arrow "
       "v 1 = 3.0 m/s toward a smaller cart marked 1.0 kg and v 2 = 0; the faces that meet have dark pads. In "
       "the bottom row the two carts are joined and move to the right with a shorter open arrow v prime = 2.0 m/s. "
       "To the right of each row an arrow with a hollow head points to the right, marked p total in the top row "
       "and p total prime in the bottom row; the two arrows have the same length. A thin arrow, marked positive, "
       "points to the right. (b) Two bars: K, 9.0 J, and a shorter bar K prime, 6.0 J. A dashed outline on top of "
       "the bar K prime reaches the height of the bar K and is marked delta K = -3.0 J.")


def pad(c, x, y, h):
    """A dark Velcro pad on the face of a cart at x, from the height y, h high."""
    c.path([(x - 0.02, y), (x + 0.02, y), (x + 0.02, y + h), (x - 0.02, y + h)], color="ink", width=style.CTRL,
           closed=True, fill="ink!60")


def pair(c, y, x1, x2):
    c.path([(0.0, y), (2.25, y)], color="ink", width=0.6)
    b1 = trolley(c, x1, y, w=W1, h=H1, label=r"2.0\,\mathrm{kg}")
    trolley(c, x2, y, w=W2, h=H2, label=r"1.0\,\mathrm{kg}")
    yb = b1.center[1] - H2 / 2
    pad(c, x1 + W1 / 2, yb, H2 * 0.8)
    pad(c, x2 - W2 / 2, yb, H2 * 0.8)


def rows(a):
    x1, x2 = 0.5, 1.85
    pair(a, YB, x1, x2)
    ya = YB + 0.5
    open_arrow(a, (x1 - KV * S_V1 / 2, ya), (x1 + KV * S_V1 / 2, ya))
    a.label((x1, ya + 0.08), r"v_1 = 3.0\,\mathrm{m/s}", pos="above", gap=3)
    a.label((x2, ya - 0.06), "v_2 = 0", pos="above", gap=0)
    x1 = 0.85
    x2 = x1 + W1 / 2 + 0.04 + W2 / 2
    pair(a, YA, x1, x2)
    xm = x1 + W1 / 2 + 0.02
    ya = YA + 0.5
    open_arrow(a, (xm - KV * S_VP / 2, ya), (xm + KV * S_VP / 2, ya))
    a.label((xm, ya + 0.08), r"v' = 2.0\,\mathrm{m/s}", pos="above", gap=3)
    for y, lab in ((YB + 0.22, r"p_\text{total}"), (YA + 0.22, r"p_\text{total}'")):
        mom_arrow(a, (XP, y), (XP + KP * S_PT, y))
        a.label((XP + KP * S_PT / 2, y + 0.05), lab, pos="above", gap=3, color="accent")
    positive(a, (XP + 0.1, YA - 0.3), 0.6)


def bars(b):
    y0, w = 0.0, 0.3
    ph.energy_bars(b, (0.2, y0), [S_K, S_KP], labels=["K", "K'"], scale=KK, w=w, gap=0.25)
    b.label((0.2 + w / 2, y0 + KK * S_K / 2), r"9.0\,\mathrm{J}", pos="center")
    x = 0.2 + w + 0.25
    b.path([(x, y0 + KK * S_KP), (x, y0 + KK * S_K), (x + w, y0 + KK * S_K), (x + w, y0 + KK * S_KP)],
           color="accent", width=style.CTRL, dash="dashed")
    b.label((x + w / 2, y0 + KK * S_KP / 2), r"6.0\,\mathrm{J}", pos="center")
    b.label((x + w / 2, y0 + KK * S_K), r"\Delta K = -3.0\,\mathrm{J}", pos="above", gap=3)


@figure("s15-07-sticky", size=(5.2, 2.15), panels=2, ratios=(1.7, 1.0), alt=ALT)
def fig(a, b):
    a.caption = "the carts"
    b.caption = "kinetic energy"
    rows(a)
    bars(b)
