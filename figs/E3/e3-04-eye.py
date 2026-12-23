"""E3, Chapter 4, fig:opi-eye. Lengths in mm.
(a) A section of a right eye seen from above, the light coming from the left, so the nose is at the bottom and the optic
nerve leaves below the axis. The drawn eye of _e3_04 (24 mm from the cornea to the retina). Parallel rays at the
heights 0 and +-1.8 mm turn at the cornea (+43 D) and at the lens and meet on the axis at the fovea (eye_trace).
(b) The reduced eye: one surface of radius R = 5.56 mm with the index 4/3 behind it (RE_* of _e3_04). Parallel rays at
+-3.2 mm turn at the surface (the paraxial rule) towards the focus 22.2 mm behind it, on the retina. The ray at the
angle theta = 20 degrees aimed at the centre of curvature N meets the surface along the normal and goes straight on to
the retina, 16.7 mm behind N, at the height h' = 16.7 mm x tan(theta) below the axis (asserted).
"""

import math

import numpy as np

from _e3_04 import (EYE_L, EYE_RAY, P_LENS0, RE_F, RE_NR, RE_R, RETINA_T, W, axis, eye, eye_parts, eye_trace, leader,
                    mark, ray)
from phb.figlib import figure, style
from phb.figlib import physics as ph

TH = 20.0

ALT = ("Two drawings of the eye, light coming from the left. (a) A section of a right eye seen from above. The clear "
       "cornea bulges at the front. Behind it the iris leaves a round hole, the pupil, and behind the pupil sits the "
       "crystalline lens, held by fibres from the ciliary muscle. The retina lines the back of the eye, with a small "
       "pit, the fovea, on the axis; the optic nerve leaves the back a little to one side. Three parallel rays bend at "
       "the cornea and at the lens and meet at the fovea. (b) The reduced eye: one curved surface of radius 5.56 "
       "millimetres, filled behind with a liquid of index 4/3. Parallel rays meet on the retina, 22.2 millimetres "
       "behind the surface. A ray at the angle theta goes straight through the centre of curvature N and reaches the "
       "retina 16.7 millimetres behind N, at the height h' below the axis.")


def reduced(c):
    """The outline of the reduced eye: the surface (an arc about N) and the white of the eye behind it."""
    N = np.array([RE_R, 0.0])
    t_s = 50.0
    xl, yl = RE_R * (1 - math.cos(math.radians(t_s))), RE_R * math.sin(math.radians(t_s))
    b = 10.0
    a = (RE_F + RETINA_T - xl) / (1 + math.sqrt(1 - (yl / b) ** 2))
    cx = RE_F + RETINA_T - a
    t_l = math.degrees(math.atan2(yl / b, (xl - cx) / a))
    white = [(cx + a * math.cos(t), b * math.sin(t)) for t in np.radians(np.linspace(t_l, -t_l, 121))]
    front = [tuple(N + RE_R * np.array([math.cos(t), math.sin(t)])) for t in
             np.radians(np.linspace(180 + t_s, 180 - t_s, 41))]
    c.region(white + front, color="accent", k=0.88)
    tr = np.radians(np.linspace(-112, 112, 91))
    outer = [(cx + a * math.cos(t), b * math.sin(t)) for t in tr]
    inner = [(cx + (a - RETINA_T) * math.cos(t), (b - RETINA_T) * math.sin(t)) for t in tr[::-1]]
    c.region(outer + inner, color="accent", k=0.55)
    c.path(white, color="ink", width=style.VECTOR)
    c.path(front, color="ink", width=style.CURVE)
    return cx, a - RETINA_T, b - RETINA_T


@figure("e3-04-eye", size=(W(1.0), 2.45), panels=2, ratios=(1.0, 0.95), alt=ALT)
def eye_fig(a, b):
    # (a) the section of the eye
    axis(a, -9.0, 26.5)
    eye(a, detail=True)
    for h in (EYE_RAY, 0.0, -EYE_RAY):
        pts, _ = eye_trace((-8.5, h), 0.0, P_LENS0, EYE_L)
        assert abs(pts[-1][1]) < 1e-9
        ray(a, pts[0], pts[1], width=style.VECTOR, at=0.5)
        a.path(pts[1:], color="accent", width=style.VECTOR)
    parts = eye_parts()
    top = parts["top"]
    leader(a, (1.05, 3.9), (-3.5, 8.0), "cornea", "left")
    leader(a, (3.05, 4.7), (-0.5, 13.2), "iris", "above")
    leader(a, (5.2, 7.0), (8.5, 13.2), "ciliary muscle", "above")
    cx, ra, rb = parts["centre"], parts["a"] - 0.3, parts["b"] - 0.3
    t = math.radians(58)
    leader(a, (cx + ra * math.cos(t), rb * math.sin(t)), (21.5, 13.2), "retina", "above")
    leader(a, (3.0, -2.05), (-3.0, -11.5), "pupil", "below")
    leader(a, (6.4, -3.2), (7.5, -13.2), "crystalline lens", "below")
    leader(a, (EYE_L + 0.25, 0.0), (28.0, 3.5), "fovea", "right")
    ne = parts["nerve_end"]
    leader(a, ne - (1.0, -0.45), (26.0, -12.5), "optic nerve", "below")
    assert top(10.0) > 10.0
    a.caption = "a right eye from above"

    # (b) the reduced eye
    N = np.array([RE_R, 0.0])
    axis(b, -12.5, RE_F + 1.5)
    ecx, ea, eb = reduced(b)
    for h in (3.2, -3.2):
        q = N + RE_R * np.array([-math.sqrt(1 - (h / RE_R) ** 2), h / RE_R])
        ray(b, (-6.0, h), q, width=style.VECTOR, at=0.5)
        b.segment(q, (RE_F, 0.0), color="accent", width=style.VECTOR)
    d = np.array([math.cos(math.radians(TH)), -math.sin(math.radians(TH))])
    start = N - (N[0] + 12.0) / d[0] * d
    # where the ray through N meets the retina (the inner side of the drawn ellipse)
    ts = np.linspace(0, 30, 300001)
    pts = N[None, :] + ts[:, None] * d[None, :]
    inside = ((pts[:, 0] - ecx) / ea) ** 2 + (pts[:, 1] / eb) ** 2
    k = int(np.argmax((inside >= 1.0) & (pts[:, 0] > RE_F - 3)))
    img = pts[k]
    assert img[1] < 0 and 0.9 * RE_NR < float(np.linalg.norm(img - N)) < RE_NR / math.cos(math.radians(TH))
    assert round(RE_NR * math.tan(math.radians(TH)), 2) == round(-(N + RE_NR / d[0] * d)[1], 2)
    ray(b, start, N, width=style.VECTOR, at=0.35)
    b.segment(N, img, color="accent", width=style.VECTOR)
    v = start + 0.5 * d
    b.segment(v, v + (11.0, 0.0), color="muted", width=style.CONSTR, dash="dotted")
    mark(b, v, v + (5.0, 0.0), v + 5.0 * d, r"\theta", r=28.0)
    b.point(N, "N", pos="above right")
    b.point(img)
    xh = RE_F + 2.6
    b.segment(img, (xh + 0.4, img[1]), color="muted", width=style.CONSTR, dash="dotted")
    b.arrow((xh, 0.0), (xh, img[1]), color="ink", width=style.CTRL, both=True)
    b.label((xh, img[1] / 2), "h'", pos="right")
    b.label((13.0, 5.6), r"n = 4/3", pos="center")
    ph.dimension(b, (0.0, -11.5), (RE_R, -11.5), None, offset=-1e-9, ext=False)
    b.label((0.0, -11.5), r"R = 5.56\ \mathrm{mm}", pos="left")
    ph.dimension(b, (RE_R, -11.5), (RE_F, -11.5), r"16.7\ \mathrm{mm}", offset=-1e-9, ext=False)
    ph.dimension(b, (0.0, -15.0), (RE_F, -15.0), r"22.2\ \mathrm{mm}", offset=-1e-9, ext=False)
    b.segment((0.0, -4.0), (0.0, -15.4), color="muted", width=style.CONSTR)
    b.segment((RE_F, -8.0), (RE_F, -15.4), color="muted", width=style.CONSTR)
    for x in (RE_R, RE_F):
        b.segment((x, -0.6), (x, -8.0 if x == RE_F else -11.9), color="muted", width=style.CONSTR, dash="dotted")
    b.caption = "the reduced eye"
