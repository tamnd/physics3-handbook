"""T1, Chapter 7, fig:sdl-predict. The question of the chapter: a Peltier module driven by a supply.

The kit of lab:sdl-peltier, drawn by rig() of _t1_07, not to scale: a steel cup of water on the module, the module
on a heat sink that stands in a bowl of water, all at the 21 °C of the room at the start. A supply of 5 V drives a
current through the module. A drawing, with no numbers to assert.
"""

from _t1_07 import rig

from phb.figlib import FULL, figure, style

ALT = ("A drawing in cross-section. A steel cup of water sits on a thin square module. The module sits on the flat top "
       "of a metal heat sink whose fins stand in a bowl of water. Two wires lead from the module to a box on the "
       "right, a supply of 5 volts. The water in the cup and in the bowl is at 21 degrees Celsius.")


@figure("t1-07-predict", size=(0.7 * FULL, 2.3), alt=ALT)
def predict(c):
    p = rig(c)
    c.path([p["plus"], (1.45, 0.2), (1.45, 0.5)], color="ink", width=style.VECTOR)
    c.path([p["minus"], (1.75, 0.17), (1.75, 0.5)], color="ink", width=style.VECTOR)
    c.rounded_rect(1.3, 0.5, 1.9, 0.9, 0.04, color="ink", width=style.VECTOR, fill="white")
    c.label((1.6, 0.7), r"5\,\mathrm{V}", pos="center")
    c.text((1.6, 0.9), "supply", pos="above", gap=3)
    c.label((0, 0.55), r"21\,^\circ\mathrm{C}", pos="center", halo=True)
    c.label((0.7, -0.6), r"21\,^\circ\mathrm{C}", pos="center", halo=True)
    for (q, r, words) in (((-0.38, 0.75), (-1.3, 0.75), "cup"), (p["module"], (-1.3, 0.3), "module"),
                          ((-0.33, -0.3), (-1.3, -0.15), "heat sink"), ((-0.97, -0.6), (-1.3, -0.6), "bowl")):
        c.path([q, r], color="ink", width=style.CONSTR)
        c.text(r, words, pos="left", gap=2)
