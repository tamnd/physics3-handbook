"""E2, Chapter 2, fig:sig-card-input. A model of one input channel of a sound card, and a clipped sine.

(a) The jack, the coupling capacitor C_in = 1 uF, the input resistance R_in = 20 kohm to ground, an amplifier, the
low-pass in front of the converter and the converter at 48000 samples each second. The high-pass corner is
1/(2 pi R_in C_in) = 7.96 Hz. (b) A sine of amplitude 1.3 V, 200 Hz, on an input whose full scale is 1.0 V: the
samples, one in each 1/48000 s, stop at +-1.0 V.
"""

import math

from _e2_01 import ground, terminal

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R_IN, C_IN = 20e3, 1e-6
FL = 1 / (2 * math.pi * R_IN * C_IN)
assert abs(FL - 7.96) < 0.005
AMP, FS, F, RATE = 1.3, 1.0, 200.0, 48000.0

ALT = ("Two panels. The first is a chain from left to right: a terminal marked jack, a capacitor C in, a node with a "
       "resistor R in down to ground, a triangle for the amplifier, a box marked low-pass, and a box marked ADC, 48 "
       "kilohertz. The second is a graph of voltage against time over 10 milliseconds: a thin grey sine of amplitude "
       "1.3 volts, and dots for every eighth sample, which follow the sine but stop at plus and minus 1.0 volt, dashed "
       "lines marked full scale, so that the tops and the bottoms of the recorded wave are flat.")


def box(c, x0, x1, y0, y1, words):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.9, closed=True)
    c.text(((x0 + x1) / 2, (y0 + y1) / 2), words, size="footnotesize")


@figure("e2-02-card-input", size=(FULL, 1.9), panels=2, share=False, ratios=(1.25, 1.0), alt=ALT)
def card_input(a, b):
    y = 1.0
    terminal(a, (0.0, y))
    a.text((0.0, y + 0.22), "jack", size="footnotesize")
    ph.capacitor(a, (0.0, y), (0.6, y), r"C_\mathrm{in}")
    ph.wire(a, [(0.6, y), (1.25, y)])
    ph.junction(a, (0.85, y))
    ph.resistor(a, (0.85, y), (0.85, 0.15), r"R_\mathrm{in}", size=0.45, side=-1)
    ground(a, (0.85, 0.15))
    # the amplifier, a triangle from x = 1.25 to 1.75
    a.path([(1.25, y - 0.25), (1.25, y + 0.25), (1.75, y)], color="ink", width=0.9, closed=True)
    ph.wire(a, [(1.75, y), (1.9, y)])
    box(a, 1.9, 2.75, y - 0.22, y + 0.22, "low-pass")
    ph.wire(a, [(2.75, y), (2.9, y)])
    box(a, 2.9, 3.5, y - 0.22, y + 0.22, "ADC")
    a.label((3.2, y - 0.22), r"48\ \mathrm{kHz}", pos="below", size="footnotesize")
    a.caption = "one channel"
    f = ph.Frame(b, (0, 10), (-1.6, 1.6), box=(0, 0, 1.9, 1.3))
    f.axes("t", "v", "ms", "V", xticks=[0, 5, 10], yticks=[-1, 0, 1], yticklabels=["-1", "0", "1"], xat=-1.6)
    for s in (-1, 1):
        b.path([f(0, s * FS), f(10, s * FS)], color="accent", width=style.CONSTR, dash="dashed")
    f.curve(lambda t: AMP * math.sin(2 * math.pi * F * t * 1e-3), 0, 10, color="muted", width=style.CTRL, n=400)
    n = int(10e-3 * RATE / 8)                # every eighth sample, so that the dots can be seen
    for k in range(n + 1):
        t = k * 8 / RATE * 1e3
        v = max(-FS, min(FS, AMP * math.sin(2 * math.pi * F * t * 1e-3)))
        f.point(t, v, r=0.9)
    b.text(f(10, FS), "full scale", pos="above left", size="footnotesize", color="accent")
    b.caption = "clipping"
