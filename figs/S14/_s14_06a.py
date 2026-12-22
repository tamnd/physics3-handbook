"""S14, Chapter 6, sections 1 to 3 (part W1): the numbers and the drawing helpers shared by the figures s14-06-... of
the opening and of sec:fst-force, sec:fst-inertia and sec:fst-frames. All the numbers are made up for the text; none
of them is a measurement, except the radius of the Earth (constants.yaml, R_E) and the length of a turn of the Earth.

APPLE: a small apple of 0.100 kg needs about 0.981 N, so about 1 N, to hold it up (with g = 9.81 m/s^2).
ONE_LINE: two pushes on a box on one line: 30 N and 20 N the same way give 50 N; 30 N and 20 N opposite give 10 N;
30 N and 30 N opposite give 0 (balanced).
SLED: ex:fst-sled, three pulls on a sled on ice, +60 N, +45 N and -80 N: the net force is +25 N.
RING: three spring scales pull a ring at equal angles (120 degrees apart), each with 2.0 N: head to tail the three
arrows close an equilateral triangle, so the vector sum is zero, while the sizes add to 6.0 N.
RIGHT: ex:fst-right-angle, 30 N east and 40 N north: 50 N, 4 north for 3 east, 53.13 degrees from east.
NET: the moving figure fst-net-force, a box shown at equal times. Speeds in squares for each step: 2 at the start, and
an acceleration of 0, +0.5 and -0.5 squares for each step squared.
PUCK: the same puck slides off at 2.0 m/s on sand, carpet and ice, and slows at 6.0, 3.0 and 0.50 m/s^2: it stops
after v^2/(2a) = 0.333, 0.667 and 4.00 m.
BUS: ex:fst-cart-bus. A bus at 12 m/s brakes at 3.0 m/s^2 (it stops in 4.0 s, over 24 m). A toy cart with light,
free wheels rolls on its floor with no force along the road and keeps 12 m/s. At t = 0.50 s and 1.0 s the bus has
moved 5.625 m and 10.5 m, the cart 6.0 m and 12 m: the cart is 0.375 m and 1.5 m ahead of its place in the bus. From the middle of a bus 12 m long, 6.0 m from
the front wall, it reaches the wall when 1.5 t^2 = 6, at t = 2.0 s.
EARTH: a point on the equator, radius R_E = 6.3781e6 m, turns once in 86164 s (a sidereal day): 465.1 m/s. In a
quarter turn the velocity turns by a right angle, so it changes by sqrt(2) v = 657.7 m/s in 21541 s: a mean
acceleration of 0.0305 m/s^2 (the steady value v^2/R is 0.0339 m/s^2, 0.35 % of g). The orbit around the Sun (1 au, a
year of 365.25 d) by the same quarter turn: 0.0053 m/s^2 (steady value 0.0059 m/s^2).
"""

import math

import numpy as np

from _s14_02a import open_arrow  # noqa: F401  (re-exported for the figures of the chapter)

from phb.figlib import style

G = 9.81

# ------------------------------------------------------------------------------------------------ section 1
APPLE_M = 0.100
assert f"{APPLE_M * G:.3f}" == "0.981" and round(APPLE_M * G) == 1

ONE_LINE = [((30, 20), 50), ((30, -20), 10), ((30, -30), 0)]
assert all(a + b == s for (a, b), s in ONE_LINE)

SLED = (60, 45, -80)
SLED_NET = sum(SLED)
assert SLED_NET == 25 and SLED[0] + SLED[1] == 105

RING_F = 2.0
RING_DIRS = [90.0, 210.0, 330.0]
_ring = sum(RING_F * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for a in RING_DIRS)
assert np.hypot(*_ring) < 1e-12 and 3 * RING_F == 6.0

RIGHT_E, RIGHT_N = 30.0, 40.0
RIGHT_NET = math.hypot(RIGHT_E, RIGHT_N)
RIGHT_ANGLE = math.degrees(math.atan2(RIGHT_N, RIGHT_E))
assert RIGHT_NET == 50.0 and round(RIGHT_ANGLE) == 53 and RIGHT_E + RIGHT_N == 70.0

NET_V0, NET_STEPS = 2.0, 4
NET_A = {"zero": 0.0, "forward": 0.5, "back": -0.5}


def net_x(a, n):
    """The place (squares) of the box after n equal steps of time, from x = 0 at a speed NET_V0 and an acceleration a."""
    return NET_V0 * n + 0.5 * a * n * n


def net_v(a, n):
    return NET_V0 + a * n


assert [net_x(NET_A["back"], n) for n in range(NET_STEPS)] == [0.0, 1.75, 3.0, 3.75]
assert [net_x(NET_A["forward"], n) for n in range(NET_STEPS)] == [0.0, 2.25, 5.0, 8.25]

# ------------------------------------------------------------------------------------------------ section 2
PUCK_V = 2.0
PUCK_SURF = [("sand", 6.0), ("carpet", 3.0), ("ice", 0.50)]
PUCK_D = {name: PUCK_V ** 2 / (2 * a) for name, a in PUCK_SURF}
assert f"{PUCK_D['sand']:.2f} {PUCK_D['carpet']:.2f} {PUCK_D['ice']:.1f}" == "0.33 0.67 4.0"

# ------------------------------------------------------------------------------------------------ section 3
BUS_V, BUS_A, BUS_L = 12.0, 3.0, 12.0
BUS_TS = [0.0, 0.5, 1.0]


def bus_x(t):
    """The place (m) of the rear of the bus at the time t after the brakes go on (t at most 4.0 s)."""
    return BUS_V * t - 0.5 * BUS_A * t * t


def cart_x(t):
    """The place (m) of the cart on the road, from the rear of the bus at t = 0, where it starts in the middle."""
    return BUS_L / 2 + BUS_V * t


assert BUS_V / BUS_A == 4.0 and BUS_V ** 2 / (2 * BUS_A) == 24.0
assert [bus_x(t) for t in BUS_TS] == [0.0, 5.625, 10.5] and [BUS_V - BUS_A * t for t in BUS_TS] == [12.0, 10.5, 9.0]
assert [cart_x(t) - bus_x(t) - BUS_L / 2 for t in BUS_TS] == [0.0, 0.375, 1.5]
assert math.sqrt(BUS_L / 2 / (0.5 * BUS_A)) == 2.0

R_E, T_SID = 6.3781e6, 86164.0
EARTH_S = 2 * math.pi * R_E
EARTH_V = EARTH_S / T_SID
EARTH_DV = math.sqrt(2) * EARTH_V
EARTH_A = EARTH_DV / (T_SID / 4)
assert f"{EARTH_S:.3g} {EARTH_V:.0f} {EARTH_DV:.0f} {T_SID / 4:.0f} {EARTH_A:.3f}" == "4.01e+07 465 658 21541 0.031"
assert f"{EARTH_V ** 2 / R_E:.4f} {100 * EARTH_V ** 2 / R_E / G:.2f}" == "0.0339 0.35"
AU, YEAR = 149597870700.0, 365.25 * 86400
ORBIT_V = 2 * math.pi * AU / YEAR
ORBIT_A = math.sqrt(2) * ORBIT_V / (YEAR / 4)
assert f"{ORBIT_A:.4f} {ORBIT_V ** 2 / AU:.4f}" == "0.0053 0.0059"
assert round(BUS_A / EARTH_A) == 98 and round(G / EARTH_A) == 321

# The bars of fig:fst-frame-sizes: the steady values, in m/s^2, as the text gives them (about 0.03 and 0.005).
SIZES = [("the turn of the Earth", 0.03), ("the orbit of the Earth", 0.005), ("a bus that brakes", BUS_A),
         ("free fall", G)]


# ------------------------------------------------------------------------------------------------ drawing helpers
def bus(c, x0, y0, L=4.0, H=1.5, r=0.2, fill="muted!30", windows=True):
    """A bus seen from the side, facing right, with its rear lower corner over (x0, y0) on the road: a body L long and
    H high on two wheels of radius r. With windows=False the inside is cut open (white) so that passengers show.
    Gives back the height of the floor inside."""
    b = y0 + r
    body = [(x0, b), (x0 + L, b), (x0 + L, b + 0.55 * H), (x0 + L - 0.12 * H, b + H), (x0, b + H)]
    c.path(body, color="ink", width=style.VECTOR, closed=True, fill=fill)
    floor = b + 0.22 * H
    if windows:
        n = 5
        w = (L - 0.35 * H) / n
        for k in range(n):
            xa = x0 + 0.1 * H + k * w
            c.path([(xa, b + 0.55 * H), (xa + 0.8 * w, b + 0.55 * H), (xa + 0.8 * w, b + 0.88 * H),
                    (xa, b + 0.88 * H)], color="ink", width=style.CTRL, closed=True, fill="white")
    else:
        c.path([(x0 + 0.08 * L, floor), (x0 + L - 0.16 * H, floor), (x0 + L - 0.16 * H, b + 0.92 * H),
                (x0 + 0.08 * L, b + 0.92 * H)], color="ink", width=style.CTRL, closed=True, fill="white")
    for xx in (x0 + 0.2 * L, x0 + 0.8 * L):
        c.circle((xx, y0 + r), r, color="ink", width=style.VECTOR, fill="ink!70")
        c.circle((xx, y0 + r), 0.4 * r, color="ink", width=style.CTRL, fill="white")
    return floor


def puck(c, x, y, w=0.3, h=0.08, fill="ink!75"):
    """A puck seen from the side, lying on the line y, its middle at x."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], color="ink",
           width=style.CTRL, closed=True, fill=fill)


def floor_strip(c, x0, x1, y, kind, depth=0.12):
    """A floor from x0 to x1 at height y, with a mark of its kind: "ice" (smooth, light), "sand" (dots) or "carpet"
    (short tufts). Plain hatching for any other kind."""
    c.path([(x0, y), (x1, y), (x1, y - depth), (x0, y - depth)], color=None, closed=True,
           fill={"ice": "muted!12", "sand": "muted!20", "carpet": "muted!30"}.get(kind, "white"))
    c.path([(x0, y), (x1, y)], color="ink", width=style.VECTOR)
    n = int((x1 - x0) / 0.08)
    if kind == "sand":
        for k in range(n):
            xx = x0 + 0.04 + k * 0.08
            c.circle((xx, y - (0.035 if k % 2 else 0.075)), 0.012, color=None, fill="ink!60")
    elif kind == "carpet":
        for k in range(n + 1):
            xx = x0 + k * 0.08
            c.path([(xx, y), (xx + 0.02, y + 0.035)], color="ink", width=style.CONSTR)
    elif kind != "ice":
        for k in range(n + 1):
            xx = x0 + k * 0.08
            c.path([(xx, y), (xx - 0.06, y - depth)], color="muted", width=style.CONSTR)


def glass(c, x, y0, w=0.5, h=0.7):
    """A drinking glass seen from the side, open at the top, its foot on the line y0 and its middle at x."""
    c.path([(x - w / 2, y0 + h), (x - 0.4 * w, y0), (x + 0.4 * w, y0), (x + w / 2, y0 + h)], color="ink",
           width=style.VECTOR, fill="accent!6")


def coin(c, x, y, w=0.18, t=0.04, fill="muted!60"):
    """A coin seen from the side, lying flat with its lower face on the line y and its middle at x."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + t), (x - w / 2, y + t)], color="ink", width=style.CTRL,
           closed=True, fill=fill)


def card(c, x0, x1, y, t=0.025, angle=0.0):
    """A playing card seen from the side, from x0 to x1, its lower face at y, turned by `angle` degrees about x0."""
    a = math.radians(angle)
    u, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    p0 = np.array([x0, y])
    L = x1 - x0
    pts = [p0, p0 + L * u, p0 + L * u + t * n, p0 + t * n]
    c.path([tuple(q) for q in pts], color="ink", width=style.CTRL, closed=True, fill="white")


def spring_scale(c, p, q, s=0.42, w=0.12):
    """A spring scale on the line from p (the hook on the body) to q (where a hand holds it): a thin line from p, the
    case of the scale (s long, w wide) in the middle, and a line on to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    L = float(np.hypot(*d))
    u = d / L
    n = np.array([-u[1], u[0]])
    a = p + (L - s) / 2 * u
    b = a + s * u
    c.path([tuple(p), tuple(a)], color="ink", width=style.CTRL)
    c.path([tuple(b), tuple(q)], color="ink", width=style.CTRL)
    case = [a + w / 2 * n, b + w / 2 * n, b - w / 2 * n, a - w / 2 * n]
    c.path([tuple(z) for z in case], color="ink", width=style.CTRL, closed=True, fill="muted!25")
    for k in range(1, 6):
        z = a + (k / 6) * s * u
        c.path([tuple(z + 0.2 * w * n), tuple(z - 0.2 * w * n)], color="ink", width=style.CONSTR)


def stick(c, tip, length=1.1, angle=125.0):
    """A hockey stick seen from the side: the blade on the ground ends at `tip` (pointing right), and the shaft goes
    up and back at `angle` degrees."""
    x, y = tip
    heel = (x - 0.28, y)
    c.path([(x, y), heel, (x - 0.28, y + 0.06), (x, y + 0.06)], color="ink", width=style.CTRL, closed=True,
           fill="muted!40")
    a = math.radians(angle)
    top = (heel[0] + length * math.cos(a), heel[1] + length * math.sin(a))
    c.path([(heel[0], heel[1] + 0.03), top], color="ink", width=2.2)
