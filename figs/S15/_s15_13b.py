"""S15, Chapter 13 (Fluids in motion), sections 03 and 04: the numbers of the text, checked, and the shapes that
the figures of these sections share. Run this file to print the numbers.

The cases (g = 9.81 m/s^2; water of density 1000 kg/m^3; no friction in the water):

- ex:flu-pipe (fig:flu-pipe, the still of the moving figure flu-pipe): a level pipe narrows from 2.0 cm to 1.0 cm
  across, with water at 0.50 m/s in the wide part (PIPE_*). Two open tubes stand on the pipe, one on each part;
  the water stands 0.30 m above the axis in the first tube (a choice). These are the start numbers of flu-pipe;
- the stream from a tap (fig:flu-tap): 1.0 cm across at the tap at 0.50 m/s, and 10 cm lower (TAP_*);
- the pressure drop in the pipe of ex:flu-pipe, and the column of water that it makes in the tubes (PIPE_DP);
- fig:flu-bars: water in a pipe that narrows to half its area and then climbs 1.0 m to its first width, at
  2.0 m/s in the wide parts; the pressure in the first part is 20 kPa above the air (BARS_*);
- ex:flu-hole and der:flu-torricelli: a hole 0.20 m below the surface of a wide bottle (TOR_*);
- ex:flu-jet (fig:flu-torricelli, the still of the moving figure flu-torricelli): the bottle stands on a box, and
  the hole is 0.45 m above the floor. These are the start numbers of flu-torricelli;
- fig:flu-wing: a wing with the air turned down behind it (no numbers);
- the answers of chk:flu-continuity and chk:flu-bernoulli.
"""

import math

try:
    import numpy as np
except ImportError:  # the numbers below do not need it
    np = None

G = 9.81                      # m/s^2, \const{g}
RHO = 1000.0                  # kg/m^3, fresh water


def area(d):
    """The area of a round cross section of diameter d (math3:S12)."""
    return math.pi * d ** 2 / 4


# ------------------------------------------------------------------------------------------- section 03
# ex:flu-pipe and the still of flu-pipe (start numbers)
PIPE_D1 = 0.020               # m, the wide part
PIPE_D2 = 0.010               # m, the narrow part
PIPE_V1 = 0.50                # m/s
PIPE_A1 = area(PIPE_D1)
PIPE_A2 = area(PIPE_D2)
PIPE_V2 = PIPE_V1 * PIPE_A1 / PIPE_A2
PIPE_Q = PIPE_A1 * PIPE_V1    # m^3/s
PIPE_QL = PIPE_Q * 1000 * 60  # L/min
assert abs(PIPE_A2 / PIPE_A1 - 0.25) < 1e-12 and abs(PIPE_V2 - 2.0) < 1e-12
assert f"{PIPE_A1:.3e}" == "3.142e-04" and f"{PIPE_A2:.3e}" == "7.854e-05"
assert f"{PIPE_A1 * 1e4:.2f}" == "3.14" and f"{PIPE_A2 * 1e5:.2f}" == "7.85"
assert f"{PIPE_V2:.1f}" == "2.0"
assert f"{PIPE_Q * 1e4:.2f}" == "1.57" and f"{PIPE_QL:.2f}" == "9.42"
assert f"{3.14e-4 * 0.50 * 1e4:.2f}" == "1.57" and f"{7.85e-5 * 2.0 * 1e4:.2f}" == "1.57"   # printed inputs
assert f"{1.57e-4 * 1000 * 60:.2f}" == "9.42"
assert f"{0.50 * 3.14e-4 / 7.85e-5:.2f}" == "2.00"
# the estimate: A1 about 3e-4 m^2, Q about 1.5e-4 m^3/s, about 0.15 L/s, about 9 L/min
assert abs(3e-4 * 0.5 - 1.5e-4) < 1e-12 and abs(0.15 * 60 - 9) < 1e-12

# the stream from a tap: v^2 = v0^2 + 2 g h (S14), then A v the same
TAP_D0 = 0.010                # m
TAP_V0 = 0.50                 # m/s
TAP_H = 0.10                  # m, the fall below the tap
TAP_V = math.sqrt(TAP_V0 ** 2 + 2 * G * TAP_H)
TAP_D = TAP_D0 * math.sqrt(TAP_V0 / TAP_V)
assert f"{TAP_V ** 2:.3f}" == "2.212" and f"{TAP_V:.2f}" == "1.49"
assert f"{TAP_V0 / TAP_V:.2f}" == "0.34"                     # the area falls to about a third
assert f"{TAP_D * 100:.2f}" == "0.58"
assert f"{1.0 * math.sqrt(0.50 / 1.49):.2f}" == "0.58"         # from the printed numbers


def tap_width(y):
    """The width (m) of the stream a fall y (m) below the tap."""
    v = math.sqrt(TAP_V0 ** 2 + 2 * G * y)
    return TAP_D0 * math.sqrt(TAP_V0 / v)


# the hose: cover three quarters of the end; if the flow stays the same, the speed becomes four times as large
assert abs(1 / (1 - 0.75) - 4) < 1e-12

# ------------------------------------------------------------------------------------------- section 04
# the pressure drop in the level pipe of ex:flu-pipe
PIPE_DP = 0.5 * RHO * (PIPE_V2 ** 2 - PIPE_V1 ** 2)          # Pa
PIPE_COL = PIPE_DP / (RHO * G)                                # m, the drop of the column in the tubes
PIPE_TUBE1 = 0.30                                             # m, the water above the axis in the first tube
PIPE_TUBE2 = PIPE_TUBE1 - PIPE_COL
assert f"{PIPE_DP:.0f}" == "1875" and f"{PIPE_DP / 1000:.1f}" == "1.9"
assert f"{0.5 * 1000 * 2.0 ** 2:.0f}" == "2000" and f"{0.5 * 1000 * 0.50 ** 2:.0f}" == "125"
assert f"{PIPE_COL * 100:.0f}" == "19" and f"{1875 / (1000 * 9.81):.3f}" == "0.191"
assert f"{PIPE_TUBE2 * 100:.0f}" == "11"

# fig:flu-bars: the three terms at three places of one pipe (pressures above the air)
BARS_V = (2.0, 4.0, 2.0)      # m/s: wide, narrow (half the area), wide again
BARS_H = (0.0, 0.0, 1.0)      # m, the height of each place
BARS_P1 = 20e3                # Pa, above the air, in the first part
BARS_KE = tuple(0.5 * RHO * v ** 2 for v in BARS_V)
BARS_PE = tuple(RHO * G * h for h in BARS_H)
BARS_TOTAL = BARS_P1 + BARS_KE[0] + BARS_PE[0]
BARS_P = tuple(BARS_TOTAL - k - u for k, u in zip(BARS_KE, BARS_PE))
assert [f"{x / 1000:.2f}" for x in BARS_KE] == ["2.00", "8.00", "2.00"]
assert [f"{x / 1000:.2f}" for x in BARS_P] == ["20.00", "14.00", "10.19"]
assert all(p > 0 for p in BARS_P)
assert abs(BARS_V[1] - 2 * BARS_V[0]) < 1e-12                 # half the area, twice the speed

# der:flu-torricelli, ex:flu-hole
TOR_DEPTH = 0.20              # m, the hole below the surface
TOR_V = math.sqrt(2 * G * TOR_DEPTH)
assert f"{2 * G * TOR_DEPTH:.3f}" == "3.924" and f"{TOR_V:.2f}" == "1.98" and f"{TOR_V:.3f}" == "1.981"
assert f"{math.sqrt(2 * 10 * 0.2):.0f}" == "2"               # the estimate
assert f"{math.sqrt(2 * G * 4 * TOR_DEPTH) / TOR_V:.0f}" == "2"   # four times as deep, twice the speed

# ex:flu-jet and the still of flu-torricelli (start numbers)
TOR_HOLE = 0.45               # m, the hole above the floor
TOR_T = math.sqrt(2 * TOR_HOLE / G)
TOR_R = TOR_V * TOR_T
assert f"{TOR_T:.3f}" == "0.303" and f"{TOR_R:.2f}" == "0.60" and f"{TOR_R:.3f}" == "0.600"
assert f"{1.98 * 0.303:.2f}" == "0.60"                       # from the printed numbers
assert abs(TOR_R - 2 * math.sqrt(TOR_DEPTH * TOR_HOLE)) < 1e-12
assert f"{2 * math.sqrt(0.20 * 0.45):.2f}" == "0.60"
assert f"{math.sqrt(2 * 0.45 / 10):.1f}" == "0.3" and abs(2 * 0.3 - 0.6) < 1e-12   # the estimate
TOR_BOX = 0.40                # m, the box under the bottle
TOR_BOTTLE_W = 0.10           # m, the width of the bottle
TOR_BOTTLE_H = 0.30           # m, the height of the bottle
TOR_LEVEL = TOR_HOLE + TOR_DEPTH   # m, the water level above the floor
assert abs(TOR_LEVEL - TOR_BOX - (TOR_HOLE - TOR_BOX + TOR_DEPTH)) < 1e-12
assert TOR_BOX < TOR_HOLE < TOR_LEVEL < TOR_BOX + TOR_BOTTLE_H


def jet(depth=TOR_DEPTH, hole=TOR_HOLE, n=40):
    """The path of the jet from a hole at x = 0 and height `hole` to the floor (m, m)."""
    v = math.sqrt(2 * G * depth)
    t1 = math.sqrt(2 * hole / G)
    return [(v * t, hole - 0.5 * G * t * t) for t in (t1 * i / n for i in range(n + 1))]


# ------------------------------------------------------------------------------------------- the wing
def wing_profile(n=60, m=0.04, p=0.4, t=0.12, tilt=6.0):
    """A wing section of chord 1 (NACA 4-digit shape, camber m at p, thickness t), tilted by `tilt` degrees with
    the front edge at the origin. Returns the outline, upper surface from the back edge to the front and lower
    surface back again."""
    up, lo = [], []
    for i in range(n + 1):
        x = 0.5 * (1 - math.cos(math.pi * i / n))
        yt = 5 * t * (0.2969 * math.sqrt(x) - 0.1260 * x - 0.3516 * x ** 2 + 0.2843 * x ** 3 - 0.1015 * x ** 4)
        yc = m / p ** 2 * (2 * p * x - x ** 2) if x < p else m / (1 - p) ** 2 * (1 - 2 * p + 2 * p * x - x ** 2)
        up.append((x, yc + yt))
        lo.append((x, yc - yt))
    c, s = math.cos(math.radians(-tilt)), math.sin(math.radians(-tilt))
    rot = [(x * c - y * s, x * s + y * c) for x, y in up[::-1] + lo[1:]]
    return rot


def streamline(y0, x0=-0.6, x1=2.3, n=80):
    """A drawn streamline that starts level at height y0, rises a little ahead of the wing, follows it and leaves
    it turned down. Not a solution of the flow: a sketch of its shape."""
    k = math.exp(-abs(y0) / 0.7)
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        hump = 0.10 * math.exp(-((x - 0.2) / 0.55) ** 2)
        down = -0.45 * 0.5 * (1 + math.tanh((x - 0.9) / 0.45))
        pts.append((x, y0 + k * (hump + down)))
    return pts


CHK_CONT = {
    "1": 0.80 * 5.0 / 2.0,                 # m/s
    "2": 5.0e-4 * 0.80,                    # m^3/s
    "2L": 5.0e-4 * 0.80 * 1000 * 60,       # L/min
    "3": 1 / 3 ** 2,                       # the speed after the pipe widens to three times its diameter
    "4": 10e-3 / 40,                       # m^3/s
}
assert f"{CHK_CONT['1']:.1f}" == "2.0" and f"{CHK_CONT['2']:.1e}" == "4.0e-04" and f"{CHK_CONT['2L']:.0f}" == "24"
assert f"{CHK_CONT['4']:.1e}" == "2.5e-04"

CHK_BERN = {
    "1": 0.5 * RHO * (3.0 ** 2 - 1.0 ** 2),   # Pa
    "3": math.sqrt(2 * G * 0.80),             # m/s
    "4": 2 ** 2,                              # the depth for twice the speed
}
assert f"{CHK_BERN['1']:.0f}" == "4000" and f"{CHK_BERN['3']:.2f}" == "3.96"

if __name__ == "__main__":
    print(f"pipe: A1 = {PIPE_A1:.4e} m^2, A2 = {PIPE_A2:.4e} m^2, v2 = {PIPE_V2:.2f} m/s, "
          f"Q = {PIPE_Q:.4e} m^3/s = {PIPE_QL:.3f} L/min")
    print(f"tap: v = {TAP_V:.4f} m/s, d = {TAP_D * 100:.4f} cm, area ratio {TAP_V0 / TAP_V:.4f}")
    print(f"pipe drop: {PIPE_DP:.1f} Pa, column {PIPE_COL:.4f} m, tubes {PIPE_TUBE1:.3f} m and {PIPE_TUBE2:.4f} m")
    print(f"bars: KE {BARS_KE}, PE {tuple(round(x, 1) for x in BARS_PE)}, p {tuple(round(x, 1) for x in BARS_P)}, "
          f"total {BARS_TOTAL:.0f} Pa")
    print(f"hole: v = {TOR_V:.4f} m/s; jet: t = {TOR_T:.4f} s, R = {TOR_R:.4f} m, "
          f"2 sqrt(hH) = {2 * math.sqrt(TOR_DEPTH * TOR_HOLE):.4f} m")
    print(f"chk: {CHK_CONT}; {CHK_BERN}")
