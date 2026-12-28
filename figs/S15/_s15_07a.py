"""S15, Chapter 7 (Conservation of momentum), the opening and sections 01 and 02: the numbers of the text, checked,
and the shapes that the figures share. Run this file to print the numbers.

The cases (the positive direction is to the right in each):

- ex:mom-two-carts (fig:mom-two-carts): a cart of 0.50 kg at 0.60 m/s hits a cart of 1.0 kg at rest on a level
  track, and moves back at 0.20 m/s after the hit;
- ex:mom-sticky (fig:mom-sticky): a cart of 2.0 kg at 3.0 m/s sticks to a cart of 1.0 kg at rest;
- ex:mom-parked (fig:mom-parked): a car of 1500 kg at 50 km/h hits a parked car of 1000 kg and locks to it
  (typical values, not measured ones);
- fig:mom-k-lost: the fraction of the kinetic energy kept, m1 / (m1 + m2), when the target is at rest;
- the answers of chk:mom-ready, chk:mom-two-carts and chk:mom-sticky.
"""

try:
    import numpy as np
    from phb.figlib import style
    from phb.figlib import physics as ph
except ImportError:  # the numbers below need neither
    np = style = ph = None


def f2(x):
    return f"{x:.2f}"


# ------------------------------------------------------------------------------------------- section 01
M1, V1, M2, V2, V1P = 0.50, 0.60, 1.0, 0.0, -0.20
P1, P2 = M1 * V1, M2 * V2
PT = P1 + P2
P1P = M1 * V1P
P2P = PT - P1P
V2P = P2P / M2
DP1, DP2 = P1P - P1, P2P - P2
assert f2(PT) == "0.30" and f2(P1P) == "-0.10" and f2(P2P) == "0.40" and f2(V2P) == "0.40"
assert f2(DP1) == "-0.40" and f2(DP2) == "0.40" and abs(DP1 + DP2) < 1e-12
V2P_STOP = PT / M2                                # the limit: cart 1 stops at the hit
assert f2(V2P_STOP) == "0.30" and V2P > V2P_STOP

# ------------------------------------------------------------------------------------------- section 02
S_M1, S_V1, S_M2, S_V2 = 2.0, 3.0, 1.0, 0.0
S_PT = S_M1 * S_V1 + S_M2 * S_V2
S_VP = S_PT / (S_M1 + S_M2)                       # eq:mom-sticky
S_K = 0.5 * S_M1 * S_V1 ** 2 + 0.5 * S_M2 * S_V2 ** 2
S_KP = 0.5 * (S_M1 + S_M2) * S_VP ** 2
S_DK = S_KP - S_K
assert S_PT == 6.0 and S_VP == 2.0 and S_K == 9.0 and S_KP == 6.0 and S_DK == -3.0
assert abs(-S_DK / S_K - 1 / 3) < 1e-12 and abs(S_KP / S_K - S_M1 / (S_M1 + S_M2)) < 1e-12


def kept(r):
    """The fraction K'/K of a sticky collision on a target at rest, against r = m2 / m1."""
    return 1.0 / (1.0 + r)


for _r in (0.5, 1.0, 2.0, 1000.0 / 1500.0):
    _m1, _v = 1.0, 1.0
    _vp = _m1 * _v / (_m1 + _r * _m1)
    assert abs(0.5 * (_m1 + _r * _m1) * _vp ** 2 / (0.5 * _m1 * _v ** 2) - kept(_r)) < 1e-12
assert kept(1.0) == 0.5 and kept(0.0) == 1.0

C_M1, C_KMH, C_M2 = 1500.0, 50.0, 1000.0
C_V = round(C_KMH / 3.6, 1)                       # the printed 13.9 m/s
assert f"{C_KMH / 3.6:.2f}" == "13.89" and f"{C_V:.1f}" == "13.9"
C_VP = C_M1 * C_V / (C_M1 + C_M2)
C_K = 0.5 * C_M1 * C_V ** 2
C_KP = 0.5 * (C_M1 + C_M2) * C_VP ** 2
C_LOST = C_K - C_KP
assert f"{C_VP:.1f}" == "8.3" and f"{C_VP * 3.6:.0f}" == "30"
assert f"{C_K / 1000:.0f}" == "145" and f"{C_KP / 1000:.0f}" == "87" and f"{C_LOST / 1000:.0f}" == "58"
assert abs(C_LOST / C_K - 0.40) < 1e-12 and abs(C_KP / C_K - kept(C_M2 / C_M1)) < 1e-12
assert f"{C_M1 / (C_M1 + C_M2):.2f}" == "0.60"
# the same from the unrounded 50 km/h
_v = C_KMH / 3.6
assert f"{C_M1 * _v / 2500:.1f}" == "8.3" and f"{0.5 * C_M1 * _v ** 2 / 1000:.0f}" == "145"
assert f"{0.4 * 0.5 * C_M1 * _v ** 2 / 1000:.0f}" == "58" and f"{0.6 * 0.5 * C_M1 * _v ** 2 / 1000:.0f}" == "87"

# ------------------------------------------------------------------------------------------- the checks
CHK_READY = {
    1: 0.50 * -0.80,                              # -0.40 kg m/s
    2: -1.0 - 2.0,                                # -3.0 N s
    3: -6.0,                                      # 6.0 N to the left
    4: 0.5 * 1.5 * 2.0 ** 2,                      # 3.0 J
    5: (3, 4),                                    # x + y = 7, 2x + y = 10
}
assert f2(CHK_READY[1]) == "-0.40" and CHK_READY[2] == -3.0 and CHK_READY[4] == 3.0
_x, _y = CHK_READY[5]
assert _x + _y == 7 and 2 * _x + _y == 10

CHK_TWO = {
    2: 0.60,                                      # kg m/s, the change of cart 2
    3: (1.0 * 0.50 + 2.0 * -0.25, (1.0 * 0.50 + 2.0 * -0.25 - 1.0 * -0.30) / 2.0),   # 0 and +0.15 m/s
    5: (0.20 * 0.010, 0.20 * 0.010 / 0.30),       # 0.0020 N s, under 1 % of 0.30 kg m/s
}
assert CHK_TWO[3][0] == 0 and f2(CHK_TWO[3][1]) == "0.15"
assert f"{CHK_TWO[5][0]:.4f}" == "0.0020" and CHK_TWO[5][1] < 0.01

CHK_STICKY = {
    1: (1.0 * 2.0 / 2.0, 0.5 * 1.0 * 2.0 ** 2, 0.5 * 2.0 * 1.0 ** 2),             # 1.0 m/s, 2.0 J, 1.0 J
    2: ((1.0 * 1.0 + 1.0 * -1.0) / 2.0, 2 * 0.5 * 1.0 * 1.0 ** 2),                # 0, 1.0 J all lost
    3: (0.020 * 5.0 / 0.50, 0.020 / 0.50),                                         # 0.20 m/s, 4 % kept
    5: (1.5 * 0.40 + 0.50 * 0.20) / 2.0,                                           # 0.35 m/s
}
assert CHK_STICKY[1] == (1.0, 2.0, 1.0) and CHK_STICKY[2] == (0.0, 1.0)
assert f2(CHK_STICKY[3][0]) == "0.20" and f2(CHK_STICKY[3][1]) == "0.04" and f2(CHK_STICKY[5]) == "0.35"


# ------------------------------------------------------------------------------------------- shapes
CW, CH = 0.62, 0.2                                # the width and the height of the body of a class cart


def trolley(c, x, y, w=CW, h=CH, label=None, r=None):
    """A class cart on a track, seen from the side, the middle of its wheels at x on the line y, with a light grey
    body (no accent, so that the same figure may hold forces in the series colours), wheels of radius r (0.1 w if
    not given). Gives back the Body."""
    return ph.cart(c, (x, y), w=w, h=h, r=r, color="muted", label=label)


def pair_marks(c, p, v, n=1, color="ink"):
    """The mark of one interaction pair: n small strokes across the middle of the arrow from p along v (as
    pair_marks of S14 Chapter 8)."""
    p, v = np.asarray(p, float), np.asarray(v, float)
    c.equal_marks(tuple(p + 0.4 * v), tuple(p + 0.6 * v), n=n, color=color)


def dashed_box(c, x0, y0, x1, y1, r=0.06):
    """The boundary of a system: a dashed rounded box (as in S14 Chapter 8)."""
    c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=style.CTRL, dash="dashed")


def track(c, x0, x1, y=0.0):
    """A level track from x0 to x1 at the height y."""
    ph.ground(c, x0, x1, y)


if __name__ == "__main__":
    print(f"two carts: p_total = {PT:.2f}, p1' = {P1P:.2f}, p2' = {P2P:.2f} kg m/s, v2' = {V2P:.2f} m/s, "
          f"dp1 = {DP1:+.2f}, dp2 = {DP2:+.2f} kg m/s; cart 1 stops: v2' = {V2P_STOP:.2f} m/s")
    print(f"sticky: p = {S_PT:.1f} kg m/s, v' = {S_VP:.1f} m/s, K = {S_K:.1f} J, K' = {S_KP:.1f} J, "
          f"dK = {S_DK:.1f} J, lost {-S_DK / S_K:.3f}, kept {S_KP / S_K:.3f}")
    print(f"parked: v = {C_KMH:.0f} km/h = {C_V:.1f} m/s, v' = {C_VP:.2f} m/s = {C_VP * 3.6:.1f} km/h, "
          f"K = {C_K:.0f} J, K' = {C_KP:.0f} J, lost {C_LOST:.0f} J ({C_LOST / C_K:.2f})")
    print("kept fraction at m2/m1 = 0.5, 1, 2:", [round(kept(r), 3) for r in (0.5, 1.0, 2.0)])
    print("chk ready", CHK_READY)
    print("chk two carts", CHK_TWO)
    print("chk sticky", CHK_STICKY)
