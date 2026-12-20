"""E1, Chapter 3, fig:gau-symmetry-fails. Where the symmetry fails: a rod of length 2h with charge lambda per length.
(a) The field on a cylinder of radius rho = 0.5h round the rod, summed from 2000 short pieces of the rod (Coulomb's
law only): near the middle it is nearly radial, near the ends it tilts and the radial part falls. The flux through
the cylinder is still q_enc/eps0, but E is not the same everywhere on it, so Gauss's law by itself does not give E.
(b) The radial part E_rho on the cylinder, as a fraction of the infinite-line value 2k lambda/rho, against z/h, for
rho = 0.1h and 0.5h, from the closed form (assert against the sum). At the middle of a long rod (rho = 0.1h) the
line formula is good to 0.5 percent (assert)."""

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style

N = 2000
ZQ = -1 + (np.arange(N) + 0.5) * 2 / N  # the pieces of the rod, h = 1, lambda = 1, k = 1
DQ = 2 / N


def esum(rho, z):
    """The field (E_rho, E_z) at (rho, z) from the sum over the pieces."""
    d = np.stack([np.full(N, rho), z - ZQ], axis=1)
    r3 = ((d * d).sum(axis=1)) ** 1.5
    return (DQ * d / r3[:, None]).sum(axis=0)


def erho(rho, z):
    """The closed form of the radial part for a rod from -1 to 1, as a fraction of 2/rho."""
    return 0.5 * ((1 - z) / np.hypot(1 - z, rho) + (1 + z) / np.hypot(1 + z, rho))


for z in (0.0, 0.7, 1.0, 1.6):
    assert abs(esum(0.5, z)[0] / (2 / 0.5) - erho(0.5, z)) < 1e-4
assert abs(erho(0.1, 0.0) - 1) < 0.005

ZS = np.linspace(-2, 2, 401)

ALT = ("(a) A charged rod drawn as a short horizontal bar, with a dashed rectangle round it that is the side view of a "
       "cylinder. Field arrows on the cylinder point straight out near the middle of the rod, and tilt outward and "
       "get shorter near and past the ends. (b) A graph of the radial field on the cylinder against the position "
       "along the rod, as a fraction of the value for an infinite line: for a thin cylinder it is close to 1 along "
       "most of the rod and drops to one half at the ends; for a wide cylinder it is lower along the rod, and a little "
       "higher beyond its ends.")


@figure("e1-03-symmetry-fails", size=(FULL, 2.3), panels=2, ratios=(1.1, 1.4), share=False, alt=ALT)
def fails(a, b):
    a.path([(-1, 0), (1, 0)], color="accent", width=3.0)
    a.label((0, 0), r"\lambda", pos="below", color="accent", gap=5)
    a.path([(-1.6, -0.5), (1.6, -0.5), (1.6, 0.5), (-1.6, 0.5)], color="accent", dash="dashed", closed=True,
           width=style.VECTOR)
    for z in np.linspace(-1.5, 1.5, 9):
        for s in (1, -1):
            e = esum(0.5, z)
            v = 0.09 * np.array([e[1], s * e[0]])
            a.arrow((z, s * 0.5), (z + v[0], s * 0.5 + v[1]), width=style.VECTOR)
    a.label((1.6, 0.5), "S", pos="above right", color="accent")
    a.caption = "the field on a cylinder"

    f = Frame(b, (-2, 2), (0, 1.1), (0, 0, 3.6, 2.4))
    f.axes(r"z/h", r"E_r/(2k\lambda/r)", xticks=(-2, -1, 0, 1, 2), yticks=(0, 0.25, 0.5, 0.75, 1))
    f.vline(-1, color="muted", width=style.CTRL, dash="dashed")
    f.vline(1, color="muted", width=style.CTRL, dash="dashed")
    f.curve(ZS, erho(0.1, ZS), color="accent")
    f.curve(ZS, erho(0.5, ZS), color="accent", dash="dashed")
    b.label(f(-0.45, erho(0.1, -0.45)), r"r = 0.1h", pos="above", color="accent", halo=True, gap=5)
    b.label(f(0, erho(0.5, 0)), r"r = 0.5h", pos="below", color="accent", halo=True, gap=6)
    b.text(f(1, 1.1), "end of rod", pos="above", color="mutedtext")
    b.caption = "the radial part"
