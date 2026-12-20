"""M2, Chapter 11, fig:wsp-intensity-loglog. The intensity of a source of P = 1 W against the distance, on log
scales. The ideal law I = P/(4 pi r^2) is a straight line of slope -2 (the accent), through 0.0796 W/m^2 at 1 m and
7.96e-4 W/m^2 at 10 m. Three ways a real field leaves it:
- a source that is not small: a line of length L = 10 m whose pieces sound independently (a road), on its middle
  normal, I = P/(2 pi L r) arctan(L/(2r)): slope -1 for r << L, slope -2 for r >> L;
- a room: the reflected sound adds a constant I_room = 4P/R_room with the room constant R_room = 75 m^2 (a classroom
  of about 300 m^2 of wall with an absorption of 0.2), drawn up to 10 m; the two parts are equal at 1.22 m;
- absorption in air at 8 kHz, 20 C and 50 % humidity (ISO 9613-1): an extra factor exp(-alpha r), alpha = 0.0242/m;
  at 1 kHz alpha = 0.00107/m changes the line by less than the width of the line below about 100 m."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_11e import iso9613_alpha

ALT = ("A graph of intensity against distance, both on logarithmic scales from 0.1 to 1000 metres and from 10 to "
       "the minus 8 to 10 watts per square metre. A straight line of slope minus 2 is the inverse square law for "
       "1 watt, with points at 1 metre and 10 metres. A dashed curve for a line source 10 metres long lies below it "
       "close to the source with a slope of minus 1 and joins it far away. A dotted curve for a room flattens out "
       "beyond about 1 metre. A dash dot curve for absorption at 8 kilohertz bends down below the line beyond about "
       "50 metres.")

P = 1.0
L = 10.0
R_ROOM = 75.0
I_ROOM = 4 * P / R_ROOM
A8 = iso9613_alpha(8000)
A1 = iso9613_alpha(1000)
assert abs(A8 - 0.0242) < 5e-5 and abs(A1 - 0.001074) < 5e-6
assert abs(math.sqrt(P / (4 * math.pi * I_ROOM)) - 1.22) < 0.005


def ideal(r):
    return P / (4 * math.pi * r * r)


def line(r):
    return P / (2 * math.pi * L * r) * math.atan(L / (2 * r))


@figure("m2-11-intensity-loglog", size=(FULL, 3.1), alt=ALT)
def loglog(c):
    lo = -8
    f = ph.Frame(c, (-1, 3), (lo, 1), box=(0, 0, 6.4, 3.8))
    f.axes("r", "I", "m", "W/m^2", xticks=[-1, 0, 1, 2, 3], yticks=list(range(lo, 2)),
           xticklabels=["0.1", "1", "10", "100", "1000"],
           yticklabels=["10^{%d}" % k if k not in (0, 1) else ("1" if k == 0 else "10") for k in range(lo, 2)])

    def lg(fn, r0, r1, **kw):
        xs = [r0 + (r1 - r0) * i / 400 for i in range(401)]
        pts = [(x, math.log10(fn(10 ** x))) for x in xs]
        pts = [p for p in pts if p[1] >= lo]
        return f.curve(([p[0] for p in pts], [p[1] for p in pts]), **kw)

    lg(ideal, -1, 3, color="accent")
    lg(line, -1, 3, color="ink", width=style.VECTOR, dash="dashed")
    lg(lambda r: ideal(r) + I_ROOM, -1, 1, color="ink", width=style.VECTOR, dash="dotted")
    lg(lambda r: ideal(r) * math.exp(-A8 * r), 1, 3, color="ink", width=style.VECTOR, dash="dash dot")
    for r in (1, 10):
        f.point(math.log10(r), math.log10(ideal(r)), color="accent", r=2.2)
    c.label(f(0, math.log10(ideal(1))), "0.0796", pos="above right", gap=10)
    c.label(f(1, math.log10(ideal(10))), "7.96\\times 10^{-4}", pos="right", gap=4)
    # the slope triangle above the line
    x0, x1 = 1.5, 2.5
    ya = math.log10(ideal(10 ** x0)) + 0.6
    c.path([f(x0, ya), f(x1, ya), f(x1, ya - 2), f(x0, ya)], color="muted", width=style.CTRL)
    c.label(f(x1, ya - 1), "2", pos="left", color="mutedtext")
    c.label(f((x0 + x1) / 2, ya), "1", pos="above", color="mutedtext")
    c.text(f(x1 + 0.04, ya - 1.6), "slope -2", pos="right", color="mutedtext")
    c.text(f(-0.95, -2.3), "line source 10 m long", pos="right")
    c.text(f(0.75, -1.02), "room", pos="above")
    c.text(f(2.12, -7.4), "absorption, 8 kHz", pos="left")
    c.label(f(-0.5, math.log10(ideal(10 ** -0.5)) + 0.25), "P/(4\\pi r^2)", pos="above right", color="accent")
