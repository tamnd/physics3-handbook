"""S15, Chapter 12 (Angular momentum), the opening and sections 01 and 02: the numbers of the text, checked, and
the shapes that the figures share. Run this file to print the numbers.

The cases (counterclockwise is positive, seen from the side that each case names):

- fig:amo-opening: a skater in a spin, seen from the front, with the arms out and with the arms in (no numbers);
- fig:amo-point: a small body on a circle about an axis, and a small body that moves in a straight line past a
  point, with r and the lever arm r_perp (no numbers);
- ex:amo-disc (fig:amo-disc): a solid disc of 2.0 kg and radius 0.15 m at 30 rad/s, I = 1/2 m r^2 = 0.0225 kg m^2
  (tbl:moi-shapes), L = 0.675 kg m^2/s; a steady torque stops it in 3.0 s: tau_net = Delta L / Delta t =
  -0.225 N m, the same as I alpha with alpha = -10 rad/s^2;
- ex:amo-skater (fig:amo-skater-curve): round values for a skater, an estimate: I falls from 3.5 to 1.0 kg m^2,
  the start rate is 1.00 turn each second, 6.28 rad/s; L = 22.0 kg m^2/s, and the end rate is 22.0 rad/s,
  3.50 turns each second;
- the diver (fig:amo-diver), a rough estimate with round values: a diver of 60 kg and 1.7 m in the layout as a
  thin rod about its middle (1/12 m l^2 = 14 kg m^2), and in the tuck as a solid ball of radius 0.38 m
  (2/5 m r^2 = 3.5 kg m^2); about four times smaller, so about four times faster: 2 rad/s becomes about 8 rad/s;
- the cat (no figure): no numbers. L = 0 at the start and at the end;
- the answers of chk:amo-ready, chk:amo-angular-momentum and chk:amo-conservation.
"""

import math

try:
    import numpy as np
    from phb.figlib import style
    from phb.figlib.tikz import tint
except ImportError:  # the numbers below need neither
    np = style = tint = None

PI = math.pi
G = 9.81                      # m/s^2, \const{g}


def ang_mom(i, w):
    """eq:amo-l: L = I omega for a body that turns about a fixed axis."""
    return i * w


def ang_mom_point(m, v, r_perp):
    """eq:amo-point: L = m v r_perp for a small body."""
    return m * v * r_perp


# ------------------------------------------------------------------------------------------- 01: ex:amo-disc
DISC_M, DISC_R, DISC_W = 2.0, 0.15, 30.0     # kg, m, rad/s
DISC_DT = 3.0                                # s, the time of the stop
DISC_I = 0.5 * DISC_M * DISC_R ** 2          # tbl:moi-shapes, a solid disc
DISC_L = ang_mom(DISC_I, DISC_W)
DISC_TAU = (0.0 - DISC_L) / DISC_DT          # eq:amo-torque, the mean net torque of the stop
DISC_ALPHA = (0.0 - DISC_W) / DISC_DT        # eq:rot-alpha
assert f"{DISC_I:.4f}" == "0.0225" and f"{DISC_L:.3f}" == "0.675"
assert f"{DISC_TAU:.3f}" == "-0.225" and f"{DISC_ALPHA:.1f}" == "-10.0"
assert abs(DISC_I * DISC_ALPHA - DISC_TAU) < 1e-12                # tau_net = I alpha again
assert f"{DISC_L + 1e-9:.2f}" == "0.68" and f"{abs(DISC_TAU) + 1e-9:.2f}" == "0.23"   # printed; 0.675 and 0.225 round half up
assert f"{0.0225 * -10.0:.3f}" == "-0.225"                          # the check from the printed I and alpha
assert f"{0.5 * 2 * 0.02:.2f}" == "0.02" and f"{0.02 * 30:.1f}" == "0.6"   # the estimate: 0.15^2 is about 0.02
assert f"{0.5 * DISC_M * DISC_R ** 2 * DISC_W:.3f}" == "0.675"
# the same disc at the rim, as small bodies: m r^2 omega for each piece sums to I omega (eq:moi-point)
assert abs(ang_mom_point(1.0, DISC_W * DISC_R, DISC_R) - 1.0 * DISC_R ** 2 * DISC_W) < 1e-12

# ------------------------------------------------------------------------------------------- 02: ex:amo-skater
SK_I1, SK_I2 = 3.5, 1.0                      # kg m^2, arms out and arms in: round values, an estimate
SK_F1 = 1.00                                 # turns each second at the start
SK_W1 = 2 * PI * SK_F1                       # eq:rot-period
SK_L = ang_mom(SK_I1, SK_W1)
SK_W2 = SK_L / SK_I2                         # eq:amo-conservation
SK_F2 = SK_W2 / (2 * PI)
assert f"{SK_W1:.2f}" == "6.28" and f"{SK_L:.1f}" == "22.0" and f"{SK_W2:.1f}" == "22.0"
assert f"{SK_F2:.2f}" == "3.50" and abs(SK_W2 / SK_W1 - SK_I1 / SK_I2) < 1e-12
assert f"{3.5 * 6.28:.1f}" == "22.0"         # from the printed, rounded start rate
assert f"{3.5 * 6:.0f}" == "21"              # the estimate: 3.5 times about 6
assert f"{ang_mom(SK_I2, SK_W2):.1f}" == "22.0"

# ------------------------------------------------------------------------------------------- 02: the diver
DV_M, DV_H = 60.0, 1.7                       # kg, m: round values, an estimate
DV_RT = 0.38                                 # m: the tuck as a solid ball of this radius
DV_I_LAYOUT = DV_M * DV_H ** 2 / 12          # tbl:moi-shapes, a thin rod about its middle
DV_I_TUCK = 0.4 * DV_M * DV_RT ** 2          # tbl:moi-shapes, a solid sphere
DV_W1 = 2.0                                  # rad/s in the layout, a round value
DV_W2 = DV_W1 * DV_I_LAYOUT / DV_I_TUCK
assert f"{DV_I_LAYOUT:.0f}" == "14" and f"{DV_I_LAYOUT:.2f}" == "14.45"
assert f"{DV_I_TUCK:.1f}" == "3.5" and f"{DV_I_LAYOUT / DV_I_TUCK:.0f}" == "4"
assert f"{DV_W2:.0f}" == "8" and f"{2.0 * 14 / 3.5:.0f}" == "8"
assert DV_W2 / (2 * PI) > 1.0                # about 8 rad/s is more than one turn each second
assert f"{60 * 1.7 ** 2 / 12:.0f}" == "14" and f"{0.4 * 60 * 0.38 ** 2:.1f}" == "3.5"

# ------------------------------------------------------------------------------------------- the checks
CHK_READY = {
    1: f"{20 * 0.40:.1f}",                                     # 20 N at right angles, 0.40 m: N m
    2: f"{60 * 2 * PI / 60:.2f}",                              # 60 rpm in rad/s
    "3I": f"{0.5 * 4.0 * 0.10 ** 2:.3f}",                      # a solid disc of 4.0 kg, radius 0.10 m
    "3K": f"{0.5 * (0.5 * 4.0 * 0.10 ** 2) * 10.0 ** 2:.1f}",   # at 10 rad/s
    "4p": f"{0.50 * 2.0:.1f}",                                 # 0.50 kg at 2.0 m/s
    "4v": f"{0.50 * 2.0 / (0.50 + 0.50):.1f}",                 # sticks to 0.50 kg at rest
    5: f"{30 * 0.40:.0f}",                                     # 30 N along 0.40 m
}
assert CHK_READY == {1: "8.0", 2: "6.28", "3I": "0.020", "3K": "1.0", "4p": "1.0", "4v": "1.0", 5: "12"}
CHK_AM = {
    1: f"{ang_mom(0.40, 5.0):.1f}",                            # a wheel, I = 0.40 kg m^2 at 5.0 rad/s
    "2L": f"{ang_mom_point(0.10, 4.0, 0.80):.2f}",             # a stone on a string
    "2Iw": f"{ang_mom(0.10 * 0.80 ** 2, 4.0 / 0.80):.2f}",     # the same as I omega
    3: f"{ang_mom_point(0.50, 2.0, 0.30):.2f}",                # a puck that passes 0.30 m from a post
    4: f"{ang_mom(0.010, 50.0) / 2.0:.2f}",                    # a fan from rest to 50 rad/s in 2.0 s
    5: f"{ang_mom(0.20, -3.0):.2f}",                           # clockwise, 3.0 rad/s
}
assert CHK_AM == {1: "2.0", "2L": "0.32", "2Iw": "0.32", 3: "0.30", 4: "0.25", 5: "-0.60"}
CHK_CONS = {
    1: f"{2.0 * 4.0 / 0.80:.0f}",                              # I from 2.0 to 0.80 kg m^2 at 4.0 rad/s
    2: f"{0.030 * 12 / (0.030 + 0.010):.1f}",                  # a disc at rest dropped on a turning disc
    4: f"{3:.0f}",                                             # I three times smaller: omega three times
}
assert CHK_CONS == {1: "10", 2: "9.0", 4: "3"}
assert f"{0.030 * 12:.2f}" == "0.36"


# ------------------------------------------------------------------------------------------- shapes
def unit(a):
    """The unit vector at a degrees."""
    return np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


def spin_arrow(c, p, rx, ry, color="accent", width=None, a0=205.0, a1=335.0):
    """A turn about an upright axis through p, seen a little from above: an arc of the ellipse (rx, ry) round p on
    its near side, from left to right. Seen from above this is a counterclockwise turn."""
    t = np.radians(np.linspace(a0, a1, 40))
    pts = [(p[0] + rx * math.cos(a), p[1] + ry * math.sin(a)) for a in t]
    c.path(pts, color=color, width=style.VECTOR if width is None else width, arrow="->", smooth=True)


def skater(c, x, arms="out", h=1.7):
    """A skater seen from the front, the feet at (x, 0): one skate on the ice, the free leg bent with its foot by
    the knee of the other leg, a body, a head, and the arms out to the sides (arms="out") or folded across the
    chest (arms="in"). Gives back the points of the two hands."""
    k = h / 1.7
    W = 1.6
    c.segment((x - 0.16 * k, 0.0), (x + 0.16 * k, 0.0), color="ink", width=2.0)             # the blade
    c.path([(x, 0.03 * k), (x, 0.45 * k), (x - 0.02 * k, 0.88 * k)], color="ink", width=W)  # the skating leg
    c.path([(x + 0.06 * k, 0.88 * k), (x + 0.26 * k, 0.62 * k), (x + 0.04 * k, 0.46 * k)], color="ink", width=W)
    c.segment((x + 0.02 * k, 0.46 * k), (x + 0.10 * k, 0.40 * k), color="ink", width=W)    # the free foot
    c.rounded_rect(x - 0.15 * k, 0.86 * k, x + 0.15 * k, 1.40 * k, 0.06 * k, color="ink", width=style.VECTOR,
                   fill="light")
    c.circle((x, 1.55 * k), 0.12 * k, color="ink", width=style.VECTOR, fill="white")
    hands = []
    for s in (-1, 1):
        sh = (x + s * 0.13 * k, 1.34 * k)
        if arms == "out":
            hand = (x + s * 0.78 * k, 1.32 * k)
            c.segment(sh, hand, color="ink", width=1.4)
        else:
            elbow = (x + s * 0.22 * k, 1.10 * k)
            hand = (x - s * 0.04 * k, 1.20 * k)
            c.path([sh, elbow, hand], color="ink", width=1.4)
        c.circle(hand, 0.035 * k, color="ink", width=style.CTRL, fill="white")
        hands.append(hand)
    return hands


def axis_line(c, x, y0, y1):
    """An upright axis of a turn: a thin dashed grey line."""
    c.segment((x, y0), (x, y1), color="muted", width=style.CTRL, dash="dashed")


def axis_mark(c, p, r):
    """The axis of a turn, seen end on: a small white circle (radius r, units of the drawing) with a dot."""
    c.circle(tuple(p), r, color="ink", width=style.VECTOR, fill="white")
    c.point(tuple(p), r=1.1)


def turn_arrow(c, p, r, a0, a1, color="ink", width=None):
    """A curved arrow round p on the circle of radius r, counterclockwise from a0 to a1 degrees, head at a1."""
    c.arc(tuple(p), r, a0, a1, arrow="->", color=color, width=style.VECTOR if width is None else width)


if __name__ == "__main__":
    print(f"disc: I = {DISC_I:.5f} kg m^2, L = {DISC_L:.4f} kg m^2/s; stop in {DISC_DT} s: tau = {DISC_TAU:.4f} N m,"
          f" alpha = {DISC_ALPHA:.2f} rad/s^2, I alpha = {DISC_I * DISC_ALPHA:.4f}")
    print(f"skater: w1 = {SK_W1:.4f} rad/s, L = {SK_L:.3f} kg m^2/s, w2 = {SK_W2:.3f} rad/s = {SK_F2:.3f} turns/s,"
          f" ratio {SK_W2 / SK_W1:.3f}")
    print(f"diver: layout {DV_I_LAYOUT:.3f}, tuck {DV_I_TUCK:.3f} kg m^2, ratio {DV_I_LAYOUT / DV_I_TUCK:.3f}, "
          f"{DV_W1} rad/s -> {DV_W2:.2f} rad/s")
    print("chk ready", CHK_READY)
    print("chk am", CHK_AM)
    print("chk cons", CHK_CONS)
