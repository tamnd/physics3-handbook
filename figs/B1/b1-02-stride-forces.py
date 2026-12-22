"""B1, Chapter 2, fig:jmp-stride-forces. The forces on a runner at five instants of one step, from the spring-mass
model of the text (a point mass of 70 kg on a massless linear spring leg, k = 10 kN/m, rest length 0.90 m), a model
and not a measurement. The runner touches down at a forward speed of 5 m/s and a downward speed of 0.535 m/s
(0.18 sqrt(g L0)); the program finds by bisection the touch-down angle that makes the contact symmetric, with the
lowest point straight above the foot, and integrates the contact by RK4. The ground force acts along the leg, from the
foot toward the mass. The five instants: touch-down, a quarter of the contact (braking), mid-contact, three quarters
(push) and the flight. The snapshots are drawn side by side, not at their true places along the track. The asserts
check the contact time and the peak force that the text prints (0.191 s, 2.52 W)."""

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
assert abs(TC - 0.191) < 0.001 and abs(FMAX / (M * G) - 2.52) < 0.01, (TC, FMAX / (M * G))
SNAPS = [min(PATH, key=lambda p: abs(p[0] - f * TC)) for f in (0.0, 0.25, 0.5, 0.75)]
fx_brake, fx_push = force(SNAPS[1])[0], force(SNAPS[3])[0]
assert fx_brake < 0 < fx_push                      # the ground brakes first and pushes forward later

S = 0.22                                           # metres of drawing for one body weight of force
WORDS = ["touch-down", "braking", "mid-contact", "push", "flight"]

ALT = ("Five drawings side by side of a runner made of a centre-of-mass sign for the body and a spring for the "
       "leg, over a line for the ground. In each a down arrow beside the body marks the weight. At touch-down the "
       "spring leans back and has no arrow along it. In the braking drawing the spring is shorter and an arrow along "
       "it points up and back. At mid-contact the spring is upright and shortest, with the longest arrow, pointing "
       "straight up, more than twice the weight. In the push drawing the arrow points up and forward. In the flight "
       "drawing the foot is off the ground and only the weight acts.")


@figure("b1-02-stride-forces", size=(5.2, 2.2), alt=ALT)
def stride_forces(c):
    gap = 1.05
    ph.ground(c, -0.55, 4 * gap + 0.55)
    W = M * G
    for i, word in enumerate(WORDS):
        x0 = i * gap
        if i < 4:
            _, x, y, _, _ = SNAPS[i]
            foot, body = (x0, 0.0), (x0 + x, y)
            ph.spring(c, foot, body, coils=6, width=0.08, lead=0.08)
            fx, fy = force(SNAPS[i])
            if math.hypot(fx, fy) > 0.05 * W:
                ph.force(c, body, (S * fx / W, S * fy / W), "F" if i == 2 else None, kind="normal", pos="right")
        else:                                       # in flight: the leg swings forward, off the ground
            body = (x0, L0 * math.cos(TH0) + 0.06)
            knee = (body[0] + 0.30 * L0 * math.sin(TH0), body[1] - 0.40 * L0)
            foot = (knee[0] - 0.05, knee[1] - 0.30 * L0)
            c.path([body, knee, foot], color="ink")         # the swinging leg, bent and off the ground
            assert foot[1] > 0.1
        ph.force(c, (body[0] - 0.11, body[1]), (0, -S), "W" if i == 4 else None, kind="weight", pos="left")
        ph.cm_mark(c, body, r=0.06)
        c.text((x0, -0.08), word, pos="below")
