"""F4, Chapter 12, fig:tns-mohr. The stress at the surface of the bolt of ex:tns-bolt and its Mohr's circle.

(a) A square of the surface, x1 along the axis of the bolt (across the page), 2 units on a side: sigma_11 = 400 MPa
drawn to 0.0014 units per MPa, and the shear 150 MPa as short arrows of one length along the four faces. A cut
through the middle with its normal n at theta = 30 degrees from x1; its traction t = (421.4, 129.9) MPa, drawn to
0.0014 units per MPa, splits into sigma_n = 429.9 MPa along n and tau = -98.2 MPa along the cut. (b) Mohr's circle
in a frame of one scale for both axes: the centre 200 MPa, the radius 250 MPa; the cut at theta = 0 is the point
(400, 150), marked theta = 0, and the cut of (a) the point (429.9, -98.2), marked theta = 30 degrees, 2 theta = 60
degrees round the circle from it; the circle crosses the axis at 450 and -50 MPa. The moving figure
interactive/tns-cut draws both panels for any theta.
"""

import math

import numpy as np

from _f4_12 import BOLT, mohr

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

TH, K, KT = 30.0, 0.0014, 0.0014
S11, S22, S12 = BOLT
_t = math.radians(TH)
N = np.array([math.cos(_t), math.sin(_t)])
T = np.array([[S11, S12], [S12, S22]]) @ N
SN, TAU = mohr(*BOLT, TH)
CEN, RAD = (S11 + S22) / 2, math.hypot((S11 - S22) / 2, S12)
assert [round(x, 1) for x in T] == [421.4, 129.9] and [round(SN, 1), round(TAU, 1)] == [429.9, -98.2]
assert abs(T @ N - SN) < 1e-9 and abs(T @ np.array([-N[1], N[0]]) - TAU) < 1e-9
assert (CEN, RAD) == (200.0, 250.0)

ALT = ("(a) A square of the surface of the bolt. Long arrows labelled 400 pull left and right on its side faces, and "
       "short arrows labelled 150 run along all four faces. A line through the middle is a cut whose normal n is 30 "
       "degrees, theta, above the axis. The traction t on the cut points right and a little up, and splits into "
       "sigma n along the normal and a short tau along the cut. (b) A circle in the plane of sigma n across and tau "
       "up, centred at 200 on the sigma axis, crossing it at minus 50 and 450. The point at 400 and 150 is the cut "
       "at theta equal to 0; the point of the cut of (a) is 60 degrees further round, below the axis, at 429.9 and "
       "minus 98.2.")


@figure("f4-12-mohr", size=(FULL, 2.6), panels=2, ratios=(1.15, 1.0), alt=ALT)
def mohrs(a, b):
    c = 1.0
    a.path([(-c, -c), (c, -c), (c, c), (-c, c)], color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.92))
    for k in (1, -1):
        a.arrow((k * (c + 0.2), 0), (k * (c + 0.2 + K * S11), 0), color="ink", width=style.VECTOR)
        a.arrow((k * (c + 0.1), -k * 0.3), (k * (c + 0.1), k * 0.3), color="ink", width=style.CTRL)
        a.arrow((-k * 0.3, k * (c + 0.1)), (k * 0.3, k * (c + 0.1)), color="ink", width=style.CTRL)
    a.label((c + 0.2 + K * S11, 0), "400", pos="above", gap=3)
    a.label((0.3, c + 0.1), "150", pos="right", size="small", gap=2)
    e = np.array([-N[1], N[0]])
    h = c / N[0]
    a.path([-h * e, h * e], color="ink", width=style.CURVE)
    q = 0.52 * e
    a.path([q, q + (0.48, 0)], color="muted", width=style.CONSTR, dash="dashed")
    a.arrow(q, q + 0.4 * N, color="muted", width=style.CTRL, dash="dashed")
    a.label(q + 0.4 * N, "\\hat{\\mathbf{n}}", pos="above", gap=2)
    a.arc(q, 0.26, 0, TH, color="ink", width=style.CTRL)
    a.label(q + 0.26 * np.array([math.cos(_t / 2), math.sin(_t / 2)]), "\\theta", pos=TH / 2, size="small", gap=2)
    a.arrow((0, 0), KT * T, color="accent", width=style.CURVE)
    a.label(KT * T, "\\mathbf{t}", pos="right", gap=3)
    ph.components(a, (0, 0), KT * T, labels=("\\sigma_\\mathrm{n}", "\\tau"), axis=TH, pos=("above", "below"))
    a.caption = "a cut through the bolt"

    f = ph.Frame(b, (-100, 500), (-300, 300), box=(0, -1.2, 2.4, 1.2))
    f.axes("\\sigma_\\mathrm{n}", "\\tau", "MPa", "MPa", xticks=(-50, 200, 450), yticks=(-250, 250),
           xticklabels=("", "200", ""), grid=False, xat=0, yat=0)
    u = np.radians(np.linspace(0, 360, 181))
    b.path(f.pts(CEN + RAD * np.cos(u), RAD * np.sin(u)), color="accent", width=style.CURVE, closed=True)
    p0, p1, o = f(S11, S12), f(SN, TAU), f(CEN, 0)
    b.path([o, p0], color="ink", width=style.CTRL)
    b.path([o, p1], color="ink", width=style.CTRL)
    a0 = math.degrees(math.atan2(S12, S11 - CEN))
    a1 = math.degrees(math.atan2(TAU, SN - CEN))
    assert round(a0 - a1, 6) == 2 * TH
    rr = 0.3
    b.arc(o, rr, a1, a0, color="ink", width=style.CTRL)
    m = math.radians((a0 + a1) / 2)
    b.label(o + rr * np.array([math.cos(m), math.sin(m)]), "2\\theta", pos=math.degrees(m), size="small", gap=2)
    b.point(o, r=1.4)
    b.point(p0, "\\theta = 0", pos="above right")
    b.point(p1, "\\theta = 30^\\circ", pos="below right")
    for x in (CEN + RAD, CEN - RAD):
        b.point(f(x, 0), r=1.4)
        b.label(f(x, 0), f"{x:.0f}", pos="below right" if x > CEN else "below left", size="footnotesize", gap=2.6,
                tick=True)
    for y in (RAD, -RAD):
        b.point(f(CEN, y), r=1.4)
    b.caption = "Mohr's circle"
