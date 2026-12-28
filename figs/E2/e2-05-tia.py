"""E2, Chapter 5, fig:opa-tia. The transimpedance amplifier with a BPW34 [vishay2011bpw34]. The anode is grounded and
the cathode goes to the inverting input, which feedback holds at 0 V; the diode has no voltage across it, and the
current I that the light frees flows through R_f, so that v_out = I R_f (eq:opa-tia): 1.5 V for 1.5 uA with 1 Mohm.
C_f = 10 pF across R_f keeps the loop steady and sets the bandwidth to 1 / (2 pi 1 Mohm 10 pF) = 16 kHz.
"""

import math

from _e2_01 import diode, ground, terminal
from _e2_05 import opamp

from phb.figlib import figure
from phb.figlib import physics as ph

I_PH, R_F, C_F = 1.5e-6, 1e6, 10e-12
assert abs(I_PH * R_F - 1.5) < 1e-12 and abs(1 / (2 * math.pi * R_F * C_F) - 15.9e3) < 0.1e3

ALT = ("A circuit. A photodiode, BPW34, stands upright on the left with light falling on it; its anode is at the "
       "ground and its cathode at the top joins the minus input of an op-amp, a node marked 0 volts. The plus input "
       "is grounded. A resistor R f of 1 megaohm and, above it, a capacitor C f of 10 picofarads both run from the "
       "node over the top to the output. An arrow I of 1.5 microamperes runs back along R f towards the node and down "
       "into the diode. The output, v out, is marked 1.5 volts.")


@figure("e2-05-tia", size=(4.25, 2.6), alt=ALT)
def tia(c):
    p = opamp(c, (2.2, 0.9))
    ym, yp = p["-"][1], p["+"][1]
    xd, xn = 1.0, 1.6
    diode(c, (xd, 0.0), (xd, 0.8), r"\mathrm{BPW34}", light=True, size=0.3, side=-1)
    ph.wire(c, [(xd, 0.8), (xd, ym), p["-"]])
    ph.current(c, (xd, ym), (xd, 0.8), None, side=-1, length=0.16, off=0.15)
    ph.junction(c, (xn, ym))
    c.label((xn, ym), r"0\ \mathrm{V}", pos="below right", size="footnotesize", color="accent", gap=2)
    yf, yc, xo = 1.75, 2.3, 3.3
    ph.wire(c, [(xn, ym), (xn, yc)])
    ph.junction(c, (xn, yf))
    ph.resistor(c, (1.95, yf), (2.95, yf), r"R_\mathrm{f} = 1\ \mathrm{M}\Omega", size=0.55, side=-1)
    ph.current(c, (2.95, yf), (1.95, yf), "I", t=0.2, side=-1, length=0.25, off=0.2)
    ph.wire(c, [(xn, yf), (1.95, yf)])
    ph.wire(c, [(2.95, yf), (xo, yf)])
    ph.capacitor(c, (2.25, yc), (2.65, yc), r"C_\mathrm{f} = 10\ \mathrm{pF}", side=1, size=0.1, plate=0.15)
    ph.wire(c, [(xn, yc), (2.25, yc)])
    ph.wire(c, [(2.65, yc), (xo, yc), (xo, 0.9)])
    ph.junction(c, (xo, yf))
    ph.junction(c, (xo, 0.9))
    ph.wire(c, [p["out"], (3.7, 0.9)])
    terminal(c, (3.7, 0.9))
    ph.wire(c, [p["+"], (1.9, yp), (1.9, 0.0)])
    ph.wire(c, [(xd, 0.0), (3.7, 0.0)])
    ph.junction(c, (1.9, 0.0))
    terminal(c, (3.7, 0.0))
    ground(c, (2.6, 0.0))
    c.label((3.75, 0.45), r"v_\mathrm{out}", pos="right", size="footnotesize")
    c.label((3.7, 0.9), r"1.5\ \mathrm{V}", pos="above", size="footnotesize", color="accent", gap=4)
    c.label((xd - 0.2, 0.95), r"1.5\ \mu\mathrm{A}", pos="left", size="footnotesize", color="accent")
