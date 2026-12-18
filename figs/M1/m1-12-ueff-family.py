"""M1, Chapter 12, fig:ueff-family. The barrier of angular momentum for four values of L.

U_eff(r) = L^2 / (2 m r^2) - G M m / r in the units G M m = 1, m = 1, for L = 0 (the pull alone, no barrier),
L = 0.7, L = 1 and L = 1.3. A larger L moves the minimum out to r0 = L^2 and raises it to -1 / (2 L^2). The program
checks the place and the depth of each minimum.
"""

import numpy as np

from phb.figlib import WIDE, figure, style

LS = [0.7, 1.0, 1.3]
for L in LS:
    r0 = L * L
    f = lambda r: L * L / (2 * r * r) - 1 / r       # noqa: E731
    assert abs(f(r0) + 1 / (2 * L * L)) < 1e-12 and f(r0 * 1.01) > f(r0) and f(r0 * 0.99) > f(r0)

ALT = ("A graph of the effective potential against r for four values of L. For L = 0 the curve falls without limit "
       "toward r = 0. For the other three it has a minimum and then rises steeply near r = 0; the larger L, the farther "
       "out and the higher the minimum.")


@figure("m1-12-ueff-family", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def ueff_family(c):
    c.view(-0.25, 4.6, -1.35, 0.95)
    c.axes(0, 4.2, -1.2, 0.8, xlabel="r", ylabel=r"U_\mathrm{eff}", xticks=(1, 2, 3, 4), yticks=(), over=0.15)
    c.function(lambda r: -1 / r, 0.84, 4.2, color="muted", width=style.VECTOR, dash="dashed")
    c.label((1.2, -1 / 1.2), "L=0", pos="right", size="footnotesize", color="muted")
    for L, k in zip(LS, (0.55, 0.25, 0.0)):
        f = lambda r, L=L: L * L / (2 * r * r) - 1 / r       # noqa: E731
        r_lo = L * L / (1 + np.sqrt(1 + 2 * L * L * 0.8))
        c.function(f, r_lo, 4.2, color="accent", width=style.CURVE if L == 1.0 else style.VECTOR)
        c.point((L * L, -1 / (2 * L * L)), r=1.6, color="accent")
        c.label((L * L, -1 / (2 * L * L)), f"L={L:g}", pos="below" if L < 0.9 else "below right" if L < 1.2 else "above right",
                size="footnotesize")
