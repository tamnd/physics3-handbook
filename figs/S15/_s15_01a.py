"""S15, Chapter 1, the opening and sections 1 to 3 (part W1): the numbers and the drawing helpers shared by the
figures s15-01-... of index.md, sec:fan-sine-cosine, sec:fan-components and sec:fan-slopes. Run this file to print
every number that the text gives. g is \\const{g}, 9.81 m/s^2. All bodies, pulls and slopes are made-up cases.

OPENING and PREDICT (fig:fan-opening, fig:fan-predict): a child pulls a sledge with a rope at 30 degrees above the
level snow. The pull of the rope is the 120 N of ex:fan-pull, so the forward component is 103.92 N, 0.866 of the pull,
more than half of it, and the upward component 60.0 N, exactly half.
SLOPE 3-4-5 (ex:fan-345, fig:fan-ex-345): rise 3, base 4, length 5. sin = 0.6, cos = 0.8, tan = 0.75, and each inverse
key gives the angle 36.8699 degrees, 36.9 to one decimal place.
SET SQUARES (fig:fan-set-squares): 30-60-90 with sides 1 : sqrt(3) : 2 (sin 30 = 0.5, cos 30 = 0.8660, tan 30 =
0.5774, tan 60 = 1.7321); 45-45-90 with sides 1 : 1 : sqrt(2) (sin 45 = cos 45 = 0.7071, tan 45 = 1).
PULL (ex:fan-pull, fig:fan-ex-pull): 120 N at 30 degrees: F_x = 103.923 N, F_y = 60.000 N. Scale drawing at one
square for 20 N: 5.196 squares across and 3.000 squares up.
SIZE (ex:fan-size, fig:fan-ex-size): F_x = 30 N, F_y = 40 N: F = 50 N, tan theta = 4/3, theta = 53.130 degrees.
TWO FORCES (ex:fan-two-forces, fig:fan-two-forces): two ropes pull a box on a floor, seen from above: F_1 = 50 N at 0
degrees, F_2 = 30 N at 120 degrees from the x axis. F_2x = -15.000 N, F_2y = 25.981 N. The sum (35.000, 25.981) N,
size 43.589 N, angle 36.587 degrees (from the printed 35.0 and 26.0: 43.600 N and 36.607 degrees, the same to 0.1).
PICTURE (ex:fan-picture, fig:fan-picture): a picture of 2.0 kg hangs from one nail by a wire whose two halves each
rise at 20 degrees above the horizontal to the nail. 2 F_T sin 20 = m g gives F_T = 28.683 N; the vertical component of
each pull is 9.81 N, half the weight, and the horizontal one 26.953 N, the same on each side.
SLOPE WEIGHT (fig:fan-slope-weight, the still of the moving figure fan-slope): a block of 2.0 kg on a slope of 30
degrees: F_g = 19.62 N, F_par = 9.81 N, F_perp = 16.991 N.
S14 BOOK (sec:fan-slopes): the book of ex:frc-book-parts, L = 1.0 m, h = 0.60 m, d = 0.80 m: sin = 0.6, the angle
36.87 degrees, and F_g sin = 11.772 N, F_g cos = 15.696 N, the same as F_g h/L and F_g d/L.
SLIP (ex:fan-slip, fig:fan-book-slip): a book on a board with mu_s = 0.35 slips at atan(0.35) = 19.290 degrees. On a
board of 1.0 m its top is then L sin = 0.3304 m high.
SMOOTH (ex:fan-smooth, fig:fan-smooth): a block of 2.0 kg on a slope of 30 degrees with no friction: a = g sin 30 =
4.905 m/s^2 down the slope; F_N = F_g cos 30 = 16.991 N.
"""

import math

import numpy as np

from phb.figlib import style
from phb.figlib import physics as ph

G = 9.81


def cosd(t):
    return math.cos(math.radians(t))


def sind(t):
    return math.sin(math.radians(t))


def tand(t):
    return math.tan(math.radians(t))


# OPENING and PULL
PULL_F, PULL_T = 120.0, 30.0
PULL_FX, PULL_FY = PULL_F * cosd(PULL_T), PULL_F * sind(PULL_T)
assert abs(PULL_FX - 103.923) < 1e-3 and abs(PULL_FY - 60.0) < 1e-9
assert PULL_FX > PULL_F / 2

# SLOPE 3-4-5
R345 = (3.0, 4.0, 5.0)
ANG345 = math.degrees(math.asin(0.6))
assert abs(ANG345 - math.degrees(math.acos(0.8))) < 1e-9 and abs(ANG345 - math.degrees(math.atan(0.75))) < 1e-9
assert abs(ANG345 - 36.8699) < 1e-4

# SIZE
SIZE_FX, SIZE_FY = 30.0, 40.0
SIZE_F = math.hypot(SIZE_FX, SIZE_FY)
SIZE_T = math.degrees(math.atan2(SIZE_FY, SIZE_FX))
assert abs(SIZE_F - 50.0) < 1e-12 and abs(SIZE_T - 53.130) < 1e-3

# TWO FORCES
TWO = ((50.0, 0.0), (30.0, 120.0))
TWO_C = tuple((F * cosd(t), F * sind(t)) for F, t in TWO)
TWO_SUM = (sum(c[0] for c in TWO_C), sum(c[1] for c in TWO_C))
TWO_F = math.hypot(*TWO_SUM)
TWO_T = math.degrees(math.atan2(TWO_SUM[1], TWO_SUM[0]))
assert abs(TWO_C[1][0] + 15.0) < 1e-9 and abs(TWO_F - 43.589) < 1e-3 and abs(TWO_T - 36.587) < 1e-3
assert round(math.hypot(35.0, 26.0), 1) == round(TWO_F, 1)
assert round(math.degrees(math.atan2(26.0, 35.0)), 1) == round(TWO_T, 1)

# PICTURE
PIC_M, PIC_T = 2.0, 20.0
PIC_FG = PIC_M * G
PIC_FT = PIC_FG / (2 * sind(PIC_T))
PIC_UP, PIC_SIDE = PIC_FT * sind(PIC_T), PIC_FT * cosd(PIC_T)
assert abs(PIC_FT - 28.683) < 1e-3 and abs(PIC_UP - PIC_FG / 2) < 1e-12

# SLOPE WEIGHT and SMOOTH
SL_M, SL_T = 2.0, 30.0
SL_FG = SL_M * G
SL_PAR, SL_PERP = SL_FG * sind(SL_T), SL_FG * cosd(SL_T)
SM_A = G * sind(SL_T)
assert abs(SL_PAR - 9.81) < 1e-9 and abs(SL_PERP - 16.991) < 1e-3 and abs(SM_A - 4.905) < 1e-9

# S14 BOOK
BOOK_M, BOOK_L, BOOK_H = 2.0, 1.0, 0.60
BOOK_T = math.degrees(math.asin(BOOK_H / BOOK_L))
BOOK_FG = BOOK_M * G
assert abs(BOOK_FG * sind(BOOK_T) - 11.772) < 1e-9 and abs(BOOK_FG * cosd(BOOK_T) - 15.696) < 1e-9

# SLIP
SLIP_MU = 0.35
SLIP_T = math.degrees(math.atan(SLIP_MU))
SLIP_H = 1.0 * sind(SLIP_T)
assert abs(SLIP_T - 19.290) < 1e-3


# ------------------------------------------------------------------------------------------------ drawing helpers
def unit(t):
    """The unit vector at t degrees from the x axis."""
    return np.array([cosd(t), sind(t)])


def dashed(c, p, q, color="ink", label=None, pos="auto", width=style.VECTOR):
    """A component: a dashed arrow from p to q, with an optional label at its tip."""
    c.arrow(tuple(p), tuple(q), color=color, width=width, dash="dashed", label=label, pos=pos)


def parts(c, p, v, axis=0.0, color="ink", labels=(None, None), pos=("auto", "auto"), helpers=True):
    """The two components of the vector v from p, along the axis at `axis` degrees and across it, as dashed arrows,
    with thin grey lines from the tip of v to their tips. Gives back the two tips."""
    p, v = np.asarray(p, float), np.asarray(v, float)
    e1 = unit(axis)
    e2 = np.array([-e1[1], e1[0]])
    a, b = float(v @ e1), float(v @ e2)
    t1, t2 = p + a * e1, p + b * e2
    if abs(a) > 1e-9:
        dashed(c, p, t1, color, labels[0], pos[0])
    if abs(b) > 1e-9:
        dashed(c, p, t2, color, labels[1], pos[1])
    if helpers and abs(a) > 1e-9 and abs(b) > 1e-9:
        c.path([tuple(t1), tuple(p + v)], color="muted", width=style.CONSTR, dash="dotted")
        c.path([tuple(t2), tuple(p + v)], color="muted", width=style.CONSTR, dash="dotted")
    return t1, t2


def sledge(c, x0, y0, w=0.9, h=0.12):
    """A sledge seen from the side, facing right: a low seat on two posts and a runner that curls up at the front.
    (x0, y0) is the back end of the runner on the snow. Gives back the point at the front where a rope is tied."""
    r = 0.07
    c.path([(x0, y0), (x0 + w, y0), (x0 + w + 0.07, y0 + 0.025), (x0 + w + 0.12, y0 + 0.08),
            (x0 + w + 0.1, y0 + 0.13)], color="ink", width=style.VECTOR)
    for s in (0.18, 0.82):
        c.path([(x0 + s * w, y0), (x0 + s * w, y0 + r)], color="ink", width=style.CTRL)
    c.rounded_rect(x0, y0 + r, x0 + w, y0 + r + h, 0.025, color="ink", width=style.VECTOR, fill="muted!30")
    return np.array([x0 + w + 0.1, y0 + 0.13])


def sitter(c, x, y, s=0.62):
    """A stick person who sits on a seat at height y, facing right, with the hips at x: head, back, legs forward
    and down, and arms that hold the front of the seat."""
    hip = np.array([x, y])
    neck = hip + (0.03 * s, 0.42 * s)
    hr = 0.1 * s
    c.circle(tuple(neck + (0.0, hr + 0.02 * s)), hr, color="ink", width=style.VECTOR, fill="white")
    c.path([tuple(hip), tuple(neck)], color="ink", width=style.CURVE)
    knee = hip + (0.3 * s, 0.07 * s)
    c.path([tuple(hip), tuple(knee), tuple(knee + (0.12 * s, -0.08 * s))], color="ink", width=style.CURVE)
    sh = neck - (0.0, 0.05 * s)
    c.path([tuple(sh), tuple(sh + (0.22 * s, -0.2 * s))], color="ink", width=style.CURVE)


def slope(foot, theta, L):
    """A Slope (no drawing) with its foot at `foot`, the angle theta (degrees) and the length L, rising to the right."""
    return ph.Slope(np.asarray(foot, float), theta, L, 1)


def ramp(c, x0, theta, L, ground=(0.15, 0.15)):
    """A solid wedge with its foot at (x0, 0), the angle theta and the length L along the slope, rising to the
    right, with the floor under it. Gives back its Slope."""
    d, h = L * cosd(theta), L * sind(theta)
    c.path([(x0, 0.0), (x0 + d, 0.0), (x0 + d, h)], color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    ph.ground(c, x0 - ground[0], x0 + d + ground[1], 0.0)
    return slope((x0, 0.0), theta, L)


def board_on_books(c, x0, theta, L, at=0.9, thick=0.04, bw=0.34, bh=0.1, ground=(0.15, 0.2)):
    """A thin board of length L whose lower end rests on the floor at x0, at the angle theta, with its underside
    on the top front edge of a stack of books at the fraction `at` of its length. Gives back the Slope of its top
    surface and the height of the stack."""
    s0 = slope((x0, 0.0), theta, L)
    u, n = s0.u, s0.n
    a = np.array([x0, 0.0])
    H = at * L * sind(theta)
    xl = x0 + at * L * cosd(theta)
    k = max(2, round(H / bh))
    hb = H / k
    for i in range(k):
        dx = 0.012 * (i % 2)
        c.path([(xl + dx, i * hb), (xl + bw + dx, i * hb), (xl + bw + dx, (i + 1) * hb), (xl + dx, (i + 1) * hb)],
               color="ink", width=style.CTRL, closed=True, fill="muted!20" if i % 2 else "muted!40")
    pts = [a, a + L * u, a + L * u + thick * n, a + thick * n]
    c.path([tuple(p) for p in pts], color="ink", width=style.VECTOR, closed=True, fill="muted!35")
    ph.ground(c, x0 - ground[0], max(xl + bw, (a + L * u)[0]) + ground[1], 0.0)
    return ph.Slope(a + thick * n, theta, L, 1), H


def book_on(c, s, at, w=0.34, h=0.08):
    """A closed book lying on the slope s with the middle of its base `at` along it: a cover with a darker spine at
    its lower end, as in S14. Gives back its Body."""
    b = ph.Body(s.at(at, h / 2), w, h, s.tilt)
    c.path([tuple(p) for p in b.outline()], color="ink", width=style.CTRL, closed=True, fill="muted!20")
    sp = [b.corner("bottom left"), b.corner("bottom left") + 0.045 * b.u, b.corner("top left") + 0.045 * b.u,
          b.corner("top left")]
    c.path([tuple(p) for p in sp], color="ink", width=style.CTRL, closed=True, fill="muted!50")
    return b


def mid(p, q):
    return tuple((np.asarray(p, float) + np.asarray(q, float)) / 2)


if __name__ == "__main__":
    print(f"pull: F_x {PULL_FX:.4f} N, F_y {PULL_FY:.4f} N, F_x/F {PULL_FX / PULL_F:.4f}, "
          f"check {math.hypot(PULL_FX, PULL_FY):.4f} N; squares at 20 N: {PULL_FX / 20:.3f}, {PULL_FY / 20:.3f}")
    print(f"3-4-5: sin 0.6, cos 0.8, tan 0.75, angle {ANG345:.4f} deg")
    print(f"special: sin30 {sind(30):.4f} cos30 {cosd(30):.4f} tan30 {tand(30):.4f} sin45 {sind(45):.4f} "
          f"tan45 {tand(45):.4f} sin60 {sind(60):.4f} cos60 {cosd(60):.4f} tan60 {tand(60):.4f}")
    print(f"size: F {SIZE_F:.4f} N, angle {SIZE_T:.4f} deg")
    print("two forces: components", [tuple(round(x, 4) for x in cc) for cc in TWO_C],
          f"sum ({TWO_SUM[0]:.4f}, {TWO_SUM[1]:.4f}) N, F {TWO_F:.4f} N, angle {TWO_T:.4f} deg; from printed "
          f"35.0, 26.0: {math.hypot(35.0, 26.0):.4f} N, {math.degrees(math.atan2(26.0, 35.0)):.4f} deg")
    print(f"picture: F_g {PIC_FG:.4f} N, sin20 {sind(20):.5f}, F_T {PIC_FT:.4f} N, up {PIC_UP:.4f} N, "
          f"side {PIC_SIDE:.4f} N, F_T/(F_g/2) {PIC_FT / (PIC_FG / 2):.4f}")
    print(f"slope 30: F_g {SL_FG:.4f} N, F_par {SL_PAR:.4f} N, F_perp {SL_PERP:.4f} N, a {SM_A:.4f} m/s^2")
    print(f"S14 book: angle {BOOK_T:.4f} deg, F_g sin {BOOK_FG * sind(BOOK_T):.4f} N, "
          f"F_g cos {BOOK_FG * cosd(BOOK_T):.4f} N")
    print(f"slip: mu_s {SLIP_MU}, angle {SLIP_T:.4f} deg, h on 1.0 m {SLIP_H:.4f} m, "
          f"check tan {tand(SLIP_T):.4f}")
