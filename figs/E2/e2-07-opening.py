"""E2, Chapter 7, fig:nse-opening. (a) A resistor of 1 Mohm at 293.15 K at the input of an amplifier with a gain of
1000 and a band from 20 Hz to 20 kHz. (b) The first 5 ms of its output, simulated (_e2_07.opening_record): a white
noise of 4 k_B T R times 1000^2 in the band, 18.0 mV rms, which is 18.0 uV at the input.
"""

from _e2_01 import ground, terminal
from _e2_07 import FS, RMS_OPEN, amplifier, opening_record

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V = opening_record()
N5 = int(0.005 * FS)
assert N5 == 240 and abs(RMS_OPEN - 18.0e-3) < 0.05e-3 and max(abs(V[:N5])) < 60

ALT = ("Two drawings. The first is a circuit: a resistor of 1 megohm goes from the input of an amplifier down to the "
       "ground, and nothing else is joined to it. The amplifier is a triangle marked gain 1000, 20 hertz to 20 "
       "kilohertz, and its output goes to a terminal marked v out. The second is a graph of the output voltage "
       "against time from 0 to 5 milliseconds, on a scale from minus 60 to 60 millivolts: a ragged line that jumps "
       "up and down with no pattern about zero, marked 18 millivolts rms.")


@figure("e2-07-opening", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.35), share=False, alt=ALT)
def opening(a, b):
    xr, yi = 0.6, 1.0
    ph.wire(a, [(xr, yi), (1.2, yi)])
    ph.junction(a, (xr, yi))
    ph.resistor(a, (xr, yi), (xr, 0.2), r"1\ \mathrm{M}\Omega", size=0.5, side=1)
    ground(a, (xr, 0.2))
    inp, out = amplifier(a, (1.2, yi), s=0.8)
    a.label((1.2 + 0.3, yi), r"\times 1000", pos="center", size="scriptsize")
    a.text((1.55, yi - 0.55), "20 Hz to 20 kHz", pos="center", size="scriptsize")
    ph.wire(a, [out, (out[0] + 0.45, out[1])])
    terminal(a, (out[0] + 0.45, out[1]), r"v_\mathrm{out}", pos="right")
    a.caption = "the circuit"
    f = ph.Frame(b, (0, 5), (-60, 60), box=(0, 0, 2.7, 1.6))
    f.axes("t", r"v_\mathrm{out}", "ms", "mV", xticks=[0, 1, 2, 3, 4, 5], yticks=[-60, -30, 0, 30, 60],
           grid=False, xat=-60)
    b.path([f(0, 0), f(5, 0)], color="muted", width=style.CONSTR)
    f.curve(([k / FS * 1e3 for k in range(N5 + 1)], list(V[:N5 + 1])), color="accent", width=style.VECTOR)
    b.label(f(5, 52), r"18\ \mathrm{mV\ rms}", pos="left", size="footnotesize", gap=2)
    b.caption = "the output, simulated"
