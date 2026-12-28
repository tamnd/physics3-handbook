"""S15, Chapter 7 (Conservation of momentum), sections 03 and 04: the numbers of the text, checked, and the shapes
that the figures share. Run this file to print the numbers.

The cases, with the positive direction to the right on the track:

- ex:mom-elastic-carts (fig:mom-collide, fig:mom-contact): a cart of 2.0 kg at 3.0 m/s hits a cart of 1.0 kg at rest,
  and the collision is elastic (the sticky case of the same carts is in section 02);
- the equal carts that swap their velocities (fig:mom-swap);
- the carts of section 01, 0.50 kg at 0.60 m/s on 1.0 kg at rest, which turn out to collide elastically, and the
  velocities after against the share m1 / (m1 + m2) of the mass (fig:mom-mass-ratio);
- ex:mom-tennis-e (fig:mom-bounce): a tennis ball dropped from 1.00 m, with simulated times between the clicks of the
  bounces, e = 0.75 and no air drag; the ITF bounce test (refs/itf2024.yaml);
- the answers of chk:mom-elastic and chk:mom-restitution.
"""

import math

try:
    import numpy as np
    from _s15_03a import open_arrow
    from phb.figlib import physics as ph
    from phb.figlib import style
except ImportError:  # the numbers below need none of them
    np = ph = style = open_arrow = None

G = 9.81


def elastic(m1, m2, v1, v2=0.0):
    """The velocities after an elastic collision on a line (der:mom-elastic-1d)."""
    u1 = ((m1 - m2) * v1 + 2 * m2 * v2) / (m1 + m2)
    u2 = ((m2 - m1) * v2 + 2 * m1 * v1) / (m1 + m2)
    return u1, u2


def kin(m, v):
    return 0.5 * m * v ** 2


# ---------------------------------------------------------------------------------------------- section 03
EL_M1, EL_M2, EL_V1 = 2.0, 1.0, 3.0
EL_U1, EL_U2 = elastic(EL_M1, EL_M2, EL_V1)
assert f"{EL_U1:.1f}" == "1.0" and f"{EL_U2:.1f}" == "4.0"
EL_P, EL_P2 = EL_M1 * EL_V1, EL_M1 * EL_U1 + EL_M2 * EL_U2
assert f"{EL_P:.1f}" == "6.0" and f"{EL_P2:.1f}" == "6.0"
EL_K, EL_K1, EL_K2 = kin(EL_M1, EL_V1), kin(EL_M1, EL_U1), kin(EL_M2, EL_U2)
assert f"{EL_K:.1f}" == "9.0" and f"{EL_K1:.1f}" == "1.0" and f"{EL_K2:.1f}" == "8.0"
assert abs(EL_K1 + EL_K2 - EL_K) < 1e-12
assert f"{EL_U2 - EL_U1:.1f}" == "3.0"            # separation speed = approach speed
EL_VC = EL_P / (EL_M1 + EL_M2)                    # the common velocity: sticky, or the moment of most squeeze
EL_KC = kin(EL_M1 + EL_M2, EL_VC)
EL_US = EL_K - EL_KC                              # stored in the bumpers at the moment of most squeeze
assert f"{EL_VC:.1f}" == "2.0" and f"{EL_KC:.1f}" == "6.0" and f"{EL_US:.1f}" == "3.0"

SW_M, SW_V = 1.0, 0.60                            # equal carts: the drawing of fig:mom-swap
assert elastic(SW_M, SW_M, SW_V) == (0.0, SW_V)
assert elastic(1.0, 1.0, 0.60, -0.20) == (-0.20, 0.60)  # any velocities: they swap

TC_M1, TC_M2, TC_V1 = 0.50, 1.0, 0.60             # the carts of section 01
TC_U1, TC_U2 = elastic(TC_M1, TC_M2, TC_V1)
assert f"{TC_U1:.2f}" == "-0.20" and f"{TC_U2:.2f}" == "0.40"
TC_K, TC_K1, TC_K2 = kin(TC_M1, TC_V1), kin(TC_M1, TC_U1), kin(TC_M2, TC_U2)
assert f"{TC_K:.3f}" == "0.090" and f"{TC_K1:.3f}" == "0.010" and f"{TC_K2:.3f}" == "0.080"


def ratios(f):
    """v1'/v1 and v2'/v1 for a cart 2 at rest, against the share f = m1 / (m1 + m2) of the mass."""
    return 2 * f - 1, 2 * f


for _f, (_m1, _m2) in ((1 / 3, (TC_M1, TC_M2)), (0.5, (1.0, 1.0)), (2 / 3, (EL_M1, EL_M2))):
    _u1, _u2 = elastic(_m1, _m2, 1.0)
    assert abs(ratios(_f)[0] - _u1) < 1e-12 and abs(ratios(_f)[1] - _u2) < 1e-12
assert abs(TC_U1 / TC_V1 - ratios(1 / 3)[0]) < 1e-12 and abs(EL_U2 / EL_V1 - ratios(2 / 3)[1]) < 1e-12
MR_DOTS = (1 / 3, 0.5, 2 / 3)                     # the dots of fig:mom-mass-ratio
_u1, _u2 = elastic(1000.0, 1.0, 1.0)              # heavy on light: v2' near 2 v1
assert f"{_u1:.3f}" == "0.998" and f"{_u2:.3f}" == "1.998"
_u1, _u2 = elastic(1.0, 1000.0, 1.0)              # light on heavy: v1' near -v1
assert f"{_u1:.3f}" == "-0.998" and f"{_u2:.3f}" == "0.002"

# ---------------------------------------------------------------------------------------------- section 04
BN_E, BN_H0 = 0.75, 1.00                          # the simulated ball
BN_V0 = math.sqrt(2 * G * BN_H0)
BN_T0 = BN_V0 / G                                 # the drop from rest to the first click
BN_FLIGHTS = [2 * BN_E ** n * BN_V0 / G for n in range(1, 6)]
BN_CLICKS = [BN_T0 + sum(BN_FLIGHTS[:n]) for n in range(6)]
assert f"{BN_T0:.4f}" == "0.4515"
assert [f"{t:.3f}" for t in BN_FLIGHTS[:3]] == ["0.677", "0.508", "0.381"]

TE_H0, TE_T1, TE_T2 = 1.00, 0.677, 0.508          # the printed readings of ex:mom-tennis-e
TE_E_T = TE_T2 / TE_T1
TE_H1 = G * TE_T1 ** 2 / 8                        # phyphox: h = g t^2 / 8
TE_E_H = math.sqrt(TE_H1 / TE_H0)
TE_H2 = G * TE_T2 ** 2 / 8
assert f"{TE_E_T:.3f}" == "0.750" and f"{TE_H1:.3f}" == "0.562" and f"{TE_E_H:.3f}" == "0.750"
assert f"{TE_H2:.3f}" == "0.316" and f"{TE_H2 / TE_H1:.3f}" == "0.563"
assert abs(TE_H1 - (G * TE_T1 / 2) ** 2 / (2 * G)) < 1e-12    # h = v^2/(2g) with v = g t / 2
ITF_H0, ITF_LO, ITF_HI = 254.0, 134.62, 147.32    # cm, refs/itf2024.yaml
ITF_E = (math.sqrt(ITF_LO / ITF_H0), math.sqrt(ITF_HI / ITF_H0))
assert f"{ITF_E[0]:.3f}" == "0.728" and f"{ITF_E[1]:.3f}" == "0.762"

# ---------------------------------------------------------------------------------------------- the checks
CHK_EL = {
    1: elastic(1.0, 1.0, 2.0),                    # (0, 2.0 m/s)
    2: elastic(3.0, 1.0, 2.0),                    # (1.0, 3.0) m/s
    3: (3.0 * 2.0, 3.0 * 1.0 + 1.0 * 3.0, kin(3.0, 2.0), kin(3.0, 1.0) + kin(1.0, 3.0)),
    4: elastic(0.0027, 7.0, 5.0),                 # a table-tennis ball on a bowling ball: back at nearly 5 m/s
    5: 4.0,                                       # separation speed = approach speed
}
assert CHK_EL[1] == (0.0, 2.0) and CHK_EL[2] == (1.0, 3.0) and CHK_EL[3] == (6.0, 6.0, 6.0, 6.0)
assert f"{CHK_EL[4][0]:.2f}" == "-5.00" and f"{CHK_EL[4][1]:.4f}" == "0.0039"

CHK_RE = {
    1: 4.0 / 5.0,                                 # 0.80
    2: (0.40 - 0.10) / (0.60 - 0.0),              # 0.50
    3: math.sqrt(1.28 / 2.0),                     # 0.80
    4: (0.60 / 0.80, G * 0.80 ** 2 / 8),          # 0.75 and 0.785 m
}
assert f"{CHK_RE[1]:.2f}" == "0.80" and f"{CHK_RE[2]:.2f}" == "0.50" and f"{CHK_RE[3]:.2f}" == "0.80"
assert f"{CHK_RE[4][0]:.2f}" == "0.75" and f"{CHK_RE[4][1]:.3f}" == "0.785"


# ---------------------------------------------------------------------------------------------- shapes
CART_W, CART_H = 0.8, 0.32


def cart(c, x, y, label=None, w=CART_W, h=CART_H):
    """A cart on the track line y, its middle at x, in grey so that the accent stays free for momentum."""
    return ph.cart(c, (x, y), w, h, label=label, color="muted")


def velocity(c, x, y, v, k, label=None, pos="above"):
    """A velocity on a line: an open arrow from x that is k units long for each m/s, with its label."""
    if abs(v) < 1e-12:
        return
    open_arrow(c, (x, y), (x + k * v, y))
    if label:
        c.label((x + k * v / 2, y + 0.06), label, pos=pos, gap=2)


def bars(c, x, y0, items, scale, w=0.22, total=None):
    """Bars on the base line y0: items are (dx, value, label, fill), each bar w wide with its middle at x + dx,
    scale units high for each unit of the value (down for a negative value), outlined in the colour of its fill
    (the part before a "!"), with its label (math) below the bar or the base line. total draws a dashed grey line
    at that value across the bars, the total that stays the same."""
    lo = x + min(it[0] for it in items) - w / 2 - 0.08
    hi = x + max(it[0] for it in items) + w / 2 + 0.08
    for dx, v, label, fill in items:
        a = x + dx - w / 2
        if abs(v) > 1e-12:
            c.path([(a, y0), (a + w, y0), (a + w, y0 + scale * v), (a, y0 + scale * v)], color=fill.split("!")[0],
                   width=style.CTRL, closed=True, fill=fill)
        if label:
            c.label((x + dx, y0 + min(0.0, scale * v)), label, pos="below", gap=2)
    c.path([(lo, y0), (hi, y0)], color="ink", width=style.AXIS)
    if total is not None:
        c.path([(lo, y0 + scale * total), (hi, y0 + scale * total)], color="muted", width=style.CONSTR,
               dash="dashed")


if __name__ == "__main__":
    print(f"elastic carts: v1' = {EL_U1:.2f}, v2' = {EL_U2:.2f} m/s; p = {EL_P:.2f} -> {EL_P2:.2f} kg m/s; "
          f"K = {EL_K:.2f} -> {EL_K1:.2f} + {EL_K2:.2f} J; common v = {EL_VC:.2f} m/s, K = {EL_KC:.2f} J, "
          f"stored {EL_US:.2f} J")
    print(f"section 01 carts: v1' = {TC_U1:.3f}, v2' = {TC_U2:.3f} m/s; K = {TC_K:.4f} -> {TC_K1:.4f} + "
          f"{TC_K2:.4f} J")
    print(f"bounce: fall {BN_T0:.4f} s, flights {[round(t, 4) for t in BN_FLIGHTS]}, clicks "
          f"{[round(t, 4) for t in BN_CLICKS]}")
    print(f"tennis: e(t) = {TE_E_T:.4f}, h1 = {TE_H1:.4f} m, e(h) = {TE_E_H:.4f}, h2 = {TE_H2:.4f} m, "
          f"h2/h1 = {TE_H2 / TE_H1:.4f}; ITF e {ITF_E[0]:.4f} to {ITF_E[1]:.4f}")
    print(f"chk:mom-elastic {CHK_EL}")
    print(f"chk:mom-restitution {CHK_RE}")
