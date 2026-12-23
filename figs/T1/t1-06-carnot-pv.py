"""T1, Chapter 6, fig:eng-carnot-pv. The Carnot cycle of ex:eng-carnot on the p-V diagram.

Air with gamma = 1.40 between T_h = 500 K and T_c = 300 K. A: 1.0 L and 400 kPa, so n = p V/(R T) = 0.09622 mol.
A to B isothermal expansion at 500 K to 2.0 L, 200 kPa. B to C adiabatic expansion to 300 K: V_C = 2.0 L times
(5/3)^(1/0.4) = 7.172 L, 33.46 kPa. C to D isothermal squeeze at 300 K to V_D = 1.0 L times (5/3)^2.5 = 3.586 L,
66.93 kPa. D to A adiabatic squeeze. Q_h = n R T_h ln 2 = 277.26 J, Q_c = n R T_c ln 2 = 166.36 J, W = 110.90 J, the
shaded area, and W/Q_h = 1 - 300/500 = 0.4. The two isotherms are drawn on, thin and grey, and the two adiabats
dashed and grey, as the house style asks; the cycle is in the accent. Asserted: the states, the heats, the work by the
trapezoid rule round the loop, and the efficiency.
"""

import math

from _t1_06 import GAMMA, R, mid_arrow

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TH, TC, VA, PA, VB = 500.0, 300.0, 1.0, 400.0, 2.0          # L and kPa
N = PA * VA / (R * TH)                                       # kPa L = J
K = (TH / TC) ** (1 / (GAMMA - 1))
VC, VD = VB * K, VA * K
ISO = lambda t: (lambda v: N * R * t / v)
ADB = lambda v0, p0: (lambda v: p0 * (v0 / v) ** GAMMA)
PB, PC, PD = ISO(TH)(VB), ISO(TC)(VC), ISO(TC)(VD)
QH, QC = N * R * TH * math.log(VB / VA), N * R * TC * math.log(VC / VD)


def loop(n=400):
    def seg(f, v0, v1):
        return [(v0 + i * (v1 - v0) / n, f(v0 + i * (v1 - v0) / n)) for i in range(n + 1)]
    return seg(ISO(TH), VA, VB) + seg(ADB(VB, PB), VB, VC)[1:] + seg(ISO(TC), VC, VD)[1:] + seg(ADB(VA, PA), VD, VA)[1:]


LOOP = loop()
W = -sum(0.5 * (p0 + p1) * (v0 - v1) for (v0, p0), (v1, p1) in zip(LOOP, LOOP[1:]))
assert round(N, 5) == 0.09622 and round(VC, 3) == 7.172 and round(VD, 3) == 3.586
assert round(PB, 1) == 200.0 and round(PC, 2) == 33.46 and round(PD, 2) == 66.93
assert round(QH, 2) == 277.26 and round(QC, 2) == 166.36 and abs(W - (QH - QC)) < 0.02
assert abs(W / QH - (1 - TC / TH)) < 1e-4

ALT = ("A p-V diagram of a Carnot cycle: the pressure from 0 to 450 kilopascals against the volume from 0 to 8 litres. "
       "Two thin grey isotherms, at 500 and at 300 kelvins, and two dashed grey adiabats cross each other. The cycle "
       "runs clockwise round the four crossings: from A at 1.0 litre and 400 kilopascals along the hot isotherm to B "
       "at 2.0 litres, down an adiabat to C at 7.17 litres, back along the cold isotherm to D at 3.59 litres, and up "
       "an adiabat to A. The heat Q h comes in on the hot isotherm and Q c goes out on the cold one. The area inside "
       "the loop, the work, is shaded.")


@figure("t1-06-carnot-pv", size=(WIDE, 2.7), alt=ALT)
def carnot_pv(c):
    f = ph.Frame(c, (0, 8.4), (0, 450), box=(0, 0, 3.3, 2.3))
    f.axes("V", "p", "L", "kPa", xticks=[0, 2, 4, 6, 8], yticks=[0, 100, 200, 300, 400], grid=True, over=0.12)
    f.curve(ISO(TH), 0.95, 8.4, color="muted", width=style.CONSTR)
    f.curve(ISO(TC), 0.6, 8.4, color="muted", width=style.CONSTR)
    f.curve(ADB(VB, PB), 1.8, 8.4, color="muted", width=style.CTRL, dash="dashed")
    f.curve(ADB(VA, PA), 0.95, 8.4, color="muted", width=style.CTRL, dash="dashed")
    c.region([f(*p) for p in LOOP], color="accent")
    c.path([f(*p) for p in LOOP], color="accent", width=style.CURVE, closed=True)
    vm = math.sqrt(VA * VB)
    mid_arrow(c, f, (vm - 0.02, ISO(TH)(vm - 0.02)), (vm + 0.02, ISO(TH)(vm + 0.02)))
    vm = math.sqrt(VB * VC)
    mid_arrow(c, f, (vm - 0.02, ADB(VB, PB)(vm - 0.02)), (vm + 0.02, ADB(VB, PB)(vm + 0.02)))
    vm = math.sqrt(VC * VD)
    mid_arrow(c, f, (vm + 0.02, ISO(TC)(vm + 0.02)), (vm - 0.02, ISO(TC)(vm - 0.02)))
    vm = math.sqrt(VD * VA)
    mid_arrow(c, f, (vm + 0.02, ADB(VA, PA)(vm + 0.02)), (vm - 0.02, ADB(VA, PA)(vm - 0.02)))
    for v, p, k, pos in ((VA, PA, "A", "above right"), (VB, PB, "B", "above right"), (VC, PC, "C", "below"),
                         (VD, PD, "D", "below left")):
        f.point(v, p, r=1.9, color="ink")
        c.label(f(v, p), r"\mathrm{" + k + "}", pos=pos)
    c.label(f(2.6, ISO(TH)(2.6)), r"500\,\mathrm{K}", pos="above right", gap=3)
    c.label(f(1.3, ISO(TC)(1.3)), r"300\,\mathrm{K}", pos="below left", gap=3)
    c.arrow(f(2.8, 340), f(1.5, ISO(TH)(1.5) + 10), color="ink", width=style.VECTOR)
    c.label(f(2.8, 340), r"Q_\mathrm{h}", pos="right", gap=2)
    c.arrow(f(4.6, ISO(TC)(4.6) - 6), f(4.1, 14), color="ink", width=style.VECTOR)
    c.label(f(4.1, 14), r"Q_\mathrm{c}", pos="left", gap=3)
