"""S14, Chapter 10, the opening and sections 1 to 3 (part W1): the numbers and the drawing helpers shared by the
figures s14-10-... of index.md, sec:frc-friction, sec:frc-slope-parts and sec:frc-on-a-slope. Run this file to print
every number that the text gives. g is \\const{g}, 9.81 m/s^2. All bodies and slopes are made-up cases; the
coefficients of friction are those of Table 6.1 of OpenStax University Physics 1, Section 6.2 [@ling2016].

BOX (ex:frc-box-start, fig:frc-push-box, fig:frc-friction-graph): a box of 10 kg on a level floor, mu_s = 0.5 and
mu_k = 0.4. F_N = 98.1 N; the limit of static friction mu_s F_N = 49.05 N; kinetic friction mu_k F_N = 39.24 N. A push
of 30 N leaves the box at rest with a friction of 30 N. A push held at 49.05 N after the slip gives a net force of
9.81 N and a = 0.981 m/s^2.
BOOK (ex:frc-book-parts, ex:frc-book-rest, fig:frc-similar, fig:frc-rest-fbd): a book of 2.0 kg on a board with
L = 1.0 m, h = 0.60 m and d = 0.80 m (Pythagoras). F_g = 19.62 N, F_par = F_g h / L = 11.772 N, F_perp = F_g d / L =
15.696 N; 11.772^2 + 15.696^2 = 384.94 = 19.62^2. At rest the friction is 11.772 N up the slope and F_N = 15.696 N;
the least mu_s that holds the book is 11.772 / 15.696 = 0.75 = h / d.
SLIP (fig:frc-slip): the same book (2.0 kg) on a board of L = 1.0 m with mu_s = 0.5, the top raised slowly. The needed
friction F_g h / L meets the limit mu_s F_g d / L at h = 0.4472 m, d = 0.8944 m, h / d = 0.5.
TILTS (fig:frc-slope-tilts): h / L = 0.35, 0.6 and 0.9, d / L = 0.9367, 0.8 and 0.4359.
OPENING (fig:frc-opening, fig:frc-predict): a book with mu_s = 0.5 on a board of L = 1.0 at h / d = 0.25 and 0.40 (at
rest) and 0.75 (it slides); the predict board at h / d = 0.30.
PARCEL (ex:frc-slide-down, fig:frc-slide-down): a parcel of 4.0 kg on a ramp L = 2.5 m, h = 1.5 m, d = 2.0 m,
mu_k = 0.30. a = g (h / L - mu_k d / L) = 9.81 x 0.36 = 3.5316 m/s^2; the forces 23.544 N down and 9.4176 N of
friction up the slope; the mass cancels.
CRATE (ex:frc-push-up, fig:frc-push-up): a crate of 30 kg pushed up a ramp L = 2.6 m, h = 1.0 m, d = 2.4 m at a steady
speed, mu_k = 0.40, the push along the slope. F_g = 294.3 N, F_par = 113.1923 N, F_perp = 271.6615 N, kinetic friction
108.6646 N, push 221.857 N. With no friction the push would be 113.19 N.
"""

import math

import numpy as np

from _s14_09a import HAND

from phb.figlib import style
from phb.figlib import physics as ph

G = 9.81

# BOX
BOX_M, BOX_MUS, BOX_MUK = 10.0, 0.5, 0.4
BOX_FN = BOX_M * G
BOX_LIM = BOX_MUS * BOX_FN
BOX_KIN = BOX_MUK * BOX_FN
BOX_PUSH = 30.0
BOX_NET = BOX_LIM - BOX_KIN
BOX_A = BOX_NET / BOX_M
assert abs(BOX_FN - 98.1) < 1e-9 and abs(BOX_LIM - 49.05) < 1e-9 and abs(BOX_KIN - 39.24) < 1e-9
assert abs(BOX_NET - 9.81) < 1e-9 and abs(BOX_A - 0.981) < 1e-9

# BOOK
BOOK_M, BOOK_L, BOOK_H = 2.0, 1.0, 0.60
BOOK_D = math.sqrt(BOOK_L ** 2 - BOOK_H ** 2)
BOOK_FG = BOOK_M * G
BOOK_PAR = BOOK_FG * BOOK_H / BOOK_L
BOOK_PERP = BOOK_FG * BOOK_D / BOOK_L
BOOK_MU = BOOK_PAR / BOOK_PERP
assert abs(BOOK_D - 0.8) < 1e-12 and abs(BOOK_FG - 19.62) < 1e-9
assert abs(BOOK_PAR - 11.772) < 1e-9 and abs(BOOK_PERP - 15.696) < 1e-9 and abs(BOOK_MU - 0.75) < 1e-12
assert abs(BOOK_PAR ** 2 + BOOK_PERP ** 2 - BOOK_FG ** 2) < 1e-9

# SLIP
SLIP_MUS = 0.5
SLIP_H = BOOK_L * SLIP_MUS / math.sqrt(1 + SLIP_MUS ** 2)
SLIP_D = math.sqrt(BOOK_L ** 2 - SLIP_H ** 2)
assert abs(SLIP_H / SLIP_D - SLIP_MUS) < 1e-12


def needed(h, fg=BOOK_FG, L=BOOK_L):
    """The friction that holds a body at rest on a slope of height h and length L: F_par = F_g h / L."""
    return fg * h / L


def limit(h, mu=SLIP_MUS, fg=BOOK_FG, L=BOOK_L):
    """The limit of static friction mu_s F_perp = mu_s F_g d / L on a slope of height h and length L."""
    return mu * fg * math.sqrt(max(L * L - h * h, 0.0)) / L


assert abs(needed(SLIP_H) - limit(SLIP_H)) < 1e-12

# TILTS
TILTS = (0.35, 0.6, 0.9)
TILT_D = tuple(math.sqrt(1 - t * t) for t in TILTS)

# OPENING: the tilts as h / d, and the height of a board of length 1 at each
OPEN_HD = (0.25, 0.40, 0.75)
PREDICT_HD = 0.30
assert OPEN_HD[1] < SLIP_MUS < OPEN_HD[2] and PREDICT_HD < SLIP_MUS


def height(hd, L=1.0):
    """The height h of a slope of length L with the ratio h / d."""
    return L * hd / math.sqrt(1 + hd * hd)


# PARCEL
PAR_M, PAR_L, PAR_H, PAR_D, PAR_MUK = 4.0, 2.5, 1.5, 2.0, 0.30
assert abs(PAR_H ** 2 + PAR_D ** 2 - PAR_L ** 2) < 1e-12
PAR_FG = PAR_M * G
PAR_DOWN = PAR_FG * PAR_H / PAR_L
PAR_FN = PAR_FG * PAR_D / PAR_L
PAR_FK = PAR_MUK * PAR_FN
PAR_A = (PAR_DOWN - PAR_FK) / PAR_M
assert abs(PAR_A - G * (PAR_H / PAR_L - PAR_MUK * PAR_D / PAR_L)) < 1e-12 and abs(PAR_A - 3.5316) < 1e-9

# CRATE
CR_M, CR_L, CR_H, CR_D, CR_MUK = 30.0, 2.6, 1.0, 2.4, 0.40
assert abs(CR_H ** 2 + CR_D ** 2 - CR_L ** 2) < 1e-12
CR_FG = CR_M * G
CR_PAR = CR_FG * CR_H / CR_L
CR_PERP = CR_FG * CR_D / CR_L
CR_FK = CR_MUK * CR_PERP
CR_PUSH = CR_PAR + CR_FK
assert abs(CR_PUSH - 221.857) < 1e-3

# SCALE: a person of 70 kg on a bathroom scale on a slope that rises 7 m over 25 m of its length; the scale reads
# F_perp / g = m d / L in kilograms
SC_M, SC_L, SC_H = 70.0, 25.0, 7.0
SC_D = math.sqrt(SC_L ** 2 - SC_H ** 2)
SC_READ = SC_M * SC_D / SC_L
assert abs(SC_D - 24.0) < 1e-12 and abs(SC_READ - 67.2) < 1e-9

# COEFFICIENTS (ling2016, Table 6.1): surfaces, mu_s, mu_k
COEFFS = (("rubber on dry concrete", 1.0, 0.7), ("shoes on wood", 0.9, 0.7), ("steel on steel, dry", 0.6, 0.3),
          ("wood on wood", 0.5, 0.3), ("shoes on ice", 0.1, 0.05), ("steel on ice", 0.04, 0.02),
          ("Teflon on steel", 0.04, 0.04))


# ------------------------------------------------------------------------------------------------ drawing helpers
def slope(foot, L, h):
    """A Slope (no drawing) with its foot at `foot`, length L and height h, rising to the right."""
    return ph.Slope(np.asarray(foot, float), math.degrees(math.atan2(h, math.sqrt(L * L - h * h))), L, 1)


def board(c, x0, L, h, thick=0.035, prop=True, ground=(0.15, 0.15), prop_at=0.1):
    """A thin board of length L whose lower end rests on the floor at x0 and whose top surface rises by about h,
    held up by a block (prop=True) whose middle is prop_at below its top, along the board. The floor runs from
    ground[0] before x0 to ground[1] past the board. Gives back the Slope of its top surface."""
    s0 = slope((x0, 0.0), L, h)
    n, u = s0.n, s0.u
    a = np.array([x0, 0.0])
    pts = [a, a + L * u, a + L * u + thick * n, a + thick * n]
    c.path([tuple(p) for p in pts], color="ink", width=style.VECTOR, closed=True, fill="muted!35")
    xt = (a + (L - prop_at) * u)[0]
    k = u[1] / u[0]
    if prop:
        xl, xr = xt - 0.05, xt + 0.05
        c.path([(xl, 0.0), (xr, 0.0), (xr, (xr - x0) * k), (xl, (xl - x0) * k)], color="ink", width=style.CTRL,
               closed=True, fill="muted!12")
    ph.ground(c, x0 - ground[0], (a + L * u)[0] + ground[1], 0.0)
    return ph.Slope(a + thick * n, s0.angle, L, 1)


def ramp(c, x0, L, h, ground=(0.15, 0.15)):
    """A ramp: a solid wedge with its foot at (x0, 0), length L along the slope and height h, rising to the right,
    with the floor under it. Gives back its Slope."""
    s = slope((x0, 0.0), L, h)
    d = math.sqrt(L * L - h * h)
    c.path([(x0, 0.0), (x0 + d, 0.0), (x0 + d, h)], color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    ph.ground(c, x0 - ground[0], x0 + d + ground[1], 0.0)
    return s


def book_on(c, s, at, w=0.34, h=0.08):
    """A closed book lying on the slope s with the middle of its base `at` along it: a cover with a darker spine at
    its lower end. Gives back its Body."""
    b = ph.Body(s.at(at, h / 2), w, h, s.tilt)
    c.path([tuple(p) for p in b.outline()], color="ink", width=style.CTRL, closed=True, fill="muted!20")
    sp = [b.corner("bottom left"), b.corner("bottom left") + 0.045 * b.u, b.corner("top left") + 0.045 * b.u,
          b.corner("top left")]
    c.path([tuple(p) for p in sp], color="ink", width=style.CTRL, closed=True, fill="muted!50")
    return b


def slide_marks(c, b, n=3, length=0.14, gap=0.03):
    """Short muted lines behind the upper end of the body b on a slope: the sign that it slides down."""
    for k in range(n):
        y = (k - (n - 1) / 2) * b.h * 0.3
        p = b.at(b.w / 2 + gap, y)
        c.path([tuple(p), tuple(p + length * b.u)], color="muted", width=style.CTRL)


def slope_forces(c, b, s, k, fg, fn, ff, ff_up=True, names=None, gap=0.03):
    """The forces on a body b on the slope s, to the scale k (units of the drawing for each newton): the weight fg
    from the centre, the normal force fn from the middle of the contact face along the normal, and the friction ff
    along the face from its upper corner (ff_up=True, friction up the slope) or its lower corner, just off the
    surface. names: three pairs (word, pos) for the weight, the normal force and the friction, or None. Gives back
    the three tips."""
    u, n = s.u, s.n
    tw = ph.force(c, b.center, (0.0, -k * fg), kind="weight")
    tn = ph.force(c, b.side("bottom"), k * fn * n, kind="normal")
    if ff_up:
        tf = ph.force(c, b.corner("bottom right") + gap * n, k * ff * u, kind="friction")
    else:
        tf = ph.force(c, b.corner("bottom left") + gap * n, -k * ff * u, kind="friction")
    if names:
        for tip, (word, pos), col in zip((tw, tn, tf), names, ("series1", "series3", "series2")):
            if word:
                c.text(tuple(tip), word, pos=pos, gap=3, color=col)
    return tw, tn, tf


def hand_along(c, p, s, size=0.5):
    """An open hand pressed flat on the lower face of a body on the slope s, with the middle of its palm at p,
    fingers up and the forearm off below: the hand of _s14_09a turned "right", then tilted with the slope, so that
    it pushes up the slope."""
    t = math.radians(s.tilt)
    ct, st = math.cos(t), math.sin(t)
    pts = []
    for u, v in HAND:
        x, y = min(v, 0.0), u            # the palm on a wall to the right: (u, v) -> (v, u) with v <= 0
        pts.append((p[0] + size * (ct * x - st * y), p[1] + size * (st * x + ct * y)))
    c.path(pts, color="ink", width=style.CTRL, fill="muted!15", smooth=True)


if __name__ == "__main__":
    print(f"box: F_N {BOX_FN:.4f} N, limit {BOX_LIM:.4f} N, kinetic {BOX_KIN:.4f} N, push {BOX_PUSH} N -> friction "
          f"{BOX_PUSH} N; net after slip {BOX_NET:.4f} N, a {BOX_A:.4f} m/s^2")
    print(f"book: d {BOOK_D:.4f} m, F_g {BOOK_FG:.4f} N, F_par {BOOK_PAR:.4f} N, F_perp {BOOK_PERP:.4f} N, "
          f"sum of squares {BOOK_PAR ** 2 + BOOK_PERP ** 2:.4f} = {BOOK_FG ** 2:.4f}; mu needed {BOOK_MU:.4f}")
    print(f"slip: mu_s {SLIP_MUS}, h {SLIP_H:.4f} m, d {SLIP_D:.4f} m, h/d {SLIP_H / SLIP_D:.4f}; "
          f"needed = limit = {needed(SLIP_H):.4f} N")
    print("tilts: h/L", TILTS, "d/L", tuple(round(x, 4) for x in TILT_D))
    print("opening: h/d", OPEN_HD, "h", tuple(round(height(x), 4) for x in OPEN_HD), "predict h",
          round(height(PREDICT_HD), 4))
    print(f"parcel: F_g {PAR_FG:.4f} N, down {PAR_DOWN:.4f} N, F_N {PAR_FN:.4f} N, friction {PAR_FK:.4f} N, "
          f"a {PAR_A:.4f} m/s^2 = g x {PAR_A / G:.4f}")
    print(f"crate: F_g {CR_FG:.4f} N, F_par {CR_PAR:.4f} N, F_perp {CR_PERP:.4f} N, friction {CR_FK:.4f} N, "
          f"push {CR_PUSH:.4f} N, push/F_g {CR_PUSH / CR_FG:.4f}")
    print(f"scale: d {SC_D:.4f} m, d/L {SC_D / SC_L:.4f}, reading {SC_READ:.4f} kg; "
          f"the parcel starts by itself if mu_s < h/d = {PAR_H / PAR_D:.4f}; no friction: a = g h / L = "
          f"{G * PAR_H / PAR_L:.4f} m/s^2")
