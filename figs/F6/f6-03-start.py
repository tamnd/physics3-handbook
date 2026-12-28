"""F6, Chapter 3, fig:nlf-start, the still of the moving figure nlf-start. The map of the chi-square of the damped
sine over the frequency f and the amplitude A, and the path of LM from A = 0.5, f = 3.5 Hz.

The levels are 200, 800, 1600, 2300, 2427, 2600, 3500 and 5000. The true minimum, chi-square 64.1, is at f = 2.007
Hz, A = 1.040. The false minima, 2419.2 at f = 3.469 Hz, A = 0.128, and 2403.9 at f = 4.183 Hz, A = 0.153, sit in
small hollows of a nearly flat plain near A = 0; the level 2427 rings each of them. LM takes 19 steps from the start
and stops in the hollow at 3.469 Hz.
"""
from _f6_03b import PB, PG, RING_BAD, ring_chi2

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LEVELS = [200, 800, 1600, 2300, 2427, 2600, 3500, 5000]
BOX = (0.5, 4.5, 0.0, 1.5)
THIRD = (0.15251528, 4.18256553)
assert len(RING_BAD) == 20 and round(ring_chi2(*THIRD), 1) == 2403.9

ALT = ("A map with the frequency f from 0.5 to 4.5 Hz across and the amplitude A from 0 to 1.5 up, filled with "
       "level curves. Around f = 2 Hz, A = 1 the curves form nested closed rings round a low minimum, marked by a "
       "dot. Elsewhere the curves run across the map, crowding toward the top. Near the bottom edge, at 3.5 Hz and "
       "at 4.2 Hz, two tiny rings mark shallow hollows, each with a dot. A path from a starting dot at f = 3.5 Hz, "
       "A = 0.5 runs down in a few steps into the hollow at 3.5 Hz.")


def c2(f, a):
    return ring_chi2(a, f)


@figure("f6-03-start", size=(FULL, 2.2), alt=ALT)
def start(c):
    f = ph.Frame(c, BOX[:2], BOX[2:], box=(0, 0, 4.6, 1.85))
    f.axes("f", "A", "Hz", "", xticks=[0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5], yticks=[0, 0.5, 1, 1.5], grid=False,
           over=0.1)
    for lev in LEVELS:
        for pts in ph.contour(c2, BOX, lev, n=200):
            if len(pts) > 1:
                c.path(f.pts(pts[:, 0], pts[:, 1]), color="light", width=style.VECTOR)
    c.path(f.pts([p[1] for p in RING_BAD], [p[0] for p in RING_BAD]), color="accent", width=style.VECTOR)
    for p in (PG, PB, THIRD):
        f.point(p[1], p[0], r=1.6, color="ink")
    f.point(3.5, 0.5, r=1.8, color="accent")
    c.text(f(PG[1], PG[0]), "true minimum", pos="right")
    c.text(f(3.5, 0.5), "start", pos="right", color="accent")
    c.text(f(3.97, 0.3), "false minima", pos="center")
