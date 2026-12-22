"""B1, Chapter 2, fig:jmp-stiffness-speed. The vertical stiffness k_vert = F_max/dy and the leg stiffness
k_leg = F_max/dL of the spring-mass model runner of the text against the forward speed at touch-down, a model and not a
measurement: a point mass of 70 kg on a massless linear spring leg, k = 10 kN/m, rest length 0.90 m, a downward speed
of 0.535 m/s (0.18 sqrt(g L0)) at touch-down, and a symmetric contact (the program finds the touch-down angle by
bisection and integrates the contact by RK4). The leg stiffness is the spring of the model, so it stays at 10 kN/m;
the vertical stiffness rises because the leg sweeps a larger angle at a higher speed. The lower plot is the contact
time. The asserts check the numbers that the text prints."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, M, K, L0 = 9.81, 70.0, 10000.0, 0.90
VY0 = 0.18 * math.sqrt(G * L0)


def stance(u, th0, h):
    """The contact from touch-down at the angle th0 from the vertical to take-off; the foot is at the origin.
    Gives back a list of (t, x, y, vx, vy)."""
    def d(s):
        x, y, vx, vy = s
        L = math.hypot(x, y)
        f = K * (L0 - L) / (M * L)
        return (vx, vy, f * x, f * y - G)
    s, t = (-L0 * math.sin(th0), L0 * math.cos(th0), u, -VY0), 0.0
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


def symmetric(u):
    """The touch-down angle for which the lowest point of the contact is above the foot (x = 0)."""
    def err(th):
        o = stance(u, th, 1e-4)
        return min(o, key=lambda p: p[2])[1]
    a, b = 0.05, 0.9
    fa = err(a)
    for _ in range(40):
        m = (a + b) / 2
        fm = err(m)
        a, fa, b = (m, fm, b) if (fm > 0) == (fa > 0) else (a, fa, m)
    return (a + b) / 2






def run(u):
    """Contact time, vertical stiffness and leg stiffness (kN/m) at the speed u."""
    th = symmetric(u)
    o = stance(u, th, 5e-5)
    low = min(o, key=lambda p: p[2])
    fmax = K * (L0 - low[2])
    return o[-1][0], fmax / (L0 * math.cos(th) - low[2]) / 1000, fmax / (L0 - low[2]) / 1000


SPEEDS = [2, 3, 4, 5, 6, 7]
DATA = {u: run(u) for u in SPEEDS}
for u, (tc, kv) in {2: (0.330, 15.6), 5: (0.191, 38.1), 7: (0.149, 57.4)}.items():
    assert abs(DATA[u][0] - tc) < 0.0015 and abs(DATA[u][1] - kv) < 0.3, (u, DATA[u])
assert all(abs(DATA[u][2] - 10.0) < 0.05 for u in SPEEDS)

ALT = ("Two graphs against the forward speed from 2 to 7 metres per second. The upper one shows the stiffness in "
       "kilonewtons per metre, from 0 to 60: the vertical stiffness rises from about 16 at 2 metres per second to "
       "about 57 at 7, and the leg stiffness stays level at 10. The lower one shows the contact time in seconds, "
       "falling from 0.33 at 2 metres per second to 0.15 at 7.")


@figure("b1-02-stiffness-speed", size=(4.4, 3.4), aspect="auto", alt=ALT)
def stiffness_speed(c):
    top = ph.Frame(c, (2, 7), (0, 60), box=(0, 2.1, 5, 4.6))
    top.axes("v", "k", "m/s", "kN/m", xticks=[2, 3, 4, 5, 6, 7], yticks=[0, 20, 40, 60], over=0.25)
    kv = top.curve(([u for u in SPEEDS], [DATA[u][1] for u in SPEEDS]), color="series1")
    kl = top.curve(([u for u in SPEEDS], [DATA[u][2] for u in SPEEDS]), color="series2")
    for u in SPEEDS:
        top.point(u, DATA[u][1], color="series1")
        top.point(u, DATA[u][2], color="series2")
    c.label(kv[-2], r"k_\mathrm{vert}", pos="above left", color="series1")
    c.label(kl[-2], r"k_\mathrm{leg}", pos="above", color="series2")
    low = ph.Frame(c, (2, 7), (0, 0.4), box=(0, 0, 5, 1.4))
    low.axes("v", "t_\\mathrm{c}", "m/s", "s", xticks=[2, 3, 4, 5, 6, 7], yticks=[0, 0.2, 0.4], over=0.25)
    low.curve(([u for u in SPEEDS], [DATA[u][0] for u in SPEEDS]), color="series3")
    for u in SPEEDS:
        low.point(u, DATA[u][0], color="series3")
