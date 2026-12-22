"""A1, Chapter 2, fig:ems-eclipse-kinds. The three kinds of eclipse, side views not to scale with the Sun at the top
and the shadows pointing down, away from it. (a) A total eclipse of the Sun: the umbra of the Moon reaches the
Earth, and around it the penumbra gives a partial eclipse. (b) An annular eclipse of the Sun: the Moon is farther
from the Earth, its umbra ends before the Earth, and the cone beyond the tip gives a ring of Sun around the Moon.
(c) An eclipse of the Moon: the Moon at three heights in the shadow of the Earth, in the penumbra only (penumbral),
across the edge of the umbra (partial) and inside the umbra (total).

The cones are the exact common tangents of the two circles, as in fig:ems-umbra (@eq:ems-umbra-length and
@eq:ems-shadow-radii), on made-up sizes: the Sun of radius 1, the Moon of radius 0.2 at 4.7 (a) and 3.9 (b) from
the Sun, the Earth of radius 1 with its surface at 5.3; in (c) the Earth of radius 0.55 at 3 and the Moon at 4.5,
with the umbra there 2.65 times the radius of the Moon, as the text gives for the real Earth and Moon. The program
also checks the numbers of the text: the umbra of the Moon, 373600 km long with the Sun at 1.4921e8 km, ends short
of the ground when the Moon is at its mean distance (378000 km from the nearest ground) and reaches it at the
least distance of 2026 and 2027, 356700 km.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import FILL, FULL, figure, style, tint

# the numbers of the text: the umbra of the Moon falls short at the mean distance and reaches the ground when near
L_MOON = k.umbra_length(1.4921e8, k.R_M)
assert round(L_MOON, -2) == 373600
assert L_MOON < k.D_MOON - round(k.R_E) and round(k.D_MOON - k.R_E, -3) == 378000     # annular at the mean distance
assert L_MOON > 356700 - k.R_E                                                       # total at the least distance
RU_E = k.shadow_radii(k.D_MOON, 1.49598e8, 6371.0)[0]
assert round(RU_E / k.R_M, 2) == 2.65

# the drawing, in axis coordinates (s along the axis from the centre of the Sun, h across it)
RS = 1.0                         # the Sun
RM = 0.2                         # the Moon in (a) and (b)
DM = {"a": 4.7, "b": 3.9}        # the distance of the Moon from the Sun in (a) and (b)
RE, SE = 1.0, 5.3                # the Earth in (a) and (b), and the distance of its surface
CE = SE + RE                     # the centre of the Earth
DC, RC = 3.0, 0.55               # the Earth in (c)
SC = 4.5                         # the distance of the Moon from the Sun in (c)
S0, S1, H = -1.2, 7.4, 2.0       # the window: s from S0 to S1, h from -H to H

UMBRA, ANTUMBRA, PENUMBRA = tint("muted", 0.4), tint("muted", 0.62), tint("muted", 0.84)


def tangents(D: float, R: float) -> dict:
    """The common tangents of the Sun and a sphere of radius R at the distance D, as pairs of points (on the Sun,
    on the sphere) in (s, h): the outer ones meet at the tip of the umbra, D + L; the inner ones cross the axis at
    D RS/(RS + R)."""
    L = D * R / (RS - R)
    xi = D * RS / (RS + R)
    a, b = math.acos(RS / (D + L)), math.acos(R / L)
    a2, b2 = math.acos(RS / xi), math.acos(R / (D - xi))
    out = {"L": L, "tip": D + L, "xi": xi}
    for sign in (1, -1):
        out[("outer", sign)] = (np.array([RS * math.cos(a), sign * RS * math.sin(a)]),
                                np.array([D + R * math.cos(b), sign * R * math.sin(b)]))
        out[("inner", sign)] = (np.array([RS * math.cos(a2), sign * RS * math.sin(a2)]),
                                np.array([D - R * math.cos(b2), -sign * R * math.sin(b2)]))
    # each line touches both circles: the radius to the point is at right angles to the line
    for kind in ("outer", "inner"):
        for sign in (1, -1):
            p, q = out[(kind, sign)]
            assert abs(np.dot(p, q - p)) < 1e-9 and abs(np.dot(q - (D, 0.0), q - p)) < 1e-9
    return out


def at(line, s: float) -> np.ndarray:
    """The point of the line (p, q) at the distance s along the axis."""
    p, q = line
    return np.array([s, p[1] + (q[1] - p[1]) * (s - p[0]) / (q[0] - p[0])])


def hit(line, centre: float, r: float) -> np.ndarray:
    """The first point where the line (p, q), followed from p past q, meets the circle of radius r about (centre, 0)."""
    p, q = line
    u = (q - p) / np.linalg.norm(q - p)
    w = p - (centre, 0.0)
    b, c = np.dot(u, w), np.dot(w, w) - r * r
    return p + (-b - math.sqrt(b * b - c)) * u


def pg(p) -> tuple[float, float]:
    """The page point of (s, h): h across, s down."""
    return float(p[1]), -float(p[0])


def body(c, s: float, r: float, night: bool = True):
    """A sphere at s on the axis, lit from the Sun above: the day half white, the night half grey, an ink limb."""
    c.circle(pg((s, 0.0)), r, color=None, fill="white")
    if night:
        t = np.linspace(math.pi, 2 * math.pi, 40)
        c.path([(r * math.cos(a), -s + r * math.sin(a)) for a in t], color=None, closed=True,
               fill=tint("muted", 0.55))
    c.circle(pg((s, 0.0)), r, color="ink", width=style.VECTOR)


def angle_on(p, centre: float) -> float:
    """The angle in degrees of the point p (in (s, h)) seen from the centre of the Earth on the page."""
    x, y = pg(p)
    return math.degrees(math.atan2(y + centre, x))


def spot(c, p, q, centre: float, r: float, color: str):
    """A thick arc of the ground of the Earth between the points p and q of its surface."""
    a, b = sorted((angle_on(p, centre), angle_on(q, centre)))
    c.arc(pg((centre, 0.0)), r, a, b, color=color, width=2.6)


def sun(c):
    k.sun(c, (0.0, 0.0), r=RS, rays=16, ray=0.1)
    c.text((0.0, 0.0), "Sun", color="white")


def sun_shadow(c, kind: str):
    """Panels (a) and (b): the Sun, the Moon, its shadow and the Earth."""
    c.view(-H, H, -S1, -S0)
    D = DM[kind]
    t = tangents(D, RM)
    up, dn = t[("outer", 1)], t[("outer", -1)]
    pu, pd = t[("inner", -1)], t[("inner", 1)]          # the upper (h > 0) and the lower edge of the penumbra
    tip = np.array([t["tip"], 0.0])
    c.path([pg(p) for p in (pu[1], at(pu, CE), at(pd, CE), pd[1])], color=None, closed=True, fill=PENUMBRA,
           layer=FILL)
    if kind == "b":
        c.path([pg(p) for p in (tip, at(up, CE), at(dn, CE))], color=None, closed=True, fill=ANTUMBRA, layer=FILL)
    c.path([pg(p) for p in (up[1], tip, dn[1])], color=None, closed=True, fill=UMBRA, layer=FILL)
    hits = {key: hit(t[key], CE, RE) for key in (("outer", 1), ("outer", -1), ("inner", 1), ("inner", -1))}
    for key, p in hits.items():
        c.path([pg(t[key][0]), pg(p)], color="ink", width=style.CTRL, dash="solid" if key[0] == "outer" else "dashed")
    sun(c)
    body(c, D, RM)
    body(c, CE, RE)
    # the shadow on the ground: the middle spot (umbra in a, the cone beyond the tip in b), and the penumbra
    spot(c, hits[("inner", -1)], hits[("inner", 1)], CE, RE, tint("muted", 0.5))
    spot(c, hits[("outer", 1)], hits[("outer", -1)], CE, RE, "ink" if kind == "a" else "muted")
    c.text(pg((D, -RM - 0.22)), "Moon", pos="left", gap=1)
    c.text(pg((CE + 0.5, 0.0)), "Earth", pos="center")
    c.text(pg((CE - 0.22, 0.0)), "total" if kind == "a" else "annular", pos="center")
    c.segment(pg((CE - 0.4, 0.0)), pg((SE + 0.06, 0.0)), color="ink", width=style.CONSTR)
    q = hits[("inner", -1)]                                # the upper edge of the penumbra on the ground
    m = 0.5 * (q + max(hits[("outer", 1)], hits[("outer", -1)], key=lambda p: p[1]))
    lab = np.array([SE - 0.4, 0.5 if kind == "a" else 0.8])
    c.segment(pg(lab + (0.08, -0.06)), pg(m), color="ink", width=style.CONSTR)
    c.text(pg(lab), "partial", pos="right", gap=1)
    return t


def moon_shadow(c):
    """Panel (c): the Sun, the Earth, its shadow and the Moon at three heights."""
    c.view(-H, H, -S1, -S0)
    t = tangents(DC, RC)
    up, dn = t[("outer", 1)], t[("outer", -1)]
    pu, pd = t[("inner", -1)], t[("inner", 1)]
    tip = np.array([t["tip"], 0.0])
    c.path([pg(p) for p in (pu[1], at(pu, S1 + 0.5), at(pd, S1 + 0.5), pd[1])], color=None, closed=True,
           fill=PENUMBRA, layer=FILL)
    c.path([pg(p) for p in (up[1], tip, dn[1])], color=None, closed=True, fill=UMBRA, layer=FILL)
    for line in (up, dn):
        c.path([pg(line[0]), pg(tip)], color="ink", width=style.CTRL)
    for line in (pu, pd):
        c.path([pg(line[0]), pg(at(line, S1 + 0.5))], color="ink", width=style.CTRL, dash="dashed")
    sun(c)
    body(c, DC, RC)
    c.text(pg((DC, RC)), "Earth", pos="right", gap=3, halo=True)
    ru, rp = k.shadow_radii(SC - DC, DC, RC, RS)
    rm = ru / 2.65
    for h, name, where in MOONS:
        c.circle(pg((SC, h * ru)), rm, color="ink", width=style.VECTOR)
        if where == "right":
            c.text(pg((SC, h * ru + rm)), name, pos="right", gap=2, halo=True)
        else:
            c.text(pg((SC + (0.42 if where == "below" else -0.42), h * ru)), name, pos="center", halo=True)
    k.not_to_scale(c, pg((S1 - 0.25, 0.0)))
    return t, ru, rp, rm


# the Moons of (c): the height of the centre in units of the radius of the umbra there, the name, where the name goes
MOONS = ((-0.25, "total", "below"), (1.0, "partial", "right"), (-2.6, "penumbral", "above"))

# the checks of the drawing
TA, TB = tangents(DM["a"], RM), tangents(DM["b"], RM)
assert TA["tip"] > SE and abs(hit(TA[("outer", 1)], CE, RE)[1]) > 0.05      # (a) the umbra reaches the ground
assert TB["tip"] < SE - 0.3                                                 # (b) it ends before the ground
TC = tangents(DC, RC)
RU_C, RP_C = k.shadow_radii(SC - DC, DC, RC, RS)
RM_C = RU_C / 2.65
assert abs(RU_C - RC * (1 - (SC - DC) / TC["L"])) < 1e-12
assert TC["tip"] < S1 - 0.5                                                 # the tip of the umbra of the Earth shows
for h, name, _ in MOONS:
    lo, hi = abs(h) * RU_C - RM_C, abs(h) * RU_C + RM_C                     # the nearest and farthest edge from the axis
    inside = {"total": hi < RU_C, "partial": lo < RU_C < hi, "penumbral": lo > RU_C and hi < RP_C}
    assert inside[name], name

ALT = ("Three side views, not to scale, each with the Sun at the top as a large disc and the shadows pointing down, "
       "away from it. (a) Total eclipse of the Sun: the Moon casts a dark cone, the umbra, whose tip lies inside "
       "the Earth, so it covers a small spot at the top of the Earth, marked total. Around it the light grey "
       "penumbra covers a wider patch of ground, marked partial. (b) Annular eclipse of the Sun: the Moon is farther "
       "from the Earth, its umbra ends before the Earth, and the mid grey cone beyond the tip reaches the ground at "
       "a spot marked annular, again inside a wider partial patch. (c) Eclipse of the Moon: the Earth casts a long "
       "dark umbra that narrows to a tip and a wider light grey penumbra. Three outlines of the Moon at its "
       "distance show three eclipses: one inside the umbra, total; one across the edge of the umbra, partial; and "
       "one in the penumbra only, penumbral.")


@figure("a1-02-eclipse-kinds", size=(FULL, 3.6), panels=3, alt=ALT)
def eclipse_kinds(a, b, c):
    sun_shadow(a, "a")
    a.caption = "total eclipse"
    sun_shadow(b, "b")
    b.caption = "annular eclipse"
    moon_shadow(c)
    c.caption = "eclipse of the Moon"
