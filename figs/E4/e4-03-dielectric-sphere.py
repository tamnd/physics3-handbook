"""E4, Chapter 3, fig:fim-dielectric-sphere. A dielectric sphere in a uniform field, and the field inside against eps_r.

Units of the radius a and of E0 (upward, along +z). (a) eps_r = 6. Outside, V = -E0 r cos(theta) + B cos(theta)/r^2
with B = a^3 E0 (eps_r - 1)/(eps_r + 2) = 5/8; inside, the uniform field A = 3 E0/(eps_r + 2) = 3/8 (asserted from
the two conditions at r = a). Outside, the lines of E are the level curves of the flux function
psi = rho^2 (1/2 + B/r^3) (rho the distance from the axis), for which E_r = (1/(r^2 sin theta)) d psi/d theta and
E_theta = -(1/(r sin theta)) d psi/d r (asserted against -grad V by differences). Far away psi = rho^2/2, so the
levels psi = (0.2 k)^2/2, k = 1 to 11, are lines that start 0.2 apart; the seven with psi < 9/8 (the value of psi on
the equator of the sphere) end on the lower half of the sphere and start again from the upper half, crowding toward
the poles, and the other four bend round it. Inside, the field is 3/8 of E0, so the lines, straight and upright, are
0.2/(3/8) = 0.533 apart: three lines, at x = 0 and +-0.533. The window is |x|, |z| <= 2.4.
(b) The field inside in units of E0 against eps_r from 1 to 100 on a log scale: the sphere 3/(eps_r + 2) (accent),
the cylinder across the field 2/(eps_r + 1) (dashed) and the slab across the field 1/eps_r (ink), with dotted lines
at glass, eps_r = 6, where the sphere keeps 0.375, and water, 78, where it keeps 0.0375 (asserted).
"""

import math

import numpy as np

from _e4_03b import head, nearest
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

EPS = 6.0
B = (EPS - 1) / (EPS + 2)
A = 3 / (EPS + 2)
# the two conditions at r = a: V continuous, A = 1 - B; eps_r dV/dr continuous, eps_r A = 1 + 2B
assert abs(A - (1 - B)) < 1e-12 and abs(EPS * A - (1 + 2 * B)) < 1e-12
assert abs(A - 3 / 8) < 1e-12 and abs(B - 5 / 8) < 1e-12
W = 2.4
SP = 0.2
LEVELS = [(SP * k) ** 2 / 2 for k in range(1, 12)]
EQ = 0.5 + B
assert sum(1 for v in LEVELS if v < EQ) == 7
INNER = SP / A
assert abs(INNER - 0.5333) < 1e-3


def psi(x, z):
    r = math.hypot(x, z)
    if r < 1.0:
        return math.nan
    return x * x * (0.5 + B / r ** 3)


def field(x, z):
    r = math.hypot(x, z)
    if r < 1.0:
        return 0.0, A
    return 3 * B * x * z / r ** 5, 1 - B * (1 / r ** 3 - 3 * z * z / r ** 5)


def volt(x, z):
    r = math.hypot(x, z)
    return -z + B * z / r ** 3


# the flux function gives the same field as -grad V, at a point outside (in the plane, rho = x)
_x, _z, _h = 1.3, 0.7, 1e-5
_r, _t = math.hypot(_x, _z), math.atan2(_x, _z)
_ex = -(volt(_x + _h, _z) - volt(_x - _h, _z)) / (2 * _h)
_ez = -(volt(_x, _z + _h) - volt(_x, _z - _h)) / (2 * _h)
assert abs(_ex - field(_x, _z)[0]) < 1e-7 and abs(_ez - field(_x, _z)[1]) < 1e-7


def _psi_polar(r, t):
    return psi(r * math.sin(t), r * math.cos(t))


_dpt = (_psi_polar(_r, _t + _h) - _psi_polar(_r, _t - _h)) / (2 * _h)
_dpr = (_psi_polar(_r + _h, _t) - _psi_polar(_r - _h, _t)) / (2 * _h)
_er, _et = _dpt / (_r ** 2 * math.sin(_t)), -_dpr / (_r * math.sin(_t))
assert abs(_er - (_ex * math.sin(_t) + _ez * math.cos(_t))) < 1e-6
assert abs(_et - (_ex * math.cos(_t) - _ez * math.sin(_t))) < 1e-6


def sphere(e):
    return 3 / (e + 2)


def cylinder(e):
    return 2 / (e + 1)


def slab(e):
    return 1 / e


assert abs(sphere(6) - 0.375) < 1e-12 and abs(sphere(78) - 0.0375) < 1e-12
assert abs(3 * 78 / 80 - 2.93) < 0.0051         # the field outside at the poles of a drop of water

ALT = ("(a) A shaded circle, the sphere, in a field that points up. Far from it the field lines are straight, "
       "upright and evenly spaced. The lines near the axis bend in toward the sphere and end on its lower half, "
       "crowded toward the bottom pole, and start again from its upper half, crowded toward the top pole; the "
       "outer lines bend round it. Inside, three straight upright lines, farther apart than the lines far away, "
       "carry the field 3/8 of E0. (b) The field inside in units of E0 against the relative permittivity from 1 to "
       "100 on a log scale. All three curves start at 1. The accent curve for the sphere falls the slowest, the "
       "dashed curve for the cylinder lies below it, and the ink curve for the slab falls the fastest. Dotted "
       "lines mark glass at 6, where the sphere keeps 0.375, and water at 78, where it keeps less than 0.04.")


@figure("e4-03-dielectric-sphere", size=(FULL, 2.6), panels=2, share=False, ratios=(1.0, 1.15), alt=ALT)
def dielectric_sphere(a, b):
    # (a) the lines of E
    a.view(-W, W, -W, W)
    a.circle((0, 0), 1.0, color=None, fill=tint("accent", 0.88), layer=1)
    box = (-W, W, -W, W)
    for v in LEVELS:
        for p in ph.contour(psi, box, v, n=240):
            if len(p) < 3:
                continue
            a.path(p, color="ink", width=style.VECTOR)
            zt = -1.75 if p[:, 1].mean() < 0.3 else 1.75
            i = nearest(p, (p[np.argmin(abs(p[:, 1] - zt)), 0], zt))
            head(a, p, i, field(*p[i]))
    for z0, z1 in ((-W, -1.0), (1.0, W)):
        pts = np.array([(0.0, z0), (0.0, z1)])
        a.path(pts, color="ink", width=style.VECTOR)
        m = np.array([(0.0, z) for z in np.linspace(z0, z1, 21)])
        head(a, m, nearest(m, (0, -1.75 if z0 < 0 else 1.75)), (0, 1))
    for x in (-INNER, 0.0, INNER):
        h = math.sqrt(1 - x * x)
        m = np.array([(x, z) for z in np.linspace(-h, h, 21)])
        a.path(m, color="ink", width=style.VECTOR)
        head(a, m, 10, (0, 1))
    a.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    a.label((INNER / 2, 0.42), "\\tfrac38 E_0", size="small", pos="center", halo=True)
    a.label((0.0, -1.0), "\\varepsilon_\\mathrm{r} = 6", pos=-60, gap=6, halo=True)
    a.label((-2.2, W), "\\mathbf{E}_0", pos="above", gap=3)
    a.caption = "lines of $\\mathbf{E}$"

    # (b) the field inside against eps_r
    f = ph.Frame(b, (0.0, 2.0), (0.0, 1.0), box=(0, 0, 2.7, 2.0))
    f.axes("\\varepsilon_\\mathrm{r}", "E_\\mathrm{in}/E_0", xticks=[0, 1, 2], xticklabels=["1", "10", "100"],
           yticks=[0, 0.25, 0.5, 0.75, 1.0], yticklabels=["0", "0.25", "0.5", "0.75", "1"], grid=False, over=0.15)
    for k in range(2, 10):
        for dec in (0, 1):
            b.tick(f(math.log10(k) + dec, 0), (0, 1), length=1.8)
    for e, name in ((6.0, "glass"), (78.0, "water")):
        u = math.log10(e)
        b.segment(f(u, 0), f(u, 1.0), color="muted", width=style.GRID, dash="dotted")
        b.text(f(u, 1.0), name, pos="above", size="footnotesize")
        for fn, col in ((sphere, "accent"), (cylinder, "ink"), (slab, "ink")):
            f.point(u, fn(e), color=col, r=1.5)
    f.curve(lambda u: slab(10 ** u), color="ink", n=300)
    f.curve(lambda u: cylinder(10 ** u), color="ink", dash="dashed", n=300)
    f.curve(lambda u: sphere(10 ** u), color="accent", n=300)
    b.text(f(1.62, sphere(10 ** 1.62)), "sphere", pos="above right", color="accent", size="footnotesize")
    uc = 1.12
    b.segment(f(uc, cylinder(10 ** uc) + 0.01), f(1.42, 0.43), color="muted", width=style.CONSTR)
    b.text(f(1.42, 0.43), "cylinder", pos="above", size="footnotesize", gap=1)
    b.text(f(0.42, 0.17), "slab", pos="center", size="footnotesize")
    b.caption = "the field inside"
