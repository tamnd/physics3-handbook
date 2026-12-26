"""S15, Chapter 7 (Conservation of momentum), sections 05 and 06: the numbers of the text, checked, and the shapes
that the figures share. Run this file to print the numbers.

The cases:

- ex:mom-skater (fig:mom-skater): a skater of 50 kg at rest on ice throws a ball of 2.0 kg forward at 10 m/s, and
  recoils at 0.40 m/s (the positive direction is the direction of the throw);
- fig:mom-explosion: a spring pushes apart two carts of masses 2m and m at rest; they leave with momenta of the
  same size in opposite directions, the light cart at twice the speed;
- DART and Dimorphos (fig:mom-dart), from data/M1/dart-dimorphos (Cheng et al. 2023, Thomas et al. 2023): the
  momentum of DART, its part along the track of Dimorphos, the mass of Dimorphos from its size and an assumed
  density, the change of velocity without ejecta, and the factor of the measured change;
- ex:mom-pool (fig:mom-pool, fig:mom-pool-parts, fig:mom-triangle): a ball at 2.0 m/s along +x hits an equal ball
  at rest; after, ball 1 moves at 30 degrees above +x and ball 2 at 60 degrees below; speeds 1.7 and 1.0 m/s;
- the answers of chk:mom-recoil and chk:mom-two-dimensions.
"""

import math

try:
    import numpy as np
    from phb.figlib import style
    from phb.figlib import physics as ph
except ImportError:  # the numbers below need neither
    np = style = ph = None


def f2(x):
    return f"{x:.2f}"


def cosd(a):
    return math.cos(math.radians(a))


def sind(a):
    return math.sin(math.radians(a))


# ------------------------------------------------------------------------------------------- section 05
SK_M, BL_M, BL_V = 50.0, 2.0, 10.0               # skater, ball, ball velocity after the throw
BL_P = BL_M * BL_V
SK_V = -BL_P / SK_M                               # eq:mom-recoil, the total stays zero
SK_P = SK_M * SK_V
assert BL_P == 20.0 and f2(SK_V) == "-0.40" and abs(SK_P + BL_P) < 1e-12
BL_K = 0.5 * BL_M * BL_V ** 2
SK_K = 0.5 * SK_M * SK_V ** 2
assert f"{BL_K:.0f}" == "100" and f"{SK_K:.1f}" == "4.0" and f"{BL_K + SK_K:.0f}" == "104"
assert abs(SK_K / BL_K - BL_M / SK_M) < 1e-12     # the kinetic energies share as 1/m

# the explosion of fig:mom-explosion: masses 2m and m, from rest
EX_M1, EX_M2 = 2.0, 1.0
EX_V2 = 1.0
EX_V1 = -EX_M2 * EX_V2 / EX_M1
assert EX_V1 == -0.5 and EX_M1 * EX_V1 + EX_M2 * EX_V2 == 0.0

# DART and Dimorphos (data/M1/dart-dimorphos/extract/dart.csv)
D_M = 579.4                                       # kg, the mass of DART at the hit
D_V = 6144.8                                      # m/s, the speed of DART relative to Dimorphos
D_ANGLE = 14.05                                   # degrees, between the path of DART and the track
D_AXES = (177.0, 174.0, 116.0)                    # m, the axes of Dimorphos
D_RHO = 2400.0                                    # kg/m3, an assumed density (1500 to 3300)
D_SEP = 1206.0                                    # m, Didymos to Dimorphos before the hit
T_PRE, T_POST, T_CHANGE = 11.92148, 11.372, -33.0  # h, h, min (Thomas et al. 2023)
DV_MEASURED = 2.70                                # mm/s, along the track (Cheng et al. 2023)
BETA_CHENG = 3.61                                 # Cheng et al. 2023, at 2400 kg/m3 (2.2 at 1500, 4.9 at 3300)

D_P = D_M * D_V
D_VT = D_V * cosd(D_ANGLE)
D_PT = D_M * D_VT
VOL = math.pi / 6 * D_AXES[0] * D_AXES[1] * D_AXES[2]
MD = D_RHO * VOL
DV_PLAIN = D_PT / (MD + D_M) * 1000              # mm/s, DART sticks, no ejecta
FACTOR = DV_MEASURED / DV_PLAIN
V_ORBIT = 2 * math.pi * D_SEP / (T_PRE * 3600)
assert f"{D_V / 1000:.2f}" == "6.14" and f"{D_VT / 1000:.2f}" == "5.96"
assert f"{D_P:.3g}" == "3.56e+06" and f"{D_PT:.3g}" == "3.45e+06"
assert f"{VOL:.3g}" == "1.87e+06" and f"{MD:.2g}" == "4.5e+09"
assert f2(DV_PLAIN) == "0.77" and f"{D_PT / MD * 1000:.2f}" == "0.77"   # the mass of DART hardly counts
assert f"{FACTOR:.1f}" == "3.5" and f"{FACTOR - 1:.1f}" == "2.5"
assert f"{V_ORBIT:.2f}" == "0.18" and f"{DV_MEASURED / 1000 / V_ORBIT * 100:.1f}" == "1.5"
assert f"{T_PRE:.2f}" == "11.92" and f"{T_POST:.2f}" == "11.37" and f"{(T_POST - T_PRE) * 60:.0f}" == "-33"
assert f"{MD / D_M:.1g}" == "8e+06"               # Dimorphos is about 8 million times heavier

# ------------------------------------------------------------------------------------------- section 06
PV1, PTH1, PTH2 = 2.0, 30.0, -60.0                # ball 1 before (along +x), the two angles after
PV1P = PV1 * sind(-PTH2) / sind(PTH1 - PTH2)      # from the two lines of eq:mom-components
PV2P = PV1 * sind(PTH1) / sind(PTH1 - PTH2)
assert f"{PV1P:.2f}" == "1.73" and f"{PV1P:.1f}" == "1.7" and f"{PV2P:.1f}" == "1.0"
assert abs(PV1P - PV1 * cosd(PTH1)) < 1e-12 and abs(PV2P - PV1 * cosd(PTH2)) < 1e-12
P1X, P1Y = PV1P * cosd(PTH1), PV1P * sind(PTH1)   # per unit mass, m/s
P2X, P2Y = PV2P * cosd(PTH2), PV2P * sind(PTH2)
assert f2(P1X) == "1.50" and f2(P2X) == "0.50" and f2(P1Y) == "0.87" and f2(P2Y) == "-0.87"
assert abs(P1X + P2X - PV1) < 1e-12 and abs(P1Y + P2Y) < 1e-12
assert f"{PV1 ** 2:.1f}" == "4.0" and f"{PV1P ** 2:.1f}" == "3.0" and f"{PV2P ** 2:.1f}" == "1.0"
assert abs(PV1P ** 2 + PV2P ** 2 - PV1 ** 2) < 1e-12 and PTH1 - PTH2 == 90.0
# the solution by substitution, as the text does it: v2' = v1' sin30 / sin60 into the x line
_r = sind(PTH1) / sind(-PTH2)
_v1p = PV1 / (cosd(PTH1) + _r * cosd(PTH2))
assert abs(_v1p - PV1P) < 1e-12 and f"{_r:.3f}" == "0.577"
assert f"{cosd(PTH1):.3f}" == "0.866" and f"{cosd(PTH2):.3f}" == "0.500"
assert f"{cosd(PTH1) + 0.577 * 0.500:.3f}" == "1.155" and f"{2.0 / 1.155:.2f}" == "1.73"
assert f"{0.577 * 1.73:.1f}" == "1.0" and f"{1.73 * cosd(30):.2f}" == "1.50" and f"{1.0 * cosd(60):.2f}" == "0.50"
assert f"{1.73 ** 2:.1f}" == "3.0" and f"{1.732 * sind(30):.3f}" == "0.866" and f"{1.0 * sind(60):.3f}" == "0.866"

# ------------------------------------------------------------------------------------------- the checks
CHK_RECOIL = {
    1: -0.010 * 400 / 4.0,                        # the rifle, -1.0 m/s
    2: (-60 * 1.0 / 40, 0.5 * 60 * 1.0 ** 2, 0.5 * 40 * 1.5 ** 2),   # skater B -1.5 m/s; K 30 J and 45 J
    4: -0.20 * 30 / 0.30,                         # the firework piece, -20 m/s (west)
    5: D_PT / (1500 * VOL + D_M) * 1000,           # mm/s at 1500 kg/m3
}
assert f"{CHK_RECOIL[1]:.1f}" == "-1.0" and f"{CHK_RECOIL[2][0]:.1f}" == "-1.5"
assert f"{CHK_RECOIL[2][1]:.0f}" == "30" and f"{CHK_RECOIL[2][2]:.0f}" == "45"
assert f"{CHK_RECOIL[4]:.0f}" == "-20" and f"{CHK_RECOIL[5]:.1f}" == "1.2"
assert f"{DV_MEASURED / CHK_RECOIL[5]:.1f}" == "2.2"   # the factor of Cheng et al. at 1500 kg/m3

CHK_2D = {
    1: (0.50 * 4.0 * cosd(30), 0.50 * 4.0 * sind(30)),             # 1.7 and 1.0 kg m/s
    2: (3.0 - 1.0, -1.0 - 0.5),                                     # 2.0 and -1.5 kg m/s
    3: 90 - 40,                                                     # 50 degrees on the other side
    4: (3.0 * cosd(60), 3.0 * cosd(30)),                            # 1.5 and 2.6 m/s
    5: cosd(70),                                                    # > 0: kinetic energy lost
}
assert f"{CHK_2D[1][0]:.1f}" == "1.7" and f"{CHK_2D[1][1]:.1f}" == "1.0"
assert CHK_2D[2] == (2.0, -1.5) and CHK_2D[3] == 50
assert f"{CHK_2D[4][0]:.1f}" == "1.5" and f"{CHK_2D[4][1]:.1f}" == "2.6"
assert abs(CHK_2D[4][0] ** 2 + CHK_2D[4][1] ** 2 - 9.0) < 1e-12
assert abs(3.0 * cosd(60) * sind(60) - 3.0 * cosd(30) * sind(30)) < 1e-12   # y check of question 4
assert CHK_2D[5] > 0                              # v1^2 = v1'^2 + v2'^2 + 2 v1' v2' cos(70) > v1'^2 + v2'^2


# ------------------------------------------------------------------------------------------- shapes
def ice(c, x0, x1, y=0.0):
    """The ice: a thin line with short light strokes below."""
    c.path([(x0, y), (x1, y)], color="ink", width=0.6)
    x = x0 + 0.1
    while x < x1 - 0.1:
        c.path([(x, y - 0.03), (x + 0.12, y - 0.03)], color="muted", width=0.4)
        x += 0.3


def pool_ball(c, p, r=0.13, label=None, fill="muted"):
    """A pool ball seen from above."""
    ph.ball(c, p, r, label=label, fill=fill, k=0.75)


if __name__ == "__main__":
    print(f"skater: p_ball {BL_P} kg m/s, v_skater {SK_V:.2f} m/s, K {BL_K:.0f} J + {SK_K:.1f} J")
    print(f"DART: p {D_P:.4g}, along the track {D_VT:.1f} m/s, {D_PT:.4g} kg m/s")
    print(f"Dimorphos: V {VOL:.4g} m3, M {MD:.4g} kg, M/m {MD / D_M:.3g}")
    print(f"dv without ejecta {DV_PLAIN:.3f} mm/s, measured {DV_MEASURED} mm/s, factor {FACTOR:.2f}")
    print(f"orbital speed {V_ORBIT:.4f} m/s, dv/v {DV_MEASURED / 1000 / V_ORBIT * 100:.2f} %")
    print(f"pool: v1' {PV1P:.4f}, v2' {PV2P:.4f}; x {P1X:.3f} + {P2X:.3f}; y {P1Y:.3f} {P2Y:.3f}")
    print(f"v^2: {PV1 ** 2:.2f} = {PV1P ** 2:.3f} + {PV2P ** 2:.3f}")
    print("chk:mom-recoil", CHK_RECOIL)
    print("chk:mom-two-dimensions", CHK_2D)
