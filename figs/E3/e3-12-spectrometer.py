"""E3, Chapter 12, fig:grt-spectrometer. Two grating spectrometers seen from above, sketches not to scale.

(a) A slit (two dark jaws with a gap at y = 0) at x = 0 stands in the focal plane of a collimator lens at x = F_C =
1.3, its focal length f_c marked below them. The light spreads from the slit to the lens (pale) and leaves it as a
beam of half-width HB = 0.3, parallel to the axis, which falls square on a transmission grating at x = 2.15. Behind
the grating two wavelengths leave as two parallel bundles: 450 nm (blue) at 20 degrees and 650 nm (red) at 36 degrees
from the normal, coloured by wl_hex of _e3_12 (longer waves turn more). A camera lens, its axis at 28 degrees, stands
1.3 from the middle of the grating, and the sensor stands in its focal plane, 0.75 behind it, square to its axis. Each
bundle hits the lens across its width and converges to the point CL + f u_c + f tan(theta - 28 deg) n_c of the sensor
(the rule of a thin lens for a parallel bundle, asserted: both points lie on the sensor, 0.21 apart, and every ray
meets the lens inside its half-height 0.5). The two points are the two images of the slit.
(b) A camera close to a grating: the grating along the x axis, lit square on from below (two arrows), its normal
dashed at the left edge of the strip. One order leaves at theta_m = 50 degrees as a beam of width D = 0.5 into the
pupil of a camera 0.95 along the beam (a stop with the pupil, a lens in it, the body of the camera behind); the beam
comes from the strip of the grating between the two rays that graze the edges of the pupil, of length W = D /
cos(theta_m) = 0.778 (asserted from the drawn points). D is marked across the beam in front of the pupil, and W along
the grating, below it; theta_m is marked between the normal and the left edge of the beam; the beam ends at the pupil,
square to it.
"""

import math

import numpy as np

from _e3_03 import glass
from _e3_12 import W, wl_hex
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

# (a)
F_C, GX, HB = 1.3, 2.15, 0.3
TC, LC, FCAM, HL = 28.0, 1.3, 0.75, 0.5
BUNDLES = ((450.0, 20.0), (650.0, 36.0))


def unit(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


UC = unit(TC)
NC = np.array([-UC[1], UC[0]])
G = np.array([GX, 0.0])
CL = G + LC * UC
SENSOR = CL + FCAM * UC


def hit_lens(p, u):
    """The point where the ray p + t u meets the plane of the camera lens (through CL, square to UC)."""
    t = float(np.dot(CL - p, UC) / np.dot(u, UC))
    return p + t * u


def focus(theta):
    return SENSOR + FCAM * math.tan(math.radians(theta - TC)) * NC


_f = [focus(t) for _, t in BUNDLES]
assert all(abs(float(np.dot(q - SENSOR, NC))) < 0.35 for q in _f)
assert round(float(np.linalg.norm(_f[1] - _f[0])), 2) == 0.21
for _, _t in BUNDLES:
    for _y in (-HB, HB):
        assert abs(float(np.dot(hit_lens(np.array([GX, _y]), unit(_t)) - CL, NC))) < HL

# (b)
TM, DP, LP = 50.0, 0.5, 0.95
UB = np.array([math.sin(math.radians(TM)), math.cos(math.radians(TM))])
NB = np.array([UB[1], -UB[0]])
WS = DP / math.cos(math.radians(TM))
_e0, _e1 = np.array([-WS / 2, 0.0]), np.array([WS / 2, 0.0])
assert abs(abs(float(np.dot(_e1 - _e0, NB))) - DP) < 1e-12 and round(WS, 3) == 0.778
# the two edge rays meet the plane of the pupil (through LP UB, square to UB) at its two edges
_p0, _p1 = _e0 + float(np.dot(LP * UB - _e0, UB)) * UB, _e1 + float(np.dot(LP * UB - _e1, UB)) * UB
assert all(abs(abs(float(np.dot(_q - LP * UB, NB))) - DP / 2) < 1e-12 for _q in (_p0, _p1))
assert abs(float(np.linalg.norm(_p1 - _p0)) - DP) < 1e-12

ALT = ("Two sketches seen from above, not to scale. (a) At the left a narrow slit stands in the focal plane of a "
       "lens, the collimator, at the distance f c. The light spreads from the slit to the lens and leaves it as a "
       "parallel beam that falls square on a transmission grating. Behind the grating two parallel bundles leave at "
       "two angles, a blue one turned less and a red one turned more, into a camera lens whose axis points between "
       "them. The lens brings each bundle to its own point on a sensor in its focal plane: two images of the slit. "
       "(b) A grating along the bottom, lit from below, with its normal dashed. A parallel beam leaves it at the "
       "angle theta m into the pupil of a camera close by. The width D of the pupil is marked across the beam, and "
       "the strip of the grating that feeds the pupil, W = D over cos theta m, is marked along the grating.")


def lens_at(c, centre, u, half, b=0.06):
    """A thin convex lens centred at `centre`, its axis along the unit vector u, of half-height `half`."""
    n = np.array([-u[1], u[0]])
    ts = np.linspace(-half, half, 41)
    pts = [centre + (b * (1 - (t / half) ** 2) + 0.01) * u + t * n for t in ts] + \
          [centre - (b * (1 - (t / half) ** 2) + 0.01) * u + t * n for t in ts[::-1]]
    glass(c, pts)
    c.polygon(pts, color="ink", width=style.VECTOR)


@figure("e3-12-spectrometer", size=(W(1.0), 2.3), panels=2, share=True, ratios=(1.45, 1.0), alt=ALT)
def spectrometer(a, b):
    # (a) the light from the slit to the collimator and on to the grating, pale
    a.polygon([(0.0, 0.0), (F_C, HB), (F_C, -HB)], fill="light", color=None, layer=FILL)
    a.polygon([(F_C, HB), (GX, HB), (GX, -HB), (F_C, -HB)], fill="light", color=None, layer=FILL)
    for y in (HB, -HB):
        a.segment((0.0, 0.0), (F_C, y), color="ink", width=style.CTRL)
        a.segment((F_C, y), (GX, y), color="ink", width=style.CTRL)
    a.arrow((F_C + 0.2, 0.0), (F_C + 0.55, 0.0), color="ink", width=style.CTRL)
    # the two bundles behind the grating, each to its own point on the sensor
    for lam, th in BUNDLES:
        col = wl_hex(lam)
        u = unit(th)
        p0, p1 = np.array([GX, HB]), np.array([GX, -HB])
        h0, h1 = hit_lens(p0, u), hit_lens(p1, u)
        q = focus(th)
        a.polygon([p0, h0, q, h1, p1], fill=col, color=None, opacity=0.3, layer=FILL)
        for p, h in ((p0, h0), (p1, h1)):
            a.segment(p, h, color=col, width=style.CTRL)
            a.segment(h, q, color=col, width=style.CTRL)
        a.arrow(G + 0.35 * u, G + 0.7 * u, color=col, width=style.VECTOR)
        a.point(q, r=1.8)
    # the slit, the collimator, the grating
    for s in (1, -1):
        a.segment((0.0, s * 0.04), (0.0, s * 0.4), color="ink", width=2.2)
    a.text((0.0, 0.4), "slit", pos="above", gap=2)
    lens_at(a, np.array([F_C, 0.0]), np.array([1.0, 0.0]), 0.42)
    a.text((F_C, 0.42), "collimator", pos="above", gap=2)
    ph.dimension(a, (0.0, -0.42), (F_C, -0.42), r"f_\mathrm{c}", offset=-0.15, color="ink")
    a.polygon([(GX - 0.03, -0.5), (GX + 0.03, -0.5), (GX + 0.03, 0.5), (GX - 0.03, 0.5)], fill="light",
              color="ink", width=style.CTRL)
    for y in np.linspace(-0.45, 0.45, 10):
        a.segment((GX - 0.03, y), (GX + 0.03, y), color="ink", width=style.CONSTR)
    a.text((GX, -0.5), "grating", pos="below", gap=2)
    # the camera lens and the sensor
    lens_at(a, CL, UC, HL)
    a.text(CL + HL * NC, "camera lens", pos="above left", gap=2)
    a.segment(SENSOR + 0.35 * NC, SENSOR - 0.35 * NC, color="ink", width=2.2)
    a.text(SENSOR - 0.35 * NC, "sensor", pos="below right", gap=2)

    # (b) the grating, lit from below, and the beam into the pupil
    b.polygon([(-1.15, -0.03), (1.15, -0.03), (1.15, 0.03), (-1.15, 0.03)], fill="light", color="ink",
              width=style.CTRL)
    for x in np.linspace(-1.1, 1.1, 23):
        b.segment((x, -0.03), (x, 0.03), color="ink", width=style.CONSTR)
    for x in (-0.95, 0.95):
        b.arrow((x, -0.6), (x, -0.08), color="ink", width=style.VECTOR)
    col = wl_hex(589.3)
    p = LP * UB
    b.polygon([_e0, _e1, _p1, _p0], fill=col, color=None, opacity=0.35, layer=FILL)
    for e, q in ((_e0, _p0), (_e1, _p1)):
        b.segment(e, q, color="ink", width=style.CTRL)
        b.arrow(e, e + 0.45 * UB, color="ink", width=style.CTRL)
    b.segment(_e0, _e0 + (0.0, 1.2), color="ink", width=style.CTRL, dash="dashed")
    b.angle(_e0, UB, (0.0, 1.0), r"\theta_m", r=18)
    # the camera: the stop with the pupil, the lens in it, the body behind
    for s in (1, -1):
        b.segment(p + s * (DP / 2 + 0.01) * NB, p + s * (DP / 2 + 0.2) * NB, color="ink", width=2.2)
    lens_at(b, p, UB, DP / 2, b=0.05)

    def q(sl, t):
        return p + sl * UB + t * NB
    b.polygon([q(0.0, 0.7), q(0.55, 0.7), q(0.55, -0.7), q(0.0, -0.7)], color="ink", width=style.VECTOR)
    b.text(q(0.55, 0.0), "camera", pos="above right", gap=2)
    ph.dimension(b, q(-0.12, DP / 2), q(-0.12, -DP / 2), "D", offset=0.0, color="ink")
    ph.dimension(b, _e0, _e1, r"W = D/\cos\theta_m", offset=-0.25, color="ink")
