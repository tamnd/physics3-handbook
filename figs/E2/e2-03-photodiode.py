"""E2, Chapter 3, fig:dio-photodiode. A photodiode in reverse on 5.0 V, and its curves in the dark and in light.

(a) The circuit of Example ex:dio-bpw34: a source of 5.0 V holds the BPW34 [vishay2011bpw34] in reverse, and the
current that light frees in it flows through 4.7 kohm, across which the output is taken. (b) The current of the
photodiode against its voltage, drawn from the model of _e2_03 (the diode law with n = 1 through an open-circuit
voltage of 0.35 V at 47 uA): in the dark, at 500 lx and at 1 klx of the standard illuminant A, which free 37.5 uA and
75 uA. The current is drawn as -I_D, from the cathode to the anode, so that the light current is positive. In reverse
each line is flat: the photodiode is a source of current. The load line of 5.0 V and 4.7 kohm meets the line of 1 klx
at -4.65 V, so the resistor gets 0.35 V. With no load the line of 1 klx crosses zero at the open-circuit voltage,
0.36 V.
"""

import math

from _e2_01 import diode, terminal
from _e2_03 import PD_I_S, PH_PER_KLX, V_T, photo_i

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

VS, R = 5.0, 4.7e3                            # V, ohm
LIGHTS = ((0.0, "dark"), (0.5, r"500\ \mathrm{lx}"), (1.0, r"1\ \mathrm{klx}"))
VOC = V_T * math.log(PH_PER_KLX / PD_I_S + 1)
assert abs(VOC - 0.362) < 0.002 and abs(PH_PER_KLX * R - 0.3525) < 1e-4

ALT = ("Two panels. The first is a circuit: a source of 5.0 volts whose top wire goes to the cathode of a photodiode, "
       "with two arrows of light falling on it; its anode goes down through a resistor of 4.7 kilohms to the bottom "
       "wire, and the output is taken across the resistor. The second is a graph of the reverse current of the "
       "photodiode, in microamperes, against its voltage, from minus 5.5 to plus 0.6 volts. Three horizontal lines: "
       "one on the axis for the dark, one at 37.5 microamperes for 500 lux and one at 75 microamperes for 1000 lux. "
       "Near zero volts each line bends down and crosses zero at a few tenths of a volt, the open-circuit voltage. A "
       "steep load line rises from minus 5 volts and crosses the two lit lines near minus 4.7 volts.")


@figure("e2-03-photodiode", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def photodiode(a, b):
    ph.battery(a, (0, 0.45), (0, 0.95), r"5.0\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    ph.wire(a, [(0, 0.95), (0, 1.5), (1.2, 1.5), (1.2, 1.35)])
    diode(a, (1.2, 0.8), (1.2, 1.35), None, light=True, side=-1)
    a.text((1.42, 1.07), "BPW34", pos="right", size="footnotesize")
    ph.junction(a, (1.2, 0.8))
    ph.resistor(a, (1.2, 0.8), (1.2, 0.0), r"4.7\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.wire(a, [(1.2, 0.0), (0, 0.0), (0, 0.45)])
    ph.wire(a, [(1.2, 0.8), (1.9, 0.8)])
    ph.wire(a, [(1.2, 0.0), (1.9, 0.0)])
    ph.junction(a, (1.2, 0.0))
    terminal(a, (1.9, 0.8))
    terminal(a, (1.9, 0.0))
    a.label((1.9, 0.4), r"V_\mathrm{out}", pos="center", size="footnotesize")
    a.caption = "the circuit"

    f = ph.Frame(b, (-5.5, 0.6), (-15, 100), box=(0, 0, 2.3, 1.6))
    f.axes(r"V_\mathrm{D}", r"-I_\mathrm{D}\;(\mu\mathrm{A})", "V", "", xticks=[-5, -4, -3, -2, -1],
           xticklabels=["-5", "-4", "-3", "-2", "-1"], yticks=[25, 50, 75], yat=-5.5, xat=0, grid=False, over=0.12)
    for klx, name in LIGHTS:
        iph = klx * PH_PER_KLX
        top = V_T * math.log((iph + 15e-6) / PD_I_S + 1)
        f.curve(lambda v, iph=iph: -1e6 * photo_i(v, iph), -5.5, top, color="accent" if klx else "ink",
                width=style.CURVE if klx else style.VECTOR, n=400)
        if klx:
            b.label(f(-2.6, 1e6 * iph), name, pos="above", size="footnotesize")
        else:
            b.text(f(-2.6, 0), name, pos="above", size="footnotesize")
    vq = -VS + R * PH_PER_KLX
    f.curve(lambda v: 1e6 * (VS + v) / R, -VS, -VS + R * 100e-6, color="ink", width=style.CTRL)
    b.label(f(-VS + R * 90e-6, 90), r"4.7\ \mathrm{k}\Omega", pos="right", size="footnotesize")
    for klx, _ in LIGHTS[1:]:
        i = klx * PH_PER_KLX
        f.point(-VS + R * i, 1e6 * i, r=1.6, color="ink")
    f.point(VOC, 0, r=1.6, color="ink")
    b.label(f(VOC, 0), r"V_\mathrm{oc}", pos="below right", size="footnotesize")
    assert abs(vq + 4.6475) < 1e-4
    b.caption = "flat lines in reverse"
