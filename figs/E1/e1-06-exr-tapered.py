"""E1, Chapter 6, fig:cur-exr-tapered. A rod whose radius grows evenly from a to b along its length L.

One thin slice of thickness dx at the distance x from the narrow end is shaded. The slices are in a row, so their
resistances add: R = integral of rho dx / (pi r(x)^2) = rho L / (pi a b).
"""

import numpy as np

from phb.figlib import WIDE, figure, style

ALT = ("A rod lying along the page, narrow at the left end and wide at the right end. The radius at the left end is "
       "marked a and at the right end b. An arrow under the rod marks its length L. A thin slice of the rod, of "
       "thickness dx, is shaded at the distance x from the left end.")

L, A, B = 3.0, 0.25, 0.55
E = 0.3
T = np.linspace(0, 2 * np.pi, 80)


def radius(x: float) -> float:
    return A + (B - A) * x / L


def ellipse(c, x, r, width):
    c.path(np.stack([x + E * r * np.cos(T), r * np.sin(T)], axis=1), color="ink", width=width)


@figure("e1-06-exr-tapered", size=(WIDE, 1.8), alt=ALT)
def tapered(c):
    c.region([(0, -A), (L, -B), (L, B), (0, A)], color="muted", k=0.9)
    xs, dx = 1.7, 0.16
    r0, r1 = radius(xs), radius(xs + dx)
    c.region([(xs, -r0), (xs + dx, -r1), (xs + dx, r1), (xs, r0)], color="accent", k=0.6)
    c.path([(0, A), (L, B)], color="ink", width=style.VECTOR)
    c.path([(0, -A), (L, -B)], color="ink", width=style.VECTOR)
    ellipse(c, 0, A, style.CTRL)
    ellipse(c, L, B, style.CTRL)
    # the radii
    c.arrow((0, 0), (0, A), color="ink", width=style.CTRL)
    c.label((E * A + 0.05, A / 2), "a", pos="right")
    c.arrow((L, 0), (L, B), color="ink", width=style.CTRL)
    c.label((L - E * B - 0.05, B / 2), "b", pos="left")
    # the slice
    c.label((xs + dx / 2, r1 + 0.04), r"\mathrm{d}x", pos="above", size="footnotesize")
    c.arrow((0, -B - 0.15), (xs, -B - 0.15), color="ink", width=style.CTRL, both=True, label="x", pos="below",
            at=0.5)
    c.arrow((0, -B - 0.55), (L, -B - 0.55), color="ink", width=style.CTRL, both=True, label="L", pos="below",
            at=0.5)
