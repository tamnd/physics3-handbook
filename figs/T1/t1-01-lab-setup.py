"""T1, Chapter 1, fig:tem-lab-setup. The jar of lab:tem-jar-zero, not to scale.

A pot of water (series1 tint) on the left, a glass jar of about 0.5 L standing in it, held down by a weight on the
metal lid. Inside the jar a BMP280 pressure sensor on a small board and a DS18B20 probe (a thin steel tube) hang from
their cables, which pass through a hole in the lid, sealed with epoxy, to an Arduino on the right. A second DS18B20
probe reads the water of the pot, its cable also going to the Arduino.
"""

from phb.figlib import WIDE, figure, style, tint

WATER = tint("series1", 0.8)
GLASS = tint("series1", 0.92)
PX0, PX1, PY1, WL = 0.0, 2.4, 2.0, 1.75    # the pot and the level of its water
JX0, JX1, JY0, JY1 = 0.55, 1.55, 0.12, 1.95  # the jar
LID = 0.12
ARD = (3.3, 0.9, 4.2, 1.4)                   # the Arduino

ALT = ("A sketch. A glass jar with a metal lid stands in a pot of water, with a weight on the lid. Inside the jar a "
       "small pressure sensor board and a thin temperature probe hang from cables that pass through a sealed hole "
       "in the lid. A second temperature probe dips into the water of the pot. The cables of the sensors run to an "
       "Arduino board beside the pot.")


@figure("t1-01-lab-setup", size=(WIDE, 2.6), alt=ALT)
def lab_setup(c):
    # the pot and its water
    c.polygon([(PX0, 0), (PX1, 0), (PX1, WL), (PX0, WL)], fill=WATER, color=WATER, width=style.CTRL)
    c.path([(PX0, PY1), (PX0, 0), (PX1, 0), (PX1, PY1)], color="ink", width=style.CURVE)
    c.text((PX0 + 0.25, 0.25), "pot of water", pos="right", gap=0, size="footnotesize")
    # the jar, with air inside, and its lid and the weight
    c.rounded_rect(JX0, JY0, JX1, JY1, 0.12, color="ink", width=style.VECTOR, fill=GLASS)
    c.polygon([(JX0 - 0.04, JY1), (JX1 + 0.04, JY1), (JX1 + 0.04, JY1 + LID), (JX0 - 0.04, JY1 + LID)],
              fill=tint("muted", 0.5), color="ink", width=style.CTRL)
    c.polygon([(0.75, JY1 + LID), (1.35, JY1 + LID), (1.35, JY1 + LID + 0.3), (0.75, JY1 + LID + 0.3)],
              fill=tint("muted", 0.7), color="ink", width=style.CTRL)
    c.text((1.35, JY1 + LID + 0.15), "weight", pos="right", gap=3, size="footnotesize")
    c.text((JX0, JY1 + LID / 2), "lid", pos="left", gap=4, size="footnotesize")
    # the two sensors in the jar
    c.path([(0.85, JY1), (0.85, 1.15)], color="ink", width=style.CTRL)
    c.polygon([(0.72, 0.95), (0.98, 0.95), (0.98, 1.15), (0.72, 1.15)], fill="white", color="ink",
              width=style.VECTOR)
    c.text((0.85, 0.95), "BMP280", pos="below", gap=3, size="footnotesize")
    c.path([(1.3, JY1), (1.3, 1.0)], color="ink", width=style.CTRL)
    c.rounded_rect(1.26, 0.55, 1.34, 1.0, 0.03, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    # the hole with epoxy where the cables leave
    c.circle((1.08, JY1 + LID / 2), 0.07, color="ink", width=style.CTRL, fill=tint("muted", 0.2))
    # the probe in the water of the pot
    c.rounded_rect(2.06, 0.5, 2.14, 1.2, 0.03, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    c.text((2.1, 0.5), "DS18B20", pos="below", gap=3, size="footnotesize")
    # the cables to the Arduino
    c.path([(0.85, JY1), (1.08, JY1 + LID / 2), (1.3, JY1)], color="ink", width=style.CTRL)
    c.path([(1.08, JY1 + LID / 2), (1.08, 2.6), (3.5, 2.6), (3.5, ARD[3])], color="ink", width=style.CTRL)
    c.path([(2.1, 1.2), (2.1, 2.3), (3.9, 2.3), (3.9, ARD[3])], color="ink", width=style.CTRL)
    c.rounded_rect(*ARD, 0.05, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    c.text(((ARD[0] + ARD[2]) / 2, (ARD[1] + ARD[3]) / 2), "Arduino", size="footnotesize")
