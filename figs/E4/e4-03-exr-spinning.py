"""E4, Chapter 3, fig:fim-exr-spinning. A charged spherical shell spinning about z, and a uniformly magnetized sphere:
the same pattern of surface current.

Both spheres have the radius R = 1 and are seen from in front and EL = 15 deg above (an orthographic view: the
sphere is a circle, and a circle of latitude an ellipse; its back half, behind the sphere, is dashed). The rings,
drawn grey, are the circles of latitude at theta = 30, 60, 90, 120 and 150 deg. On the front half of each ring three
arrows along phi-hat, at phi = -90 deg (the point nearest the eye) and -90 +- 50 deg, have the length 0.55 sin(theta)
in space: longest at the equator, and none at the poles, where the current is zero (dots).
(a) The shell with the charge Q, spinning at omega about +z (the curved arrow above it, counterclockwise seen from
above): a point at theta moves at omega R sin(theta) along phi-hat, so K = sigma omega R sin(theta) phi-hat, with
sigma = Q/4 pi R^2.
(b) The sphere with M along +z (accent): its bound current is K_b = M x n-hat = M sin(theta) phi-hat. Asserted with
numpy at points of the sphere: the two currents are the same vector field when M = sigma omega R, the arrows point
along +phi-hat in both, and the numbers of the solution for Q = 1.0 uC, R = 5.0 cm and 100 turns per second,
B = mu0 Q omega/6 pi R = 8.4e-10 T and m = Q R^2 omega/3.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

EL = math.radians(15.0)
THETAS = [30, 60, 90, 120, 150]
PHIS = [-140, -90, -40]
L0 = 0.55
VIEW = np.array([0.0, -math.cos(EL), math.sin(EL)])        # toward the eye
UP = np.array([0.0, math.sin(EL), math.cos(EL)])           # up on the page
assert abs(VIEW @ UP) < 1e-15

# the two currents: K = sigma omega R sin(theta) phi-hat, and M x n-hat with M = sigma omega R z-hat
MU0 = 1.25663706127e-6
for th in np.radians([10, 45, 90, 135, 170]):
    for ph in np.radians([-120, -90, 0, 60]):
        n = np.array([math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)])
        phi_hat = np.array([-math.sin(ph), math.cos(ph), 0.0])
        k_spin = math.sin(th) * phi_hat                     # sigma omega R = 1
        k_mag = np.cross([0.0, 0.0, 1.0], n)                 # M = 1
        assert np.allclose(k_spin, k_mag)
assert np.allclose(np.cross([0.0, 0.0, 1.0], [0.0, -1.0, 0.0]), [1.0, 0.0, 0.0])   # +x at the front point
Q, R, OM = 1.0e-6, 0.05, 2 * math.pi * 100
B_IN = MU0 * Q * OM / (6 * math.pi * R)
M_SPIN = Q * OM / (4 * math.pi * R)
assert f"{B_IN:.1e}" == "8.4e-10"
assert abs(2 / 3 * MU0 * M_SPIN - B_IN) < 1e-20 and abs(4 / 3 * math.pi * R ** 3 * M_SPIN - Q * R ** 2 * OM / 3) < 1e-15


def proj(p):
    p = np.asarray(p, float)
    return np.array([p[0], p @ UP])


def ring_point(th, ph):
    return np.array([math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)])


def rings(c):
    for deg in THETAS:
        th = math.radians(deg)
        phs = np.radians(np.linspace(-180, 180, 361))
        pts = np.array([proj(ring_point(th, p)) for p in phs])
        vis = np.array([ring_point(th, p) @ VIEW > 0 for p in phs])
        for want, col, w, dash in ((True, "muted", style.CTRL, "solid"), (False, "muted", style.CONSTR, "dashed")):
            run = []
            for q, v in zip(pts, vis):
                if v == want:
                    run.append(q)
                elif run:
                    if len(run) > 1:
                        c.path(run, color=col, width=w, dash=dash)
                    run = []
            if len(run) > 1:
                c.path(run, color=col, width=w, dash=dash)
        for pd in PHIS:
            ph = math.radians(pd)
            p = ring_point(th, ph)
            assert p @ VIEW > 0
            t = np.array([-math.sin(ph), math.cos(ph), 0.0]) * L0 * math.sin(th)
            c.path([proj(p - t / 2), proj(p + t / 2)], color="ink", width=style.CURVE, arrow="->")


def axis(c):
    top, bot = proj((0, 0, 1)), proj((0, 0, -1))
    c.segment(proj((0, 0, 1.0)), proj((0, 0, 1.55)), color="ink", width=style.CTRL, arrow="->")
    c.segment(bot, top, color="muted", width=style.CONSTR, dash="dashed")
    c.segment(proj((0, 0, -1.0)), proj((0, 0, -1.35)), color="ink", width=style.CTRL)
    c.label(proj((0, 0, 1.55)), "z", pos="right")
    c.point(top, r=1.6)
    c.point(bot, r=1.6, color="muted")


ALT = ("Two spheres side by side, each seen from in front and a little above, with a vertical z axis through it "
       "and five grey circles of latitude drawn as ellipses, their back halves dashed. On the front half of each "
       "circle three short bold arrows point the same way round, to the right at the front: the arrows are longest "
       "on the equator, shorter on the circles above and below, and there are none at the two poles, marked by "
       "dots. (a) A thin shell, marked +Q, with a curved arrow omega round the axis above it, turning the same way "
       "as the arrows; the current is marked sigma omega R sin theta. (b) A shaded solid sphere with an accent "
       "arrow M pointing up through its centre; its bound current is marked M sin theta. The arrows of the two "
       "drawings are the same.")


@figure("e4-03-exr-spinning", size=(4.75, 2.2), panels=2, alt=ALT)
def spinning(a, b):
    for c in (a, b):
        c.view(-1.55, 2.25, -1.4, 1.75)
    a.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("accent", 0.93), layer=0)
    b.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("muted", 0.82), layer=0)
    for c in (a, b):
        axis(c)
        rings(c)
    # (a) the spin
    zc, rc = 1.32, 0.28
    phs = np.radians(np.linspace(-160, 10, 60))
    arc = [proj((rc * math.cos(p), rc * math.sin(p), zc)) for p in phs]
    a.path(arc, color="ink", width=style.VECTOR, arrow="->")
    a.label(arc[0], "\\omega", pos="left")
    a.label(proj((-0.72, 0, 0.72)), "+Q", pos="above left")
    eq = proj(ring_point(math.pi / 2, 0.0))
    a.label(eq, "\\sigma\\omega R\\sin\\theta", pos="right", gap=5, size="footnotesize")
    a.caption = "a spinning charged shell"
    # (b) the magnetized sphere
    b.arrow(proj((0, 0, -0.55)), proj((0, 0, 0.55)), color="accent", width=style.CURVE)
    b.label(proj((0, 0, 0.25)), "\\mathbf{M}", pos="left", color="accent", halo=True)
    b.label(eq, "M\\sin\\theta", pos="right", gap=5, size="footnotesize")
    b.caption = "a uniformly magnetized sphere"
