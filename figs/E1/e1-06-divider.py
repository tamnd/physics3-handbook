"""E1, Chapter 6, fig:cur-divider. A voltage divider, and its output with a load.

(a) R1 and R2 in series across the input V_in; the output V_out is the voltage across R2, and a load R_L may be
joined to it. (b) The output of the divider of Example ex:cur-divider (V_in = 9.0 V, R1 = R2 = 10 kOhm) against the
load, on a logarithmic scale: V_out = V_in R_p/(R1 + R_p) with R_p = R2 R_L/(R2 + R_L). It is 4.5 V with no load,
3.0 V with a load of 10 kOhm, and within 1 % of 4.5 V for a load above 495 kOhm.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V_IN, R1, R2 = 9.0, 10e3, 10e3


def v_out(rl):
    rp = R2 * rl / (R2 + rl)
    return V_IN * rp / (R1 + rp)


assert abs(v_out(1e30) - 4.5) < 1e-9 and abs(v_out(10e3) - 3.0) < 1e-12
R_ONE = 1 / (1 / (0.99 * 4.5 / (V_IN - 0.99 * 4.5) * R1) - 1 / R2)   # the load that gives 99 % of 4.5 V
assert abs(v_out(R_ONE) - 0.99 * 4.5) < 1e-9 and 490e3 < R_ONE < 500e3

ALT = ("Two panels. The first is a circuit: two input terminals with the voltage V in, and between them the "
       "resistors R1 and R2 in series. Two output terminals take the voltage V out across R2, and a load resistor "
       "R L, drawn in grey, can be joined across them. The second panel is a graph of V out against the load "
       "resistance, from 1 kilohm to 10 megohms on a logarithmic scale. The curve rises from 0.75 volts at "
       "1 kilohm, passes 3.0 volts at 10 kilohms, and comes near the dashed line at 4.5 volts, the output with "
       "no load, above about 500 kilohms.")


@figure("e1-06-divider", size=(FULL, 2.0), panels=2, share=False, ratios=(1, 1.5), alt=ALT)
def divider(a, b):
    # (a) the circuit
    for p in ((0, 2.0), (0, 0.0), (2.0, 1.0), (2.0, 0.0)):
        a.point(p, hollow=True, r=2.0)
    ph.wire(a, [(0.06, 2.0), (1.0, 2.0)])
    ph.resistor(a, (1.0, 2.0), (1.0, 1.0), "R_1", size=0.6, side=1)
    ph.resistor(a, (1.0, 1.0), (1.0, 0.0), "R_2", size=0.6, side=1)
    ph.wire(a, [(1.0, 0.0), (0.06, 0.0)])
    ph.wire(a, [(1.0, 1.0), (1.94, 1.0)])
    ph.wire(a, [(1.0, 0.0), (1.94, 0.0)])
    ph.junction(a, (1.0, 1.0))
    ph.junction(a, (1.0, 0.0))
    ph.wire(a, [(2.06, 1.0), (2.7, 1.0)], color="muted")
    ph.wire(a, [(2.06, 0.0), (2.7, 0.0)], color="muted")
    ph.resistor(a, (2.7, 1.0), (2.7, 0.0), r"R_\text{L}", size=0.6, color="muted", side=-1)
    a.path([(0, 1.85), (0, 0.15)], color="muted", width=style.CONSTR, arrow="<-")
    a.label((0, 1.0), r"V_\text{in}", pos="left")
    a.path([(2.0, 0.88), (2.0, 0.12)], color="muted", width=style.CONSTR, arrow="<-")
    a.label((2.0, 0.5), r"V_\text{out}", pos="left", size="footnotesize")
    a.caption = "the divider"
    # (b) the output against the load, x = log10(R_L / ohm)
    f = ph.Frame(b, (3, 7), (0, 5.5), box=(0, 0, 3.0, 1.9))
    f.axes(r"R_\text{L}", r"V_\text{out}", r"\text{Ω}", "V", xticks=[3, 4, 5, 6, 7],
           xticklabels=["10^{3}", "10^{4}", "10^{5}", "10^{6}", "10^{7}"], yticks=[0, 1, 2, 3, 4, 5])
    b.path([f(3, 4.5), f(7, 4.5)], color="muted", width=style.CONSTR, dash="dashed")
    b.label(f(3.05, 4.5), r"\text{no load}", pos="above right", size="footnotesize", color="muted")
    f.curve(lambda x: v_out(10 ** x), 3, 7, color="accent", n=300)
    f.point(4, 3.0)
    b.label(f(4, 3.0), r"3.0\ \mathrm{V}", pos="below right", size="footnotesize")
    x1 = math.log10(R_ONE)
    b.path([f(x1, 0), f(x1, v_out(R_ONE))], color="muted", width=style.CONSTR, dash="dotted")
    b.label(f(x1, 2.2), r"99\ \%", pos="right", size="footnotesize")
    b.caption = "output against the load"
