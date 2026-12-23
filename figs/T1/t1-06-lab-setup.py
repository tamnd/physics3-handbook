"""T1, Chapter 6, fig:eng-lab-setup. The kit of lab:eng-stirling, not to scale.

The toy Stirling engine of _t1_06 stands on a mug of hot water. Probe 1, a DS18B20 on its cable, slips past the rim
under the bottom plate into the water. Probe 2 is taped to the top plate. Both cables lead to the Arduino on the
right. A strip of white tape on the rim of the flywheel marks each turn for the phone on the left, which films it.
A drawing, with no numbers to assert.
"""

from _t1_06 import HOT, METAL, toy, vessel

from phb.figlib import FULL, figure, style, tint

ALT = ("A drawing of the kit. In the middle a toy Stirling engine stands on a mug of hot water. A thin probe, probe 1, "
       "goes past the rim of the mug into the water. A second probe, probe 2, is taped to the top plate of the "
       "engine. The cables of both probes lead to a small board, the Arduino, on the right. A strip of tape on "
       "the rim of the flywheel marks each turn. On the left a phone on a stand faces the flywheel.")


@figure("t1-06-lab-setup", size=(FULL, 2.6), alt=ALT)
def lab_setup(c):
    w = toy(c, 0.0, 0.0, turn=30.0, tape=True)
    vessel(c, 0.0, 0.0, "mug", HOT)
    # the table
    c.path([(-2.4, -0.95), (2.5, -0.95)], color="ink", width=style.CURVE)
    # probe 1 into the water, past the rim, and its cable
    c.path([(0.45, -0.75), (0.45, -0.08), (0.7, -0.02), (1.0, 0.05), (1.6, 0.3)], color="ink", width=style.VECTOR,
           smooth=True)
    c.path([(0.45, -0.75), (0.45, -0.3)], color="ink", width=2.2)
    c.text((0.45, -0.55), "probe 1", pos="left", gap=4)
    # probe 2 on the top plate, under a strip of tape, and its cable
    c.path([(0.6, 0.475), (0.74, 0.475)], color="ink", width=2.2)
    c.polygon([(0.57, 0.45), (0.59, 0.51), (0.76, 0.51), (0.78, 0.45)], fill=tint("muted", 0.6), color="ink",
              width=style.CONSTR)
    c.path([(0.77, 0.48), (1.1, 0.5), (1.6, 0.5)], color="ink", width=style.VECTOR, smooth=True)
    c.path([(0.68, 0.51), (1.0, 0.95)], color="ink", width=style.CTRL)
    c.text((1.0, 0.95), "probe 2", pos="right", gap=2)
    # the Arduino
    c.rounded_rect(1.6, 0.2, 2.3, 0.65, 0.05, color="ink", width=style.VECTOR, fill=tint("muted", 0.7))
    c.text((1.95, 0.2), "Arduino", pos="below", gap=4)
    # the tape on the flywheel, and the phone on its stand
    c.path([w["rim"], (0.55, 1.9)], color="ink", width=style.CTRL)
    c.text((0.55, 1.9), "tape", pos="right", gap=2)
    c.rounded_rect(-1.95, 0.6, -1.75, 1.6, 0.04, color="ink", width=style.VECTOR, fill=METAL)
    c.path([(-1.85, 0.6), (-1.85, -0.95)], color="ink", width=style.VECTOR)
    c.path([(-2.1, -0.95), (-1.85, -0.75), (-1.6, -0.95)], color="ink", width=style.VECTOR)
    c.text((-1.95, 1.4), "phone", pos="left", gap=3)
    c.text((-0.2, -0.8), "hot water", pos="center")
