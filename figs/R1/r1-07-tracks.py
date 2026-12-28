"""R1, Chapter 7, fig:fvc-tracks. The radius of a track from a chord and its sagitta, and three tracks in the 2 m
bubble chamber of CERN drawn to scale.

(a) An arc of radius r with a chord of length L. The sagitta s runs from the middle of the chord to the arc; the
centre lies r - s below the middle of the chord, and the end of the chord r from the centre, so that
(r - s)^2 + (L/2)^2 = r^2 (eq:fvc-sagitta). Drawn with r = 1, L = 1.6, s = 0.4.
(b) The chamber, 2 m long and 0.6 m high, in a field of 1.7 T out of the page, in metres on one scale. A beam proton
of 24 GeV/c enters at the left on a circle of radius 47.09 m and falls 4.3 cm over the 2 m. A photon (dashed, no
track) turns into a positron of 0.46 GeV/c (r = 0.90 m, bending down) and an electron of 28.5 MeV/c (r = 0.056 m,
curling up), as in lab:fvc-tracks and ex:fvc-electron-track. The tracks are named p, e+ and e-, the photon gamma. Positive charges bend clockwise, negative ones
counterclockwise. The electron is drawn as one full turn, without the energy loss that makes its spiral.
"""

import math

from phb.figlib import FULL, figure, style

B = 1.7
K = 0.2998                                     # p in GeV/c = K B r in metres


def radius(p_gev: float) -> float:
    return p_gev / (K * B)


R_BEAM, R_POS, R_ELE = radius(24.0), radius(0.46), radius(0.02854)
assert round(R_BEAM, 2) == 47.09 and round(R_POS, 2) == 0.90 and round(R_ELE, 3) == 0.056

# (a) the geometry
R_A, L_A = 1.0, 1.6
S_A = R_A - math.sqrt(R_A ** 2 - (L_A / 2) ** 2)
assert abs(S_A - 0.4) < 1e-12 and abs(L_A ** 2 / (8 * S_A) + S_A / 2 - R_A) < 1e-12
HALF = math.degrees(math.asin(L_A / 2 / R_A))

# (b) the chamber
LONG, HIGH = 2.0, 0.6
Y_BEAM = 0.50
VERTEX = (0.40, 0.30)
X_END = 1.0                                    # where the positron's arc is cut


def arc_down(c0, r, x1, n=80):
    """A track that starts at c0 heading along +x and bends clockwise on a circle of radius r, up to x = x1."""
    cx, cy = c0[0], c0[1] - r
    t1 = math.asin((x1 - c0[0]) / r)
    return [(cx + r * math.sin(t1 * k / n), cy + r * math.cos(t1 * k / n)) for k in range(n + 1)]


BEAM = arc_down((0.0, Y_BEAM), R_BEAM, LONG)
POS = arc_down(VERTEX, R_POS, X_END)
assert abs((Y_BEAM - BEAM[-1][1]) - 0.0426) < 1e-3 and POS[-1][1] > 0.05
P_AT = BEAM[64]                                # the point at x = 1.6 m that carries the name of the proton
assert abs(P_AT[0] - 1.6) < 1e-3

ALT = ("Two drawings. The first shows an arc of a circle with a chord across it. A short segment marked s runs "
       "from the middle of the chord up to the arc. A segment marked r minus s runs down from the middle of the "
       "chord to the centre, half the chord is marked L over 2, and a radius marked r runs from the centre to the "
       "end of the chord, closing a right triangle. The second shows a rectangle 2 metres long and 0.6 metres high, "
       "with a scale in metres below it. A nearly straight track of a 24 G e V over c proton crosses it from the "
       "left, marked p. A dashed photon line, marked gamma, ends at a point where two tracks begin: the track of a "
       "positron of 0.46 G e V over c, marked e plus, that bends gently down to the right, and a small circle, "
       "the track of an electron of 28.5 M e V over c, marked e minus.")


@figure("r1-07-tracks", size=(FULL, 3.5), panels=2, cols=1, share=False, alt=ALT)
def tracks(a, b):
    # (a)
    a.view(-1.45, 1.45, -0.12, 1.12)
    top = (0.0, R_A)
    mid = (0.0, R_A - S_A)
    end = (L_A / 2, R_A - S_A)
    a.arc((0.0, 0.0), R_A, 90 - HALF - 12, 90 + HALF + 12, color="accent", width=style.CURVE)
    a.path([(-L_A / 2, R_A - S_A), end], color="ink", width=style.VECTOR)
    a.path([mid, top], color="ink", width=style.VECTOR)
    a.path([(0.0, 0.0), mid], color="ink", width=style.CTRL, dash="dashed")
    a.path([(0.0, 0.0), end], color="ink", width=style.CTRL, dash="dashed")
    a.right_angle(mid, end, (0.0, 0.0))
    a.point((0.0, 0.0), color="ink", r=2.0)
    a.label((0.0, 0.5 * (R_A + mid[1])), "s", pos="left", gap=3)
    a.label((0.0, 0.5 * mid[1]), "r - s", pos="left", gap=3)
    a.label((0.5 * end[0], end[1]), "L/2", pos="above", gap=3)
    a.label((0.5 * end[0], 0.5 * end[1]), "r", pos="below right", gap=2)
    # (b)
    b.view(-0.1, 2.3, -0.17, 0.65)
    b.path([(0.0, 0.0), (LONG, 0.0), (LONG, HIGH), (0.0, HIGH)], color="ink", width=style.AXIS, closed=True)
    for x in (0.0, 0.5, 1.0, 1.5, 2.0):
        b.tick((x, 0.0), (0, 1))
    for x in (0, 1, 2):
        b.label((x, 0.0), f"{x}", pos="below", size="footnotesize", gap=2.6, tick=True)
    b.text((LONG, 0.0), "$x$ (m)", pos="right", gap=6)
    b.path(BEAM, color="ink", width=style.VECTOR)
    b.label(P_AT, "p", pos="below", gap=3)
    b.path([(0.0, VERTEX[1]), VERTEX], color="muted", width=style.CTRL, dash="dashed")
    b.label((0.2, VERTEX[1]), "\\gamma", pos="below", gap=3)
    b.path(POS, color="accent", width=style.CURVE)
    b.label(POS[-1], "e^+", pos="right", color="accent", gap=4)
    b.circle((VERTEX[0], VERTEX[1] + R_ELE), R_ELE, color="accent", width=style.CURVE)
    b.label((VERTEX[0] - R_ELE, VERTEX[1] + R_ELE), "e^-", pos="left", color="accent", gap=3)
    b.point(VERTEX, color="ink", r=1.6)
    a.caption = "a chord and its sagitta"
    b.caption = "tracks in the chamber, to scale"
