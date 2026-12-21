"""E1, Chapter 3, fig:gau-patch-rest. Why the field at a conductor is sigma/eps0 and not sigma/(2 eps0). (a) A charged
plane: its field is sigma/(2 eps0) on each side, pointing away from it. (b) The surface of a charged conductor, cut
in two parts: a small patch near the points just above and just below it, and the rest of the charges. The patch
by itself acts as a plane: sigma/(2 eps0) away from it on both sides. The rest gives sigma/(2 eps0) outward at both
points, since its charges are all far away on the scale of the patch and its field is continuous across the patch.
The sum is sigma/eps0 outside and zero in the metal.

Check on a charged metal sphere (radius 1, charge per area sigma, k = 1, so sigma/(2 eps0) = 2 pi): the field of the
sphere without a cap of half-angle ALPHA, at the centre of the cap, is 2 pi (1 - sin(ALPHA/2)) (closed form, assert
against a sum over rings), and the cap gives +-2 pi at the points a height H above and below its centre (sum over
rings, assert). Outside the sum is the field kQ/r^2 = 4 pi of the whole sphere, and inside it is zero (assert)."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

ALPHA, H = 0.02, 1e-5
TWO_PI = 2 * math.pi


def rings(th, z):
    """The field along the axis at height z (sphere of radius 1 centred at 0, sigma = 1, k = 1) of the rings th."""
    dq = 2 * math.pi * np.sin(th)
    dz = z - np.cos(th)
    return dq * dz / (np.sin(th) ** 2 + dz**2) ** 1.5


def integral(y, x):
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(x)))


TH_REST = np.linspace(ALPHA, math.pi, 200001)
REST = integral(rings(TH_REST, 1.0), TH_REST) / TWO_PI
assert abs(REST - (1 - math.sin(ALPHA / 2))) < 1e-6 and abs(REST - 1) < 0.01
TH_CAP = np.concatenate([[0.0], np.geomspace(1e-9, ALPHA, 200001)])
CAP_OUT = integral(rings(TH_CAP, 1 + H), TH_CAP) / TWO_PI
CAP_IN = integral(rings(TH_CAP, 1 - H), TH_CAP) / TWO_PI
assert abs(CAP_OUT - 1) < 0.02 and abs(CAP_IN + 1) < 0.02
assert abs(CAP_OUT + REST - 2) < 0.02 and abs(CAP_IN + REST) < 0.02  # kQ/r^2 = 4 pi = 2 x 2 pi outside, 0 inside

L = 0.8  # the length of an arrow for sigma/(2 eps0)
G = 0.1  # the gap between the surface and the arrows

ALT = ("(a) A horizontal charged plane with plus signs. Three arrows above it point up and three below it point down, "
       "all of the same length, marked sigma over two epsilon zero. (b) A horizontal metal surface with plus signs, "
       "metal below and air above, and a short piece of it marked as the patch. Three columns of arrows show the "
       "field just above and just below the patch. Patch: one arrow up above it, one arrow down below it. Rest of "
       "the charges: one arrow up above and one arrow up below. Sum: one arrow twice as long up above, marked sigma "
       "over epsilon zero, and zero below.")


@figure("e1-03-patch-rest", size=(FULL, 2.3), panels=2, ratios=(1, 1.55), share=True, alt=ALT)
def patch(a, b):
    a.segment((-1.2, 0), (1.2, 0), color="accent", width=style.CURVE * 1.6)
    for x in np.linspace(-1.05, 1.05, 8):   # between the arrows
        a.label((x, 0), "+", pos="center", color="accent", gap=0, halo=True)
    for x in (-0.6, 0.0, 0.6):
        a.arrow((x, G), (x, G + L), color="ink", width=style.VECTOR)
        a.arrow((x, -G), (x, -G - L), color="ink", width=style.VECTOR)
    a.label((0.6, G + L / 2), r"\dfrac{\sigma}{2\varepsilon_0}", pos="right", gap=3)
    a.label((0.6, -G - L / 2), r"\dfrac{\sigma}{2\varepsilon_0}", pos="right", gap=3)
    a.caption = "a charged plane"

    b.path([(-1.9, 0), (1.9, 0), (1.9, -1.2), (-1.9, -1.2)], color=None, closed=True, fill=tint("muted", 0.75),
           layer=0)
    b.segment((-1.9, 0), (1.9, 0), color="ink", width=style.VECTOR)
    b.segment((-1.55, 0), (1.55, 0), color="accent", width=style.CURVE * 1.6)
    for x in np.linspace(-1.575, 1.575, 10):   # between the columns of arrows
        b.label((x, -0.14), "+", pos="center", color="accent", gap=0)
    cols = ((-1.0, "patch", "accent", (CAP_OUT, CAP_IN)), (0.0, "rest", "ink", (REST, REST)),
            (1.0, "sum", "ink", (CAP_OUT + REST, CAP_IN + REST)))
    for x, name, col, (up, down) in cols:
        for y0, e in ((G, up), (-G, down)):
            n = round(e)  # in units of sigma/(2 eps0): -1, 0, 1 or 2
            if n == 0:
                b.label((x, y0 - L / 2), "0", pos="center")
                continue
            if y0 > 0:
                b.arrow((x, y0), (x, y0 + n * L), color=col, width=style.VECTOR)
            elif n > 0:
                b.arrow((x, y0 - n * L), (x, y0), color=col, width=style.VECTOR)
            else:
                b.arrow((x, y0), (x, y0 + n * L), color=col, width=style.VECTOR)
        b.text((x, G + 2 * L + 0.1), r"\strut " + name, pos="above", color=col)
    b.label((1.0, G + L), r"\dfrac{\sigma}{\varepsilon_0}", pos="right", gap=3)
    b.text((-1.7, 0.45), "air", pos="center", color="mutedtext")
    b.text((-1.6, -0.95), "metal", pos="center", color="mutedtext")
    b.caption = "the surface of a conductor"
