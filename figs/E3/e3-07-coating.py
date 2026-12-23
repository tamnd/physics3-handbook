"""E3, Chapter 7, fig:ifr-coating. A quarter-wave coating of MgF2 on N-BK7 glass.

(a) A sketch, not to scale: a layer of MgF2 99.75 nm thick (D_MGF2 of _e3_07, a quarter wave at 550 nm) on glass.
Light comes from the upper left (slanted so that the rays stay apart; in the text it falls almost straight down).
Both reflections are off a higher index, so both turn the wave over; the wave that crossed the layer twice comes back
half a wave behind. The two reflected waves are drawn on their rays, crest against trough along a dotted wavefront.

(b) The reflectance R against the wavelength, 400 to 700 nm, at normal incidence: bare N-BK7, ((n - 1)/(n + 1))^2
with the Sellmeier n of Schott, and with the layer, the exact two-face formula with the dispersion of both (MgF2 by
Dodge 1984). Coated: 1.247 % at 550, 2.264 % at 400, 1.579 % at 700; bare 4.239 % at 550 (asserted).
"""

import math

import numpy as np

from _e3_07 import D_MGF2, W, bare_R, coated_R, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

T_IN = 35.0                 # degrees, in air
N_DRAW = 1.38               # the index the rays are drawn with
DL = 0.5                    # the drawn thickness of the layer
AX = 0.9                    # where the light meets the layer
X0, X1 = -0.5, 2.9          # the drawn ends of the layer
TOP = 1.5                   # the height the rays reach
WL = 0.42                   # the drawn wavelength
AMP = 0.09                  # the drawn amplitude

assert round(float(bare_R(550.0)), 5) == 0.04239 and round(D_MGF2, 2) == 99.75
assert abs(float(coated_R(550.0)) - 0.01247) < 5e-6

ALT = ("Two panels. (a) A sketch, not to scale, of a thin layer of magnesium fluoride, 99.75 nanometres thick, on "
       "glass, with air above. Light comes in from the upper left. One wave reflects at the top of the layer, the "
       "other at the glass below it; the two come back up side by side, drawn as waves, and a crest of one lies "
       "beside a trough of the other: they are half a wave out of step. (b) A graph of the reflectance in percent, "
       "0 to 5, against the wavelength from 400 to 700 nanometres. Bare glass reflects a little over 4 percent "
       "everywhere. Coated glass reflects about 1.2 percent at 550 nanometres, rising to about 2.3 percent at 400 "
       "and 1.6 percent at 700.")


def wave(c, p0, u, q0, q1, phase):
    """A sine wave drawn along the ray from p0 in the direction u, between the wavefront coordinates q0 and q1 (q is
    measured along u from the top point AX), with the given phase."""
    nrm = np.array([-u[1], u[0]])
    s0 = float(np.dot(p0 - np.array([AX, 0.0]), u))
    qs = np.linspace(q0, q1, 121)
    pts = [p0 + (q - s0) * u + AMP * math.sin(2 * math.pi * q / WL + phase) * nrm for q in qs]
    c.path(pts, color="ink", width=style.VECTOR)


@figure("e3-07-coating", size=(W(1.0), 2.1), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def coating(a, b):
    # ------------------------------------------------------------------------------------- (a) the layer
    a.path([(X0, -DL), (X1, -DL), (X1, -1.15), (X0, -1.15)], color=None, fill="muted!25", closed=True)
    a.path([(X0, 0), (X1, 0), (X1, -DL), (X0, -DL)], color=None, fill="muted!50", closed=True)
    a.segment((X0, 0), (X1, 0), color="ink", width=style.CTRL)
    a.segment((X0, -DL), (X1, -DL), color="ink", width=style.CTRL)
    ti = math.radians(T_IN)
    tt = math.asin(math.sin(ti) / N_DRAW)
    p = np.array([AX, 0.0])
    up = np.array([math.sin(ti), math.cos(ti)])
    q = p + (DL * math.tan(tt), -DL)
    r = p + (2 * DL * math.tan(tt), 0.0)
    ln = TOP / math.cos(ti)
    ray(a, p + ln * np.array([-math.sin(ti), math.cos(ti)]), p, width=style.CURVE, at=0.5)
    ray(a, p, p + ln * up, width=style.VECTOR, at=0.9)
    a.segment(p, q, color="accent", width=style.VECTOR)
    a.segment(q, r, color="accent", width=style.VECTOR)
    ray(a, r, r + ln * up, width=style.VECTOR, at=0.9)
    q0, q1 = 0.45, 0.45 + 2.25 * WL
    wave(a, p, up, q0, q1, 0.0)
    wave(a, r, up, q0, q1, math.pi)
    qc = 1.25 * WL + WL           # a crest of the first wave
    s_r = float(np.dot(r - p, up))
    nrm = np.array([-up[1], up[0]])
    c1 = p + qc * up + AMP * nrm
    c2 = r + (qc - s_r) * up - AMP * nrm
    a.segment(c1 + 0.12 * (c1 - c2) / np.linalg.norm(c1 - c2), c2 - 0.12 * (c1 - c2) / np.linalg.norm(c1 - c2),
              color="muted", width=style.CONSTR, dash="dotted")
    mid = 0.5 * ((p + ln * up) + (r + ln * up))
    a.text(mid + (0.0, 0.05), "half a wave out of step", pos="above", gap=2)
    a.text((X1 - 0.05, 0.16), "air", pos="left", gap=0)
    a.label((X1 - 0.05, -DL / 2), r"\mathrm{MgF_2}", pos="left", gap=0)
    a.text((X1 - 0.05, -0.85), "glass", pos="left", gap=0)
    ph.dimension(a, (X0 + 0.15, 0.0), (X0 + 0.15, -DL), r"99.75\ \mathrm{nm}", offset=0)
    a.caption = "the layer"
    # ------------------------------------------------------------------------------------- (b) the reflectance
    f = ph.Frame(b, (400, 700), (0, 0.05), box=(0, 0, 3.3, 1.9))
    f.axes(r"\lambda", "R", r"\mathrm{nm}", r"\%", xticks=[400, 500, 600, 700],
           yticks=[0, 0.01, 0.02, 0.03, 0.04, 0.05], yticklabels=["0", "1", "2", "3", "4", "5"], grid=False)
    lam = np.linspace(400, 700, 301)
    f.curve((lam, bare_R(lam)), color="ink", width=style.CURVE)
    f.curve((lam, coated_R(lam)), color="accent", width=style.CURVE)
    b.text(f(550, float(bare_R(550.0))), "bare N-BK7", pos="below", gap=5)
    b.text(f(550, float(coated_R(550.0))), "coated", pos="below", color="accent", gap=5)
    b.caption = "the reflectance"
