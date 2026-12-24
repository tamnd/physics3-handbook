"""E3, Chapter 6, fig:frs-dipole. The swinging electrons in the glass (n = 1.5168, below the air) that send out the
reflected p wave, at the point O where the rays meet the surface.

(a) theta_1 = 40 degrees, theta_2 = 25.07 degrees. Three electrons on the refracted ray swing across it, in the page
(double arrows along (cos theta_2, sin theta_2)). The middle one carries its pattern of radiation, the figure eight
r = L sin^2(phi - phi_swing), zero along the swing and largest across it. A dotted line from this electron, parallel
to the reflected ray, meets the pattern at L cos^2(theta_1 + theta_2) = 0.178 L (the thick stroke), the part of its
light that goes along the reflected ray (asserted).

(b) theta_1 = theta_B = 56.6 degrees, theta_2 = 33.4 degrees: the reflected ray would make a right angle with the
refracted ray (the square mark; theta_2 is not marked, to keep the lobe clear), along the line of the swing,
where the pattern is zero (asserted), so it is drawn dashed and faint and marked "no p light".
"""

import math

import numpy as np

from _e3_06 import BREWSTER, N_GLASS, W, k_inc, k_ref, k_tra, ray, snell
from phb.figlib import FILL, figure, style

T_A = 40.0
LOBE = 0.62
STEPS = (0.32, 1.05, 1.8)        # the electrons, as distances along the refracted ray
assert round(snell(T_A), 2) == 25.07 and round(math.cos(math.radians(T_A + snell(T_A))) ** 2, 3) == 0.178
assert abs(math.cos(math.radians(BREWSTER + snell(BREWSTER))) ** 2) < 1e-24

ALT = ("Two panels, each with air above a horizontal glass surface and a ray of light that meets it at a point O and "
       "splits into a reflected and a refracted ray. Three electrons on the refracted ray, in the glass, swing "
       "across it, shown by double arrows. The middle electron has a figure-eight pattern that shows how much light "
       "it sends in each direction: none along its swing, most across it. (a) At 40 degrees, a dotted line from this "
       "electron parallel to the reflected ray cuts the pattern a short way out, so some light goes that way. (b) At "
       "Brewster's angle, 56.6 degrees, the reflected ray would be at a right angle to the "
       "refracted ray, along the line of the swing, where the pattern is zero. That ray is drawn "
       "faint and dashed and marked no p light.")


def _panel(c, t1, brewster):
    t2 = snell(t1)
    o = np.array([0.0, 0.0])
    c.region([(-1.75, 0), (2.1, 0), (2.1, -2.0), (-1.75, -2.0)], color="muted", k=0.86)
    c.segment((-1.75, 0), (2.1, 0), color="ink", width=style.CTRL)
    c.segment((0, 1.35), (0, -1.0), color="muted", width=style.CONSTR, dash="dashed")
    c.text((-1.75, 0), "air", pos="above right", gap=3)
    c.text((-1.75, 0), "glass", pos="below right", gap=3)
    ray(c, o - 1.6 * k_inc(t1), o, width=style.CURVE, at=0.5)
    end_t = o + 2.15 * k_tra(t2)
    ray(c, o, end_t, width=style.CURVE, at=0.95)
    end_r = o + 1.6 * k_ref(t1)
    if brewster:
        c.segment(o, end_r, color="accent!45", width=style.VECTOR, dash="dashed")
        c.text(end_r, "no p light", pos="above", gap=3)
        c.right_angle(o, end_r, end_t, s=5.0)
    else:
        ray(c, o, end_r, width=style.VECTOR, at=0.6)
    c.point(o, "O", pos="below left", r=1.5)
    c.angle(o, (0, 1), o - k_inc(t1), f"{t1:.1f}^\\circ" if brewster else f"{t1:.0f}^\\circ", r=17)
    swing = np.array([math.cos(math.radians(t2)), math.sin(math.radians(t2))])
    for s in STEPS:
        e = o + s * k_tra(t2)
        c.arrow(e - 0.2 * swing, e + 0.2 * swing, color="ink", width=style.VECTOR, both=True)
        c.point(e, r=1.8)
    # the pattern of the middle electron
    e = o + STEPS[1] * k_tra(t2)
    phi_s = math.atan2(swing[1], swing[0])
    phis = np.linspace(0, 2 * math.pi, 241)
    lobe = [e + LOBE * math.sin(p - phi_s) ** 2 * np.array([math.cos(p), math.sin(p)]) for p in phis]
    c.path(lobe, color="accent", width=style.CTRL, fill="accent!15", closed=True)
    c.segment(e, e + 0.85 * k_ref(t1), color="muted", width=style.CONSTR, dash="dotted")
    part = LOBE * math.cos(math.radians(t1 + t2)) ** 2
    if part > 1e-6:
        c.segment(e, e + part * k_ref(t1), color="accent", width=style.CURVE)
    c.text(o + STEPS[2] * k_tra(t2) + 0.22 * swing, "electrons", pos="right", gap=3)


@figure("e3-06-dipole", size=(W(1.0), 2.4), panels=2, share=True, alt=ALT)
def dipole(a, b):
    _panel(a, T_A, False)
    a.caption = "away from Brewster's angle"
    _panel(b, BREWSTER, True)
    b.caption = "at Brewster's angle"
