"""Q1, Chapter 11, fig:dbw-orbit-waves. De Broglie's picture of Bohr's orbits: a wave of the wavelength h/(m_e v)
wrapped round a circular orbit of radius r. On a Coulomb orbit v = v_1 sqrt(a_0/r), so the number of wavelengths on
the circle is N = 2 pi r/lambda = sqrt(r/a_0). The wave is drawn as r (1 + 0.16 cos(N phi)) for phi from 0 to 2 pi,
with the angle phi measured from the right. For r = n^2 a_0 (eq:bhr-radius) N = n and the wave joins itself; for
r = 6.25 a_0, N = 2.5 and it meets itself out of step. Each panel has its own scale: the radii grow as n^2.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("Five small panels in a row. Each shows a dashed circle with a wavy closed or open line around it, the wave "
       "on the orbit. In the first four, labelled n equals 1, 2, 3 and 4, the wavy line has 1, 2, 3 and 4 crests and "
       "joins itself smoothly. In the fifth, labelled r equals 6.25 a0, the line has two and a half crests, and its "
       "two ends meet at the right with a jump from a crest to a trough.")

CASES = [(1.0, "n = 1"), (2.0, "n = 2"), (3.0, "n = 3"), (4.0, "n = 4"), (2.5, "r = 6.25a_0")]
for nn, _ in CASES:
    assert abs(math.sqrt(nn ** 2) - nn) < 1e-12
assert abs(math.cos(2.5 * 2 * math.pi) + 1) < 1e-12


def wave(nn):
    return [((1 + 0.16 * math.cos(nn * p)) * math.cos(p), (1 + 0.16 * math.cos(nn * p)) * math.sin(p))
            for p in (2 * math.pi * i / 360 for i in range(361))]


@figure("q1-11-orbit-waves", size=(FULL, 1.45), panels=5, share=False, alt=ALT)
def orbit_waves(*panels):
    for c, (nn, cap) in zip(panels, CASES, strict=True):
        c.circle((0, 0), 1.0, color="muted", width=style.CONSTR, dash="dashed")
        c.point((0, 0), color="ink", r=1.6)
        c.path(wave(nn), color="accent", width=style.VECTOR)
        c.caption = f"${cap}$"
