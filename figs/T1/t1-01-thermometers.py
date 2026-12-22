"""T1, Chapter 1, fig:tem-thermometers. Four thermometers and the property that each one reads. Not to scale.

(a) A liquid in glass: a bulb and a thin bore, the column (accent) of length L from the zero mark. (b) A platinum
resistance sensor: a coil of platinum wire (accent) at the tip of a sheath, two leads, the resistance R. (c) A type K
thermocouple: a chromel wire (ink) and an alumel wire (accent) joined at the hot end (a dot), their free ends at a
voltmeter, the voltage U. (d) A thermistor: a bead of metal oxide (accent) with two leads, the resistance R.
"""

from phb.figlib import FULL, figure, style, tint

ALT = ("Four sketches. (a) A glass thermometer: a bulb at the bottom and a thin bore above it, with a column of "
       "liquid of length L marked by a brace. (b) A platinum sensor: a thin sheath with a coil of wire at its lower "
       "tip and two leads at the top, marked R. (c) A thermocouple: two wires of different metals joined at a dot at "
       "the bottom, the hot end, and their free ends at the top going to a meter that reads the voltage U. (d) A "
       "thermistor: a small bead with two leads, marked R.")


@figure("t1-01-thermometers", size=(FULL, 2.4), panels=4, alt=ALT)
def thermometers(a, b, c, d):
    # (a) liquid in glass
    a.circle((0.0, 0.0), 0.16, color="ink", width=style.VECTOR, fill=tint("accent", 0.4))
    a.path([(-0.05, 0.15), (-0.05, 1.9)], color="ink", width=style.VECTOR)
    a.path([(0.05, 0.15), (0.05, 1.9)], color="ink", width=style.VECTOR)
    a.path([(-0.05, 1.9), (0.05, 1.9)], color="ink", width=style.VECTOR)
    a.polygon([(-0.025, 0.15), (0.025, 0.15), (0.025, 1.15), (-0.025, 1.15)], fill="accent", color="accent",
              width=style.CTRL)
    a.path([(0.05, 0.4), (0.15, 0.4)], color="ink", width=style.CTRL)
    a.brace((0.12, 1.15), (0.12, 0.4), "L")
    a.caption = "liquid in glass"
    # (b) platinum sensor
    b.polygon([(-0.07, 0.0), (0.07, 0.0), (0.07, 1.6), (-0.07, 1.6)], fill="white", color="ink",
              width=style.VECTOR)
    b.path([(0.04 * (-1) ** k, 0.08 + 0.05 * k) for k in range(10)], color="accent", width=style.VECTOR)
    b.path([(-0.04, 0.53), (-0.04, 1.95)], color="ink", width=style.CTRL)
    b.path([(0.04, 0.53), (0.04, 1.95)], color="ink", width=style.CTRL)
    b.label((0.07, 0.3), "R", pos="right", gap=4)
    b.text((-0.07, 0.3), "coil", pos="left", gap=3, size="footnotesize")
    b.caption = "platinum"
    # (c) thermocouple
    c.path([(0.0, 0.0), (-0.15, 1.4)], color="ink", width=style.VECTOR)
    c.path([(0.0, 0.0), (0.15, 1.4)], color="accent", width=style.VECTOR)
    c.point((0.0, 0.0), r=2.2)
    c.text((0.0, 0.0), "hot end", pos="below", gap=3, size="footnotesize")
    c.circle((0.0, 1.75), 0.2, color="ink", width=style.VECTOR, fill="white")
    c.label((0.0, 1.75), r"\mathrm{V}", pos="center")
    c.path([(-0.15, 1.4), (-0.12, 1.6)], color="ink", width=style.VECTOR)
    c.path([(0.15, 1.4), (0.12, 1.6)], color="accent", width=style.VECTOR)
    c.label((0.2, 1.75), "U", pos="right", gap=3)
    c.text((-0.1, 0.9), "chromel", pos="left", gap=3, size="footnotesize")
    c.text((0.1, 0.9), "alumel", pos="right", gap=3, size="footnotesize", color="accent")
    c.caption = "type K"
    # (d) thermistor
    d.circle((0.0, 0.3), 0.11, color="ink", width=style.VECTOR, fill="accent")
    d.path([(-0.05, 0.39), (-0.05, 1.6)], color="ink", width=style.CTRL)
    d.path([(0.05, 0.39), (0.05, 1.6)], color="ink", width=style.CTRL)
    d.label((0.11, 0.3), "R", pos="right", gap=4)
    d.text((-0.11, 0.3), "bead", pos="left", gap=3, size="footnotesize")
    d.caption = "thermistor"
