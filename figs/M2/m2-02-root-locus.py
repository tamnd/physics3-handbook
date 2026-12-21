"""M2, Chapter 2, fig:dmp-root-locus. The two roots s of s^2 + gamma s + omega0^2 = 0 as gamma grows.

In units of omega0. For gamma < 2 omega0 the roots are -gamma/2 +- i omega_d, a complex pair on the circle |s| = omega0
(dashed), which they leave only at critical damping, gamma = 2 omega0, where they meet at s = -omega0. The ticks at -1 on the real axis and at +-1 on the imaginary
axis have no number, because the curve and the dots cover that place; the dots name them. For gamma >
2 omega0 they are real and move apart: one toward 0, slowly, the other toward minus infinity. The dots are the roots at
gamma/omega0 = 0, 1, 2 and 3; at 3 they are -0.382 and -2.618.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def roots(g: float):
    """The two roots for omega0 = 1, as complex numbers."""
    d = complex(g * g / 4 - 1) ** 0.5
    return -g / 2 + d, -g / 2 - d


r3 = roots(3.0)
assert abs(r3[0].real + 0.382) < 1e-3 and abs(r3[1].real + 2.618) < 1e-3
assert all(abs(abs(r) - 1) < 1e-12 for g in np.linspace(0, 1.99, 50) for r in roots(g))

ALT = ("The complex plane of the root s, in units of omega zero. With no damping the two roots sit on the imaginary "
       "axis at plus and minus i. As the damping grows they move along a circle of radius 1 into the left "
       "half of the plane, and meet on the real axis at minus 1 at critical damping. With more damping they split "
       "along the real axis: one moves toward 0 and the other toward the left.")


@figure("m2-02-root-locus", size=(FULL, 2.7), alt=ALT)
def root_locus(c):
    f = ph.Frame(c, (-4.3, 0.7), (-1.35, 1.35))
    f.axes(r"\mathrm{Re}\,s/\omega_0", r"\mathrm{Im}\,s/\omega_0", xticks=[-4, -3, -2, -1, 0], yticks=[-1, 1],
           xticklabels=["-4", "-3", "-2", "", "0"], yticklabels=["", ""], xat=0, yat=0, grid=False, over=0.2)
    th = np.linspace(math.pi / 2, 3 * math.pi / 2, 100)
    c.path(np.c_[np.cos(th), np.sin(th)], color="muted", width=style.CTRL, dash="dashed")
    g = np.linspace(0, 2, 200)
    up = np.array([roots(x)[0] for x in g])
    c.path(np.c_[up.real, up.imag], color="accent", width=style.CURVE)
    c.path(np.c_[up.real, -up.imag], color="accent", width=style.CURVE)
    g2 = np.linspace(2, 8.6, 300)
    sp = np.array([roots(x)[0].real for x in g2])
    sm = np.array([roots(x)[1].real for x in g2])
    c.path(np.c_[sp, 0 * sp], color="accent", width=style.CURVE)
    keep = sm >= -4.3
    c.path(np.c_[sm[keep], 0 * sm[keep]], color="accent", width=style.CURVE)
    # arrows in the direction of growing gamma
    for z0, z1 in [(roots(0.6)[0], roots(0.8)[0]), (np.conj(roots(0.6)[0]), np.conj(roots(0.8)[0]))]:
        c.arrow((z0.real, z0.imag), (z1.real, z1.imag), color="accent", width=style.VECTOR)
    c.arrow((-0.62, 0.0), (-0.45, 0.0), color="accent", width=style.VECTOR)
    c.arrow((-1.75, 0.0), (-2.0, 0.0), color="accent", width=style.VECTOR)
    for gv, name in [(0.0, r"\gamma = 0"), (1.0, r"\gamma = \omega_0"), (3.0, "")]:
        for z in roots(gv):
            c.point((z.real, z.imag), color="ink", r=1.9)
        z = roots(gv)[0]
        if gv < 2:
            c.label((z.real, z.imag), name, pos="above left" if gv else "right")
    c.point((-1.0, 0.0), color="ink", r=1.9)
    c.label((-1.0, 0.0), r"\gamma = 2\,\omega_0", pos="above left")
    c.label((r3[1].real, 0.0), r"\gamma = 3\,\omega_0", pos="above")
    c.label((r3[0].real, 0.0), r"\gamma = 3\,\omega_0", pos="below", gap=4)
