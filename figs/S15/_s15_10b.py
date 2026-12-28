"""S15, Chapter 10 (Rotational motion), sections 02 and 03: the numbers of the text, checked, and the shapes that
the figures of these sections share. Run this file to print the numbers.

The cases (a counterclockwise turn is positive, seen from the side that each case names; angles in radians):

- ex:rot-record (fig:rot-disc, the still of the moving figure rot-disc): a disc of radius 12 cm at 33 1/3 rpm,
  seen from above; points at 4, 8 and 12 cm from the axis (REC_*). These are the start numbers of rot-disc;
- fig:rot-clock: the minute hand and the hour hand of a clock over 15 min; a wall clock with a minute hand of
  0.15 m (CLK_*);
- ex:rot-equator (fig:rot-earth): the Earth turns once in a sidereal day of 86164 s; the speed of the ground at the
  equator, at 30 and at 60 degrees of latitude, for a round Earth of radius R_E (EAR_*);
- ex:rot-fan (fig:rot-slowdown, the still of the moving figure rot-slowdown): a fan at 1200 rpm that slows
  steadily to rest in 8.0 s (FAN_*). These are the start numbers of rot-slowdown;
- ex:rot-blade (fig:rot-blade): a point on the blade of that fan, 0.20 m from the axis (BLD_*);
- the answers of chk:rot-angular-velocity and chk:rot-angular-acceleration.
"""

import math

try:
    import numpy as np
    from phb.figlib import style
except ImportError:  # the numbers below need neither
    np = style = None

TAU = 2 * math.pi
R_E = 6.3781e6                # \const{R_E}, m; the text prints 6.378e6
R_E_PRINT = 6.378e6


def cosd(a):
    return math.cos(math.radians(a))


# ------------------------------------------------------------------------------------------- section 02
# ex:rot-record and the still of rot-disc (start numbers)
assert f"{1.2 / 2.0:.2f}" == "0.60"                                     # the door of the text: 1.2 rad in 2.0 s
REC_RPM = 100 / 3             # 33 1/3 turns in 60 s
REC_R = 0.12                  # m, the radius of the disc
REC_RADII = (0.04, 0.08, 0.12)
REC_F = REC_RPM / 60          # Hz
REC_T = 1 / REC_F             # s
REC_W = TAU * REC_F           # rad/s
assert f"{REC_F:.3f}" == "0.556" and f"{REC_T:.2f}" == "1.80"
assert f"{REC_W:.2f}" == "3.49" and f"{TAU * 0.556:.2f}" == "3.49"            # from the printed f too
assert f"{TAU / 1.80:.2f}" == "3.49"                                         # from the printed T too
REC_V = tuple(REC_W * r for r in REC_RADII)
assert [f"{v:.2f}" for v in REC_V] == ["0.14", "0.28", "0.42"]
assert f"{REC_V[2]:.3f}" == "0.419" and f"{3.49 * REC_R:.3f}" == "0.419"
assert f"{REC_W * REC_R / 2:.2f}" == "0.21"                                  # half way out: half the speed
assert f"{TAU * REC_R:.3f}" == "0.754" and f"{0.754 / 1.80:.3f}" == "0.419"  # the rim, once round in T

# fig:rot-clock: the minute hand and the hour hand, and 15 min
CLK_TMIN, CLK_THOUR, CLK_TSEC = 3600.0, 43200.0, 60.0
CLK_WMIN, CLK_WHOUR = TAU / CLK_TMIN, TAU / CLK_THOUR
assert f"{CLK_WMIN:.3e}" == "1.745e-03" and f"{CLK_WHOUR:.3e}" == "1.454e-04"
assert round(CLK_WMIN / CLK_WHOUR) == 12
CLK_DT = 900.0                # s, 15 min
CLK_DMIN, CLK_DHOUR = CLK_WMIN * CLK_DT, CLK_WHOUR * CLK_DT
assert f"{CLK_DMIN:.2f}" == "1.57" and abs(CLK_DMIN - math.pi / 2) < 1e-12
assert f"{CLK_DHOUR:.3f}" == "0.131" and abs(CLK_DHOUR - math.pi / 24) < 1e-12
CLK_L = 0.15                  # m, the minute hand of a wall clock
assert f"{CLK_WMIN * CLK_L:.2e}" == "2.62e-04"                               # 0.26 mm/s
assert f"{1.745e-3 * CLK_L * 1000:.2f}" == "0.26"
assert f"{TAU / CLK_TSEC:.3f}" == "0.105"                                    # the second hand

# ex:rot-equator (fig:rot-earth)
EAR_T = 86164.0               # s, the sidereal day
EAR_W = TAU / EAR_T
EAR_W_IERS = 7.292115e-5      # rad/s, petit2010, Table 1.1
assert f"{EAR_W:.3e}" == "7.292e-05" and f"{EAR_W_IERS:.3e}" == "7.292e-05"
EAR_LATS = (0.0, 30.0, 60.0)
EAR_V = tuple(7.292e-5 * R_E_PRINT * cosd(p) for p in EAR_LATS)              # from the printed inputs
assert [f"{v:.0f}" for v in EAR_V] == ["465", "403", "233"]
assert [f"{EAR_W * R_E * cosd(p):.0f}" for p in EAR_LATS] == ["465", "403", "233"]   # full precision too
assert f"{465 * 0.866:.0f}" == "403" and f"{7.292e-5 * R_E_PRINT * 0.500:.0f}" == "233"
EAR_V24 = TAU * R_E_PRINT / 86400.0                                          # with a day of 24 h
assert f"{EAR_V24:.0f}" == "464" and f"{100 * (86400 / EAR_T - 1):.2f}" == "0.27"
assert f"{86400 - EAR_T:.0f}" == "236"                                        # about 4 min

# ------------------------------------------------------------------------------------------- section 03
# ex:rot-fan and the still of rot-slowdown (start numbers)
FAN_RPM = 1200.0
FAN_F = FAN_RPM / 60          # Hz
FAN_W0 = TAU * FAN_F          # rad/s
FAN_TSTOP = 8.0               # s
FAN_A = (0.0 - FAN_W0) / FAN_TSTOP
assert f"{FAN_F:.1f}" == "20.0" and f"{FAN_W0:.1f}" == "125.7" and f"{FAN_W0:.0f}" == "126"
assert f"{FAN_A:.2f}" == "-15.71" and f"{FAN_A:.1f}" == "-15.7"
assert f"{-125.7 / 8.0:.1f}" == "-15.7"                                       # from the printed w0
FAN_DTH = 0.5 * (FAN_W0 + 0.0) * FAN_TSTOP                                     # eq:rot-theta-mean
assert f"{FAN_DTH:.0f}" == "503" and f"{0.5 * 125.7 * 8.0:.1f}" == "502.8"
assert f"{FAN_DTH / TAU:.1f}" == "80.0" and f"{FAN_RPM / 60 * FAN_TSTOP / 2:.1f}" == "80.0"
assert abs(FAN_W0 * FAN_TSTOP + 0.5 * FAN_A * FAN_TSTOP ** 2 - FAN_DTH) < 1e-9   # eq:rot-theta-t
assert abs(FAN_W0 ** 2 / (-2 * FAN_A) - FAN_DTH) < 1e-9                         # eq:rot-omega2
assert f"{FAN_W0 * FAN_TSTOP:.0f}" == "1005"                                    # with no slowing
# the first half and the second half of the slowdown
FAN_W4 = FAN_W0 + FAN_A * 4.0
FAN_DTH4 = FAN_W0 * 4.0 + 0.5 * FAN_A * 16.0
assert f"{FAN_W4:.1f}" == "62.8" and f"{FAN_DTH4 / TAU:.1f}" == "60.0" and f"{(FAN_DTH - FAN_DTH4) / TAU:.1f}" == "20.0"
# the slope triangle of fig:rot-slowdown, from 2 s to 6 s
FAN_T1, FAN_T2 = 2.0, 6.0
assert f"{FAN_A * (FAN_T2 - FAN_T1):.1f}" == "-62.8"

# ex:rot-blade
BLD_R = 0.20                  # m
BLD_AT = FAN_A * BLD_R
BLD_V0 = FAN_W0 * BLD_R
assert f"{BLD_AT:.2f}" == "-3.14" and f"{-15.7 * BLD_R:.2f}" == "-3.14" and f"{BLD_AT:.1f}" == "-3.1"
assert f"{BLD_V0:.1f}" == "25.1" and f"{BLD_V0 / FAN_TSTOP:.2f}" == "3.14"      # check: v0 lost in 8.0 s

# ------------------------------------------------------------------------------------------- the checks
CHK_AV = {
    1: f"{6.0 / 2.0:.1f}",                                    # 6.0 rad in 2.0 s
    2: (f"{3000 / 60:.1f}", f"{TAU * 3000 / 60:.0f}"),        # a drill at 3000 rpm: f, omega
    3: f"{TAU / CLK_TSEC:.3f}",                               # the second hand
    4: f"{4.0 * 0.30:.1f}",                                   # 4.0 rad/s, 0.30 m
    5: f"{2.0 / 1.0:.1f}",                                    # two riders at 1.0 m and 2.0 m: the ratio of speeds
}
assert CHK_AV == {1: "3.0", 2: ("50.0", "314"), 3: "0.105", 4: "1.2", 5: "2.0"}
CHK_AA = {
    1: f"{(8.0 - 2.0) / 3.0:.1f}",                            # 2.0 to 8.0 rad/s in 3.0 s
    2: f"{2.0 * 0.25:.2f}",                                   # a_t at 0.25 m
    3: (f"{4.0 * 5.0:.0f}", f"{0.5 * 4.0 * 5.0 ** 2:.0f}"),   # from rest, 4.0 rad/s^2, 5.0 s
    4: f"{(0 - 30.0 ** 2) / (2 * 60.0):.1f}",                 # 30 rad/s to rest in 60 rad
}
assert CHK_AA == {1: "2.0", 2: "0.50", 3: ("20", "50"), 4: "-7.5"}


# ------------------------------------------------------------------------------------------- shapes
def unit(a):
    return np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


def axis_mark(c, p, r):
    """The axis of a turn, seen end on: a small white circle (radius r, units of the drawing) with a dot."""
    c.circle(tuple(p), r, color="ink", width=style.VECTOR, fill="white")
    c.point(tuple(p), r=1.1)


def turn_arrow(c, p, r, a0, a1, ccw=True, color="ink"):
    """A curved arrow round p on the circle of radius r, from a0 to a1 degrees (counterclockwise from a0). ccw
    puts the head at a1, else at a0."""
    c.arc(tuple(p), r, a0, a1, arrow="->" if ccw else "<-", color=color, width=style.VECTOR)


if __name__ == "__main__":
    print(f"record: f = {REC_F:.4f} Hz, T = {REC_T:.3f} s, w = {REC_W:.4f} rad/s, v = "
          + ", ".join(f"{v:.4f}" for v in REC_V) + " m/s")
    print(f"clock: w_min = {CLK_WMIN:.4e}, w_hour = {CLK_WHOUR:.4e} rad/s; 15 min: {CLK_DMIN:.4f}, {CLK_DHOUR:.4f} "
          f"rad; tip of 0.15 m: {CLK_WMIN * CLK_L:.3e} m/s")
    print(f"earth: w = {EAR_W:.6e} rad/s (IERS {EAR_W_IERS:.6e}); v = " + ", ".join(f"{v:.2f}" for v in EAR_V)
          + f" m/s; 24 h: {EAR_V24:.2f} m/s")
    print(f"fan: f = {FAN_F:.1f} Hz, w0 = {FAN_W0:.4f} rad/s, alpha = {FAN_A:.4f} rad/s^2, dtheta = {FAN_DTH:.3f} "
          f"rad = {FAN_DTH / TAU:.3f} turns; at 4 s: w = {FAN_W4:.3f}, turns {FAN_DTH4 / TAU:.3f}")
    print(f"blade: a_t = {BLD_AT:.4f} m/s^2, v0 = {BLD_V0:.3f} m/s")
    print("checks:", CHK_AV, CHK_AA)
