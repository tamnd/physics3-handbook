"""E2, Chapter 8, fig:dig-transfer. The model CMOS inverter of _e2_08.inverter on 5.0 V. (a) Its transfer curve,
with the input limits of 74HC at 5.0 V, V_IL = 1.5 V and V_IH = 3.5 V, as shaded bands. (b) An input that switches
between 0.4 V and 4.6 V every 2 us with a gaussian noise of 0.3 V rms (random.Random(8), 50 samples each microsecond)
and the output of the model inverter for each sample: the output stays within 0.2 V of the supply or the ground.
"""

import random

from _e2_08 import V_CC, V_IH, V_IL, inverter

from phb.figlib import FILL, FULL, figure, style, tint
from phb.figlib import physics as ph

VS = [k * V_CC / 400 for k in range(401)]
OUT = [inverter(v) for v in VS]
assert abs(inverter(V_IL) - 4.87) < 0.01 and abs(inverter(V_IH) - 0.13) < 0.01

RATE, T_END, NOISE = 50, 8.0, 0.3
_r = random.Random(8)
TS = [k / RATE for k in range(int(T_END * RATE) + 1)]
CLEAN = [4.6 if int(t // 2) % 2 == 1 else 0.4 for t in TS]
VIN = [v + _r.gauss(0.0, NOISE) for v in CLEAN]
VOUT = [inverter(v) for v in VIN]
_rms = (sum((a - b) ** 2 for a, b in zip(VIN, CLEAN)) / len(VIN)) ** 0.5
assert abs(_rms - NOISE) < 0.03, _rms
assert max(abs(v - c) for v, c in zip(VIN, CLEAN)) < 1.1
assert all((o > 4.8) if c < 1 else (o < 0.2) for o, c in zip(VOUT, CLEAN))

ALT = ("Two drawings. The first is a graph of the output voltage against the input voltage, both from 0 to 5 volts. "
       "The curve stays near 5 volts up to an input of about 2 volts, falls steeply near 2.5 volts, and stays near 0 "
       "above about 3 volts. Shaded bands cover the inputs below V I L, 1.5 volts, and above V I H, 3.5 volts. The "
       "second drawing shows two signals against time from 0 to 8 microseconds. The upper one, the input, switches "
       "between about 0.4 and 4.6 volts every 2 microseconds and is ragged with noise of several tenths of a volt. "
       "The lower one, the output, is a clean square wave between 5 volts and 0, low when the input is high.")


@figure("e2-08-transfer", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def transfer(a, b):
    f = ph.Frame(a, (0, 5), (0, 5), box=(0, 0, 1.75, 1.75))
    for x0, x1 in ((0, V_IL), (V_IH, 5)):
        a.path([f(x0, 0), f(x1, 0), f(x1, 5), f(x0, 5)], color=None, closed=True, fill=tint("accent", 0.88),
               layer=FILL)
    f.axes(r"v_\mathrm{in}", r"v_\mathrm{out}", "V", "V", xticks=[0, V_IL, 2.5, V_IH, 5],
           xticklabels=["0", r"V_\mathrm{IL}", "", r"V_\mathrm{IH}", "5"], yticks=[0, 2.5, 5], grid=False)
    f.curve((VS, OUT), color="accent", width=style.CURVE)
    a.caption = "the transfer curve"
    g1 = ph.Frame(b, (0, T_END), (-0.5, 5.5), box=(0, 1.15, 2.3, 1.85))
    g1.axes("", r"v_\mathrm{in}", "", "V", xticks=[], yticks=[0, 5], grid=False)
    g1.curve((TS, VIN), color="ink", width=style.CTRL)
    g2 = ph.Frame(b, (0, T_END), (-0.5, 5.5), box=(0, 0, 2.3, 0.75))
    g2.axes(r"t\ (\mu\mathrm{s})", r"v_\mathrm{out}", "", "V", xticks=[0, 2, 4, 6, 8], yticks=[0, 5], grid=False)
    g2.curve((TS, VOUT), color="accent", width=style.CURVE)
    b.caption = "a noisy input"
