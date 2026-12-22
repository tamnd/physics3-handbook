"""B1, Chapter 2, fig:jmp-spring-run. One contact of the spring-mass model of a runner, a model and not a
measurement: a point mass of 70 kg on a massless linear spring leg, k = 10 kN/m, rest length L0 = 0.90 m. The runner
touches down at a forward speed of 5 m/s and a downward speed of 0.535 m/s (0.18 sqrt(g L0)); the program finds by
bisection the touch-down angle that makes the contact symmetric, with the lowest point straight above the foot, and
integrates the contact by RK4. The leg is drawn at five instants (touch-down, a quarter, a half and three quarters of
the contact, take-off) at its true length and angle; the curve is the path of the mass, with half of the flight before
and after the contact. The asserts check the numbers that the text prints: the contact time 0.191 s, the peak force
2.52 W, the drop of the mass 0.0455 m, the vertical stiffness 38 kN/m and the touch-down angle."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, M, K, L0, U = 9.81, 70.0, 10000.0, 0.90, 5.0
VY0 = 0.18 * math.sqrt(G * L0)


def stance(th0, h):
    """The contact from touch-down at the angle th0 from the vertical to take-off; the foot is at the origin.
    Gives back a list of (t, x, y, vx, vy)."""
    def d(s):
        x, y, vx, vy = s
        L = math.hypot(x, y)
        f = K * (L0 - L) / (M * L)
        return (vx, vy, f * x, f * y - G)
    s, t = (-L0 * math.sin(th0), L0 * math.cos(th0), U, -VY0), 0.0
    out = [(t, *s)]
    while True:
        k1 = d(s)
        k2 = d(tuple(a + h / 2 * b for a, b in zip(s, k1)))
        k3 = d(tuple(a + h / 2 * b for a, b in zip(s, k2)))
        k4 = d(tuple(a + h * b for a, b in zip(s, k3)))
        s = tuple(a + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4) for a, b1, b2, b3, b4 in zip(s, k1, k2, k3, k4))
        t += h
        out.append((t, *s))
        if math.hypot(s[0], s[1]) >= L0 and t > 1e-3:
            return out


def symmetric():
    """The touch-down angle for which the lowest point of the contact is above the foot (x = 0)."""
    def err(th):
        o = stance(th, 1e-4)
        return min(o, key=lambda p: p[2])[1]
    a, b = 0.05, 0.9
    fa = err(a)
    for _ in range(40):
        m = (a + b) / 2
        fm = err(m)
        a, fa, b = (m, fm, b) if (fm > 0) == (fa > 0) else (a, fa, m)
    return (a + b) / 2


TH0 = symmetric()
PATH = stance(TH0, 2e-5)
TC = PATH[-1][0]


def force(p):
    """The ground force on the mass, (Fx, Fy), along the leg."""
    _, x, y, _, _ = p
    L = math.hypot(x, y)
    f = max(K * (L0 - L), 0.0)
    return f * x / L, f * y / L


FMAX = max(math.hypot(*force(p)) for p in PATH)
LOW = min(PATH, key=lambda p: p[2])
DY = L0 * math.cos(TH0) - LOW[2]
assert abs(TC - 0.191) < 0.001 and abs(FMAX / (M * G) - 2.52) < 0.01, (TC, FMAX / (M * G))
assert abs(DY - 0.0455) < 0.0005 and abs(FMAX / DY - 38000) < 600, (DY, FMAX / DY)
assert abs(math.degrees(TH0) - 30.9) < 0.2 and abs(LOW[1]) < 1e-3, math.degrees(TH0)
TF = 2 * VY0 / G                                  # the flight time between two contacts
assert abs(TF - 0.109) < 0.001
_, XT, YT, VXT, VYT = PATH[-1]
HALF = [TF / 2 * k / 20 for k in range(1, 21)]
BEFORE = [(PATH[0][1] - U * t, PATH[0][2] + VY0 * t - G * t * t / 2) for t in reversed(HALF)]
AFTER = [(XT + VXT * t, YT + VYT * t - G * t * t / 2) for t in HALF]
SNAPS = [min(PATH, key=lambda p: abs(p[0] - f * TC)) for f in (0.0, 0.25, 0.5, 0.75, 1.0)]

ALT = ("A side view of one foot contact of a spring-mass runner. A curve, the path of the body, comes down from the "
       "left, dips a little below a dashed level line through its touch-down height, and rises again to the right. "
       "Five springs fan out from one point on the ground to five dots on the curve: the first leans back, the "
       "middle one is upright and shortest, the last leans forward. The first spring is labelled L zero, and the "
       "angle between it and the vertical is marked theta zero.")


@figure("b1-02-spring-run", size=(4.2, 2.3), alt=ALT)
def spring_run(c):
    ph.ground(c, -0.95, 0.95)
    c.segment((-0.95, L0 * math.cos(TH0)), (0.95, L0 * math.cos(TH0)), color="muted", dash="dashed")
    c.curve(BEFORE + [(p[1], p[2]) for p in PATH] + AFTER, color="series1")
    for i, (_, x, y, _, _) in enumerate(SNAPS):
        ph.spring(c, (0, 0), (x, y), coils=5, width=0.035, lead=0.1, color="ink" if i in (0, 2, 4) else "muted",
                  label="L_0" if i == 0 else None)
        c.point((x, y), color="ink", r=2.4)
    c.angle((0, 0), (0, 1), SNAPS[0][1:3], label=r"\theta_0", r=46)
