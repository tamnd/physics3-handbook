"""F5, Chapter 7, fig:ham-orbits. Orbits with the leapfrog: a perihelion that turns, and a step that changes.

(a) A planet with a = 1 au and the eccentricity 0.3, from perihelion at (0.7, 0), with the leapfrog of 32 steps a year
for 30 orbits (turns of _f5_07). After each orbit, the energy gives a = -GM/(2E), and the Laplace-Runge-Lenz vector
gives e = |A|/GM and the direction of the perihelion. The ellipse with these elements is drawn in ink, the first one in
accent, and the perihelion of each as an accent dot. At the end of each orbit the energy is near the edge of its band,
so a and e of these ellipses differ from 1 and 0.3 by up to 0.022 and 0.031. The perihelion turns by -4.45 degrees an
orbit, -133 degrees in 30 orbits. (b) |E/E0 - 1| on an orbit with e = 0.9 after each of 1 to 1000 orbits, both axes on
base-10 logarithmic scales, with 1000 steps an orbit, as in Example_adaptive: the fixed step 1/1000 year (ink) stays at
9.33e-2, and the step eta r^(3/2) from r (accent, eta = 1.3376e-3, found by bisection) grows from 7.43e-6 after one
orbit to 6.52e-3 after 1000. The narrow dips of the fixed step are orbits that end close to perihelion, r near 0.1.
"""

import math

from _f5_07 import GM, adapt, energy, kepler, leapfrog, start, turns

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

STATES, ANGLES = turns(0.3, 32, 30)
STEP = math.degrees(ANGLES[-1] / 30)
assert f"{STEP:.2f}" == "-4.45" and f"{math.degrees(ANGLES[-1]):.0f}" == "-133"


def elements(q, p):
    """a, e and the direction of the perihelion of the ellipse through (q, p)."""
    ell = q[0] * p[1] - q[1] * p[0]
    r = math.hypot(q[0], q[1])
    ax, ay = p[1] * ell - GM * q[0] / r, -p[0] * ell - GM * q[1] / r
    return -GM / (2 * energy(q, p)), math.hypot(ax, ay) / GM, math.atan2(ay, ax)


ELLIPSES = [elements(q, p) for q, p in STATES]
assert all(abs(a - 1) < 0.025 and abs(e - 0.3) < 0.035 for a, e, _ in ELLIPSES)

N, E9 = 1000, 0.9
_q, _p = start(E9)
E0 = energy(_q, _p)
FIXED = []
for _ in range(N):
    for _ in range(N):
        leapfrog(kepler, _q, _p, 1 / N)
    FIXED.append(abs(energy(_q, _p) / E0 - 1))
LO, HI = 1e-6, 1.0
for _ in range(60):
    MID = math.sqrt(LO * HI)
    if adapt(E9, MID, 1)[2] > N:
        LO = MID
    else:
        HI = MID
FROM_R = []
_q, _p = start(E9)
_s, _o = 0.0, 1
while _o <= N:
    _h = HI * math.hypot(_q[0], _q[1]) ** 1.5
    leapfrog(kepler, _q, _p, _h)
    _s += _h
    while _o <= N and _s >= _o:
        FROM_R.append(abs(energy(_q, _p) / E0 - 1))
        _o += 1
assert f"{HI:.4e}" == "1.3376e-03"
assert [f"{FIXED[o - 1]:.2e}" for o in (1, 10, 100, 1000)] == ["9.33e-02"] * 4
assert [f"{FROM_R[o - 1]:.2e}" for o in (1, 10, 100, 1000)] == ["7.43e-06", "1.07e-04", "7.22e-04", "6.52e-03"]

ALT = ("Two panels. Left: the plane of x and y in au, from -1.4 to 1.4, with a black dot at the origin labelled "
       "Sun. Thirty-one thin ellipses of the same size and shape, each about 2 au long, overlap in a fan. The "
       "first, in accent, has its nearest point to the Sun at (0.7, 0) on the right. Each later ellipse is "
       "turned a little clockwise from the one before, and the last is turned by about 133 degrees. Accent dots "
       "mark the nearest point of each ellipse, on an arc of radius 0.7 from the right round to the lower left. "
       "Right: the error of the energy against the number of orbits from 1 to 1000, both on log scales, from 10 "
       "to the -6 to 1. A black line labelled fixed step runs flat near 0.09, with a few narrow dips after 100 "
       "orbits. An accent line labelled step from r starts near 10 to the -5 and rises steadily to about 0.007 "
       "at 1000 orbits, with small spikes near the end, still below the black line.")


@figure("f5-07-orbits", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def orbits_fig(a, b):
    g = ph.Frame(a, (-1.4, 1.4), (-1.4, 1.4), box=(0, 0, 1.8, 1.8))
    g.axes("x", "y", "au", "au", xticks=[-1, 0, 1], yticks=[-1, 0, 1], grid=False, xat=-1.4, yat=-1.4)
    phis = [k * math.pi / 90 for k in range(180)]
    for k, (ax, e, w) in reversed(list(enumerate(ELLIPSES))):
        rs = [ax * (1 - e * e) / (1 + e * math.cos(f)) for f in phis]
        a.path(g.pts([r * math.cos(f + w) for r, f in zip(rs, phis)], [r * math.sin(f + w) for r, f in zip(rs, phis)]),
               color="accent" if k == 0 else "ink", width=style.CURVE if k == 0 else style.CONSTR, closed=True)
    for ax, e, w in ELLIPSES:
        g.point(ax * (1 - e) * math.cos(w), ax * (1 - e) * math.sin(w), r=1.0, color="accent")
    g.point(0, 0, r=2.2, color="ink")
    a.text(g(0, 0), "Sun", pos="above")
    a.caption = "30 orbits, 32 steps a year"
    h = ph.Frame(b, (0, 3), (-6, 0), box=(0, 0, 2.2, 1.8))
    h.axes("n", "|E/E_0 - 1|", "", "", xticks=[0, 1, 2, 3], xticklabels=["1", "10", "10^2", "10^3"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], grid=False)
    xs = [math.log10(o) for o in range(1, N + 1)]
    h.curve((xs, [math.log10(v) for v in FIXED]), color="ink", width=style.VECTOR)
    h.curve((xs, [math.log10(v) for v in FROM_R]), color="accent", width=style.CURVE)
    b.text(h(1.5, math.log10(FIXED[30])), "fixed step", pos="above")
    b.text(h(1.5, math.log10(FROM_R[30])), "step from $r$", pos="below right", color="accent")
    b.caption = "$e = 0.9$, 1000 steps an orbit"
