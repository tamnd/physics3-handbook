"""M3, Chapter 8, fig:gyr-sleeping. The sleeping top: the model top of _m3_08 spun with its axis near the vertical, so
that p_phi = p_psi. (a) The effective potential of eq:gyr-veff less m g l, in mJ, against the tilt from 0 to 60
degrees, at 20, 12.87 and 10 turns a second: a well about the vertical at 20 (1.32 mJ at 20 degrees), a curve flat near
0 at the limit 12.87 (0.03 mJ at 20 degrees), and a hill at 10 (-0.33 mJ at 20 degrees). (b) The two rates at which a
top near the vertical circles, the roots of I1 x^2 - I3 w3 x + m g l = 0, against the spin w3 from 40 to 200 rad/s:
5.89 and 44.37 rad/s at 20 turns a second (125.7 rad/s), 9.17 and 28.53 at 15. They meet at w3 = sqrt(4 I1 m g l)/I3
= 80.86 rad/s (12.87 turns a second), where both are 16.17 rad/s. Below it the roots are complex, and a small tilt
grows at the rate sqrt(4 I1 m g l - I3^2 w3^2)/(2 I1), drawn dashed: 5.84 per second at 12 turns a second and 10.18
at 10, while the axis turns at I3 w3/(2 I1), 15.08 and 12.57 rad/s."""

import math

import numpy as np

import _m3_08 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

WS = 2 * math.sqrt(k.I1 * k.MGL) / k.I3
assert round(WS, 2) == 80.86 and round(WS / (2 * math.pi), 2) == 12.87
REV = (20.0, WS / (2 * math.pi), 10.0)


def dv(th, f):
    """V(theta) - m g l in mJ at f turns a second with p_phi = p_psi."""
    w = 2 * math.pi * f
    return 1e3 * (k.veff(th, w, k.I3 * w) - k.MGL)


_at = np.radians([5, 10, 20, 40, 60])
assert [list(np.round(dv(_at, f), 4)) for f in REV] == [[0.0795, 0.3204, 1.3223, 5.9723, 16.3321],
                                                        [0.0001, 0.0017, 0.0276, 0.4559, 2.4517],
                                                        [-0.0221, -0.0875, -0.3348, -1.088, -1.4332]]


def roots(w):
    d = np.sqrt(np.maximum((k.I3 * w) ** 2 - 4 * k.I1 * k.MGL, 0.0))
    return (k.I3 * w - d) / (2 * k.I1), (k.I3 * w + d) / (2 * k.I1)


def growth(w):
    return np.sqrt(np.maximum(4 * k.I1 * k.MGL - (k.I3 * w) ** 2, 0.0)) / (2 * k.I1)


_r = lambda f: [round(float(x), 3) for x in roots(2 * math.pi * f)]
assert _r(20) == [5.894, 44.372] and _r(15) == [9.165, 28.534] and round(float(roots(WS)[0]), 3) == 16.171
assert round(float(growth(2 * math.pi * 12)), 3) == 5.841 and round(float(growth(2 * math.pi * 10)), 3) == 10.178
assert round(k.I3 * 2 * math.pi * 12 / (2 * k.I1), 2) == 15.08 and round(k.I3 * 2 * math.pi * 10 / (2 * k.I1), 3) \
    == 12.566
YA = (-2.0, 6.0)
ALT = ("(a) A graph of the effective potential less m g l, in millijoules, against the tilt from 0 to 60 degrees, for "
       "three spins. At 20 turns a second the curve rises steeply from zero, a well about the vertical. At 12.87 turns "
       "a second it stays flat near zero out to about 30 degrees and then rises slowly. At 10 turns a second it falls "
       "from zero, a hill. (b) A graph of rate against the spin from 40 to 200 radians per second. Above a marked spin "
       "of 80.86 two curves open out from one point at 16.2 radians per second: a slow rate that falls to about 3 and a "
       "fast rate that rises toward 80. Below the marked spin a dashed curve, the rate at which a small tilt grows, "
       "rises from zero to about 14 at 40 radians per second.")


@figure("m3-08-sleeping", size=(FULL, 2.4), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def sleeping(a, b):
    f = ph.Frame(a, (0, 60), YA, box=(0, 0, 3.2, 2.0))
    f.axes(r"\theta", r"V - mgl", r"^\circ", "mJ", xticks=[0, 20, 40, 60], yticks=[-2, 0, 2, 4, 6], xat=YA[0])
    a.path([f(0, 0), f(60, 0)], color="muted", width=style.CONSTR)
    tt = np.radians(np.linspace(0.2, 60, 300))
    for rev, col, name, pos in ((20.0, "series3", r"20\ \mathrm{rev/s}", "right"),
                                (REV[1], "series1", r"12.87", "above left"),
                                (10.0, "series2", r"10", "above")):
        v = dv(tt, rev)
        keep = v <= YA[1]
        x = np.degrees(tt[keep])
        f.curve((x, v[keep]), color=col)
        j = -1 if rev > 10 else int(np.argmin(abs(x - 45)))
        a.label(f(x[j], v[keep][j]), name, pos=pos, gap=2, size="small", color=col)
    a.caption = r"$V - mgl$ with $p_\phi = p_\psi$"

    g = ph.Frame(b, (40, 200), (0, 80), box=(0, 0, 3.2, 2.0))
    g.axes(r"\omega_3", "", r"\mathrm{rad/s}", "", xticks=[40, 80, 120, 160, 200], yticks=[0, 20, 40, 60, 80])
    b.label(g(40, 80) + (0, 0.22), r"\text{rate (s}^{-1}\text{)}", pos="right", gap=2)
    w = np.linspace(WS, 200, 300)
    lo, hi = roots(w)
    g.curve((np.concatenate([w[::-1], w]), np.concatenate([hi[::-1], lo])), color="series1")
    b.label(g(200, float(hi[-1])), r"\text{fast}", pos="left", gap=3, size="small")
    b.label(g(200, float(lo[-1])), r"\text{slow}", pos="above left", gap=2, size="small")
    v = np.linspace(40, WS, 200)
    g.curve((v, growth(v)), color="series2", dash="dashed")
    b.label(g(46, float(growth(46.0))), r"\text{growth}", pos="above right", gap=2, size="small", color="series2")
    b.path([g(WS, 0), g(WS, float(roots(WS)[0]))], color="muted", width=style.CONSTR, dash="dashed")
    b.point(g(WS, float(roots(WS)[0])), r=1.8)
    b.label(g(WS, 2.5), r"80.86", pos="right", gap=2, size="small")
    b.caption = "the rates near the vertical"
