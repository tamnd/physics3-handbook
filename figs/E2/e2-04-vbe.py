"""E2, Chapter 4, fig:trn-vbe. The two currents of the 2N3904 against V_BE, on a log scale.

The collector current is the exponential law of the junction, I_C = I_S exp(V_BE/V_T) with I_S = 1.0e-14 A, and a
resistance of 1 ohm in the emitter that bends it at the top. The points are the typical V_BE(on) of the data sheet
[onsemi2021bjt], 0.65 V at 1 mA, 0.725 V at 10 mA and 0.87 V at 100 mA. The base current is I_C/150 at every V_BE: a
line parallel to the first, lower by log10(150) = 2.18 decades. Each factor of ten takes 59 mV.
"""

import math

from _e2_04 import BETA, SHEET_VBE, V_T, vbe_of_ic

from phb.figlib import figure, style
from phb.figlib import physics as ph

DEC = V_T * math.log(10)
assert abs(DEC - 0.0592) < 0.0005 and abs(math.log10(BETA) - 2.18) < 0.005
NAMES = {-9: r"1\ \mathrm{nA}", -8: r"10\ \mathrm{nA}", -7: r"0.1\ \mu\mathrm{A}", -6: r"1\ \mu\mathrm{A}",
         -5: r"10\ \mu\mathrm{A}", -4: r"0.1\ \mathrm{mA}", -3: r"1\ \mathrm{mA}", -2: r"10\ \mathrm{mA}",
         -1: r"100\ \mathrm{mA}"}

ALT = ("A graph of two currents on a log scale, from 1 nanoampere to 100 milliamperes, against the voltage between "
       "base and emitter, from 0.4 to 0.9 volts. The upper line, the collector current, is straight and rises by a "
       "factor of ten for every 59 millivolts, and bends to the right only above 10 milliamperes. Three dots from "
       "the data sheet lie on it: 1 milliampere at 0.65 volts, 10 milliamperes at 0.725 volts and 100 milliamperes "
       "at 0.87 volts. The lower line, the base current, runs parallel to it, 150 times lower at every voltage.")


@figure("e2-04-vbe", size=(4.8, 2.5), alt=ALT)
def vbe(c):
    f = ph.Frame(c, (0.40, 0.90), (-9, -1), box=(0, 0, 3.6, 2.1))
    f.axes(r"V_\mathrm{BE}", "I", "V", "", xticks=[0.4, 0.5, 0.6, 0.7, 0.8, 0.9],
           xticklabels=["0.4", "0.5", "0.6", "0.7", "0.8", "0.9"], yticks=list(range(-9, 0)),
           yticklabels=[NAMES[k] for k in range(-9, 0)])
    lgs = [-9 + 8.0 * k / 400 for k in range(401)]
    vs = [vbe_of_ic(10 ** lg) for lg in lgs]
    keep = [k for k, v in enumerate(vs) if 0.4 <= v <= 0.9]
    f.curve(([vs[k] for k in keep], [lgs[k] for k in keep]))
    lb = [lg - math.log10(BETA) for lg in lgs]
    keep = [k for k, lg in enumerate(lb) if lg >= -9 and 0.4 <= vs[k] <= 0.9]
    f.curve(([vs[k] for k in keep], [lb[k] for k in keep]), color="ink", width=style.VECTOR)
    for i, v in SHEET_VBE:
        f.point(v, math.log10(i), r=1.8, color="ink")
    c.label(f(0.55, -4.0), r"I_\mathrm{C}", pos="left", color="accent", halo=True)
    c.label(f(0.66, -5.6), r"I_\mathrm{B}", pos="below right", halo=True)
    # the step of one decade on the straight part of I_C, from 1 uA to 10 uA
    va = vbe_of_ic(1e-6)
    c.path([f(va, -6), f(va + DEC, -6), f(va + DEC, -5)], color="muted", width=style.CTRL)
    c.label(f(va + DEC / 2, -6), r"59\ \mathrm{mV}", pos="below", size="footnotesize", halo=True)
    # the gap of 150 times between the lines, at 0.70 V
    v = 0.70
    lo_, hi_ = -9.0, -1.0
    for _ in range(60):
        m = (lo_ + hi_) / 2
        lo_, hi_ = (lo_, m) if vbe_of_ic(10 ** m) > v else (m, hi_)
    hi = lo_
    c.path([f(v, hi - math.log10(BETA)), f(v, hi)], color="muted", width=style.CTRL, arrow="<->")
    c.label(f(v, hi - 1.1), r"\times 150", pos="right", size="footnotesize", halo=True)
