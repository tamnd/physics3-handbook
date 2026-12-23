"""A1, Chapter 12, fig:bbg-olbers-shells. Why an endless, unchanging universe full of stars would have a bright
sky: two shells of stars of equal thickness around us, drawn as rings (a slice through the shells, not to scale).

With the same number of stars in each unit of volume, a thin shell of radius r and thickness dr holds a count of
stars proportional to its area, 4 pi r^2 dr, so the shell at 2r holds 4 times as many stars as the shell at r. The
light of each star falls off as 1/r^2 (the inverse-square law of flux, chapter A1.4), so each star of the shell
at 2r gives a quarter as much light. The product is the same for every shell, and so the light of the sky would
grow without end as shells are added. This is the argument of olbers1823, as harrison1987 tells it.

The drawing: the ring at r holds 6 stars drawn as dots of radius 2.4 pt, the ring at 2r holds 24 stars of radius
1.2 pt. The area of a dot stands for the light that reaches us from one star, so the two rings have the same total
area of dots. The program checks the counts and the areas.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

R1, R2, DR = 1.0, 2.0, 0.28                  # the radii of the rings and their common thickness (drawing units)
N1, N2 = 6, 24
S1, S2 = 2.4, 1.2                            # pt, the radii of the dots
RNG = np.random.default_rng(1823)

assert N2 / N1 == (R2 / R1) ** 2 == 4 and S2 / S1 == R1 / R2
assert math.isclose(N1 * S1 ** 2, N2 * S2 ** 2)          # the same light from each ring

ALT = ("A diagram not to scale: an observer at the centre of two thin rings of the same thickness, the slices of "
       "two shells of stars. The inner ring, at distance r, holds 6 large dots for bright stars. The outer ring, "
       "at distance 2r, holds 24 dots of a quarter of the area. Text beside it reads: the shell at r has N stars, "
       "each giving light F; the shell at 2r has 4N stars, each giving F/4; the number grows as r squared and the "
       "brightness falls as 1 over r squared, so each shell gives the same light.")


def ring(n: int, r: float, phase: float) -> np.ndarray:
    """n stars spread around the ring of radius r, each moved a little at random within the ring."""
    a = phase + 2 * math.pi * (np.arange(n) + RNG.uniform(-0.2, 0.2, n)) / n
    rr = r + RNG.uniform(-0.3, 0.3, n) * DR
    return np.stack([rr * np.cos(a), rr * np.sin(a)], axis=1)


@figure("a1-12-olbers-shells", size=(WIDE, 2.0), alt=ALT)
def olbers_shells(c):
    t = np.linspace(0, 2 * math.pi, 181)
    for r in (R1, R2):
        outer = np.stack([(r + DR / 2) * np.cos(t), (r + DR / 2) * np.sin(t)], axis=1)
        inner = np.stack([(r - DR / 2) * np.cos(t[::-1]), (r - DR / 2) * np.sin(t[::-1])], axis=1)
        c.path(np.concatenate([outer, inner]), color=None, closed=True, fill=tint("accent", 0.88))
    for p in ring(N1, R1, 0.3):
        c.point(p, color="accent", r=S1)
    for p in ring(N2, R2, 0.1):
        c.point(p, color="accent", r=S2)
    c.point((0, 0), color="ink", r=1.7)
    c.text((0, 0), "you", pos="below", gap=3)
    a1, a2 = math.radians(125), math.radians(55)
    c.arrow((0.1 * math.cos(a1), 0.1 * math.sin(a1)), (R1 * math.cos(a1), R1 * math.sin(a1)), width=style.CTRL,
            label="r", pos="left", at=0.55)
    c.arrow((0.1 * math.cos(a2), 0.1 * math.sin(a2)), (R2 * math.cos(a2), R2 * math.sin(a2)), width=style.CTRL,
            label="2r", pos="right", at=0.6)
    x, y = 2.6, 1.2
    for i, s in enumerate((r"shell at $r$: $N$ stars, each $F$",
                           r"shell at $2r$: $4N$ stars, each $F/4$",
                           r"number $\propto r^2$, brightness $\propto 1/r^2$",
                           "so each shell gives us the same light")):
        c.text((x, y - 0.62 * i), s, pos="right", gap=0, color="accent" if i == 3 else "ink")
