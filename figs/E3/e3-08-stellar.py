"""E3, Chapter 8, fig:coh-stellar. Michelson's stellar interferometer, not to scale.

(a) The layout, seen from the side. The parallel light of the star comes down from above onto the outer mirrors M1
and M4, at 45 degrees on the steel beam across the top of the telescope, a distance d apart. They send it along the
beam to the inner mirrors M2 and M3, also at 45 degrees, which send both beams down into the tube. The telescope is
the 100-inch reflector at Mount Wilson, drawn by its concave primary mirror at the bottom of the tube, a parabola of
focal length 1.25 (in the units of the sketch). It reflects the two beams back up and brings them together in its
focus, where a strip of grey shows the fringes. The further small mirrors that take the light out to the eyepiece
are left out.

(b) The visibility against the spacing d of the outer mirrors, from 0 to 4.5 m, for a uniform disc,
V = |2 J1(u) / u| with u = pi d theta_s / lambda (eq:coh-disc), at lambda = 575 nm. The angular diameter is taken as
theta_s = 1.22 x 575 nm / 3.07 m = 2.285e-7 rad, the value of ex:coh-betelgeuse (the text gives 2.28e-7 rad; within
0.5 percent, asserted), so that the first zero, at u = 3.8317 (the first zero of J1), falls at d = 3.0692 m, which
rounds to the 3.07 m of the text (asserted). J1 is computed from its integral J1(u) = (1/pi) int_0^pi cos(t - u sin t)
dt by the trapezoid rule on 257 points, checked against its series at u = 0.5.
"""

import math

import numpy as np

from _e3_07 import W, grey, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

# ---------------------------------------------------------------------------------------------- (b) the model
LAM = 575e-9
D0 = 3.07
THETA = 1.22 * LAM / D0
DM = 4.5
_T = np.linspace(0.0, math.pi, 257)
_WT = np.full(_T.size, _T[1] - _T[0])
_WT[[0, -1]] *= 0.5


def j1(u):
    """The Bessel function J1 by its integral (see the docstring); u a number or an array."""
    u = np.atleast_1d(np.asarray(u, float))
    return (np.cos(_T[None, :] - u[:, None] * np.sin(_T)[None, :]) @ _WT) / math.pi


def vis(d):
    u = math.pi * np.atleast_1d(np.asarray(d, float)) * THETA / LAM
    out = np.ones_like(u)
    nz = u != 0
    out[nz] = 2 * j1(u[nz]) / u[nz]
    return np.abs(out)


def _zero(f, lo, hi):
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return 0.5 * (lo + hi)


_u = 0.5
assert abs(float(j1(_u)[0]) - (_u / 2 - _u ** 3 / 16 + _u ** 5 / 384 - _u ** 7 / 18432)) < 1e-8
U0 = _zero(lambda u: float(j1(u)[0]), 3.0, 4.5)
DZ = U0 * LAM / (math.pi * THETA)
assert abs(U0 - 3.8317) < 1e-4
assert abs(THETA / 2.28e-7 - 1) < 0.005 and round(DZ, 2) == 3.07
assert round(1.22 * LAM / 2.28e-7, 3) == 3.077

# ---------------------------------------------------------------------------------------------- (a) the layout
XO, XI = 1.8, 0.45          # the outer and inner mirrors, at x = -+XO and -+XI on the line y = 0
HM = 0.2                    # half the length of a mirror
YTOP = 1.35                 # where the starlight is drawn from
TW = 0.75                   # half the width of the tube
YP, FM, YB = -2.55, 1.25, -2.75    # the vertex of the primary mirror, its focal length, the bottom of the tube
YF = YP + FM                        # the focus
HMP = 0.65                          # half the width of the primary mirror
NFR = 60                    # the slices of the strip of fringes

ALT = ("Two panels. (a) A side view, not to scale, of Michelson's stellar interferometer. Parallel light from a star "
       "comes down from above onto two outer mirrors, M1 on the left and M4 on the right, a distance d apart at the "
       "two ends of a horizontal steel beam. They are tilted at 45 degrees and send the light inward along the beam to "
       "two inner mirrors, M2 and M3, near the middle, which send both beams down into the tube of a telescope below "
       "the beam. A concave mirror at the bottom of the tube reflects the two beams back up and brings them together "
       "in its focus, where a small strip of light and dark bands shows the fringes. (b) A graph of the visibility of the fringes, from 0 to 1, against the spacing "
       "d of the outer mirrors, from 0 to 4.5 metres, for a uniform disc with the angular diameter of Betelgeuse at "
       "575 nanometres. The curve starts at 1, falls to zero at 3.07 metres, marked by a dot and a dotted line, and "
       "rises to a small lobe beyond.")


def mirror(c, p, slope):
    """A mirror at 45 degrees at p: slope -1 for one that turns light from above to the right (or from the left
    down), +1 for its mirror image."""
    p = np.asarray(p, float)
    u = np.array([1.0, slope]) / math.sqrt(2)
    c.segment(p - HM * u, p + HM * u, color="ink", width=2.0)


@figure("e3-08-stellar", size=(W(1.0), 2.6), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def stellar(a, b):
    # ------------------------------------------------------------------------------------- (a) the layout
    beam = [(-XO - 0.35, -0.28), (XO + 0.35, -0.28), (XO + 0.35, -0.14), (-XO - 0.35, -0.14)]
    a.polygon(beam, color="ink", width=style.CTRL, fill="muted!35")
    tube = [(-TW, -0.28), (-TW, YB), (TW, YB), (TW, -0.28)]
    a.path(tube, color="ink", width=1.2)
    # the concave primary mirror, y = YP + x^2 / (4 FM)
    xm = np.linspace(-HMP, HMP, 41)
    face = [(x, YP + x * x / (4 * FM)) for x in xm]
    a.polygon(face + [(HMP, YP - 0.1), (-HMP, YP - 0.1)], color=None, fill="muted!45")
    a.path(face, color="ink", width=2.0)
    ym = YP + XI * XI / (4 * FM)
    for s in (-1, 1):
        ray(a, (s * XO, YTOP), (s * XO, 0.0), at=0.45)
        ray(a, (s * XO, 0.0), (s * XI, 0.0), at=0.5)
        ray(a, (s * XI, 0.0), (s * XI, ym), at=0.55)
        ray(a, (s * XI, ym), (0.0, YF), at=0.45)
        mirror(a, (s * XO, 0.0), s)
        mirror(a, (s * XI, 0.0), s)
    # the fringes in the focus
    xs = np.linspace(-0.28, 0.28, NFR + 1)
    for x0, x1 in zip(xs[:-1], xs[1:]):
        v = math.cos(math.pi * 0.5 * (x0 + x1) / 0.08) ** 2
        a.path([(x0, YF - 0.06), (x1 + 0.003, YF - 0.06), (x1 + 0.003, YF + 0.06), (x0, YF + 0.06)], color=None,
               fill=grey(v), closed=True)
    a.polygon([(-0.28, YF - 0.06), (0.28, YF - 0.06), (0.28, YF + 0.06), (-0.28, YF + 0.06)], color="ink",
              width=style.CONSTR)
    a.text((0.0, YF + 0.06), "fringes", pos="above", gap=3)
    a.text((0.0, YB), "concave mirror", pos="below", gap=3)
    a.text((TW, -1.9), "telescope", pos="right", gap=4)
    a.text((XO - 0.2, -0.28), "steel beam", pos="below", gap=3)
    a.text((0.0, YTOP), "starlight", pos="above", gap=3)
    a.label((-XO - HM / math.sqrt(2), 0.0), "M_1", pos="left", gap=3)
    a.label((XO + HM / math.sqrt(2), 0.0), "M_4", pos="right", gap=3)
    a.label((-XI, HM / math.sqrt(2)), "M_2", pos="above", gap=2)
    a.label((XI, HM / math.sqrt(2)), "M_3", pos="above", gap=2)
    ph.dimension(a, (-XO, 0.55), (XO, 0.55), "d", ext=False)
    a.caption = "the layout"
    # ------------------------------------------------------------------------------------- (b) the visibility
    f = ph.Frame(b, (0, DM), (0, 1), box=(0, 0, 2.7, 2.2))
    f.axes("d", r"\mathcal{V}", "m", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1], grid=False)
    d = np.linspace(0, DM, 901)
    f.curve((d, vis(d)), color="accent", width=style.CURVE)
    f.point(DZ, 0.0, color="accent", r=2.2)
    b.segment(f(DZ, 0.0), f(DZ, 0.3), color="muted", width=style.CONSTR, dash="dotted")
    b.label(f(DZ, 0.3), r"3.07\ \mathrm{m}", pos="above", color="accent", gap=2)
    b.caption = r"uniform disc, $575\ \mathrm{nm}$"
