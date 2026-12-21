"""A1, Chapter 2, fig:ems-opening. The total eclipse of the Moon of 7 September 2025, as Vietnam saw it (UTC+7).

(a) The path of the centre of the Moon through the shadow of the Earth from 23:00 to 03:30, a dot every 30 min, and
the Moon to scale at each full hour, on a map of the sky that moves with the centre of the shadow (the point opposite
the Sun), north up and east left. (b) The Moon at 23:36, 23:48, 00:00, 00:12 and 00:24 as it enters the umbra, each
with the edge of the umbra drawn on past the Moon. The positions of the Sun and the Moon are those of JPL Horizons
(run le2025, geocentric, apparent, every 2 min). The radii of the shadow are those of @eq:ems-shadow-radii seen from
the Earth, enlarged by the rule of Danjon as in the NASA tables: umbra 1.01 pi_M + pi_S - s_S, penumbra 1.01 pi_M +
pi_S + s_S (pi the horizontal parallaxes, s_S the angular radius of the Sun). The umbra is 2.7 times as wide as the
Moon, and the contacts with it come at 23:27, 00:31, 01:53 and 02:56, as in the text.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import FULL, figure, tint

TZ = 7.0                                    # Vietnam time, UTC+7
ROWS = k.horizons("le2025")
T = np.array([r["jd_ut"] for r in ROWS])
T0 = k.jd(2025, 9, 7, 0, 0, tz=0.0)          # 0 h UT of 7 September 2025


def offset(r):
    """The place of the centre of the Moon from the centre of the shadow, in degrees: east and north."""
    ra0, dec0 = (r["sun_ra"] + 180.0) % 360.0, -r["sun_dec"]
    dra = (r["moon_ra"] - ra0 + 180.0) % 360.0 - 180.0
    return dra * math.cos(math.radians(dec0)), r["moon_dec"] - dec0


def radii(r):
    """The angular radii in degrees of the umbra, the penumbra and the Moon (the rule of Danjon)."""
    dm, ds = r["moon_dist"] * k.AU, r["sun_dist"] * k.AU
    pm = math.degrees(math.asin(k.R_EQ / dm))
    ps = math.degrees(math.asin(k.R_EQ / ds))
    ss = math.degrees(math.asin(k.R_SUN / ds))
    sm = math.degrees(math.asin(k.R_M / dm))
    return 1.01 * pm + ps - ss, 1.01 * pm + ps + ss, sm


OFF = np.array([offset(r) for r in ROWS])
RAD = np.array([radii(r) for r in ROWS])
HOURS = (T - T0) * 24 + TZ                  # Vietnam time in hours from 0 h on 7 September (24 is midnight)
DIST = np.hypot(OFF[:, 0], OFF[:, 1])


def at(h):
    """(east, north, r_umbra, r_penumbra, r_moon) at the Vietnam time h (hours, 24 = midnight), interpolated."""
    return tuple(float(np.interp(h, HOURS, col)) for col in (OFF[:, 0], OFF[:, 1], RAD[:, 0], RAD[:, 1], RAD[:, 2]))


def contacts():
    """The Vietnam times of the four contacts of the Moon with the umbra, U1 to U4, by linear interpolation."""
    out = []
    for g in (DIST - RAD[:, 0] - RAD[:, 2], DIST - RAD[:, 0] + RAD[:, 2]):
        for i in range(len(g) - 1):
            if g[i] * g[i + 1] < 0:
                out.append(HOURS[i] + (HOURS[i + 1] - HOURS[i]) * g[i] / (g[i] - g[i + 1]))
    return sorted(out)


U1, U2, U3, U4 = contacts()
for got, want in zip((U1, U2, U3, U4), (23 + 27 / 60, 24 + 31 / 60, 25 + 53 / 60, 26 + 56.4 / 60)):
    assert abs(got - want) < 1.0 / 60, (got, want)          # the times of the text, to the minute
MID = HOURS[int(np.argmin(DIST))]
RU, RP, RM = at(MID)[2:]
assert abs(RU - 0.736) < 0.001 and round(RP, 2) == 1.27 and round(RM, 3) == 0.269 and round(RU / RM, 1) == 2.7

PATH = [23 + 0.5 * i for i in range(10)]   # 23:00 to 03:30 every 30 min
DISCS = [23.0, 24.0, 25.0, 26.0, 27.0]     # the Moon drawn at the full hours
ENTRY = [23.6, 23.8, 24.0, 24.2, 24.4]     # 23:36 to 00:24 every 12 min
assert all(U1 < h < U2 for h in ENTRY)


def clock(h):
    m = int(round(h * 60)) % (24 * 60)
    return f"{m // 60:02d}:{m % 60:02d}"


def disc(p, r, n=180):
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([p[0] + r * np.cos(a), p[1] + r * np.sin(a)], axis=1)


def clip(poly, cen, r):
    """The part of the convex polygon poly inside the circle (cen, r), by Sutherland and Hodgman with the circle as a
    polygon of many sides."""
    out = list(map(np.asarray, poly))
    edge = disc(cen, r, 360)
    for i in range(len(edge)):
        a, b = edge[i], edge[(i + 1) % len(edge)]

        def side(p):
            return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])

        src, out = out, []
        for j in range(len(src)):
            p, q = src[j], src[(j + 1) % len(src)]
            sp, sq = side(p), side(q)
            if sp >= 0:
                out.append(p)
            if sp * sq < 0:
                out.append(p + (q - p) * sp / (sp - sq))
        if not out:
            return []
    return out


def moon(c, p, r, ucen, ru):
    """The full Moon at p, radius r: white, with its part inside the umbra (centre ucen, radius ru) in the accent."""
    c.circle(p, r, color=None, fill="white")
    part = clip(disc(p, r), ucen, ru)
    if len(part) > 2:
        c.path(part, color=None, closed=True, fill=tint("accent", 0.45))
    c.circle(p, r, color="ink", width=0.6)


ALT = ("Two panels about the total eclipse of the Moon of 7 September 2025, seen from Vietnam. Panel (a) is a map of "
       "the sky that moves with the shadow of the Earth, north up and east to the left. The shadow is two circles: "
       "the umbra, 0.74 degrees in radius, inside the penumbra, 1.27 degrees. The path of the centre of the Moon "
       "runs from the lower right to the upper left, a little south of the centre of the shadow, with a dot every "
       "30 minutes from 23:00 to 03:30. The Moon is drawn to scale at 23:00, 00:00, 01:00, 02:00 and 03:00: the "
       "part of it inside the umbra is shaded, and the whole Moon is inside from 00:31 to 01:53. Panel (b) shows the "
       "Moon at 23:36, 23:48, 00:00, 00:12 and 00:24 as the umbra covers it from the east. In each the edge of the "
       "shadow on the Moon is an arc of one circle, drawn on past the Moon, about 2.7 times as wide as the Moon.")


@figure("a1-02-opening", size=(FULL, 2.9), panels=2, ratios=(1.3, 1), share=False, alt=ALT)
def opening(a, b):
    # (a) the map that moves with the shadow: x = west, so that east is on the left
    a.circle((0, 0), RP, color="muted", width=0.5, fill=tint("muted", 0.88))
    a.circle((0, 0), RU, color="ink", width=0.6, fill=tint("muted", 0.6))
    pts = [(-e, n) for e, n, *_ in (at(h) for h in np.linspace(PATH[0], PATH[-1], 136))]
    a.path(pts, color="ink", width=0.5)
    for h in DISCS:
        e, n, ru, _, rm = at(h)
        moon(a, (-e, n), rm, (0.0, 0.0), ru)
    d = np.array(pts[-1]) - np.array(pts[0])
    d /= np.linalg.norm(d)
    nrm = np.array([-d[1], d[0]])
    nrm = nrm if nrm[1] > 0 else -nrm            # to the upper right of the path
    for i, h in enumerate(PATH):
        e, n, *_ = at(h)
        p = np.array([-e, n])
        a.point(p, r=1.3)
        if h in DISCS:
            a.text(p - (RM + 0.05) * nrm, clock(h), pos=math.degrees(math.atan2(-nrm[1], -nrm[0])), gap=1.5)
        elif h == PATH[-1]:                       # the last dot, on the limb of the Moon of 03:00
            a.text(p, clock(h), pos="above left", gap=1.5)
        else:
            a.text(p + (RM + 0.02) * nrm, clock(h), pos=math.degrees(math.atan2(nrm[1], nrm[0])), gap=1.5, halo=True)
    a.text((0.12, 0.5), "umbra")
    a.text((0.0, 0.5 * (RU + RP) + 0.02), "penumbra")
    # north and east, and a scale of one degree
    o = np.array([-1.25, -1.15])
    a.arrow(o, o + (0, 0.3), color="muted", width=0.5)
    a.arrow(o, o + (-0.3, 0), color="muted", width=0.5)
    a.text(o + (0, 0.3), "N", pos="above", gap=1.5, color="mutedtext")
    a.text(o + (-0.3, 0), "E", pos="left", gap=1.5, color="mutedtext")
    s0 = np.array([0.4, 1.32])
    a.segment(s0, s0 + (1.0, 0), color="ink", width=0.6)
    for x in (0.0, 1.0):
        a.tick(s0 + (x, 0), (0, 1), length=4)
    a.label(s0 + (0.5, 0), r"1^\circ", pos="above", gap=2)
    a.caption = "path through the shadow"

    # (b) the Moon as it enters the umbra, every 12 min, all at one scale
    R = 0.32
    spots = [(-0.85, 0.5), (0.0, 0.5), (0.85, 0.5), (-0.425, -0.55), (0.425, -0.55)]
    for h, q in zip(ENTRY, spots):
        e, n, ru, _, rm = at(h)
        s = R / rm                              # the scale of this panel, units per degree
        q = np.array(q)
        ucen = q + s * np.array([e, -n])         # the centre of the umbra seen from the Moon, east on the left
        moon(b, q, R, ucen, s * ru)
        # the edge of the umbra drawn on past the Moon, 0.16 units beyond each point where it crosses the limb
        Ru, D = s * ru, float(np.linalg.norm(q - ucen))
        half = math.degrees(math.acos((D * D + Ru * Ru - R * R) / (2 * D * Ru))) + math.degrees(0.16 / Ru)
        mid = math.degrees(math.atan2(q[1] - ucen[1], q[0] - ucen[0]))
        b.arc(ucen, Ru, mid - half, mid + half, color="muted", width=0.5, dash="dashed")
        b.text(q - (0, R + 0.12), clock(h), pos="below", gap=1)
    b.view(-1.3, 1.3, -1.15, 0.95)
    b.caption = "entering the umbra"
