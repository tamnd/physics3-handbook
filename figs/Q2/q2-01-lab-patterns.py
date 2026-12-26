"""Q2, Chapter 1, fig:wfn-lab-patterns. The light on the wall in the simulated lab: lambda = 650 nm, L = 3.05 m, slits
0.040 and 0.044 mm wide and 0.104 mm apart, 11.1 lux of slit 1 at the centre. Each panel: the illuminance against the
height. Asserted: the stripes are 19.1 mm apart, and tbl:wfn-lab-light, where a round hole of 4 mm averages the light.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three graphs of the light in lux against the height on the wall from minus 60 to 60 millimetres. Panel "
       "a, slit 1: one broad hump with the top at 11 lux. Panel b, both slits: high narrow peaks, 49 lux at the "
       "centre and about 28 beside it, with dark places between them. Panel c, slit 2: one broad hump with the "
       "top at 14. Dots mark the centre and the place at minus 9.5 millimetres. The second dot lies near 10 in "
       "panels a and c and at zero in panel b.")
LL, D, A1, A2 = 650e-9 * 3.05 * 1e6, 0.104, 0.040, 0.044             # mm^2, mm, mm, mm
GAP = LL / D
TOP = 11.1


def amp(y, a):
    u = math.pi * a * y / LL
    return math.sqrt(TOP) * a / A1 * (1.0 if abs(u) < 1e-9 else math.sin(u) / u)


def light(y, open_slits):
    e1, e2 = amp(y, A1) * (1 in open_slits), amp(y, A2) * (2 in open_slits)
    return e1 * e1 + e2 * e2 + 2 * e1 * e2 * math.cos(2 * math.pi * y / GAP)


def hole(y, open_slits, n=200):
    zs = [-2 + (k + 0.5) * 4 / n for k in range(n)]
    w = [math.sqrt(4 - z * z) for z in zs]
    return sum(q * light(y + z, open_slits) for q, z in zip(w, zs)) / sum(w)


CASES = [((1,), "slit 1"), ((1, 2), "both slits"), ((2,), "slit 2")]
assert f"{GAP:.1f}" == "19.1"
READ = [[hole(y, s) for y in (0, GAP / 2)] for s, _ in CASES]
for got, want in zip(READ, ((11.1, 9.6), (47.7, 1.2), (14.0, 11.3))):
    assert all(abs(p - q) < 0.03 * q + 0.25 for p, q in zip(got, want)), READ


@figure("q2-01-lab-patterns", size=(FULL, 2.4), panels=3, share=True, alt=ALT)
def lab_patterns(*panels):
    for c, (s, words) in zip(panels, CASES):
        g = ph.Frame(c, (-60, 60), (0, 55), box=(0, 0, 3.8, 2.8))
        g.axes("y", "E" if c is panels[0] else "", "mm", "lux", xticks=[-40, 0, 40], yticks=[0, 20, 40],
               over=(0.05, 0.08))
        g.curve(lambda y, s=s: light(y, s), n=481, color="accent", width=style.CURVE)
        for y in (0, -GAP / 2):
            c.point(g(y, light(y, s)), r=2.4, color="ink")
        c.caption = words
