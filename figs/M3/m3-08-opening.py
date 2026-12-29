"""M3, Chapter 8, fig:gyr-opening. The model top of _m3_08 (50 g, a disc of radius 3.0 cm with its centre 3.0 cm
from the tip) spun at 20 turns a second and let go at rest at the tilt 30 degrees, from eq:gyr-theta with the
conserved p_phi and p_psi, solved by RK4 (_m3_08.motion). (a) The top on a table, in units of 1 cm, and the path of
the end of its spindle, 5.6 cm from the tip (the disc drawn smaller than to scale), for one turn of the
precession. (b) The path of the axis seen from above,
the horizontal part of e3, between the circles of the tilts 30 degrees and 38.1 degrees (_m3_08.TH2): the axis dips
and comes back every 0.153 s and goes round once in 1.10 s, with 7 cusps in a turn."""

import math

import numpy as np

import _m3_08 as k
from phb.figlib import FULL, figure, style

assert round(k.ONUT, 3) == 0.153 and round(k.OPREC, 2) == 1.10 and int(k.OPREC / k.ONUT) == 7
ONE = k.OT <= k.OPREC + 1e-9
ALT = ("(a) A spinning top on a table, its axis leaning about 30 degrees from the vertical, drawn as a disc on a thin "
       "spindle with its tip on the table. A curve traced by the top end of the spindle runs round the vertical line "
       "through the tip in a wide circle, with small scallops that point upward. (b) The same path seen from above: a "
       "ring between two dashed circles, labelled 30 degrees and 38.1 degrees. The path starts on the inner circle, "
       "swings out to the outer one and back in seven arches, and each return to the inner circle is a sharp cusp. An "
       "arrow shows that it goes round counterclockwise.")


@figure("m3-08-opening", size=(FULL, 2.5), panels=2, share=False, ratios=(1.0, 1.0), view=(-62, 18),
        alt=ALT)
def opening(a, b):
    k.table(a, half=4.4)
    a.segment3((0, 0, 0), (0, 0, 7.0), color="muted", width=style.CONSTR, dash="dashed")
    phi0 = k.OPHI[0] + math.radians(110)
    e3 = k.axis(phi0, k.TH0)
    k.top(a, e3)
    s = 5.6
    pts = s * np.array([k.axis(phi0 + p, t) for p, t in zip(k.OPHI[ONE][::10], k.OTH[ONE][::10])])
    for p, q in zip(pts[:-1], pts[1:]):
        a.segment3(p, q, color="accent", width=style.VECTOR)
    m = k.arc3(a, (0, 0, 0), (0, 0, 1), e3, 1.4)
    a.label(m, r"30^\circ", pos="above left", gap=2)
    a.caption = "a top let go at a tilt of $30^\\circ$"

    t = np.linspace(0, 2 * math.pi, 181)
    for th, name, ang in ((k.TH0, r"30^\circ", 195), (k.TH2, rf"{math.degrees(k.TH2):.1f}^\circ", 160)):
        r = math.sin(th)
        b.path(np.stack([r * np.cos(t), r * np.sin(t)], axis=1), color="muted", width=style.CONSTR, dash="dashed")
        q = math.radians(ang)
        b.label((r * math.cos(q), r * math.sin(q)), name, pos="left" if ang < 180 else "right", gap=2,
                size="small", color="mutedtext")
    xy = np.array([k.axis(p, th)[:2] for p, th in zip(k.OPHI[ONE][::5], k.OTH[ONE][::5])])
    b.path(xy, color="accent", width=style.CURVE)
    b.point(tuple(xy[0]), r=1.6)
    b.arc((0, 0), 0.3, -40, 40, color="ink", width=style.CTRL, arrow="->")
    b.point((0, 0), r=1.2, color="muted")
    b.caption = "the axis seen from above"
