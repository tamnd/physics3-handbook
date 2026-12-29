"""M3, Chapter 8, fig:gyr-paths. The three kinds of nod of the model top of _m3_08 (50 g, 3.0 cm), seen from above as
in the opening: the horizontal part of its axis e3 over 1.1 s, about one turn of the precession, from eq:gyr-theta
solved by RK4 (_m3_08.motion) over 1.3 s, of which the first 1.1 s are drawn. Spin 20 turns a second, let go at the tilt 30 degrees with theta-dot = 0 and three
starting rates of the azimuth. (a) phi-dot0 = -4 rad/s: the axis first runs backward, and the path makes loops
between the tilts 30 and 43.47 degrees, with phi-dot from -4.0 to 12.79 rad/s. (b) phi-dot0 = 0: cusps, between 30 and
38.06 degrees, phi-dot from 0 to 10.41 rad/s. (c) phi-dot0 = +3 rad/s: waves, between 30 and 33.91 degrees, phi-dot
from 3.0 to 8.24 rad/s. The mean rate phi(1.3 s)/1.3 s is near 5.7 rad/s in all three (5.729, 5.708 and 5.730), close to the slow
steady rate 5.778 rad/s at 30 degrees, and the nod repeats every 0.151, 0.153 and 0.155 s."""

import math

import numpy as np

import _m3_08 as k
from phb.figlib import FULL, figure, style

CASES = []
for pd0, kind, top, mean, nod in ((-4.0, "loops", 43.47, 5.729, 0.151), (0.0, "cusps", 38.06, 5.708, 0.153),
                                  (3.0, "waves", 33.91, 5.730, 0.155)):
    t, th, phi, pphi = k.motion(k.W20, k.TH0, 0.0, pd0, t1=1.3)
    phid = (pphi - k.I3 * k.W20 * np.cos(th)) / (k.I1 * np.sin(th) ** 2)
    assert round(math.degrees(float(np.max(th))), 2) == top and np.min(th) > k.TH0 - 1e-6
    assert round(float(phid[0]), 6) == pd0
    dip = np.nonzero((th[1:-1] < th[:-2]) & (th[1:-1] <= th[2:]))[0] + 1
    assert round(float(np.mean(np.diff(t[dip]))), 3) == nod and round(float(phi[-1] / t[-1]), 3) == mean
    keep = t <= 1.1 + 1e-9
    t, th, phi = t[keep], th[keep], phi[keep]
    CASES.append((pd0, kind, top, t, th, phi, float(phid.min()), float(phid.max())))
assert [(round(a, 2), round(b, 2)) for *_, a, b in CASES] == [(-4.0, 12.79), (0.0, 10.41), (3.0, 8.24)]
assert round(k.two_rates(k.W20, k.TH0)[0], 3) == 5.778
ALT = ("Three views from above of the path of the tip of the axis of a top, each between two dashed circles, the "
       "inner one at 30 degrees. (a) Loops: the path runs between 30 and 43.5 degrees and makes a small backward loop "
       "at each visit to the inner circle. (b) Cusps: between 30 and 38.1 degrees, the path comes to a sharp point on "
       "the inner circle each time. (c) Waves: between 30 and 33.9 degrees, the path is a gentle wave that never "
       "stops going forward. In each, the path goes once round counterclockwise in about 1.1 seconds.")


@figure("m3-08-paths", size=(FULL, 2.3), panels=3, share=False, alt=ALT)
def paths(a, b, c):
    t = np.linspace(0, 2 * math.pi, 181)
    for p, (pd0, kind, top, _, th, phi, _, _) in zip((a, b, c), CASES):
        for ang, name, at in ((30.0, r"30^\circ", 200), (top, rf"{top:.1f}^\circ", 160)):
            r = math.sin(math.radians(ang))
            p.path(np.stack([r * np.cos(t), r * np.sin(t)], axis=1), color="muted", width=style.CONSTR,
                   dash="dashed")
            q = math.radians(at)
            p.label((r * math.cos(q), r * math.sin(q)), name, pos="left" if at < 180 else "right", gap=2,
                    size="small", color="mutedtext")
        xy = np.array([k.axis(f, s)[:2] for f, s in zip(phi[::5], th[::5])])
        p.path(xy, color="accent", width=style.CURVE)
        p.point(tuple(xy[0]), r=1.6)
        p.arc((0, 0), 0.22, -40, 40, color="ink", width=style.CTRL, arrow="->")
        p.point((0, 0), r=1.2, color="muted")
        sign = "-" if pd0 < 0 else ("+" if pd0 > 0 else "")
        p.caption = rf"{kind}, $\dot\phi_0 = {sign}{abs(pd0):g}\,\mathrm{{rad/s}}$" if pd0 else \
            rf"{kind}, $\dot\phi_0 = 0$"
