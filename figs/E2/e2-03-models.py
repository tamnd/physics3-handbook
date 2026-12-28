"""E2, Chapter 3, fig:dio-models. Three models of the 1N4148, each over its true curve, light.

Each panel draws I_D (mA) from -2 to 12 against V_D (V) from -0.6 to 1.0. (a) The ideal diode: I = 0 for V < 0, and
V = 0 for I > 0. (b) The fixed drop: I = 0 below V_F = 0.7 V, any current at 0.7 V. (c) The drop with a resistance:
V = V_0 + I r through the points of the data sheet at 1 mA (0.62 V) and 10 mA (0.73 V), so r = 0.11 V / 9 mA = 12 ohm
and V_0 = 0.61 V.
"""

from _e2_03 import i_of_v, v_of_i

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

R_M = (0.73 - 0.62) / 9e-3
V0 = 0.62 - 1e-3 * R_M
assert abs(R_M - 12.2) < 0.1 and abs(V0 - 0.61) < 0.003

ALT = ("Three graphs of current against voltage, each with the true curve of the diode drawn light: zero current "
       "for negative voltage and a steep rise near 0.7 volts. The first model, the ideal diode, is drawn thick along "
       "the negative voltage axis and then straight up the current axis at zero volts. The second, the fixed drop, "
       "runs along the voltage axis up to 0.7 volts and then straight up. The third, the drop with a resistance, "
       "runs along the axis up to 0.61 volts and then rises as a steep straight line through the points at 1 and 10 "
       "milliamperes.")


def panel(c, model, caption: str):
    # the axis runs on to 12 mA so that the point at 10 mA stays clear of the axis name; the axes cross at 0, so the
    # tick 0 is left out, where its label would lie under the line
    f = ph.Frame(c, (-0.6, 1.0), (-2, 12), box=(0, 0, 1.45, 1.45))
    f.axes(r"V_\mathrm{D}", r"I_\mathrm{D}", "V", "mA", xticks=[-0.4, 0, 0.4, 0.7, 1.0],
           xticklabels=["-0.4", "", "0.4", "0.7", ""], yticks=[5, 10], yat=0, xat=0, grid=False, over=0.12)
    f.curve(lambda v: 1e3 * i_of_v(v), -0.6, v_of_i(9.0e-3), color="light", width=2.4, n=300)
    f.curve(model, color="accent")
    c.caption = caption
    return f


@figure("e2-03-models", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def models(a, b, c):
    f = panel(a, ([-0.6, 0, 0], [0, 0, 10]), "ideal diode")
    a.label(f(0, 6.5), r"V_\mathrm{D} = 0", pos="right", size="footnotesize", color="accent")
    a.label(f(-0.3, 1.4), r"I_\mathrm{D} = 0", pos="above", size="footnotesize", color="accent")
    f = panel(b, ([-0.6, 0.7, 0.7], [0, 0, 10]), "fixed drop")
    b.label(f(0.7, 6.5), r"V_\mathrm{F}", pos="right", size="footnotesize", color="accent")
    g = panel(c, ([-0.6, V0, V0 + 10e-3 * R_M], [0, 0, 10]), "drop with a resistance")
    for i, v in ((1.0, 0.62), (10.0, 0.73)):
        g.point(v, i, r=1.6)
    c.label(g(V0, 0), r"V_0", pos="above left", size="footnotesize")
    c.label(g(0.69, 6.5), r"1/r", pos="right", size="footnotesize", color="accent")
