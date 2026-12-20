"""E1, Chapter 11, fig:lac-driven. (a) A series RLC circuit driven by an alternating source V0 cos(w t), drawn as a
circle with a wave in it, with the current I, the same in all three parts. (b) The amplitudes of the voltages of
ex:lac-driven at resonance (f0 = 1.59 kHz): the source and the resistor 1.0 V, the coil and the capacitor 10 V each,
Q = 10 times the source."""

from _e1_11_ac import W0, C, L, Q, R, V0, ac_source

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

I0 = V0 / R
BARS = [("V_0", V0), ("V_R", I0 * R), ("V_L", W0 * L * I0), ("V_C", I0 / (W0 * C))]
assert [round(v, 6) for _, v in BARS] == [1.0, 1.0, 10.0, 10.0] and round(Q * V0, 6) == 10.0

ALT = ("Two panels. The first is a circuit loop: an alternating source, a circle with a wave in it, on the left; a "
       "resistor R along the top; a coil L down the right side; and a capacitor C along the bottom. An arrow I shows "
       "the current. The second is a bar chart of the amplitudes of the voltages at resonance: the source and the "
       "resistor each 1 volt, the coil and the capacitor each 10 volts.")


@figure("e1-11-driven", size=(FULL, 2.2), panels=2, share=False, ratios=(1.2, 1), aspect="auto", alt=ALT)
def driven(a, b):
    ac_source(a, (0, 0), (0, 2), r"V_0\cos(\omega t)", side=1)
    ph.wire(a, [(0, 2), (0.5, 2)])
    ph.resistor(a, (0.5, 2), (1.9, 2), "R")
    ph.wire(a, [(1.9, 2), (2.6, 2)])
    ph.inductor(a, (2.6, 2), (2.6, 0), "L", size=1.0, loops=5, side=-1)
    ph.wire(a, [(2.6, 0), (1.7, 0)])
    ph.capacitor(a, (1.7, 0), (0.9, 0), "C", side=-1)
    ph.wire(a, [(0.9, 0), (0, 0)])
    ph.current(a, (1.9, 2), (2.6, 2), "I", t=0.5, side=1)
    a.caption = "the circuit"

    f = ph.Frame(b, (0, 4), (0, 11), box=(0, 0, 2.6, 1.8))
    f.axes("", "", yunit="", xticks=[], yticks=[0, 2, 4, 6, 8, 10], grid=False, over=(0.1, 0.15))
    b.text(f(0, 11), "amplitude (V)", pos="above right")
    for k, (name, v) in enumerate(BARS):
        x0 = 0.25 + k
        b.region([f(x0, 0), f(x0 + 0.5, 0), f(x0 + 0.5, v), f(x0, v)], color="accent" if k else "muted", k=0.5)
        b.label(f(x0 + 0.25, 0), name, pos="below")
    b.caption = "voltages at resonance"
