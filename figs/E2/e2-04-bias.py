"""E2, Chapter 4, fig:trn-bias. A 2N3904 biased from a 9.0 V battery: the divider of 47 kohm and 10 kohm on the base,
1.0 kohm in the emitter and 4.7 kohm in the collector, with the steady voltages of the model.

The operating point solves I_E = (V_Th - V_BE)/(R_E + R_Th/(beta + 1)) with V_BE = vbe_of_ic(I_C) of the model of
_e2_04 and beta = 150: I_C = 0.877 mA, the base at 1.53 V, the emitter at 0.88 V and the collector at 4.88 V, as in
Example ex:trn-bias.
"""

from _e2_01 import ground, terminal
from _e2_04 import BETA, npn, vbe_of_ic

from phb.figlib import figure
from phb.figlib import physics as ph

VCC, R1, R2, RC, RE = 9.0, 47e3, 10e3, 4.7e3, 1.0e3


def bias(beta: float = BETA, vcc: float = VCC, r1: float = R1, r2: float = R2, re: float = RE):
    """The collector current (A) and the base, emitter voltages (V) of the stage, by iteration."""
    vth, rth = vcc * r2 / (r1 + r2), r1 * r2 / (r1 + r2)
    ic = 1e-3
    for _ in range(60):
        ie = (vth - vbe_of_ic(ic)) / (re + rth / (beta + 1))
        ic = ie * beta / (beta + 1)
    return ic, ie * re + vbe_of_ic(ic), ie * re


IC, VB, VE = bias()
VC = VCC - IC * RC
assert abs(IC - 0.877e-3) < 0.002e-3 and abs(VB - 1.53) < 0.005 and abs(VE - 0.883) < 0.003
assert abs(VC - 4.88) < 0.01
assert abs(bias(100.0)[0] - 0.853e-3) < 0.002e-3 and abs(bias(300.0)[0] - 0.902e-3) < 0.002e-3

ALT = ("A circuit. A top rail at plus 9.0 volts and a bottom rail at the ground. On the left, a resistor of 47 "
       "kilohms from the top rail and one of 10 kilohms to the ground form a divider; their joint feeds the base of "
       "an npn transistor and is marked 1.53 volts. The collector goes up through a resistor of 4.7 kilohms to the "
       "top rail and is marked 4.88 volts, with an arrow of 0.877 milliamperes. The emitter goes down through a "
       "resistor of 1.0 kilohm to the ground and is marked 0.88 volts.")


def v(x: float) -> str:
    return rf"{x:.2f}\ \mathrm{{V}}"


@figure("e2-04-bias", size=(2.7, 2.5), alt=ALT)
def bias_fig(c):
    top, base = 2.25, 1.05
    xd, xt = 0.55, 1.35
    t = npn(c, (xt, base), s=0.6)
    xc = t["C"][0]
    ph.wire(c, [(xd, top), (xc, top)])
    terminal(c, (xc + 0.35, top))
    ph.wire(c, [(xc, top), (xc + 0.35, top)])
    c.label((xc + 0.35, top), r"+9.0\ \mathrm{V}", pos="right", size="footnotesize")
    ph.resistor(c, (xd, top), (xd, base), r"R_1\ 47\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.resistor(c, (xd, base), (xd, 0.0), r"R_2\ 10\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.junction(c, (xd, base))
    ph.wire(c, [(xd, base), t["B"]])
    c.label((xd + 0.06, base + 0.03), v(VB), pos="above right", size="scriptsize", color="muted")
    ph.resistor(c, (xc, top), (xc, 1.62), r"R_\mathrm{C}\ 4.7\ \mathrm{k}\Omega", size=0.42, side=1)
    ph.wire(c, [(xc, 1.62), t["C"]])
    ph.current(c, (xc, 1.62), t["C"], label=r"0.877\ \mathrm{mA}", side=-1, length=0.12, off=0.1)
    c.label((xc + 0.06, 1.5), v(VC), pos="right", size="scriptsize", color="muted")
    ph.resistor(c, t["E"], (xc, 0.0), r"R_\mathrm{E}\ 1.0\ \mathrm{k}\Omega", size=0.36, side=1)
    c.label((xc - 0.06, 0.6), v(VE), pos="left", size="scriptsize", color="muted")
    ph.wire(c, [(xd, 0.0), (xc, 0.0)])
    ground(c, ((xd + xc) / 2, 0.0))
