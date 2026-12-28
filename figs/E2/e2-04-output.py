"""E2, Chapter 4, fig:trn-output. The output curves of the 2N3904: I_C against V_CE for five base currents.

The curves are the Ebers-Moll model of _e2_04 with beta = 150, an Early voltage of 120 V and 1.5 ohm in series. (a) Up
to 10 V: in the active region each curve is nearly flat at 150 I_B, and rises by 4 percent from 5 V to 10 V, the
Early effect. Below a few tenths of a volt all the curves fall together: saturation. With no base current the
collector carries almost nothing: cut-off. (b) The first volt drawn wider: the curves bend over between 0.1 V and
0.3 V.
"""

from _e2_04 import ic_of

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

IBS = (10e-6, 20e-6, 30e-6, 40e-6, 50e-6)
assert abs(ic_of(50e-6, 10.0) / ic_of(50e-6, 5.0) - 1.04) < 0.005 and ic_of(50e-6, 0.1) < 0.3 * ic_of(50e-6, 1.0)

ALT = ("Two graphs of the collector current, from 0 to 9 milliamperes, against the voltage from collector to "
       "emitter. In the first, from 0 to 10 volts, five curves for base currents of 10 to 50 microamperes rise "
       "steeply from the origin and turn flat within a few tenths of a volt, at 1.5, 3.0, 4.5, 6.0 and 7.5 "
       "milliamperes; each then climbs slowly to the right, by about 4 percent from 5 to 10 volts. The steep part "
       "at the left is marked saturation, the flat part active region, and the axis itself, for no base current, "
       "cut-off. The second graph shows the first volt wider: the curves leave the origin together and bend over "
       "between 0.1 and 0.3 volts.")


@figure("e2-04-output", size=(FULL, 2.3), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def output(a, b):
    f = ph.Frame(a, (0, 10), (0, 9), box=(0, 0, 2.6, 1.7))
    f.axes(r"V_\mathrm{CE}", r"I_\mathrm{C}", "V", "mA", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 2, 4, 6, 8],
           grid=False)
    for ib in IBS:
        f.curve(lambda v, ib=ib: max(0.0, 1e3 * ic_of(ib, v)), 0, 10, n=240)
        a.label(f(10, 1e3 * ic_of(ib, 10)), f"{round(ib * 1e6):d}" + r"\ \mu\mathrm{A}", pos="right",
                size="scriptsize")
    a.text(f(10.2, 10.1), "base current", pos="right", size="scriptsize", color="muted")
    a.text(f(0.5, 8.6), "saturation", pos="right", size="scriptsize", color="muted", halo=True)
    a.path([f(0.55, 8.4), f(0.2, 7.6)], color="muted", width=style.CTRL, arrow="->")
    a.text(f(6.5, 7.1), "active region", pos="center", size="scriptsize", color="muted", halo=True)
    a.text(f(5.0, 0.75), "cut-off", pos="center", size="scriptsize", color="muted", halo=True)
    a.caption = "up to 10 V"

    g = ph.Frame(b, (0, 1.0), (0, 9), box=(0, 0, 1.8, 1.7))
    g.axes(r"V_\mathrm{CE}", r"I_\mathrm{C}", "V", "mA", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"], yticks=[0, 2, 4, 6, 8], grid=False)
    for ib in IBS:
        g.curve(lambda v, ib=ib: max(0.0, 1e3 * ic_of(ib, v)), 0, 1.0, n=300)
    b.caption = "the first volt"
