"""S15, Chapter 2 (Work), problems: the numbers of exercises.md and solutions.md, shared by the figures s15-02-exr-... .
It imports nothing from phb, so `python3 _s15_02c.py` prints every number that the problems, the solutions and the
answers to the checks give; the asserts check the numbers as the text prints them. g is \\const{g}, 9.81 m/s^2. All
bodies, pulls, ramps, springs and graphs are made-up cases. The lab readings of LAB are SIMULATED (_s15_02a.py).

CHECKS (the answers to chk:wrk-...): the numbers of the six check blocks of the sections.
CRATE (exr:wrk-crate): a pack of water of 9.0 kg lifted 1.50 m at a steady speed: 88.29 N, 132.4 J; held still and
carried along a level corridor: 0 J. An apple of 100 g lifted by 1.0 m takes 0.981 J, so 135 apples.
CAR (exr:wrk-car-push): two friends push a stalled car 25 m along a level road with 220 N each: 5500 J each, 11000 J
in all; the normal force of the road, 12000 N, does 0 J.
HANDLE (exr:wrk-handle, fig:wrk-exr-handle): a suitcase on wheels pulled 150 m by its handle with 30 N at 50 degrees
above the floor: 2892.5 J; along the floor 19.28 N. At 35 degrees: 3686.2 J.
LIFTER (exr:wrk-lifter): a barbell of 80 kg raised by 1.90 m, held, and lowered by 1.90 m, at a steady speed:
784.8 N, +1491.1 J, 0, -1491.1 J; the round trip 0 for the hands and 0 for gravity.
CURLING (exr:wrk-curling): a stone of 19.0 kg slides 28 m on level ice to rest, mu_k = 0.012: F_N = 186.39 N,
friction 2.2367 N, work -62.63 J. With mu_k = 0.010 over the same 28 m: -52.19 J.
BOX (exr:wrk-box, fig:wrk-exr-box): a box of books of 30 kg dragged 6.0 m over a level floor by a rope with 150 N at
25 degrees, mu_k = 0.35: F_g 294.3 N, F_N 230.91 N, friction 80.82 N; works +815.68, -484.90, 0, 0; net 330.77 J,
F_net 55.13 N. A level rope: +900, friction 103.005 N, -618.03 J, net 281.97 J.
FLOORS (exr:wrk-floors): a student of 52 kg rises 9.0 m: -4591.1 J by every path, +4591.1 J down, 0 for the round
trip; with a rucksack of 6.0 kg, -5120.8 J.
RAMP (exr:wrk-ramp, fig:wrk-exr-ramp): a wheelchair ramp of slope 1:12 that rises 0.60 m; a wheelchair and its rider
of 95 kg pushed at a steady speed, no friction: 4.764 degrees, run 7.20 m, length 7.225 m, push 77.39 N, work
559.17 J = m g h; a straight lift 931.95 N.
WELL (exr:wrk-well, fig:wrk-exr-well): a bucket of 12 kg pulled up 7.5 m. Steady speed: rope +882.9 J, gravity
-882.9 J, net 0. A steady pull of 130 N: rope +975 J, gravity -882.9 J, net 92.1 J = 12.28 N x 7.5 m.
BOW (exr:wrk-bow, fig:wrk-exr-bow): the pull on the string of a compound bow rises from 0 to 250 N over 0.10 m,
stays at 250 N to 0.35 m, and falls to 100 N at 0.45 m: 12.5 + 62.5 + 17.5 = 92.5 J. A bow whose pull grows in a
straight line to 200 N at 0.45 m: 45 J.
EXPANDER (exr:wrk-expander): k = 350 N/m stretched by 0.40 m: 140 N, 28 J; first 0.20 m 7 J, second 0.20 m 21 J.
TROLLEY (exr:wrk-trolley, fig:wrk-exr-trolley): the force of the hands on a trolley along the motion: 30 N from 0 to
4.0 m, falling steadily to 0 at 5.0 m, then -20 N from 5.0 m to 7.0 m: 120 + 15 = 135 J, then -40 J; 95 J in all,
the same as a steady 13.57 N.
GARAGE (exr:wrk-garage): the trapezoid under F = k x from x1 to x2 is k (x2^2 - x1^2) / 2. A spring of 2400 N/m from
0.30 m to 0.80 m: 720 N to 1920 N, 660 J. From x to 2x takes three times the work from 0 to x.
LAB (exr:wrk-lab-sheet, fig:wrk-exr-lab): SIMULATED readings of the text. mu_k for each row of the plastic sheet,
the scatter of mu_k from the scatter of 0.15 N of a reading, and the reading predicted at h = 0.600 m.
TILT (exr:wrk-lab-tilt): W_board / W_lift = 1 + mu_k / tan(alpha); twice the lift at tan(alpha) = mu_k = 0.30:
16.70 degrees, h = 0.345 m; the simulated ratios at 0.301 m and 0.398 m bracket 2.
HIKE (exr:wrk-hike): a hiker of 60 kg with a pack of 8 kg climbs about 1500 m over a path of about 11 km: the work
of gravity about -1.0e6 J; the mean component of the weight along the path about 91 N.
CLAIMS (exr:wrk-claims): 0 J; 0 J; +3000 J - 800 J = 2200 J; 0 J; a child of 25 kg down a slide 2.0 m high: +490.5 J.
"""

import math

G = 9.81


def cosd(t):
    return math.cos(math.radians(t))


def sind(t):
    return math.sin(math.radians(t))


def tand(t):
    return math.tan(math.radians(t))


def atand(x):
    return math.degrees(math.atan(x))


def work(f, d, t):
    """The work of a constant force f along a straight displacement d, at the angle t (degrees) between them."""
    return f * d * cosd(t)


def ok(x, s, nd):
    """True when x printed with nd decimals reads s."""
    return f"{x:.{nd}f}" == s


# CHECKS
CK = {
    "ready_weight": 15 * G, "ready_comp": 80 * cosd(25), "ready_fric": 0.40 * 50, "ready_spring": 150 * 0.040,
    "ready_area": 0.5 * 2.0 * 4.0,
    "fd_push": 40 * 15, "fd_crane": 500 * G * 8.0,
    "ang_rope": work(60, 20, 40), "ang_120": work(30, 4.0, 120), "ang_puck_f": 0.05 * 0.17 * G,
    "ang_puck_w": -0.05 * 0.17 * G * 12,
    "net_sum": 40 - 15 + 0, "net_lift": -60 * G * 12, "net_ball": 0.50 * G * 3.0,
    "gr_rect": 25 * 3.0, "gr_spring": 0.5 * 500 * 0.040**2, "gr_trap": (10 + 30) / 2 * 2.0,
    "lab_scale": 1.25 * G, "lab_wboard": 12.1 * 1.200, "lab_extra": 12.1 * 1.200 - 17.7 * 0.502,
}
assert ok(CK["ready_weight"], "147", 0) and ok(CK["ready_comp"], "72.5", 1) and CK["ready_spring"] == 6.0
assert ok(CK["fd_crane"], "39240", 0) and ok(CK["ang_rope"], "919", 0) and ok(CK["ang_120"], "-60.0", 1)
assert ok(CK["ang_puck_w"], "-1.0", 1) and ok(CK["net_lift"], "-7063", 0) and ok(CK["net_ball"], "14.7", 1)
assert ok(CK["gr_spring"], "0.40", 2) and CK["gr_trap"] == 40 and ok(CK["lab_scale"], "12.3", 1)
assert ok(CK["lab_wboard"], "14.52", 2) and ok(CK["lab_extra"], "5.63", 2)

# CRATE
CR_M, CR_H, CR_CARRY, CR_HOLD, CR_APPLE = 9.0, 1.50, 12.0, 20.0, 0.100
CR_F = CR_M * G
CR_W = CR_F * CR_H
CR_APPLE_W = CR_APPLE * G * 1.0
CR_N = CR_W / CR_APPLE_W
assert ok(CR_F, "88.3", 1) and ok(CR_W, "132", 0) and ok(CR_APPLE_W, "0.981", 3) and ok(CR_N, "135", 0)

# CAR
CAR_F, CAR_D, CAR_FN = 220.0, 25.0, 12000.0
CAR_W1 = CAR_F * CAR_D
CAR_W = 2 * CAR_W1
CAR_WN = work(CAR_FN, CAR_D, 90.0)
assert CAR_W1 == 5500 and CAR_W == 11000 and abs(CAR_WN) < 1e-9

# HANDLE
HD_F, HD_D, HD_T1, HD_T2 = 30.0, 150.0, 50.0, 35.0
HD_W1 = work(HD_F, HD_D, HD_T1)
HD_ALONG = HD_F * cosd(HD_T1)
HD_W2 = work(HD_F, HD_D, HD_T2)
assert ok(HD_W1, "2893", 0) and ok(HD_ALONG, "19.3", 1) and ok(HD_W2, "3686", 0)

# LIFTER
LF_M, LF_H = 80.0, 1.90
LF_F = LF_M * G
LF_UP = work(LF_F, LF_H, 0.0)
LF_DOWN = work(LF_F, LF_H, 180.0)
LF_G = work(LF_F, LF_H, 180.0) + work(LF_F, LF_H, 0.0)  # gravity: against the rise, along the fall
assert ok(LF_F, "784.8", 1) and ok(LF_UP, "1491", 0) and ok(LF_DOWN, "-1491", 0) and abs(LF_UP + LF_DOWN) < 1e-9

# CURLING
CU_M, CU_MU, CU_D, CU_MU2 = 19.0, 0.012, 28.0, 0.010
CU_FN = CU_M * G
CU_FF = CU_MU * CU_FN
CU_W = work(CU_FF, CU_D, 180.0)
CU_W2 = work(CU_MU2 * CU_FN, CU_D, 180.0)
assert ok(CU_FN, "186.4", 1) and ok(CU_FF, "2.24", 2) and ok(CU_W, "-62.6", 1) and ok(CU_W2, "-52.2", 1)

# BOX
BX_M, BX_F, BX_T, BX_MU, BX_D = 30.0, 150.0, 25.0, 0.35, 6.0
BX_FG = BX_M * G
BX_UP = BX_F * sind(BX_T)
BX_FN = BX_FG - BX_UP
BX_FF = BX_MU * BX_FN
BX_FWD = BX_F * cosd(BX_T)
BX_W = {"tension": work(BX_F, BX_D, BX_T), "friction": work(BX_FF, BX_D, 180.0),
        "weight": work(BX_FG, BX_D, 90.0), "normal": work(BX_FN, BX_D, 90.0)}
BX_WNET = sum(BX_W.values())
BX_FNET = BX_FWD - BX_FF
BX_LEVEL_FF = BX_MU * BX_FG
BX_LEVEL = (work(BX_F, BX_D, 0.0), work(BX_LEVEL_FF, BX_D, 180.0))
BX_LEVEL_NET = sum(BX_LEVEL)
assert abs(BX_WNET - BX_FNET * BX_D) < 1e-9
assert ok(BX_FG, "294.3", 1) and ok(BX_UP, "63.4", 1) and ok(BX_FN, "230.9", 1) and ok(BX_FF, "80.8", 1)
assert ok(BX_W["tension"], "816", 0) and ok(BX_W["friction"], "-485", 0) and ok(BX_WNET, "331", 0)
assert ok(BX_FWD, "135.9", 1) and ok(BX_FNET, "55.1", 1)
assert ok(BX_LEVEL_FF, "103.0", 1) and ok(BX_LEVEL[1], "-618", 0) and ok(BX_LEVEL_NET, "282", 0)

# FLOORS
FL_M, FL_H, FL_BAG = 52.0, 9.0, 6.0
FL_FG = FL_M * G
FL_UP = -FL_FG * FL_H
FL_DOWN = FL_FG * FL_H
FL_BAG_UP = -(FL_M + FL_BAG) * G * FL_H
assert ok(FL_FG, "510.1", 1) and ok(FL_UP, "-4591", 0) and ok(FL_BAG_UP, "-5121", 0)

# RAMP
RP_M, RP_H, RP_RUN_PER_RISE = 95.0, 0.60, 12.0
RP_A = atand(1 / RP_RUN_PER_RISE)
RP_RUN = RP_H * RP_RUN_PER_RISE
RP_L = math.hypot(RP_RUN, RP_H)
RP_FG = RP_M * G
RP_PUSH = RP_FG * sind(RP_A)
RP_W = RP_PUSH * RP_L
assert abs(RP_L - RP_H / sind(RP_A)) < 1e-9 and abs(RP_W - RP_FG * RP_H) < 1e-9
assert ok(RP_A, "4.76", 2) and ok(RP_RUN, "7.20", 2) and ok(RP_L, "7.22", 2) and ok(RP_PUSH, "77.4", 1)
assert ok(RP_W, "559", 0) and ok(RP_FG, "932", 0)

# WELL
WL_M, WL_D, WL_F = 12.0, 7.5, 130.0
WL_FG = WL_M * G
WL_STEADY = (WL_FG * WL_D, -WL_FG * WL_D)
WL_PULL = (WL_F * WL_D, -WL_FG * WL_D)
WL_NET = sum(WL_PULL)
WL_FNET = WL_F - WL_FG
assert abs(WL_NET - WL_FNET * WL_D) < 1e-9
assert ok(WL_FG, "117.72", 2) and ok(WL_STEADY[0], "882.9", 1) and WL_PULL[0] == 975.0
assert ok(WL_NET, "92.1", 1) and ok(WL_FNET, "12.28", 2)

# BOW: the corners of the graph (draw in m, pull in N)
BW_PTS = [(0.0, 0.0), (0.10, 250.0), (0.35, 250.0), (0.45, 100.0)]
BW_PARTS = tuple((x1 - x0) * (y0 + y1) / 2 for (x0, y0), (x1, y1) in zip(BW_PTS, BW_PTS[1:], strict=False))
BW_W = sum(BW_PARTS)
BW_LINE_F, BW_LINE_X = 200.0, 0.45
BW_LINE_W = 0.5 * BW_LINE_F * BW_LINE_X
assert [round(p, 6) for p in BW_PARTS] == [12.5, 62.5, 17.5] and abs(BW_W - 92.5) < 1e-9
assert abs(BW_LINE_W - 45.0) < 1e-9

# EXPANDER
EX_K, EX_X = 350.0, 0.40
EX_F = EX_K * EX_X
EX_W = 0.5 * EX_K * EX_X**2
EX_W1 = 0.5 * EX_K * (EX_X / 2) ** 2
EX_W2 = EX_W - EX_W1
assert abs(EX_F - 140) < 1e-9 and abs(EX_W - 28) < 1e-9 and abs(EX_W1 - 7) < 1e-9 and abs(EX_W2 - 21) < 1e-9

# TROLLEY: the corners of the graph (distance in m, force in N), with a step at 5.0 m
TR_PTS = [(0.0, 30.0), (4.0, 30.0), (5.0, 0.0), (5.0, -20.0), (7.0, -20.0)]
TR_RECT, TR_TRI, TR_BACK = 30.0 * 4.0, 0.5 * 1.0 * 30.0, -20.0 * 2.0
TR_PUSH = TR_RECT + TR_TRI
TR_W = TR_PUSH + TR_BACK
TR_MEAN = TR_W / 7.0
assert (TR_RECT, TR_TRI, TR_PUSH, TR_BACK, TR_W) == (120.0, 15.0, 135.0, -40.0, 95.0) and ok(TR_MEAN, "13.6", 1)

# GARAGE
GS_K, GS_X1, GS_X2 = 2400.0, 0.30, 0.80
GS_F1, GS_F2 = GS_K * GS_X1, GS_K * GS_X2
GS_W = 0.5 * (GS_F1 + GS_F2) * (GS_X2 - GS_X1)
assert abs(GS_W - 0.5 * GS_K * (GS_X2**2 - GS_X1**2)) < 1e-9
assert ok(GS_F1, "720", 0) and ok(GS_F2, "1920", 0) and ok(GS_W, "660", 0)

# LAB (SIMULATED readings of sec:wrk-ramp-lab)
LAB_L, LAB_LIFT, LAB_M = 1.200, 17.7, 1.80
LAB_H = (0.200, 0.301, 0.398, 0.502)
LAB_F = {"board": (8.3, 9.4, 11.0, 12.1), "sheet": (5.1, 6.3, 7.9, 9.4)}
LAB_SIN = tuple(h / LAB_L for h in LAB_H)
LAB_COS = tuple(math.sqrt(1 - s * s) for s in LAB_SIN)
LAB_WLIFT = tuple(LAB_LIFT * h for h in LAB_H)
LAB_EXTRA = {k: tuple(f * LAB_L - wl for f, wl in zip(row, LAB_WLIFT, strict=True)) for k, row in LAB_F.items()}
LAB_MU = {k: tuple(e / (LAB_LIFT * cs * LAB_L) for e, cs in zip(row, LAB_COS, strict=True))
          for k, row in LAB_EXTRA.items()}
LAB_MU_MEAN = {k: sum(v) / len(v) for k, v in LAB_MU.items()}
LAB_READ_ERR = 0.15                                   # the scatter of one reading, N
LAB_EXTRA_ERR = LAB_READ_ERR * LAB_L                  # its share of the extra work, J
LAB_MU_ERR = LAB_EXTRA_ERR / (LAB_LIFT * LAB_L)       # its share of mu_k, near a level board
LAB_H6 = 0.600
LAB_S6 = LAB_H6 / LAB_L
LAB_F6 = LAB_LIFT * (LAB_S6 + 0.12 * math.sqrt(1 - LAB_S6**2))
assert [f"{e:.2f}" for e in LAB_EXTRA["sheet"]] == ["2.58", "2.23", "2.44", "2.39"]
assert [f"{e:.2f}" for e in LAB_EXTRA["board"]] == ["6.42", "5.95", "6.16", "5.63"]
assert [f"{c:.3f}" for c in LAB_COS] == ["0.986", "0.968", "0.943", "0.908"]
assert [f"{m:.3f}" for m in LAB_MU["sheet"]] == ["0.123", "0.109", "0.122", "0.124"]
assert ok(LAB_MU_MEAN["sheet"], "0.12", 2) and ok(LAB_MU_MEAN["board"], "0.30", 2)
assert ok(LAB_EXTRA_ERR, "0.18", 2) and ok(LAB_MU_ERR, "0.008", 3) and ok(LAB_F6, "10.7", 1)

# TILT
TL_MU = 0.30
TL_A = atand(TL_MU)
TL_H = LAB_L * sind(TL_A)
TL_RATIO = tuple(f * LAB_L / wl for f, wl in zip(LAB_F["board"], LAB_WLIFT, strict=True))
TL_RATIO_MODEL = tuple(1 + TL_MU * cs / s for s, cs in zip(LAB_SIN, LAB_COS, strict=True))
assert ok(TL_A, "16.7", 1) and ok(TL_H, "0.345", 3)
assert [f"{r:.2f}" for r in TL_RATIO] == ["2.81", "2.12", "1.87", "1.63"]

# HIKE
HK_M, HK_PACK, HK_H, HK_PATH = 60.0, 8.0, 1500.0, 11000.0
HK_FG = (HK_M + HK_PACK) * G
HK_W = -HK_FG * HK_H
HK_MEAN = HK_FG * HK_H / HK_PATH
assert ok(HK_FG, "667", 0) and ok(HK_W / 1e6, "-1.0", 1) and ok(HK_MEAN, "91", 0)

# CLAIMS
CL_NET = 3000.0 - 800.0
CL_CHILD = 25.0 * G * 2.0
assert CL_NET == 2200.0 and ok(CL_CHILD, "490.5", 1)

if __name__ == "__main__":
    print("checks:", {k: round(v, 4) for k, v in CK.items()})
    print(f"crate: F {CR_F:.3f}, W {CR_W:.4f}, apple {CR_APPLE_W:.4f}, apples {CR_N:.3f}")
    print(f"car: each {CAR_W1}, both {CAR_W}, normal {CAR_WN:.3g}")
    print(f"handle: W50 {HD_W1:.3f}, along {HD_ALONG:.4f}, W35 {HD_W2:.3f}")
    print(f"lifter: F {LF_F:.3f}, up {LF_UP:.3f}, down {LF_DOWN:.3f}, gravity round trip {LF_G:.3g}")
    print(f"curling: F_N {CU_FN:.4f}, friction {CU_FF:.5f}, W {CU_W:.4f}, W(0.010) {CU_W2:.4f}")
    print(f"box: F_g {BX_FG:.3f}, up {BX_UP:.4f}, F_N {BX_FN:.4f}, friction {BX_FF:.4f}, fwd {BX_FWD:.4f}")
    print("  works", {k: round(v, 4) for k, v in BX_W.items()}, f"net {BX_WNET:.4f}, F_net {BX_FNET:.4f}")
    print(f"  level rope: friction {BX_LEVEL_FF:.4f}, works {BX_LEVEL[0]:.3f}, {BX_LEVEL[1]:.4f}, "
          f"net {BX_LEVEL_NET:.4f}")
    print(f"floors: F_g {FL_FG:.3f}, up {FL_UP:.3f}, down {FL_DOWN:.3f}, with bag {FL_BAG_UP:.3f}")
    print(f"ramp: angle {RP_A:.4f}, run {RP_RUN:.3f}, L {RP_L:.5f}, F_g {RP_FG:.3f}, push {RP_PUSH:.4f}, "
          f"W {RP_W:.4f}")
    print(f"well: F_g {WL_FG:.3f}, steady {WL_STEADY}, pull {WL_PULL}, net {WL_NET:.4f}, F_net {WL_FNET:.3f}")
    print(f"bow: parts {BW_PARTS}, total {BW_W:.4f}, straight line {BW_LINE_W:.4f}")
    print(f"expander: F {EX_F:.3f}, W {EX_W:.4f}, first {EX_W1:.4f}, second {EX_W2:.4f}")
    print(f"trolley: rect {TR_RECT}, tri {TR_TRI}, push {TR_PUSH}, back {TR_BACK}, all {TR_W}, mean {TR_MEAN:.4f}")
    print(f"garage: F1 {GS_F1:.2f}, F2 {GS_F2:.2f}, W {GS_W:.4f}")
    print("lab (SIMULATED):")
    print("  sin", [round(s, 5) for s in LAB_SIN], "cos", [round(cs, 5) for cs in LAB_COS])
    print("  wlift", [round(w, 4) for w in LAB_WLIFT])
    for _k in LAB_F:
        print(f"  {_k}: extra", [round(e, 4) for e in LAB_EXTRA[_k]], "mu", [round(m, 4) for m in LAB_MU[_k]],
              f"mean {LAB_MU_MEAN[_k]:.4f}")
    print(f"  reading scatter: extra {LAB_EXTRA_ERR:.3f} J, mu {LAB_MU_ERR:.4f}; at 0.600 m F = {LAB_F6:.4f} N")
    print(f"tilt: angle {TL_A:.4f}, h {TL_H:.5f}, ratios {[round(r, 4) for r in TL_RATIO]}, "
          f"model {[round(r, 4) for r in TL_RATIO_MODEL]}")
    print(f"hike: F_g {HK_FG:.3f}, W {HK_W:.1f}, mean along path {HK_MEAN:.3f}")
    print(f"claims: net {CL_NET}, child {CL_CHILD:.3f}")
