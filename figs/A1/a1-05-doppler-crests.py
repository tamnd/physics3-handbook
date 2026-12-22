"""A1, Chapter 5, fig:spc-doppler-crests. The crests of the light of a star that moves away from the observer, a
sketch not to scale (der:spc-radial-velocity).

The star sends out a crest every period T_0 and moves v_r T_0 between two crests. The drawing shows it at four places,
one period apart, and the crest that each place sent out: the upper half of a circle of radius c times the time since. The speed is
drawn as v_r = 0.25 c, thousands of times faster than a real star, so that the gaps show. On the side of the observer
(left) two crests are lambda = (c + v_r) T_0 apart; on the far side they are (c - v_r) T_0 apart. The program checks
the two gaps.
"""

import numpy as np

import _a1_05 as k
from phb.figlib import WIDE, figure

CT = 0.8                     # c T_0 in units of the drawing
VT = 0.25 * CT               # v_r T_0
N = 4
XS = [i * VT for i in range(N)]                 # the places of the star, the newest last
R = [(N - 1 - i) * CT for i in range(N)]        # the radius of the crest from each place now
LEFT = [x - r for x, r in zip(XS, R)][:-1]
RIGHT = [x + r for x, r in zip(XS, R)][:-1]
assert np.allclose(np.diff(LEFT), CT + VT) and np.allclose(np.diff(RIGHT), -(CT - VT))

ALT = ("A sketch, not to scale. A star moves to the right, away from an observer far off on the left, and is drawn "
       "at four places one period apart along a horizontal line. Around each place is a half circle, the crest that the "
       "star sent out from there; the oldest crest is the largest. The half circles crowd together on the right, ahead "
       "of the star, and spread apart on the left, towards the observer. A brace marks the gap v_r T_0 between two "
       "places of the star, and a brace on the left marks the longer gap lambda between two crests that reach the "
       "observer.")


@figure("a1-05-doppler-crests", size=(WIDE, 1.9), alt=ALT)
def doppler_crests(c):
    for x, r in zip(XS, R):
        if r > 0:
            c.arc((x, 0), r, 0, 180, n=90, color="accent", width=0.8)
    c.path([(LEFT[0] - 0.1, 0), (RIGHT[0] + 0.2, 0)], color="muted", width=0.4)
    for i, x in enumerate(XS):
        c.point((x, 0), color="ink" if i == N - 1 else "muted", r=2.0 if i == N - 1 else 1.4)
    c.arrow((XS[-1], 0), (XS[-1] + 0.45, 0), color="ink", width=1.0, label=r"v_\mathrm{r}", pos="below")
    c.arrow((LEFT[0] - 0.1, 0), (LEFT[0] - 1.5, 0), color="ink", width=0.6)
    c.text((LEFT[0] - 0.8, 0), "to the observer", pos="above", gap=4)
    c.brace((XS[1], -0.12), (XS[0], -0.12), r"v_\mathrm{r} T_0", amplitude=3.0)
    c.brace((LEFT[1], -0.12), (LEFT[0], -0.12), r"\lambda", amplitude=3.0)
    c.brace((RIGHT[0], -0.12), (RIGHT[1], -0.12), "", amplitude=3.0)
    k.not_to_scale(c, (RIGHT[0] - 0.2, 2.3), pos="right")
