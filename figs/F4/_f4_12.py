"""Shared numbers of F4, Chapter 12: Cartesian tensors.

The phone (opening, section 3): a uniform box of 171 g, 147.6 mm by 71.6 mm by 7.8 mm, on two threads d = 6.0 cm
apart and l = 50 cm long. Its principal moments about its centre are I1 = 7.39e-5 (long edge), I2 = 3.11e-4 (short
edge) and I3 = 3.84e-4 kg m^2 (normal of the face). The period of a twist on the threads is
T = (4 pi/d) sqrt(I l/(m g)): 0.98 s, 2.02 s and 2.24 s about the three edges, 1.25 s about the diagonal of the face,
which is 25.9 degrees from the long edge, with the moment 1.19e-4 kg m^2.
period(I, m)   that period in seconds.
moment(deg)    the moment of the phone about the line in its face at deg from the long edge, n_i I_ij n_j.

The cube (opening): beech, 680 kg/m^3, 5.0 cm on a side, 0.085 kg, I = m a^2/6 = 3.54e-5 kg m^2 about every line,
and the period 0.965 s.

The Earth (section 1): Omega = 7.292e-5 rad/s, R = 6371 km, Hanoi at 21.0 degrees north moves east at 434 m/s.

The wind (section 2): 10.0 m/s from the north, v = (0, -10.0) in east and north, the runway axes turned by 60
degrees, v' = (-8.66, -5.00); the air has rho = 1.20 kg/m^3, so Pi_22 = 120 Pa and in the runway axes
Pi' = ((90.0, 52.0), (52.0, 30.0)) Pa.

The dumbbell (section 3): two balls of 0.50 kg on a rod 0.40 m long at 30 degrees to the axle, omega = 10 rad/s,
L = (-0.173, 0, 0.100) kg m^2/s, of size 0.200 at 60 degrees from the axle.

The stresses (section 4): the can carries 41.25 MPa along its axis and 82.5 MPa round it; on axes turned by 30
degrees, 51.6, 72.2 and the shear 17.9 MPa. The bolt carries 400 MPa along its axis and the shear 150 MPa; Mohr's
circle has its centre at 200 MPa and the radius 250 MPa, the principal stresses 450 and -50 MPa at 18.4 degrees.
turn(s11, s22, s12, deg)  the stress table in axes turned by deg, as (s11', s22', s12').
mohr(s11, s22, s12, deg)  the normal stress and the shear on a cut whose normal is deg from x1, eq:tns-mohr.

The media (section 5): quartz conducts 10.4 W/(m K) along its axis and 6.21 across it, so the lines of equal
temperature round a hot wire are ellipses sqrt(10.4/6.21) = 1.29 times longer along the axis. Where the slope -grad T
is at 45 degrees to the axis the point of the ellipse is at 30.8 degrees, and the flow runs along the radius, 14.2
degrees off the slope. Calcite at 589.3 nm has n_o = 1.65834, n_e = 1.48613, eps_perp = 2.7501, eps_par = 2.2086;
for k at 45 degrees to the axis, E is 38.77 degrees from the axis and the walk-off is 6.23 degrees.

The lab (section 7): the periods of the phone are 0.983 s (long edge), 2.017 s (short edge), 2.239 s (flat) and
1.248 s (diagonal); the gyroscope sees omega_x/omega_y = tan 25.9 = 0.485 when the phone hangs from a corner.

Drawing: P3(x, y, z) is the oblique view used for the sketches of bodies in space (x to the right, z up, y into the
page drawn at 30 degrees and half length). box3(c, centre, size) draws a box in that view with its three visible
faces tinted. threads(c, tops, h) hangs a body from a ceiling on two threads h long. outline(w, h, r, deg, centre)
is a rectangle with round corners turned by deg; phone(c, w, h, deg, centre) draws the phone with its screen.
hung(c, side, up) draws the phone, in units of 10 cm, hanging from its top corner on the side +1 (+x) or -1 (-x) by a
straw 7 cm long, with the threads 3.0 cm each side going up by `up`, the upright line through the corner (dashed),
and the axes x and y of the gyroscope; it gives back the centre of the phone. tilt(c, centre, side, text) marks the
angle between y and the upright line.
"""

import math

import numpy as np

from phb.figlib import style, tint
from phb.figlib import physics as ph

G0 = 9.81

# the phone and its threads
PM, PA, PB, PC = 0.171, 0.1476, 0.0716, 0.0078
PI1 = PM * (PB ** 2 + PC ** 2) / 12
PI2 = PM * (PA ** 2 + PC ** 2) / 12
PI3 = PM * (PA ** 2 + PB ** 2) / 12
TD, TL = 0.060, 0.50
DIAG = math.degrees(math.atan2(PB, PA))


def period(i, m=PM):
    return 4 * math.pi / TD * math.sqrt(i * TL / (m * G0))


def moment(deg):
    t = math.radians(deg)
    return PI1 * math.cos(t) ** 2 + PI2 * math.sin(t) ** 2


# the cube
CRHO, CA = 680.0, 0.050
CM = CRHO * CA ** 3
CI = CM * CA ** 2 / 6

# the Earth
OMEGA, RE, LAT = 7.292e-5, 6.371e6, 21.0
VEAST = OMEGA * RE * math.cos(math.radians(LAT))

# the wind
WIND, PHI, RHO = 10.0, 60.0, 1.20
V = np.array([0.0, -WIND])


def rot(deg):
    t = math.radians(deg)
    return np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])


VP = rot(PHI) @ V
PIF = RHO * np.outer(V, V)
PIP = rot(PHI) @ PIF @ rot(PHI).T

# the dumbbell
DM, DL, DANG, DW = 0.50, 0.40, 30.0, 10.0
_s, _c = math.sin(math.radians(DANG)), math.cos(math.radians(DANG))
DI = 2 * DM * (DL / 2) ** 2 * np.array([[1 - _s * _s, 0, -_s * _c], [0, 1, 0], [-_s * _c, 0, 1 - _c * _c]])
DLV = DI @ np.array([0, 0, DW])

# the stresses
CAN = (41.25, 82.5, 0.0)
BOLT = (400.0, 0.0, 150.0)


def turn(s11, s22, s12, deg):
    r = rot(deg)
    s = r @ np.array([[s11, s12], [s12, s22]]) @ r.T
    return float(s[0, 0]), float(s[1, 1]), float(s[0, 1])


def mohr(s11, s22, s12, deg):
    t = math.radians(2 * deg)
    c, d = (s11 + s22) / 2, (s11 - s22) / 2
    return c + d * math.cos(t) + s12 * math.sin(t), -d * math.sin(t) + s12 * math.cos(t)


assert [round(1e5 * PI1, 2), round(1e4 * PI2, 2), round(1e4 * PI3, 2)] == [7.39, 3.11, 3.84]
assert [round(period(i), 2) for i in (PI1, PI2, PI3, moment(DIAG))] == [0.98, 2.02, 2.24, 1.25]
assert round(DIAG, 1) == 25.9 and round(1e4 * moment(DIAG), 2) == 1.19
assert round(CM, 3) == 0.085 and round(1e5 * CI, 2) == 3.54 and round(period(CI, CM), 3) == 0.965
assert round(VEAST) == 434
assert [round(x, 2) for x in VP] == [-8.66, -5.00]
assert [round(x, 1) for x in (PIP[0, 0], PIP[0, 1], PIP[1, 1])] == [90.0, 52.0, 30.0]
assert [round(x, 3) for x in DLV] == [-0.173, 0.0, 0.100] and round(float(np.linalg.norm(DLV)), 3) == 0.200
assert [round(x, 1) for x in turn(*CAN, 30)] == [51.6, 72.2, 17.9]
assert [round(x, 1) for x in mohr(*BOLT, 0)] == [400.0, 150.0]

# the media
KPAR, KPER = 10.4, 6.21
WAXR = math.sqrt(KPAR / KPER)
WAXPT = math.degrees(math.atan(math.tan(math.radians(45.0)) * KPER / KPAR))
NO, NE = 1.65834, 1.48613
EPER, EPAR = NO ** 2, NE ** 2
EANG = math.degrees(math.atan(EPAR / EPER))
WALK = 45.0 - EANG

assert round(WAXR, 2) == 1.29 and round(WAXPT, 1) == 30.8 and round(45.0 - WAXPT, 1) == 14.2
assert round(EPER, 4) == 2.7501 and round(EPAR, 4) == 2.2086 and round(EANG, 2) == 38.77 and round(WALK, 2) == 6.23

# the lab
TP1, TP2, TP3, TPD = (period(i) for i in (PI1, PI2, PI3, moment(DIAG)))
assert [round(t, 3) for t in (TP1, TP2, TP3, TPD)] == [0.983, 2.017, 2.239, 1.248]
assert round(math.tan(math.radians(DIAG)), 3) == 0.485


# drawing
def P3(x, y=0.0, z=None):
    if z is None:
        x, y, z = x
    return np.array([x + 0.5 * y * math.cos(math.radians(30)), z + 0.5 * y * math.sin(math.radians(30))])


def box3(c, centre, size, k=(0.85, 0.7, 0.6), color="ink"):
    """A box of the size (sx, sy, sz) about centre in the view P3: the front, the top and the right side."""
    x, y, z = centre
    sx, sy, sz = size[0] / 2, size[1] / 2, size[2] / 2
    front = [(x - sx, y - sy, z - sz), (x + sx, y - sy, z - sz), (x + sx, y - sy, z + sz), (x - sx, y - sy, z + sz)]
    top = [(x - sx, y - sy, z + sz), (x + sx, y - sy, z + sz), (x + sx, y + sy, z + sz), (x - sx, y + sy, z + sz)]
    side = [(x + sx, y - sy, z - sz), (x + sx, y + sy, z - sz), (x + sx, y + sy, z + sz), (x + sx, y - sy, z + sz)]
    for face, kk in zip((front, top, side), k, strict=True):
        c.path([P3(p) for p in face], color=color, width=style.CTRL, closed=True, fill=tint("ink", kk))


def threads(c, tops, h, w=0.5):
    """Two threads going up by h from the points tops to a ceiling."""
    for p in tops:
        c.path([p, (p[0], p[1] + h)], color="ink", width=style.CONSTR)
    xs = [p[0] for p in tops]
    ph.ceiling(c, min(xs) - w, max(xs) + w, tops[0][1] + h)


def outline(w, h, r, deg=0.0, centre=(0.0, 0.0)):
    pts = []
    for cx, cy, a0 in ((w / 2 - r, -h / 2 + r, -90), (w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90),
                       (-w / 2 + r, -h / 2 + r, 180)):
        for t in np.radians(np.linspace(a0, a0 + 90, 7)):
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    t = math.radians(deg)
    m = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    return [tuple(m @ np.array(p) + np.array(centre)) for p in pts]


def phone(c, w, h, deg=0.0, centre=(0.0, 0.0)):
    c.path(outline(w, h, 0.09, deg, centre), color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.75))
    c.path(outline(w - 0.08, h - 0.08, 0.06, deg, centre), color="ink", width=style.CONSTR, closed=True,
           fill=tint("ink", 0.92))


def hung(c, side, up):
    """The phone (units of 10 cm) hanging from its top corner on the side `side` (+1 or -1) by a straw 7 cm long
    across the corner, the threads 3.0 cm each side going up by `up` to a ceiling. The corner is at (0, 0) and the
    centre straight below it. Gives back the centre."""
    deg = side * DIAG
    r = 5 * math.hypot(PA, PB)
    centre = np.array([0.0, -r])
    phone(c, 10 * PB, 10 * PA, deg, centre)
    c.path([(-0.35, 0), (0.35, 0)], color="ink", width=style.CURVE)
    threads(c, [(-0.3, 0.0), (0.3, 0.0)], up, w=0.15)
    c.path([(0, 0.0), (0, -2 * r - 0.15)], color="muted", width=style.CONSTR, dash="dashed")
    t = math.radians(deg)
    ex, ey = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
    for e, name, turn in ((ex, "x", side * 90), (ey, "y", 0)):
        c.arrow(centre, centre + 0.26 * e, color="ink", width=style.VECTOR)
        c.label(centre + 0.26 * e, name, pos=math.degrees(math.atan2(e[1], e[0])) + turn, gap=2)
    return centre


def tilt(c, centre, side, text):
    """The angle between the axis y of the hung phone and the upright line, marked below its centre: the axis y is
    carried on down as a thin line, the arc joins it to the dashed upright, and `text` sits at the end of the arc,
    on the far side of that line, toward the long edge."""
    t = math.radians(side * DIAG)
    down = np.array([math.sin(t), -math.cos(t)])
    c.path([centre, centre + 0.5 * down], color="ink", width=style.CONSTR)
    a0, a1 = sorted((-90.0, -90.0 + side * DIAG))
    c.arc(centre, 0.3, a0, a1, color="ink", width=style.CTRL)
    c.label(centre + 0.3 * down, text, pos="right" if side > 0 else "left", size="small", gap=2)
