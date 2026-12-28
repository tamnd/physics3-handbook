"""S15, Chapter 8 (Centre of mass), the opening and section 01: the numbers of the text, checked, and the shapes
that the figures share. Run this file to print the numbers.

The cases (an origin and a positive direction are chosen in each):

- fig:cmo-two-masses: a mass of 1.0 kg at x = 0.20 m and a mass of 3.0 kg at x = 1.00 m on a light rod;
- ex:cmo-seesaw (fig:cmo-seesaw): children of 30 kg and 40 kg sit 3.5 m apart on a light board, the origin at the
  lighter child; then the same board with a mass of 10 kg;
- ex:cmo-earth-moon (fig:cmo-earth-moon): the Earth and the Moon, the masses and the distance of the NASA Moon fact
  sheet [@williams2024], the origin at the centre of the Earth;
- ex:cmo-l-shape (fig:cmo-l-shape): a uniform card L of two rectangles, arms 20 cm long and 4 cm wide;
- the answers of chk:cmo-ready and chk:cmo-finding.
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


def cm(masses, positions):
    """The weighted mean of the positions, with the masses as weights (eq:cmo-line)."""
    return sum(m * x for m, x in zip(masses, positions)) / sum(masses)


# ------------------------------------------------------------------------------------------- section 01
# two masses on a light rod
TM_M1, TM_X1, TM_M2, TM_X2 = 1.0, 0.20, 3.0, 1.00
TM_X = cm((TM_M1, TM_M2), (TM_X1, TM_X2))
assert f2(TM_X) == "0.80" and f2(TM_X - TM_X1) == "0.60" and f2(TM_X2 - TM_X) == "0.20"
assert abs((TM_X - TM_X1) / (TM_X2 - TM_X) - TM_M2 / TM_M1) < 1e-12          # the inverse ratio of the masses

# the seesaw, origin at the 30 kg child, positive toward the 40 kg child
SS_M1, SS_M2, SS_D = 30.0, 40.0, 3.5
SS_X = cm((SS_M1, SS_M2), (0.0, SS_D))
assert f"{SS_X:.1f}" == "2.0" and f"{SS_D - SS_X:.1f}" == "1.5"
assert f"{SS_M2 * SS_D:.0f}" == "140" and f"{SS_M1 + SS_M2:.0f}" == "70"
assert abs(SS_M1 * SS_X - SS_M2 * (SS_D - SS_X)) < 1e-9 and f"{SS_M1 * SS_X:.0f}" == "60"
assert f"{cm((1.0, 1.0), (0.0, SS_D)):.2f}" == "1.75"                         # equal masses: the middle
SS_MB = 10.0                                                                   # a board of 10 kg, at its middle
SS_XB = cm((SS_M1, SS_M2, SS_MB), (0.0, SS_D, SS_D / 2))
assert f"{SS_MB * SS_D / 2:.1f}" == "17.5" and f"{SS_M1 + SS_M2 + SS_MB:.0f}" == "80"
assert f"{SS_XB:.2f}" == "1.97" and f"{100 * (SS_X - SS_XB):.0f}" == "3"

# the Earth and the Moon [@williams2024], origin at the centre of the Earth, positive toward the Moon
EM_ME, EM_MM, EM_D = 5.97e24, 7.35e22, 3.844e8
EM_X = EM_MM * EM_D / (EM_ME + EM_MM)
assert f"{EM_ME + EM_MM:.3e}" == "6.044e+24" and f"{EM_MM * EM_D:.3e}" == "2.825e+31"
assert f"{EM_X:.3e}" == "4.675e+06" and f"{EM_X / 1e3:.0f}" == "4675"
EM_RATIO = EM_ME / EM_MM
assert f"{EM_RATIO:.0f}" == "81" and f"{EM_D / 80 / 1e3:.0f}" == "4805"          # the estimate: 1/80 of the way
R_E_MEAN = 6.3710087714e6                                                      # \const{R_E_mean}
assert EM_X < R_E_MEAN and f"{EM_X / R_E_MEAN:.2f}" == "0.73"
assert f"{(R_E_MEAN - EM_X) / 1e3:.0f}" == "1696"                              # about 1700 km below the surface
EM_X_FULL = 0.07346e24 * 0.3844e9 / (5.9724e24 + 0.07346e24)                   # all the digits of the fact sheet
assert f"{EM_X_FULL / 1e3:.0f}" == "4671"
assert cm((EM_ME, 0.0), (0.0, EM_D)) == 0.0                                    # no Moon: the centre of the Earth

# the L shape, origin at the outer corner, x along the foot, y up the upright, lengths in cm
L_W, L_L = 4.0, 20.0
L_AA, L_XA, L_YA = L_W * L_L, L_W / 2, L_L / 2                                # A: the upright, 4 cm by 20 cm
L_AB, L_XB, L_YB = (L_L - L_W) * L_W, L_W + (L_L - L_W) / 2, L_W / 2          # B: the rest of the foot, 16 cm by 4 cm
assert (L_AA, L_XA, L_YA) == (80.0, 2.0, 10.0) and (L_AB, L_XB, L_YB) == (64.0, 12.0, 2.0)
L_X = cm((L_AA, L_AB), (L_XA, L_XB))
L_Y = cm((L_AA, L_AB), (L_YA, L_YB))
assert L_AA * L_XA + L_AB * L_XB == 928.0 and L_AA * L_YA + L_AB * L_YB == 928.0 and L_AA + L_AB == 144.0
assert L_X == L_Y and f"{L_X:.3f}" == "6.444" and f"{L_X:.1f}" == "6.4"
assert L_X > L_W and L_Y > L_W                                                 # outside the card
# the other cut: a foot of 20 cm by 4 cm and an upright of 4 cm by 16 cm give the same point
assert cm((80.0, 64.0), (10.0, 2.0)) == L_X and cm((80.0, 64.0), (2.0, 12.0)) == L_Y
# the point lies on the line from the centre of A to the centre of B, nearer A
_t = (L_X - L_XA) / (L_XB - L_XA)
assert abs(L_YA + _t * (L_YB - L_YA) - L_Y) < 1e-12 and 0 < _t < 0.5 and f"{_t:.3f}" == "0.444"

# ------------------------------------------------------------------------------------------- the checks
G = 9.81
CHK_READY = {
    1: (6 + 2 * 9) / 3,                           # 8
    2: 2.0 * 0.50 + 1.0 * -0.40,                  # +0.60 kg m/s
    3: G,                                         # a parabola, g down
    4: -50.0,                                     # 50 N back on A
    5: 60.0 * G,                                  # 588.6 N, about 589 N
}
assert CHK_READY[1] == 8 and f2(CHK_READY[2]) == "0.60" and f"{CHK_READY[5]:.1f}" == "588.6"

CHK_FINDING = {
    1: cm((2.0, 0.50), (0.0, 1.0)),                                            # 0.20 m
    2: (cm((1.0, 1.0, 2.0), (0.0, 0.40, 0.20)), cm((1.0, 1.0, 2.0), (0.0, 0.0, 0.30))),   # (0.20 m, 0.15 m)
    4: 0.90 / 0.30,                                                            # A has 3 times the mass of B
    5: cm((0.10, 0.20), (0.50, 1.00)),                                         # 0.83 m
}
assert f2(CHK_FINDING[1]) == "0.20" and tuple(map(f2, CHK_FINDING[2])) == ("0.20", "0.15")
assert f"{CHK_FINDING[4]:.0f}" == "3" and f2(CHK_FINDING[5]) == "0.83"


# ------------------------------------------------------------------------------------------- shapes
# a stick person in any pose, side view. Segment masses (fractions of the body) at the middles of the segments,
# rounded from tables of body segments: head 0.08, trunk 0.50, thighs 0.20, shanks and feet 0.12, arms 0.10.
SEG = {"head": 0.08, "trunk": 0.50, "thigh": 0.20, "shin": 0.12, "arm": 0.10}
assert abs(sum(SEG.values()) - 1.0) < 1e-12


def _u(a):
    return np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


def pose(h, trunk, thigh, shin, arm, reach=0.32):
    """The joints of a stick person of height h with the hip at (0, 0). Each angle (degrees, 0 to the right, 90
    up) is the direction of a segment: trunk from the hip to the neck, thigh from the hip to the knee, shin from the
    knee to the foot, arm from the shoulder to the hand; reach is the length of the arm as a part of h (shorter in
    a tuck, where the elbows bend). Gives back (joints, centre of mass)."""
    hip = np.zeros(2)
    neck = hip + 0.30 * h * _u(trunk)
    head = neck + 0.08 * h * _u(trunk)
    knee = hip + 0.25 * h * _u(thigh)
    foot = knee + 0.25 * h * _u(shin)
    sh = hip + 0.26 * h * _u(trunk)
    hand = sh + reach * h * _u(arm)
    j = {"hip": hip, "neck": neck, "head": head, "knee": knee, "foot": foot, "shoulder": sh, "hand": hand}
    mid = {"head": head, "trunk": (hip + neck) / 2, "thigh": (hip + knee) / 2, "shin": (knee + foot) / 2,
           "arm": (sh + hand) / 2}
    return j, sum(SEG[k] * mid[k] for k in SEG)


def body(c, at, h, trunk, thigh, shin, arm, reach=0.32, mark=True, color="ink"):
    """Draw the stick person of pose(...) placed so that its centre of mass is at `at`, with the sign of the centre
    of mass there (mark=True). Gives back the joints, moved."""
    j, g = pose(h, trunk, thigh, shin, arm, reach)
    d = np.asarray(at, float) - g
    j = {k: v + d for k, v in j.items()}
    hr = 0.065 * h
    for p, q in (("hip", "neck"), ("hip", "knee"), ("knee", "foot"), ("shoulder", "hand")):
        c.path([tuple(j[p]), tuple(j[q])], color=color, width=1.5)
    c.circle(tuple(j["head"]), hr, color=color, width=style.VECTOR, fill="white")
    if mark:
        ph.cm_mark(c, tuple(at), r=0.055 * h)
    return j


# the poses of a forward dive, (trunk, thigh, shin, arm) in degrees, and the reach of the arm in the tuck:
# each is a standing pose (front to the right) turned clockwise, by 0, 80, 100 and 168 degrees
TAKEOFF = (90, 268, 270, 55)
PIKE = (10, -50, -50, -35)
TUCK = (-10, -50, 170, -143, 0.22)   # the hands hold the shins
ENTRY = (-78, 102, 102, -78)


def path_y(x, x0, y0, xt, yt):
    """The parabola through the take-off (x0, y0) with its top at (xt, yt)."""
    k = (yt - y0) / (xt - x0) ** 2
    return yt - k * (x - xt) ** 2


def board(c, x0, x1, y, t=0.06):
    """A diving board from x0 to x1 with its top at y, on a pillar at x0 that stands on a floor at y = -0.2."""
    c.polygon([(x0, y - t), (x1, y - t), (x1, y), (x0, y)], fill="light", color="ink", width=style.VECTOR)
    c.polygon([(x0 - 0.3, -0.2), (x0 + 0.05, -0.2), (x0 + 0.05, y - t), (x0 - 0.3, y - t)], fill="light",
              color="ink", width=style.VECTOR)


def water(c, x0, x1, y=0.0):
    """The surface of the water from x0 to x1 at y, with short waves below it."""
    c.path([(x0, y), (x1, y)], color="ink", width=style.VECTOR)
    n = int((x1 - x0) / 0.5)
    for i in range(n):
        xa = x0 + 0.2 + i * 0.5
        t = np.linspace(0, 1, 13)
        c.path([(xa + 0.22 * s, y - 0.1 + 0.025 * math.sin(2 * math.pi * s)) for s in t], color="muted",
               width=style.CONSTR)


def sitter(c, hip, h, facing=1, color="ink"):
    """A child who sits on a board, the hip at `hip` (on the board), facing +x (facing=1) or -x: the trunk up, the
    thigh along the board, the shin down, the arms forward. Gives back the centre of the child, drawn as a dot
    halfway up the trunk."""
    s = facing
    hip = np.asarray(hip, float)
    neck = hip + (0.03 * s * h, 0.42 * h)
    head = neck + (0.01 * s * h, 0.10 * h)
    knee = hip + (0.26 * s * h, 0.0)
    foot = knee + (0.03 * s * h, -0.26 * h)
    sh = hip + (0.025 * s * h, 0.36 * h)
    hand = sh + (0.26 * s * h, -0.12 * h)
    for p, q in ((hip, neck), (hip, knee), (knee, foot), (sh, hand)):
        c.path([tuple(p), tuple(q)], color=color, width=style.CURVE)
    c.circle(tuple(head), 0.085 * h, color=color, width=style.VECTOR, fill="white")
    return hip + (0.0, 0.18 * h)


if __name__ == "__main__":
    print(f"two masses: x_cm = {TM_X:.2f} m, distances {TM_X - TM_X1:.2f} m and {TM_X2 - TM_X:.2f} m")
    print(f"seesaw: x_cm = {SS_X:.2f} m from the 30 kg child, {SS_D - SS_X:.2f} m from the 40 kg child; "
          f"with a 10 kg board {SS_XB:.4f} m")
    print(f"Earth-Moon: x_cm = {EM_X:.4e} m = {EM_X / 1e3:.0f} km; full digits {EM_X_FULL / 1e3:.0f} km; "
          f"R_E = {R_E_MEAN / 1e3:.0f} km, ratio {EM_X / R_E_MEAN:.3f}, depth {(R_E_MEAN - EM_X) / 1e3:.0f} km; "
          f"mass ratio {EM_RATIO:.1f}, estimate d/80 = {EM_D / 80 / 1e3:.0f} km")
    print(f"L shape: x_cm = y_cm = {L_X:.3f} cm (928/144), fraction along A to B {_t:.3f}")
    for name, chk in (("chk:cmo-ready", CHK_READY), ("chk:cmo-finding", CHK_FINDING)):
        print(name, {k: (tuple(round(x, 3) for x in v) if isinstance(v, tuple) else round(v, 3))
                     for k, v in chk.items()})
    for nm, p in (("takeoff", TAKEOFF), ("pike", PIKE), ("tuck", TUCK), ("entry", ENTRY)):
        if np is not None:
            j, g = pose(1.0, *p)
            print(nm, "cm from hip", np.round(g, 3))
