"""E4, Chapter 2, fig:mpl-precession. The precession of the equinoxes: the torque on the bulge, the cone of the axis.

(a) A cut through the axis of the Earth and the Sun, the plane of the orbit horizontal. The Earth is an ellipse of
semi-axes 1 and C_AX = 0.72 (the bulge drawn far too large; the true flattening is 1/298), its axis u tilted by
eps = 23.44 deg from the normal, the north pole leaning away from the Sun (a solstice). The sphere of radius C_AX is
drawn lighter, so that the bulge shows as the two darker crescents. The Sun, drawn far too close, is at (-D_SUN, 0).
The grey arrows are its pull on the near and the far end of the bulge, of length proportional to 1/s^2 with s the
distance to the Sun. The near end is pulled harder, and the two curved arrows show the turn that the torque drives,
which brings the equator toward the plane of the orbit (counterclockwise on the page). C omega is along u (accent).
(b) The same in space, from the azimuth -60 deg and the elevation 16 deg: the normal of the orbit vertical, the plane
of the orbit as a light circle, the vector C omega (accent) from the centre of the Earth on the cone of half-angle
eps round the normal, and the circle traced by its tip, with an arrow clockwise seen from above (westward, against
the spin and the orbit).
Asserted: the rates of the example (Sun 15.9, Moon 34.7 before the tilt of its orbit, total 50.4 arcseconds a year)
and the period of about 25 800 years from the measured 50.29 arcseconds a year; the torque of the Sun on two point
masses at the ends of the bulge turns the equator toward the plane of the orbit, and dL/dt = torque moves the tip of
L clockwise seen from above, as drawn.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

EPS = math.radians(23.44)
# the rates of the example, in arcseconds a year
H, OMEGA, N_SUN, YEAR = 3.273795e-3, 7.292115e-5, 1.991e-7, 3.156e7
GM_MOON, D_MOON = 4.903e12, 3.844e8
ARCSEC = 180 / math.pi * 3600


def rate(k):
    return 1.5 * k * H * math.cos(EPS) / OMEGA


R_SUN = rate(N_SUN ** 2) * YEAR * ARCSEC
K_MOON = GM_MOON / D_MOON ** 3
R_MOON = rate(K_MOON) * YEAR * ARCSEC
assert abs(rate(N_SUN ** 2) - 2.449e-12) < 0.002e-12 and abs(R_SUN - 15.9) < 0.05
assert abs(K_MOON - 8.632e-14) < 0.001e-14 and abs(K_MOON / N_SUN ** 2 - 2.18) < 0.005
assert abs(R_MOON - 34.7) < 0.05 and abs(R_SUN + 34.5 - 50.4) < 0.05   # the text lowers 34.7 to 34.5 for the tilt
assert abs(1296000 / 50.29 - 25800) < 50 and abs(1296000 / (R_SUN + 34.5) - 25800) < 150

# (a) the cut through the axis
C_AX, D_SUN, R_SUN_DRAWN = 0.72, 3.45, 0.42
U = np.array([math.sin(EPS), math.cos(EPS)])       # the axis, north pole up and away from the Sun
E = np.array([math.cos(EPS), -math.sin(EPS)])      # the equator in the cut
SUN = np.array([-D_SUN, 0.0])
NEAR, FAR = -E, E                                  # the ends of the bulge, near and far from the Sun


def pull(p):
    s = SUN - p
    return s / np.linalg.norm(s) ** 3


# the torque about the centre, on the page (x right, z up): counterclockwise if > 0
TAU = sum(p[0] * pull(p)[1] - p[1] * pull(p)[0] for p in (NEAR, FAR))
assert TAU > 0 and np.linalg.norm(pull(NEAR)) / np.linalg.norm(pull(FAR)) > 2.5
# counterclockwise turns the near end of the equator, at 180 - eps, toward 180: into the plane of the orbit
# in space: x right, z up, y into the page; counterclockwise on the page is a torque along -y
L = np.array([math.sin(EPS), 0.0, math.cos(EPS)])
T3 = np.array([0.0, -TAU, 0.0])
assert np.cross(L, T3)[2] < 0                      # the tip of L moves clockwise seen from above
LEN_PULL = 0.62 / np.linalg.norm(pull(NEAR))       # the near pull is drawn 0.62 long


def ellipse(n=160):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return [math.cos(s) * E + C_AX * math.sin(s) * U for s in t]


# (b) the cone
LC = 1.55
PHI0 = math.radians(-20)                           # the azimuth of C omega in the drawing
AZ, EL = -60, 16


def on_cone(phi, r=LC):
    return r * np.array([math.sin(EPS) * math.cos(phi), math.sin(EPS) * math.sin(phi), math.cos(EPS)])


ALT = ("Two drawings. (a) A cut through the Earth and the Sun, with the plane of the orbit as a horizontal line. The "
       "Sun is a grey disc at the left. The Earth is a flattened ellipse whose bulge at the equator shows as two "
       "darker crescents; its axis leans 23.44 degrees from the vertical normal, marked epsilon, with the north pole "
       "away from the Sun, and an accent arrow C omega points along the axis. A long grey arrow pulls the near end "
       "of the bulge toward the Sun and a short one pulls the far end. Two curved arrows near the ends of the bulge "
       "show the equator being turned toward the plane of the orbit. (b) The same in space: the vertical normal, a "
       "light circle for the plane of the orbit, and the accent arrow C omega from the centre of the Earth at the "
       "angle epsilon from the normal, on a cone. Its tip runs round a circle at the top, with an arrow clockwise "
       "seen from above, once in about 25 800 years.")


@figure("e4-02-precession", size=(FULL, 2.45), panels=2, ratios=(3.3, 2.0), share=False, view=(AZ, EL), alt=ALT)
def precession(a, b):
    # (a) the torque on the bulge
    a.view(-3.95, 1.85, -1.45, 1.85)
    a.segment((-3.95, 0), (1.85, 0), color="muted", width=style.CTRL)
    a.text((-2.95, -0.04), "plane of the orbit", pos="below right", size="footnotesize")
    a.segment((0, -1.35), (0, 1.75), color="muted", width=style.CONSTR, dash="dashed")
    a.text((0, 1.75), "normal", pos="above", size="footnotesize")
    a.circle(SUN, R_SUN_DRAWN, color="muted", width=style.CONSTR, fill=tint("muted", 0.55))
    a.text(SUN + (0, R_SUN_DRAWN), "Sun", pos="above", size="footnotesize")
    a.path(ellipse(), closed=True, color="ink", width=style.CURVE, fill=tint("muted", 0.55))
    a.circle((0, 0), C_AX, color=None, fill=tint("muted", 0.85))
    a.segment(-1.0 * E, 1.0 * E, color="muted", width=style.CONSTR, dash="dashed")
    a.segment(-1.3 * U, C_AX * U, color="muted", width=style.CTRL)
    a.arrow(C_AX * U, 1.55 * U, color="accent", width=style.CURVE)
    a.label(1.5 * U, "C\\omega", pos="right", color="accent", halo=True)
    a.arc((0, 0), 1.05, 90 - math.degrees(EPS), 90, color="ink", width=style.CTRL)
    a.label(1.05 * np.array([math.cos(math.radians(90 - 11.7)), math.sin(math.radians(90 - 11.7))]),
            "\\varepsilon", pos="above", gap=1.5, halo=True)
    for p in (NEAR, FAR):
        a.arrow(p, p + LEN_PULL * pull(p), color="muted", width=style.CURVE)
    d = math.degrees(EPS)
    a.arc((0, 0), 1.2, 180 - d - 40, 180 - d - 8, color="ink", width=style.VECTOR, arrow="->")
    a.arc((0, 0), 1.2, -d - 40, -d - 8, color="ink", width=style.VECTOR, arrow="->")
    a.caption = "the torque of the Sun"

    # (b) the cone in space
    b.view(-1.35, 1.35, -0.5, 2.15)
    ring = [np.array([1.25 * math.cos(t), 1.25 * math.sin(t), 0.0]) for t in np.linspace(0, 2 * math.pi, 121)]
    b.path(ring, color="light", width=style.CTRL)
    b.segment3((0, 0, -0.35), (0, 0, 2.0), color="muted", width=style.CONSTR, dash="dashed")
    b.text((0, 0, 2.0), "normal", pos="above", size="footnotesize")
    top = [on_cone(t) for t in np.linspace(0, 2 * math.pi, 121)]
    b.path(top, color="muted", width=style.CTRL)
    # the two outlines of the cone: the generators whose page direction from the apex is extreme
    ang = [math.atan2(*b.P(on_cone(t))[::-1]) for t in np.linspace(0, 2 * math.pi, 721)]
    ts = np.linspace(0, 2 * math.pi, 721)
    for t in (ts[int(np.argmax(ang))], ts[int(np.argmin(ang))]):
        b.segment3((0, 0, 0), on_cone(t), color="muted", width=style.CONSTR)
    b.circle((0, 0), 0.2, color="ink", width=style.VECTOR, fill=tint("muted", 0.55))
    b.arrow3((0, 0, 0), on_cone(PHI0), color="accent", width=style.CURVE)
    b.label(on_cone(PHI0), "C\\omega", pos="right", color="accent", halo=True)
    arc = [on_cone(PHI0 - math.radians(s)) for s in np.linspace(14, 95, 40)]
    b.path(arc, color="ink", width=style.VECTOR, arrow="->")
    eps_arc = [0.8 * np.array([math.sin(s) * math.cos(PHI0), math.sin(s) * math.sin(PHI0), math.cos(s)])
               for s in np.linspace(0, EPS, 20)]
    b.path(eps_arc, color="ink", width=style.CTRL)
    s = EPS / 2
    b.label(0.8 * np.array([math.sin(s) * math.cos(PHI0), math.sin(s) * math.sin(PHI0), math.cos(s)]),
            "\\varepsilon", pos="right", gap=1.5, halo=True)
    b.text((0, 0, -0.35), "once in about 25 800 years", pos="below", size="footnotesize")
    b.caption = "the cone of the axis"
