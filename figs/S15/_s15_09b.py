"""S15, Chapter 9 (Torque and equilibrium), sections 03 and 04: the numbers of the text, checked, and the shapes that
the figures of these sections share. Run this file to print the numbers. g is \\const{g} = 9.81 m/s^2.

The cases (torques about a named axis, counterclockwise positive seen from the front):

- fig:trq-couple: two forces of 5.0 N, equal and opposite, at the two ends of a bar 0.40 m long;
- ex:trq-seesaw (fig:trq-seesaw, the still of the moving figure trq-seesaw): a uniform board 5.0 m long of mass
  20 kg, pivoted at its middle; a child of 40 kg sits 1.8 m to the left of the pivot, and a child of 30 kg balances
  her on the right;
- the crowbar of fig:trq-levers: a load of 800 N 0.15 m from the pivot, the effort 1.2 m from it;
- ex:trq-plank (fig:trq-plank): a uniform plank 4.0 m long of mass 20 kg on supports at its two ends, a painter of
  70 kg 1.0 m from the left end;
- fig:trq-shelf: a light bracket holds a load of 40 N 0.15 m from the wall, its top screw 0.10 m above its bottom
  contact;
- ex:trq-biceps (fig:trq-forearm): the forearm level, a bag of 5.0 kg in the hand 0.35 m from the elbow, the biceps
  pulling straight up 0.040 m from the elbow, the forearm and hand of 1.5 kg with their centre of gravity 0.15 m from
  the elbow (typical numbers of an adult; [@urone2022, Section 9.6] gives 0.0400 m for the biceps);
- the answers of chk:trq-balance and chk:trq-beams.
"""

import math

try:
    import numpy as np
    from phb.figlib import style
except ImportError:  # the numbers below need neither
    np = style = None

G = 9.81                                                                       # \const{g}

# ------------------------------------------------------------------------------------------- section 03
# two equal and opposite forces on different lines
CP_F, CP_D = 5.0, 0.40
CP_TAU_MID = 2 * CP_F * CP_D / 2                                               # about the middle: two torques
CP_TAU_END = CP_F * CP_D                                                       # about one end: one torque
assert f"{CP_F * CP_D / 2:.1f}" == "1.0" and f"{CP_TAU_MID:.1f}" == "2.0" and f"{CP_TAU_END:.1f}" == "2.0"

# the seesaw: the start numbers of the still of trq-seesaw (plain constants)
SS_L = 5.0          # the board, m
SS_MB = 20.0        # the board, kg (at the pivot, so no torque about it)
SS_M1 = 40.0        # the child on the left, kg
SS_R1 = 1.8         # her distance to the left of the pivot, m
SS_M2 = 30.0        # the child on the right, kg
SS_R2 = 2.4         # his distance to the right of the pivot, m (the balance)
SS_FG1, SS_FG2 = SS_M1 * G, SS_M2 * G
SS_TAU1 = SS_FG1 * SS_R1                                                       # counterclockwise, +
SS_R2_FOUND = SS_TAU1 / SS_FG2
SS_FP = (SS_M1 + SS_M2 + SS_MB) * G                                            # the push of the pivot, up
assert f"{SS_FG1:.0f}" == "392" and f"{SS_FG2:.0f}" == "294"
assert f"{SS_TAU1:.0f}" == "706" and f"{SS_R2_FOUND:.1f}" == "2.4" and abs(SS_R2_FOUND - SS_R2) < 1e-9
assert f"{392 * 1.8:.0f}" == "706" and f"{706 / 294:.1f}" == "2.4"           # from the printed numbers too
assert f"{SS_M1 * SS_R1:.0f}" == "72" and f"{SS_M2 * SS_R2:.0f}" == "72"     # the masses times the distances
assert SS_R2 < SS_L / 2                                                        # he sits on the board
assert f"{SS_FP:.0f}" == "883" and f"{(SS_M1 + SS_M2) * G:.0f}" == "687"    # with the board; a light board
assert f"{SS_MB * G:.0f}" == "196" and f"{SS_M1 + SS_M2 + SS_MB:.0f}" == "90"
assert f"{SS_M1 / SS_M2 * SS_R1:.1f}" == "2.4"                                # the estimate: 4/3 of 1.8 m

# a crowbar (a lever with the pivot between)
CB_LOAD, CB_RL, CB_RE = 800.0, 0.15, 1.2
CB_EFFORT = CB_LOAD * CB_RL / CB_RE
assert f"{CB_LOAD * CB_RL:.0f}" == "120" and f"{CB_EFFORT:.0f}" == "100" and f"{CB_RE / CB_RL:.0f}" == "8"

# ------------------------------------------------------------------------------------------- section 04
# the plank on two supports, the axis at the left support
PL_L, PL_M, PL_MP, PL_X = 4.0, 20.0, 70.0, 1.0
PL_FG, PL_FGP = PL_M * G, PL_MP * G                                            # the plank, the painter
PL_TAU = PL_FG * PL_L / 2 + PL_FGP * PL_X
PL_FR = PL_TAU / PL_L
PL_FL = PL_FG + PL_FGP - PL_FR
assert f"{PL_FG:.0f}" == "196" and f"{PL_FGP:.0f}" == "687" and f"{PL_FG + PL_FGP:.0f}" == "883"
assert f"{PL_TAU:.0f}" == "1079" and f"{PL_FR:.0f}" == "270" and f"{PL_FL:.0f}" == "613"
assert f"{196 + 687 - 270:.0f}" == "613"                                      # from the printed numbers
assert f"{(687 * 3.0 + 196 * 2.0) / 4.0:.0f}" == "613"                         # the check about the right support
assert f"{(PL_FG + PL_FGP) / 2:.0f}" == "441"                                 # the painter at the middle
PL_FL_CHECK = (PL_FG * PL_L / 2 + PL_FGP * (PL_L - PL_X)) / PL_L             # the axis at the right support
assert abs(PL_FL_CHECK - PL_FL) < 1e-9
PL_EST_L = PL_FG / 2 + 0.75 * PL_FGP                                           # half the plank, 3/4 of the painter
PL_EST_R = PL_FG / 2 + 0.25 * PL_FGP
assert f"{PL_EST_L:.0f}" == "613" and f"{PL_EST_R:.0f}" == "270"            # the estimate is exact here
assert f"{PL_FG / 2:.0f}" == "98" and f"{0.75 * PL_FGP:.0f}" == "515" and f"{0.25 * PL_FGP:.0f}" == "172"

# the shelf on a bracket, the axis at the bottom contact
SH_W, SH_X, SH_H = 40.0, 0.15, 0.10
SH_FT = SH_W * SH_X / SH_H
assert f"{SH_W * SH_X:.1f}" == "6.0" and f"{SH_FT:.0f}" == "60"
assert f"{SH_W * SH_X / (SH_H / 2):.0f}" == "120"                             # screws half as far apart

# the forearm and the biceps, the axis at the elbow
BI_M, BI_R, BI_MA, BI_RA, BI_RB = 5.0, 0.35, 1.5, 0.15, 0.040
BI_TAU = (BI_M * BI_R + BI_MA * BI_RA) * G
BI_FB = BI_TAU / BI_RB
BI_FE = BI_FB - (BI_M + BI_MA) * G                                            # the elbow pushes down on the forearm
assert f"{BI_M * G:.1f}" == "49.1" and f"{BI_MA * G:.1f}" == "14.7"
assert f"{BI_M * G * BI_R:.1f}" == "17.2" and f"{BI_MA * G * BI_RA:.2f}" == "2.21"
assert f"{BI_TAU:.1f}" == "19.4" and f"{BI_FB:.0f}" == "484" and f"{BI_FE:.0f}" == "421"
assert f"{(BI_M + BI_MA) * G:.1f}" == "63.8" and f"{484 - 63.8:.0f}" == "420"
assert f"{BI_FE:.2g}" == "4.2e+02"                                              # printed as 420 N (two figures)
assert f"{BI_R / BI_RB * 1:.0f}" == "9"                                           # the hand moves 9 cm for 1 cm
assert f"{19.4 / 0.040:.0f}" == "485"                                         # the printed torque, rounded
assert f"{BI_R / BI_RB:.2f}" == "8.75" and f"{BI_FB / (BI_M * G):.1f}" == "9.9"
BI_EST = 9 * 50.0                                                              # nine times about 50 N
assert f"{BI_EST:.0f}" == "450"
BI_FB_NOBAG = BI_MA * G * BI_RA / BI_RB                                        # the empty hand
assert f"{BI_FB_NOBAG:.0f}" == "55"

# ------------------------------------------------------------------------------------------- check answers
CHK_BALANCE = {
    "1 net force (N)": 0.0, "1 net torque (N m)": 3.0 * 0.20,                 # 3.0 N, lines 0.20 m apart
    "2 distance (m)": 30.0 * 2.0 / 40.0,                                       # 40 kg balances 30 kg at 2.0 m
    "5 effort (N)": 600.0 * 0.10 / 1.5,                                        # crowbar
}
assert f"{CHK_BALANCE['1 net torque (N m)']:.2f}" == "0.60" and f"{CHK_BALANCE['2 distance (m)']:.1f}" == "1.5"
assert f"{CHK_BALANCE['5 effort (N)']:.0f}" == "40"
CHK_BEAMS = {
    "1 each support (N)": 600.0 / 2,
    "2 right (N)": 600.0 * 1.0 / 3.0, "2 left (N)": 600.0 - 600.0 * 1.0 / 3.0,
    "3 pull (N)": 40.0 * 0.15 / 0.20,
    "5 biceps (N)": 2.0 * G * 0.30 / 0.040,
}
assert f"{CHK_BEAMS['1 each support (N)']:.0f}" == "300" and f"{CHK_BEAMS['2 right (N)']:.0f}" == "200"
assert f"{CHK_BEAMS['2 left (N)']:.0f}" == "400" and f"{CHK_BEAMS['3 pull (N)']:.0f}" == "30"
assert f"{CHK_BEAMS['5 biceps (N)']:.0f}" == "147"


# ------------------------------------------------------------------------------------------- shapes
def axis_mark(c, p, r=0.06):
    """The axis of the torques: a small white circle with a dot in it, r in the units of the canvas."""
    c.circle(tuple(p), r, color="ink", width=style.CTRL, fill="white")
    c.point(tuple(p), r=1.0)


def turn(c, p, r, a0, a1, color="ink", width=None, label=None, at=None, pos=None, math=True):
    """A curved arrow about the point p: the arc of radius r from the angle a0 to a1 in degrees, counterclockwise
    when a1 > a0 and clockwise when a1 < a0, with the head at a1. The label goes outside the arc at the angle `at`
    (the middle of the arc by default)."""
    p = np.asarray(p, float)
    t = np.radians(np.linspace(a0, a1, 48))
    pts = p + r * np.stack([np.cos(t), np.sin(t)], axis=1)
    c.path([tuple(q) for q in pts], color=color, width=width or style.VECTOR, arrow="->")
    if label:
        a = (a0 + a1) / 2 if at is None else at
        q = p + r * np.array([math_cos(a), math_sin(a)])
        c.label(tuple(q), label, pos=a if pos is None else pos, color=color, gap=3, math=math)


def math_cos(a):
    return math.cos(math.radians(a))


def math_sin(a):
    return math.sin(math.radians(a))


def wedge(c, top, w=0.3, h=0.35):
    """A pivot: a grey triangle with its tip at `top`."""
    x, y = top
    c.polygon([(x, y), (x - w / 2, y - h), (x + w / 2, y - h)], fill="light", color="ink", width=style.VECTOR)


def bar(c, x0, x1, y, t=0.08, fill="light"):
    """A bar or a board from x0 to x1, its top at y and its thickness t."""
    c.polygon([(x0, y - t), (x1, y - t), (x1, y), (x0, y)], fill=fill, color="ink", width=style.VECTOR)


if __name__ == "__main__":
    print(f"couple: {CP_F} N, {CP_D} m: about the middle {CP_TAU_MID:.2f} N m, about an end {CP_TAU_END:.2f} N m")
    print(f"seesaw: F_g1 = {SS_FG1:.2f} N, tau1 = {SS_TAU1:.2f} N m, F_g2 = {SS_FG2:.2f} N, r2 = {SS_R2_FOUND:.4f} m; "
          f"pivot {SS_FP:.2f} N (light board {(SS_M1 + SS_M2) * G:.2f} N)")
    print(f"start numbers of trq-seesaw: L = {SS_L} m, board {SS_MB} kg, {SS_M1} kg at -{SS_R1} m, "
          f"{SS_M2} kg at +{SS_R2} m")
    print(f"crowbar: effort {CB_EFFORT:.1f} N, ratio {CB_RE / CB_RL:.1f}")
    print(f"plank: F_g {PL_FG:.2f}, painter {PL_FGP:.2f}, torque {PL_TAU:.2f} N m, F_R = {PL_FR:.3f} N, "
          f"F_L = {PL_FL:.3f} N (check {PL_FL_CHECK:.3f})")
    print(f"shelf: pull {SH_FT:.1f} N, half gap {SH_W * SH_X / (SH_H / 2):.1f} N")
    print(f"biceps: torque {BI_TAU:.4f} N m, F_B = {BI_FB:.2f} N, F_E = {BI_FE:.2f} N, ratio {BI_FB / (BI_M * G):.2f}, "
          f"empty hand {BI_FB_NOBAG:.2f} N")
    print("chk:trq-balance", {k: round(v, 3) for k, v in CHK_BALANCE.items()})
    print("chk:trq-beams", {k: round(v, 3) for k, v in CHK_BEAMS.items()})
