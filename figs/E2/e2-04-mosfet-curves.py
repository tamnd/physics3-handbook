"""E2, Chapter 4, fig:trn-mosfet-curves. The curves of the 2N7000, from the model of _e2_04 fitted to the typical
output curves of the data sheet [onsemi2025mosfet].

(a) I_D against V_GS at V_DS = 10 V. The solid curve is the part of the typical curves, with a threshold of 2.54 V; the
dashed curve is a part with the largest threshold of the data sheet, 3.0 V. The band marks the range of the
threshold, 0.8 V to 3.0 V. At the 3.3 V of an ESP32 pin the two parts carry at most 152 mA and 36 mA. The dots are read
from the typical output curves. (b) I_D against V_DS for the typical part at V_GS = 3.0, 3.3, 4.0 and 4.5 V. Near the
origin each curve is a straight line, a resistance; it turns flat at V_DS = V_GS - V_0. The dashed line marks the
200 mA of a small fan.
"""

from _e2_04 import FET_SHEET, V_0, V_0_WORST, V_ESP, V_TH_MAX, V_TH_MIN, fet_id

from phb.figlib import FILL, FULL, figure, style, tint
from phb.figlib import physics as ph

VGS = (3.0, 3.3, 4.0, 4.5)
assert abs(fet_id(4.5, 3.0) - 0.604) < 0.001 and fet_id(V_ESP, 3.0) < 0.2

ALT = ("Two graphs. The first shows the drain current, from 0 to 500 milliamperes, against the gate voltage, from 0 "
       "to 5 volts. A shaded band along the axis from 0.8 to 3.0 volts marks the range of the threshold. A solid "
       "curve leaves the axis near 2.5 volts and rises ever faster, through dots at 70 milliamperes at 3 volts and "
       "400 milliamperes at 4 volts. A dashed curve for a part with a threshold of 3.0 volts leaves the axis half a "
       "volt later. A vertical line at 3.3 volts, marked ESP32, meets the solid curve at 152 milliamperes and the "
       "dashed one at 36 milliamperes. The second graph shows the drain current against the drain voltage, from 0 "
       "to 3 volts, for gate voltages of 3.0, 3.3, 4.0 and 4.5 volts. Each curve starts as a straight line from the "
       "origin and turns flat, at 70, 152, 400 and 604 milliamperes. A dashed level line at 200 milliamperes is "
       "marked fan.")


@figure("e2-04-mosfet-curves", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def mosfet_curves(a, b):
    f = ph.Frame(a, (0, 5.0), (0, 500), box=(0, 0, 2.2, 1.8))
    band = [f(V_TH_MIN, 0), f(V_TH_MAX, 0), f(V_TH_MAX, 25), f(V_TH_MIN, 25)]
    a.path(band, color=None, closed=True, fill=tint("muted", 0.75), layer=FILL)
    f.axes(r"V_\mathrm{GS}", r"I_\mathrm{D}", "V", "mA", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 100, 200, 300, 400, 500],
           grid=False)
    a.text(f(1.9, 25), "threshold", pos="above", size="scriptsize", color="muted", halo=True)
    f.curve(lambda v: 1e3 * fet_id(v, 10.0), V_0, 4.2, n=200)
    f.curve(lambda v: 1e3 * fet_id(v, 10.0, V_0_WORST), V_0_WORST, 4.66, color="ink", width=style.VECTOR,
            dash="dashed", n=200)
    for v, i in FET_SHEET:
        if i <= 0.5:
            f.point(v, 1e3 * i, r=1.7, color="ink")
    a.path([f(V_ESP, 0), f(V_ESP, 470)], color="muted", width=style.CTRL)
    a.text(f(V_ESP, 470), "ESP32", pos="left", size="scriptsize", color="muted")
    f.point(V_ESP, 1e3 * fet_id(V_ESP, 10.0), r=1.7)
    a.label(f(V_ESP, 1e3 * fet_id(V_ESP, 10.0)), r"152\ \mathrm{mA}", pos="left", size="scriptsize", halo=True)
    f.point(V_ESP, 1e3 * fet_id(V_ESP, 10.0, V_0_WORST), r=1.7, color="ink")
    a.label(f(V_ESP + 0.05, 1e3 * fet_id(V_ESP, 10.0, V_0_WORST)), r"36\ \mathrm{mA}", pos="right",
            size="scriptsize", halo=True)
    a.caption = "at a drain voltage of 10 V"

    g = ph.Frame(b, (0, 3.0), (0, 700), box=(0, 0, 2.2, 1.8))
    g.axes(r"V_\mathrm{DS}", r"I_\mathrm{D}", "V", "mA", xticks=[0, 1, 2, 3], yticks=[0, 200, 400, 600], grid=False)
    for v in VGS:
        g.curve(lambda x, v=v: 1e3 * fet_id(v, x), 0, 3.0, n=200)
        b.label(g(3.0, 1e3 * fet_id(v, 3.0)), f"{v:.1f}" + r"\ \mathrm{V}", pos="right", size="scriptsize")
    b.path([g(0, 200), g(3.0, 200)], color="ink", width=style.CTRL, dash="dashed")
    b.text(g(1.6, 200), "fan", pos="above", size="scriptsize", halo=True)
    b.label(g(3.15, 690), r"V_\mathrm{GS}", pos="right", size="scriptsize", color="muted")
    b.caption = r"the typical part"
