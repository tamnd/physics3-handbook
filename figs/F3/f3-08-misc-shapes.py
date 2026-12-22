"""F3, Chapter 8, fig:ith-misc-shapes. One charge, three closed surfaces, one flux.

A charge q = 1.0 nC inside three closed surfaces, each drawn as its cut through the charge, at one scale (cm), with
eight short radial field lines from the charge (thin grey, arrows pointing away from it); the dot of the charge is
labelled q in (a) and (b). The flux of the field of q out of each flat face is (q/(4 pi eps0)) times the solid angle
of the face seen from the charge, from the formula of the solid angle of a rectangle, with the sign + when the charge
is on the inner side of the face (checked against the midpoint rule on a 200 x 200 grid of each face of the cube, to
0.02 V m). (a) A circle of radius 5 cm about the charge, the cut of the sphere; flux 112.9 V m (accent). (b) A square
of side 10 cm, the cut z = -1 cm of the cube with the charge at (3, 2, -1) cm from its centre; the outward fluxes of
the four faces cut are written beside their edges, +x 35.3, -x 9.7, +y 25.3, -y 10.9 V m, and those of the two faces
parallel to the cut, +z 12.6 and -z 19.1, in a note below the square; sum 112.9 V m (accent). (c) A flat box of 20 by
20 by 2 cm with the charge at its centre, cut through the charge across the large faces: each large face 51.4 and
each narrow face 2.5 V m; sum 112.9 V m (accent). Asserted (V m): q/eps0 = 112.94; the cube faces 35.348 (35.3, not
35.4), 9.66, 25.33, 10.88, 12.61, 19.11 with the sum 112.94; the flat box 51.41 twice and 2.53 four times, sum
112.94, the large faces 91.0 percent; for mis:ith-charge-outside, the charge 10 cm from the centre of the cube on the
x axis gives the near face -18.823, the far face 3.601, each side 3.806 and the sum 0 (to 1e-3), with the field 3595
V/m at the centre of the near face and 399 V/m at the centre of the far face.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

EPS0 = 8.8541878128e-12
Q = 1.0e-9
KQ = Q / (4 * math.pi * EPS0)


def corner(x, y, d):
    """The solid angle of the rectangle [0, x] x [0, y] seen from the height d over its corner at the origin."""
    return math.atan2(x * y, d * math.sqrt(x * x + y * y + d * d))


def rect(x0, x1, y0, y1, d):
    return corner(x1, y1, d) - corner(x0, y1, d) - corner(x1, y0, d) + corner(x0, y0, d)


def box_flux(c, lo, hi):
    """The outward flux (V m) of the charge at c through the faces +x, -x, +y, -y, +z, -z of the box lo..hi (m)."""
    out = []
    for ax in range(3):
        o = [k for k in range(3) if k != ax]
        for sg, val in ((1, hi[ax]), (-1, lo[ax])):
            side = sg * (val - c[ax])                       # > 0: the charge is on the inner side of the face
            om = rect(lo[o[0]] - c[o[0]], hi[o[0]] - c[o[0]], lo[o[1]] - c[o[1]], hi[o[1]] - c[o[1]], abs(side))
            out.append(math.copysign(1.0, side) * KQ * om)
    return np.array(out)


def box_flux_grid(c, lo, hi, n=200):
    out = []
    for ax in range(3):
        o = [k for k in range(3) if k != ax]
        a = (np.arange(n) + 0.5) / n * (hi[o[0]] - lo[o[0]]) + lo[o[0]]
        b = (np.arange(n) + 0.5) / n * (hi[o[1]] - lo[o[1]]) + lo[o[1]]
        aa, bb = np.meshgrid(a, b, indexing="ij")
        da = (a[1] - a[0]) * (b[1] - b[0])
        for sg, val in ((1, hi[ax]), (-1, lo[ax])):
            d = np.zeros(aa.shape + (3,))
            d[..., o[0]], d[..., o[1]], d[..., ax] = aa - c[o[0]], bb - c[o[1]], val - c[ax]
            r = np.linalg.norm(d, axis=-1)
            out.append(float((sg * KQ * d[..., ax] / r ** 3).sum() * da))
    return np.array(out)


TOTAL = Q / EPS0
assert round(TOTAL, 2) == 112.94 and round(TOTAL, 1) == 112.9
CUBE_LO, CUBE_HI = np.full(3, -0.05), np.full(3, 0.05)
QC = np.array([0.03, 0.02, -0.01])
CUBE = box_flux(QC, CUBE_LO, CUBE_HI)
assert np.allclose(CUBE, [35.35, 9.66, 25.33, 10.88, 12.61, 19.11], atol=0.005)
assert abs(CUBE.sum() - TOTAL) < 1e-9 and round(CUBE.sum(), 2) == 112.94
assert np.allclose(box_flux_grid(QC, CUBE_LO, CUBE_HI), CUBE, atol=0.02)
# The +x face lets out 35.348 V m: 35.3 to one decimal (35.4 comes from rounding 35.35 twice).
assert abs(CUBE[0] - 35.348) < 5e-4
assert (round(CUBE.min(), 1), round(CUBE.max(), 1)) == (9.7, 35.3)
FLAT = box_flux(np.zeros(3), np.array([-0.1, -0.1, -0.01]), np.array([0.1, 0.1, 0.01]))
assert np.allclose(FLAT, [2.53, 2.53, 2.53, 2.53, 51.41, 51.41], atol=0.005)
assert abs(FLAT.sum() - TOTAL) < 1e-9 and round((FLAT[4] + FLAT[5]) / FLAT.sum(), 3) == 0.910
OUTSIDE = box_flux(np.array([0.10, 0.0, 0.0]), CUBE_LO, CUBE_HI)
assert np.allclose(OUTSIDE, [-18.823, 3.601, 3.806, 3.806, 3.806, 3.806], atol=1e-3) and abs(OUTSIDE.sum()) < 1e-3
assert np.allclose(box_flux_grid(np.array([0.10, 0.0, 0.0]), CUBE_LO, CUBE_HI), OUTSIDE, atol=0.02)
assert round(KQ / 0.05 ** 2) == 3595 and round(KQ / 0.15 ** 2) == 399
assert [round(v, 1) for v in (-OUTSIDE[0], OUTSIDE[1], OUTSIDE[2])] == [18.8, 3.6, 3.8]

ALT = ("Three cuts through a charge q of 1.0 nanocoulomb, each the cut of a closed surface around it, drawn at one "
       "scale, with short field lines pointing away from the charge. (a) A circle of radius 5 centimetres about the "
       "charge, the sphere, with the flux 112.9 volt metres. (b) A square of side 10 centimetres, the cube, with the "
       "charge off the centre, toward the upper right. Beside its edges the fluxes out of the faces: plus x 35.3, "
       "minus x 9.7, plus y 25.3 and minus y 10.9 volt metres; a note below it gives plus z 12.6 and minus z 19.1. The "
       "sum is 112.9. (c) A long thin rectangle of 20 by 2 centimetres, the flat box, with the charge at its centre: "
       "each large face lets out 51.4 and each narrow end 2.5 volt metres, and the sum is 112.9. The three totals "
       "are in the accent colour.")


def rays(c, q, lengths, angles, start=1.3):
    """Short radial field lines from the charge at q, out to the given lengths, with an arrow at the end."""
    q = np.asarray(q, float)
    for a, ln in zip(angles, lengths):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        c.path([q + start * u, q + ln * u], color="muted", width=style.CONSTR, arrow="->")


def exit_length(q, a, x0, x1, y0, y1):
    """The distance from q along the angle a (degrees) to the edge of the rectangle x0..x1 by y0..y1."""
    u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    ts = []
    for k, (lo, hi) in enumerate(((x0, x1), (y0, y1))):
        if abs(u[k]) > 1e-12:
            ts += [(lo - q[k]) / u[k], (hi - q[k]) / u[k]]
    return min(t for t in ts if t > 0)


def charge(c, q, pos):
    c.point(q, r=2.2)
    c.label(q, "q", pos=pos, gap=3.5)


@figure("f3-08-misc-shapes", size=(FULL, 2.5), panels=3, share=True, ratios=(0.62, 1.0, 1.12), alt=ALT)
def misc_shapes(a, b, c):
    angs = [22.5 + 45 * k for k in range(8)]
    a.circle((0, 0), 5.0, color="ink", width=style.CURVE)
    rays(a, (0, 0), [6.4] * 8, angs)
    charge(a, (0, 0), 90)
    a.text((0, -10.4), "flux $= 112.9$ V m", pos="below", color="accent")
    a.caption = "a sphere"

    qb = (3.0, 2.0)
    b.polygon([(-5, -5), (5, -5), (5, 5), (-5, 5)], color="ink", width=style.CURVE)
    rays(b, qb, [exit_length(qb, t, -5, 5, -5, 5) + 1.1 for t in angs], angs)
    charge(b, qb, 90)
    vals = dict(zip(("+x", "-x", "+y", "-y", "+z", "-z"), CUBE))
    b.label((5.0, -1.0), f"+x\\;{vals['+x']:.1f}", pos="right", gap=3)
    b.label((-5.0, 2.6), f"-x\\;{vals['-x']:.1f}", pos="left", gap=3)
    b.label((-1.3, 5.0), f"+y\\;{vals['+y']:.1f}", pos="above", gap=3)
    b.label((3.0, -5.0), f"-y\\;{vals['-y']:.1f}", pos="below", gap=3)
    b.label((0.0, -8.9), f"+z\\;{vals['+z']:.1f},\\quad -z\\;{vals['-z']:.1f}", pos="center",
            size="footnotesize")
    b.text((0, -10.4), "sum $= 112.9$ V m", pos="below", color="accent")
    b.caption = "a cube"

    c.polygon([(-10, -1), (10, -1), (10, 1), (-10, 1)], color="ink", width=style.CURVE)
    angc = [0, 25, 90, 155, 180, 205, 270, 335]
    rays(c, (0, 0), [exit_length((0, 0), t, -10, 10, -1, 1) + 1.3 for t in angc], angc, start=0.5)
    c.point((0, 0), r=2.2)
    c.label((-6.0, 1.0), f"{FLAT[4]:.1f}", pos="above", gap=3)
    c.label((6.0, -1.0), f"{FLAT[5]:.1f}", pos="below", gap=3)
    c.label((10.0, 1.0), f"{FLAT[0]:.1f}", pos="above right", gap=2)
    c.label((-10.0, 1.0), f"{FLAT[1]:.1f}", pos="above left", gap=2)
    c.text((0, -10.4), "sum $= 112.9$ V m", pos="below", color="accent")
    c.caption = "a flat box"
