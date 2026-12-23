"""E3, Chapter 4: the shared models, numbers and drawings of the figures of Optical instruments.

- The reduced eye of sec:opi-eye: one surface of radius R = 50/9 mm = 5.56 mm with the index 4/3 behind it, power
  +60 D, parallel rays meet 22.2 mm behind the surface, the centre of curvature N lies 16.7 mm in front of the retina
  (asserted).
- The numbers of the text: the near point 25 cm (+4.0 D of accommodation), the far point 0.50 m (-2.0 D), the
  magnifier of 100 mm (2.5 times), the microscope of 4 mm and 25 mm, the telescopes of 900 mm with 10 mm and 25 mm, and
  Jupiter near opposition (47 arcsec, 28 arcmin through 36 times; the greatest elongations of the four moons), all
  asserted against in/scr/calc4.py.
- The drawn eye, eye(c, x0, ...): a section of an eye that faces the light coming from the left, in mm (scaled by s),
  with the cornea, the iris, the crystalline lens, the retina and, with detail=True, the ciliary muscle, the fovea
  and the optic nerve. Its rays come from a paraxial model of two thin elements: the cornea of +43 D, turned at the
  point where the ray meets the drawn cornea, and the lens, turned in its middle plane, in a liquid of index 1.336
  (eye_trace). eye_lens_power() finds the power of the lens that brings a given ray to the axis at a given place.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_03 import W, axis, glass, lens, mark, obj, ray, thin_image, unit, water  # noqa: F401

# ---------------------------------------------------------------------------------------------- the reduced eye
RE_N = 4.0 / 3.0
RE_R = 50.0 / 9.0                       # mm
RE_P = (RE_N - 1) / (RE_R / 1000)       # D
RE_F = RE_N * RE_R / (RE_N - 1)         # mm, the surface to the retina
RE_NR = RE_F - RE_R                     # mm, N to the retina
assert round(RE_R, 2) == 5.56 and round(RE_P, 1) == 60.0 and round(RE_F, 1) == 22.2 and round(RE_NR, 1) == 16.7
assert round(RE_NR * 9.3e-3, 2) == 0.16           # the Sun on the retina, mm

# ---------------------------------------------------------------------------------------------- numbers of the text
D_NP = 0.25                                       # m, the standard near point
ACC_NP = 1 / D_NP                                 # D, the accommodation for 25 cm
FP_MYOPE = 0.50                                   # m
P_CONTACT = -1 / FP_MYOPE                         # D
assert round(ACC_NP, 1) == 4.0 and round(P_CONTACT, 1) == -2.0 and round(-1 / (0.5 - 0.012), 2) == -2.05

MAG_F = 100.0                                     # mm
assert 250 / MAG_F == 2.5 and round(1 / (1 / MAG_F + 1 / 250), 1) == 71.4

MIC_FO, MIC_FE, MIC_L = 4.0, 25.0, 160.0
assert -MIC_L / MIC_FO * 250 / MIC_FE == -400 and MIC_FO + MIC_L + MIC_FE == 189

TEL_FO, TEL_FE10, TEL_FE25 = 900.0, 10.0, 25.0
M_PREDICT = -TEL_FO / TEL_FE10
M_OPEN = -TEL_FO / TEL_FE25
assert M_PREDICT == -90 and M_OPEN == -36

AU = 1.495978707e11
JUP_DIST = 4.2 * AU                                # m, Jupiter near opposition (calc4.py)
JUP_ARCSEC = math.degrees(142984e3 / JUP_DIST) * 3600
JUP_APP_ARCMIN = JUP_ARCSEC * abs(M_OPEN) / 60
# the greatest elongations of the moons in arcmin, as seen from the Earth
ELONG = {name: math.degrees(a / JUP_DIST) * 60 for name, a in
         (("Io", 421.7e6), ("Europa", 671.0e6), ("Ganymede", 1070.4e6), ("Callisto", 1882.7e6))}
assert round(JUP_ARCSEC) == 47 and round(JUP_APP_ARCMIN) == 28
assert [round(v, 1) for v in ELONG.values()] == [2.3, 3.7, 5.9, 10.3]
MOON_ARCMIN = 31.0                                 # the full Moon to the eye


# ---------------------------------------------------------------------------------------------- the drawn eye
CORNEA_R = 7.8          # mm, the radius of the drawn cornea
LIMBUS = 5.8            # mm, the height where the cornea meets the white of the eye
IRIS_X = 3.0            # mm behind the vertex of the cornea
PUPIL = 2.4             # mm, the radius of the pupil
LENS_X = 5.6            # mm, the middle plane of the lens
LENS_H = 4.3            # mm, the half-height of the lens
BALL_B = 11.5           # mm, the half-height of the eyeball
RETINA_T = 0.6          # mm, the drawn thickness of the retina
P_CORNEA = 0.043        # per mm (+43 D)
N_EYE = 1.336
X_LIMBUS = CORNEA_R - math.sqrt(CORNEA_R ** 2 - LIMBUS ** 2)


def ball(L):
    """The ellipse of the white of an eye whose retina lies L mm behind the vertex of the cornea: (centre, a, b).
    It passes through the limbus, and its back lies RETINA_T behind the retina."""
    b = BALL_B
    a = (L + RETINA_T - X_LIMBUS) / (1 + math.sqrt(1 - (LIMBUS / b) ** 2))
    return L + RETINA_T - a, a, b


def cornea_hit(p, u):
    """The point where the line through p with the slope u (eye coordinates, mm) meets the drawn cornea."""
    p = np.asarray(p, float)
    d = np.array([1.0, u]) / math.hypot(1.0, u)
    oc = p - np.array([CORNEA_R, 0.0])
    b = float(oc @ d)
    t = -b - math.sqrt(b * b - (float(oc @ oc) - CORNEA_R ** 2))
    return p + t * d


def eye_trace(p, u, P_lens, x_end):
    """A paraxial ray through the drawn eye: it starts at p (eye coordinates, mm) with the slope u in air, turns at
    the cornea (+43 D) and at the middle plane of the lens (P_lens, per mm), and ends at x = x_end. Gives the points
    and the slope in the eye."""
    q1 = cornea_hit(p, u)
    nu = u - q1[1] * P_CORNEA
    q2 = q1 + (LENS_X - q1[0]) * np.array([1.0, nu / N_EYE])
    nu -= q2[1] * P_lens
    q3 = q2 + (x_end - LENS_X) * np.array([1.0, nu / N_EYE])
    return [np.asarray(p, float), q1, q2, q3], nu / N_EYE


def eye_lens_power(p, u, x_focus):
    """The power of the lens (per mm) that brings the ray from p with the slope u to the axis at x_focus."""
    q1 = cornea_hit(p, u)
    nu = u - q1[1] * P_CORNEA
    yl = q1[1] + (LENS_X - q1[0]) * nu / N_EYE
    return (nu + N_EYE * yl / (x_focus - LENS_X)) / yl


EYE_L = 24.0                                       # mm, a normal eye
EYE_RAY = 1.8                                      # mm, the height of the drawn outer rays
P_LENS0 = eye_lens_power((-5.0, EYE_RAY), 0.0, EYE_L)
assert 18.0 < P_LENS0 * 1000 < 22.0                # about +20 D, as in the text


def lens_outline(bulge=False):
    """The outline of the crystalline lens (mm): relaxed, or bulged by accommodation."""
    h = LENS_H - (0.35 if bulge else 0.0)
    tf, tb = (2.2, 2.5) if bulge else (1.45, 2.05)
    ys = np.linspace(-h, h, 31)
    front = [(LENS_X - 0.15 - tf * (1 - (y / h) ** 2), y) for y in ys[::-1]]
    back = [(LENS_X - 0.15 + tb * (1 - (y / h) ** 2), y) for y in ys]
    return back + front


def eye(c, x0=0.0, y0=0.0, s=1.0, L=EYE_L, bulge=False, detail=False, relaxed_dash=False, retina=True):
    """Draw an eye facing left, the vertex of its cornea at (x0, y0), s drawing units per mm. relaxed_dash adds the
    outline of the relaxed lens, dashed, over a bulged one. Gives the function that turns eye coordinates (mm)
    into drawing coordinates."""
    from phb.figlib import style

    def P(x, y):
        return (x0 + s * x, y0 + s * y)

    cx, a, b = ball(L)
    t_l = math.degrees(math.atan2(LIMBUS / b, (X_LIMBUS - cx) / a))
    ts = np.radians(np.linspace(t_l, -t_l, 121))
    white = [P(cx + a * math.cos(t), b * math.sin(t)) for t in ts]
    tc = math.degrees(math.asin(LIMBUS / CORNEA_R))
    cs = np.radians(np.linspace(-tc, tc, 41))
    front = [P(CORNEA_R - CORNEA_R * math.cos(t), CORNEA_R * math.sin(t)) for t in cs]
    # the liquid inside, a faint tint
    c.region(white + front, color="accent", k=0.95)
    if retina:
        tr = np.radians(np.linspace(-112, 112, 91))
        a2, b2 = a - RETINA_T, b - RETINA_T
        outer = [P(cx + a * math.cos(t), b * math.sin(t)) for t in tr]
        inner = []
        for t in tr[::-1]:
            dip = 0.45 * math.exp(-(math.degrees(t) / 5.0) ** 2) if detail else 0.0
            inner.append(P(cx + (a2 + dip) * math.cos(t), (b2 + dip) * math.sin(t)))
        c.region(outer + inner, color="accent", k=0.55)
    c.path(white, color="ink", width=style.VECTOR)
    c.path(front, color="ink", width=style.VECTOR)
    # the iris, with the pupil between its two halves
    for sg in (1, -1):
        c.region([P(IRIS_X - 0.25, sg * PUPIL), P(IRIS_X + 0.25, sg * PUPIL), P(IRIS_X + 0.35, sg * (LIMBUS + 0.1)),
                  P(IRIS_X - 0.15, sg * (LIMBUS + 0.1))], color="ink", k=0.35)
    pts = [P(x, y) for x, y in lens_outline(bulge)]
    glass(c, pts, k=0.7)
    c.polygon(pts, color="ink", width=style.CTRL)
    if relaxed_dash:
        c.polygon([P(x, y) for x, y in lens_outline(False)], color="ink", width=style.CTRL, dash="dashed")
    if detail:
        for sg in (1, -1):
            # the ciliary muscle: a wedge against the wall of the eye, behind the root of the iris
            xs = np.linspace(X_LIMBUS + 0.7, 7.4, 12)
            wall = [P(x, sg * b * math.sqrt(max(0.0, 1 - ((x - cx) / a) ** 2))) for x in xs]
            apex = P(LENS_X - 0.2, sg * (LENS_H + 1.4))
            c.region(wall + [apex], color="ink", k=0.55)
            c.polygon(wall + [apex], color="ink", width=style.CTRL)
            # the fibres that hold the lens
            for dx in (-0.5, 0.0, 0.5):
                c.segment(P(LENS_X - 0.2 + dx, sg * (LENS_H + 1.4 - 0.3 * abs(dx))),
                          P(LENS_X - 0.15 + 0.8 * dx, sg * (LENS_H - 0.15)), color="muted", width=style.CONSTR)
        # the optic nerve leaves the back of the eye on the side of the nose (below, for a right eye from above)
        t_n = math.radians(-24.0)
        u = np.array([a * math.cos(t_n), b * math.sin(t_n)])
        nrm = np.array([math.cos(t_n) / a, math.sin(t_n) / b])
        nrm /= np.linalg.norm(nrm)
        side = np.array([-nrm[1], nrm[0]])
        base = np.array([cx, 0.0]) + u
        for k in (-1, 1):
            p0 = base + k * 1.5 * side
            c.segment(P(*p0), P(*(p0 + 6.5 * nrm)), color="ink", width=style.VECTOR)
        nerve = [base - 1.5 * side, base + 1.5 * side, base + 1.5 * side + 6.5 * nrm, base - 1.5 * side + 6.5 * nrm]
        c.region([P(*q) for q in nerve], color="muted", k=0.75)

    return P


def eye_parts(L=EYE_L):
    """Points of the drawn eye for labels (mm, eye coordinates)."""
    cx, a, b = ball(L)
    t_n = math.radians(-24.0)
    nrm = np.array([math.cos(t_n) / a, math.sin(t_n) / b])
    nrm /= np.linalg.norm(nrm)
    nerve_end = np.array([cx + a * math.cos(t_n), b * math.sin(t_n)]) + 6.0 * nrm
    return {"centre": cx, "a": a, "b": b, "nerve_end": nerve_end,
            "top": lambda x: b * math.sqrt(max(0.0, 1 - ((x - cx) / a) ** 2))}


def broken_axis(c, x0, x1, xb, gap, s):
    """The axis from x0 to x1 with a break mark (two slanted strokes) at xb."""
    from phb.figlib import style
    axis(c, x0, xb - gap)
    axis(c, xb + gap, x1)
    for x in (xb - gap, xb + gap):
        c.segment((x - 0.4 * s, -s), (x + 0.4 * s, s), color="ink", width=style.VECTOR)


def leader(c, p, q, text, pos, math_=False):
    """A label at q with a thin grey line from the point p of the drawing."""
    from phb.figlib import style
    c.segment(p, q, color="muted", width=style.CONSTR)
    c.label(q, text, pos=pos, math=math_)
