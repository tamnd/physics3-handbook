"""F3, Chapter 4, fig:mul-spherical-element. The spherical volume element, and a thinner one near the pole.

The sphere of the radius r = 2.5 is a wire frame of meridians every 45 degrees and the circles of latitude at 45, 90
and 135 degrees; the parts on the near side are solid and those on the far side dashed. The element of the accent
lies between r and r + dr = 3.0, theta = 55 to 69 degrees (d theta = 14 degrees) and phi = 60 to 78 degrees (d phi =
18 degrees); it is drawn from patches of its six faces in the order of depth. Its sides are dr = 0.5, r d theta =
0.61 and r sin(theta) d phi = 0.64 (asserted). The grey element near the pole, theta = 15 to 29 degrees, has the same
d theta and d phi; its side along the circle of latitude is r sin(15 deg) d phi = 0.20, a third of the other, and
its volume 0.42 times the other (asserted). The volume of each, the integral of r^2 sin(theta) dr d theta d phi, is
computed by Gauss-Legendre quadrature and asserted against the closed form. The circle of latitude through the
element and its radius r sin(theta) from the z axis are dashed. The camera is the one of chapter 1: x toward the
lower left, y to the right.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

R0, DR, TH, DTH, PH, DPH, POLE = 2.5, 0.5, 55.0, 14.0, 60.0, 18.0, 15.0
AZ, EL = 35.0, 22.0
dt, dp = math.radians(DTH), math.radians(DPH)
assert round(R0 * dt, 2) == 0.61 and round(R0 * math.sin(math.radians(TH)) * dp, 2) == 0.64
assert round(R0 * math.sin(math.radians(POLE)) * dp, 2) == 0.20
XG, WG = np.polynomial.legendre.leggauss(8)


def volume(t0: float) -> float:
    """The volume of the element from the polar angle t0 (degrees): Gauss-Legendre in r and theta, times d phi."""
    rs, wr = R0 + DR / 2 * (XG + 1), DR / 2 * WG
    a = math.radians(t0)
    ts, wt = a + dt / 2 * (XG + 1), dt / 2 * WG
    return float(np.sum(np.outer(wr * rs ** 2, wt * np.sin(ts)))) * dp


for t0 in (TH, POLE):
    a = math.radians(t0)
    exact = ((R0 + DR) ** 3 - R0 ** 3) / 3 * (math.cos(a) - math.cos(a + dt)) * dp
    assert abs(volume(t0) - exact) < 1e-12
assert round(volume(POLE) / volume(TH), 2) == 0.42

ALT = ("A sphere of radius r drawn as a wire frame, with the axes x toward the lower left, y to the right and z up "
       "from its centre. A thin line from the centre goes to a point of the sphere at the angle theta from the z axis; "
       "theta is marked between them, and the angle phi is marked in the xy plane between the x axis and the line "
       "under the point. On the sphere at that point sits a small curved box in the accent, reaching outward: its "
       "sides are d r along the radius, r d theta along the meridian and r sin theta d phi along the circle of "
       "latitude. That circle is dashed, and so is its radius r sin theta from the z axis to the box. Near the north "
       "pole a grey box with the same angles d theta and d phi is much narrower along its circle of latitude.")


def sph(r, t, p):
    t, p = math.radians(t), math.radians(p)
    return np.array([r * math.sin(t) * math.cos(p), r * math.sin(t) * math.sin(p), r * math.cos(t)])


def element(c, t0, color, k, n=6):
    """The box r..r+dr, t0..t0+dth, PH..PH+dph from patches of its faces, and its edges."""
    ts, ps = np.linspace(t0, t0 + DTH, n + 1), np.linspace(PH, PH + DPH, n + 1)
    ed = dict(edge=None, opacity=1.0)
    for r, kk in ((R0, k), (R0 + DR, k)):
        for i in range(n):
            for j in range(n):
                c.polygon3([sph(r, ts[i], ps[j]), sph(r, ts[i + 1], ps[j]), sph(r, ts[i + 1], ps[j + 1]),
                            sph(r, ts[i], ps[j + 1])], fill=color, k=kk, **ed)
    for t in (t0, t0 + DTH):
        for j in range(n):
            c.polygon3([sph(R0, t, ps[j]), sph(R0 + DR, t, ps[j]), sph(R0 + DR, t, ps[j + 1]),
                        sph(R0, t, ps[j + 1])], fill=color, k=k + 0.15, **ed)
    for p in (PH, PH + DPH):
        for i in range(n):
            c.polygon3([sph(R0, ts[i], p), sph(R0 + DR, ts[i], p), sph(R0 + DR, ts[i + 1], p),
                        sph(R0, ts[i + 1], p)], fill=color, k=k - 0.12, **ed)
    for r in (R0, R0 + DR):
        for t in (t0, t0 + DTH):
            for j in range(n):
                c.segment3(sph(r, t, ps[j]), sph(r, t, ps[j + 1]), color=color, width=style.VECTOR)
        for p in (PH, PH + DPH):
            for i in range(n):
                c.segment3(sph(r, ts[i], p), sph(r, ts[i + 1], p), color=color, width=style.VECTOR)
    for t in (t0, t0 + DTH):
        for p in (PH, PH + DPH):
            c.segment3(sph(R0, t, p), sph(R0 + DR, t, p), color=color, width=style.VECTOR)


@figure("f3-04-spherical-element", size=(4.2, 3.45), view=(AZ, EL), alt=ALT)
def spherical(c):
    a, e = math.radians(AZ), math.radians(EL)
    eye = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])

    def wire(pts, dash_back=True, color="muted"):
        for p, q in zip(pts[:-1], pts[1:]):
            if (p + q) @ eye > 0:
                c.segment3(p, q, color=color, width=style.CONSTR)
            elif dash_back:
                c.path([p, q], color="light", width=style.CONSTR, dash="dashed", layer=0)

    c.circle((0, 0), R0, color="muted", width=style.CONSTR, layer=0)
    for p in range(0, 360, 45):
        wire([sph(R0, t, p) for t in np.linspace(0, 180, 73)])
    for t in (45, 90, 135):
        wire([sph(R0, t, p) for p in np.linspace(0, 360, 145)])
    lat = [sph(R0, TH, p) for p in np.linspace(0, 360, 145)]
    for p, q in zip(lat[:-1], lat[1:]):
        c.segment3(p, q, color="ink", width=style.CTRL, dash="dashed")
    o = np.zeros(3)
    for v, name, pos in (((R0 + 1.3, 0, 0), "x", "below left"), ((0, R0 + 1.1, 0), "y", "right"),
                         ((0, 0, R0 + 1.0), "z", "above")):
        c.arrow3(o, np.array(v, float), color="ink", width=style.AXIS)
        c.label(v, name, pos=pos, gap=1.5)
    corner = sph(R0, TH, PH)
    foot = np.array([corner[0], corner[1], 0.0])
    c.segment3(o, corner, color="ink", width=style.CTRL)
    c.segment3(o, foot, color="muted", width=style.CONSTR)
    c.segment3(foot, corner, color="muted", width=style.CONSTR, dash="dashed")
    c.segment3((0, 0, corner[2]), corner, color="ink", width=style.CTRL, dash="dashed")
    for i, (u, v) in enumerate(zip(np.linspace(0, TH, 24)[:-1], np.linspace(0, TH, 24)[1:])):
        c.segment3(sph(0.9, u, PH), sph(0.9, v, PH), color="ink", width=style.CTRL)
    for u, v in zip(np.linspace(0, PH, 24)[:-1], np.linspace(0, PH, 24)[1:]):
        c.segment3(sph(0.9, 90, u), sph(0.9, 90, v), color="ink", width=style.CTRL)
    element(c, TH, "accent", 0.5)
    element(c, POLE, "muted", 0.62)
    c.label(sph(1.1, TH / 2, PH), "\\theta", pos="above right", gap=1.5)
    c.label(sph(1.1, 90, PH / 2), "\\varphi", pos="below", gap=1.5)
    c.label(corner * 0.62, "r", pos="below right", gap=1.5)
    c.label((np.array([0, 0, corner[2]]) + corner) / 2, "r\\sin\\theta", pos="above", gap=1.5, halo=True)
    c.label(sph(R0 + DR, TH + DTH, PH), "\\mathrm{d}r", pos="below", gap=2.5)
    c.label(sph(R0 + DR, TH + DTH / 2, PH + DPH), "r\\,\\mathrm{d}\\theta", pos="right", gap=2.5)
    c.label(sph(R0 + DR, TH + DTH, PH + DPH / 2), "r\\sin\\theta\\,\\mathrm{d}\\varphi", pos="below right", gap=2,
            halo=True)
