"""M2, Chapter 10, fig:dsp-mis-tsunami-scale. One wavelength (238 km) of the tsunami of ex:dsp-tsunami over an
ocean 4 km deep, drawn to the same scale in both directions. A wave 1 m high would be 1/4000 of the depth."""

from phb.figlib import FULL, figure, style, tint

ALT = ("A long thin band at the bottom of a wide frame, drawn to scale: the ocean, 4 kilometres deep, under one "
       "wavelength of a tsunami, 238 kilometres long. The band is about sixty times longer than it is thick. A wave "
       "one metre high would be far too thin to see at this scale.")

LAM, DEPTH = 238.0, 4.0           # km


@figure("m2-10-mis-tsunami-scale", size=(FULL, 1.0), alt=ALT)
def scale(c):
    c.polygon([(0, 0), (LAM, 0), (LAM, DEPTH), (0, DEPTH)], fill=tint("accent", 0.6), color="accent",
              width=style.CTRL)
    c.path([(0, -0.6), (LAM, -0.6)], color="ink", width=style.CTRL, arrow="<->")
    c.label((LAM / 2, -0.6), "\\lambda = 238\\ \\mathrm{km}", pos="below", gap=3)
    c.path([(LAM + 2.0, 0), (LAM + 2.0, DEPTH)], color="ink", width=style.CTRL)
    c.label((LAM + 2.0, DEPTH / 2), "h = 4\\ \\mathrm{km}", pos="right", gap=3)
    c.text((LAM / 2, DEPTH), "ocean, to scale", pos="above", gap=6)
    assert round(LAM / DEPTH) == 60
