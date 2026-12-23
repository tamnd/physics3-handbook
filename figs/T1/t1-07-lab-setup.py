"""T1, Chapter 7, fig:sdl-lab-setup. The kit of lab:sdl-peltier, not to scale.

Both panels draw the rig of _t1_07: a heat sink in a bowl of water, the module on its top face, a steel cup of
water on the module. (a) As an engine: the two leads of the module go to a resistor of 3.3 ohm, and the Arduino
reads the voltage across it at A0. Probe 1 is in the cup and probe 2 in the bowl; their cables lead to the Arduino.
(b) As a fridge: a supply of 5 V drives the module through a meter. A drawing, with no numbers to assert.
"""

from _t1_07 import rig

from phb.figlib import FULL, figure, style, tint

ALT = ("Two drawings of the same kit in cross-section: a steel cup of water on a thin module, on a heat sink whose "
       "fins stand in a bowl of water. (a) Two wires lead from the module to a resistor, and two more from its ends "
       "to a small board, the Arduino. A probe hangs in the cup and another in the bowl, and their cables also go "
       "to the Arduino. (b) The wires from the module lead through a meter, a circle marked A, to a supply of 5 "
       "volts.")

W = style.VECTOR


@figure("t1-07-lab-setup", size=(FULL, 2.6), panels=2, ratios=(3, 2), alt=ALT)
def lab_setup(a, b):
    p = rig(a)
    for (q, r, words) in (((-0.38, 0.75), (-1.25, 0.75), "cup"), (p["module"], (-1.25, 0.3), "module"),
                          ((-0.33, -0.3), (-1.25, -0.15), "heat sink"), ((-0.97, -0.6), (-1.25, -0.6), "bowl")):
        a.path([q, r], color="ink", width=style.CONSTR)
        a.text(r, words, pos="left", gap=2)
    # the resistor and the Arduino across it
    a.path([p["plus"], (1.2, 0.2), (1.2, 0.525), (1.3, 0.525)], color="ink", width=W)
    a.path([p["minus"], (1.8, 0.17), (1.8, 0.525), (1.7, 0.525)], color="ink", width=W)
    a.polygon([(1.3, 0.47), (1.7, 0.47), (1.7, 0.58), (1.3, 0.58)], fill="white", color="ink", width=W)
    a.label((1.5, 0.58), r"3.3\,\Omega", pos="above", gap=2)
    a.path([(1.2, 0.525), (1.2, 1.2), (1.25, 1.2)], color="ink", width=W)
    a.path([(1.8, 0.525), (1.8, 1.0)], color="ink", width=W)
    a.point((1.2, 0.525), r=1.2)
    a.point((1.8, 0.525), r=1.2)
    a.rounded_rect(1.25, 1.0, 2.35, 1.4, 0.04, color="ink", width=W, fill=tint("muted", 0.7))
    a.text((1.8, 1.2), "Arduino", pos="center")
    # probe 1 in the cup, probe 2 in the bowl
    a.path([(0.1, 0.4), (0.1, 0.62)], color="ink", width=2.2)
    a.path([(0.1, 0.62), (0.1, 1.6), (2.0, 1.6), (2.0, 1.4)], color="ink", width=style.CTRL)
    a.text((0.8, 1.6), "probe 1", pos="above", gap=2)
    a.path([(0.75, -0.6), (0.75, -0.38)], color="ink", width=2.2)
    a.path([(0.75, -0.38), (0.8, -0.05), (2.55, -0.05), (2.55, 1.2), (2.35, 1.2)], color="ink", width=style.CTRL)
    a.text((2.0, -0.05), "probe 2", pos="below", gap=2)
    a.caption = "as an engine"
    p = rig(b)
    b.path([p["plus"], (1.5, 0.2), (1.5, 0.37)], color="ink", width=W)
    b.circle((1.5, 0.52), 0.15, color="ink", width=W, fill="white")
    b.label((1.5, 0.52), r"\mathrm{A}", pos="center")
    b.path([(1.5, 0.67), (1.5, 0.95)], color="ink", width=W)
    b.path([p["minus"], (2.1, 0.17), (2.1, 1.15), (1.9, 1.15)], color="ink", width=W)
    b.rounded_rect(1.3, 0.95, 1.9, 1.35, 0.04, color="ink", width=W, fill="white")
    b.label((1.6, 1.15), r"5\,\mathrm{V}", pos="center")
    b.text((1.3, 1.15), "supply", pos="left", gap=3)
    b.text((1.65, 0.52), "meter", pos="right", gap=2)
    b.caption = "as a fridge"
