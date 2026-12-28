"""S15, Chapter 7, fig:mom-collide (ex:mom-elastic-carts), the still of the moving figure mom-collide. A cart of
2.0 kg at 3.0 m/s hits a cart of 1.0 kg at rest, elastically, the positive direction to the right. (a) Before:
v_1 = 3.0 m/s, v_2 = 0; bars p_1 = 6.0, p_2 = 0, p_total = 6.0 kg m/s and K_1 = 9.0, K_2 = 0, K = 9.0 J. (b) After:
v_1' = 1.0 m/s, v_2' = 4.0 m/s; bars p_1' = 2.0, p_2' = 4.0, p_total' = 6.0 kg m/s and K_1' = 1.0, K_2' = 8.0,
K' = 9.0 J. The dashed lines are the totals, the same before and after. Velocities are open arrows at 0.25 units for
each m/s; the bars are 0.08 units for each kg m/s and 0.06 units for each J (two scales, not to be compared).
"""

from _s15_06a import positive
from _s15_07a import trolley
from _s15_07b import EL_K, EL_K1, EL_K2, EL_M1, EL_M2, EL_P, EL_U1, EL_U2, EL_V1, bars, velocity

from phb.figlib import figure

KV, KP, KK = 0.25, 0.08, 0.06
YT, YV, YB = 1.0, 1.42, 0.0         # the track, the velocity arrows, the base of the bars
X1, X2 = 0.6, 2.3
W1, W2 = 0.75, 0.55                 # the heavy cart is the longer one
DX = (0.0, 0.32, 0.8)
XP, XK = 0.3, 1.75
assert (EL_M1, EL_M2, EL_V1, EL_U1, EL_U2) == (2.0, 1.0, 3.0, 1.0, 4.0) and EL_P == 6.0 and EL_K == 9.0
assert (EL_K1, EL_K2) == (1.0, 8.0)

ALT = ("Two panels, each with two carts on a level track and two groups of bars below them. A thin arrow, marked "
       "positive, points to the right. (a) Before: a long cart, marked m 1, moves to the right with an open arrow "
       "v 1 = 3.0 m/s toward a short cart, marked m 2, at rest, v 2 = 0. The momentum bars are p 1, no bar for p 2, "
       "and p total as tall as p 1; the kinetic energy bars are K 1, no bar for K 2, and K as tall as K 1. (b) After: "
       "the long cart moves to the right with a short arrow v 1 prime = 1.0 m/s, and the short cart with a long "
       "arrow v 2 prime = 4.0 m/s. The momentum bars are a short p 1 prime, a taller p 2 prime and p total prime; "
       "the kinetic energy bars are a short K 1 prime, a tall K 2 prime and K prime. In each group a dashed line "
       "marks the total, and the total bars have the same height in both panels.")


def panel(c, v1, v2, l1, l2, p, k, names_p, names_k):
    c.path([(-0.05, YT), (3.0, YT)], color="ink", width=0.6)
    trolley(c, X1, YT, w=W1, h=0.2, label="m_1")
    trolley(c, X2, YT, w=W2, h=0.2, label="m_2")
    for x, v, lab in ((X1, v1, l1), (X2, v2, l2)):
        if v == 0:
            c.label((x, YV - 0.06), lab, pos="above", gap=0)
        else:
            velocity(c, x - KV * v / 2, YV, v, KV, lab)
    fp, fk = ("accent!20", "accent!20", "accent!55"), ("accent!20", "accent!20", "accent!55")
    bars(c, XP, YB, [(d, val, n, f) for d, val, n, f in zip(DX, p, names_p, fp, strict=True)], KP, total=EL_P)
    bars(c, XK, YB, [(d, val, n, f) for d, val, n, f in zip(DX, k, names_k, fk, strict=True)], KK, total=EL_K)
    c.text((XP + 0.4, YB - 0.42), "momentum", pos="below")
    c.text((XK + 0.4, YB - 0.42), "kinetic energy", pos="below")


@figure("s15-07-collide", size=(5.2, 2.3), panels=2, ratios=(1.0, 1.0), alt=ALT)
def fig(a, b):
    a.caption = "before"
    b.caption = "after"
    panel(a, EL_V1, 0.0, r"v_1 = 3.0\,\mathrm{m/s}", "v_2 = 0", (EL_P, 0.0, EL_P), (EL_K, 0.0, EL_K),
          ("p_1", "p_2", r"p_\text{total}"), ("K_1", "K_2", "K"))
    panel(b, EL_U1, EL_U2, r"v_1' = 1.0\,\mathrm{m/s}", r"v_2' = 4.0\,\mathrm{m/s}",
          (EL_M1 * EL_U1, EL_M2 * EL_U2, EL_P), (EL_K1, EL_K2, EL_K),
          ("p_1'", "p_2'", r"p_\text{total}'"), ("K_1'", "K_2'", "K'"))
    positive(a, (1.3, YV), 0.4)
