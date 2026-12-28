"""E2, Chapter 5, fig:opa-buffer. A reference at half the supply. (a) Two resistors of 100 kohm divide 5.0 V: 2.50 V
with no load. The Thevenin resistance of the divider is 50 kohm (sec:ckt-thevenin), so a load of 10 kohm pulls the
middle down to 2.50 V x 10 / 60 = 0.42 V. (b) A follower between the divider and the load: the divider sees no
current and stays at 2.50 V, and the output of the op-amp gives the 2.50 V / 10 kohm = 0.25 mA of the load.
"""

from _e2_01 import ground, terminal
from _e2_05 import V_DD, opamp

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

R_DIV, R_LOAD = 100e3, 10e3
V_MID = V_DD / 2
R_TH = R_DIV / 2
V_LOADED = V_MID * R_LOAD / (R_TH + R_LOAD)
assert abs(V_MID - 2.50) < 1e-12 and abs(R_TH - 50e3) < 1e-9 and abs(V_LOADED - 0.417) < 0.001
assert abs(V_MID / R_LOAD - 0.25e-3) < 1e-12

ALT = ("Two circuits. In the first, two resistors of 100 kilohms in series run from plus 5.0 volts down to the "
       "ground. Their middle is marked 2.50 volts, then 0.42 volts: a load of 10 kilohms hangs from the middle to the "
       "ground. In the second, the middle of the same divider goes to the plus input of an op-amp wired as a "
       "follower, and the load of 10 kilohms hangs from the output instead. Both the middle and the output are marked "
       "2.50 volts, and an arrow of 0.25 milliamperes runs down through the load.")


def divider(c, x: float, top: float, mid: float, bot: float):
    """The divider of two resistors of 100 kohm from 5.0 V at the top to the ground at the bottom."""
    terminal(c, (x, top), r"+5.0\ \mathrm{V}", pos="above")
    ph.resistor(c, (x, top), (x, mid), r"100\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.resistor(c, (x, mid), (x, bot), r"100\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.junction(c, (x, mid))


@figure("e2-05-buffer", size=(FULL, 2.2), panels=2, ratios=(1.0, 2.2), alt=ALT)
def buffer(a, b):
    top, mid, bot = 1.75, 0.95, 0.0
    divider(a, 0.4, top, mid, bot)
    ph.wire(a, [(0.4, mid), (1.3, mid)])
    ph.resistor(a, (1.3, mid), (1.3, bot), r"10\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.wire(a, [(0.4, bot), (1.3, bot)])
    ground(a, (0.85, bot))
    a.label((0.85, mid), r"2.50 \to 0.42\ \mathrm{V}", pos="above", size="footnotesize", color="accent", gap=3)
    a.caption = "a divider"
    divider(b, 0.4, top, mid, bot)
    p = opamp(b, (1.05, 0.75), minus_top=False)
    ph.wire(b, [(0.4, mid), p["+"]])
    b.label((0.62, mid), r"2.50\ \mathrm{V}", pos="above", size="footnotesize", color="accent", gap=3)
    xo = 2.05
    ph.wire(b, [p["-"], (0.75, p["-"][1]), (0.75, 0.3), (xo, 0.3), (xo, 0.75)])
    ph.junction(b, (xo, 0.75))
    ph.wire(b, [p["out"], (2.8, 0.75)])
    b.label((2.25, 0.75), r"2.50\ \mathrm{V}", pos="above", size="footnotesize", color="accent", gap=3)
    ph.resistor(b, (2.8, 0.75), (2.8, bot), r"10\ \mathrm{k}\Omega", size=0.45, side=-1)
    ph.current(b, (2.8, 0.75), (2.8, bot), r"0.25\ \mathrm{mA}", t=0.5, side=1, length=0.22, off=0.18)
    ph.wire(b, [(0.4, bot), (2.8, bot)])
    ground(b, (1.4, bot))
    b.caption = "with a follower"
