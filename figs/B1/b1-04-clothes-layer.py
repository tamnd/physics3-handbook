"""B1, Chapter 4, fig:bdy-clothes-layer, Section 4 (keeping warm). The temperature between the skin and the air for
the resting person that defines 1 clo (Gagge et al. 1941): skin 33 °C, air 21 °C, 38 kcal/(h m^2) = 44.2 W/m^2
through the clothes. The x axis is the thermal resistance counted from the skin; the heat flow is the same in each
layer, so the temperature is a straight line in it. Clothes: 1 clo = 0.155 m^2 K/W (IUPS 2001); the whole
resistance is 12 K/(44.2 W/m^2) = 0.272 m^2 K/W, so the air layer is 0.117 m^2 K/W."""

from phb.figlib import figure
from phb.figlib import physics as ph

TS, TA = 33.0, 21.0
Q = 38 * 4184 / 3600
RCL = 0.155
RT = (TS - TA) / Q
TCL = TS - Q * RCL
assert round(Q, 1) == 44.2 and round(RT, 3) == 0.272 and round(RT - RCL, 3) == 0.117 and round(TCL, 1) == 26.2

ALT = ("A graph of the temperature in degrees Celsius, from 18 to 35, against the thermal resistance counted from "
       "the skin, in square metres kelvin per watt, from 0 to 0.3. A shaded band from 0 to 0.155 is labelled "
       "clothes, 1 clo, and the band from 0.155 to 0.272 is labelled air layer. A straight line falls from 33 °C at "
       "the skin to 26.2 °C at the outside of the clothes and to 21 °C at 0.272, with dots at the three points.")


@figure("b1-04-clothes-layer", size=(4.2, 2.5), aspect="auto", alt=ALT)
def clothes_layer(c):
    ph.plot_frame(c, 0, 0.32, 18, 35, x="R", xunit=r"m^2 K/W", y="T", yunit="°C",
                  xticks=[0, 0.1, 0.2, 0.3], yticks=[20, 25, 30, 35])
    c.region([(0, 18), (RCL, 18), (RCL, 35), (0, 35)], color="muted", k=0.8)
    c.text((RCL / 2, 19.2), "clothes, 1 clo", pos="center")
    c.text(((RCL + RT) / 2, 19.2), "air layer", pos="center")
    c.segment((RT, 18), (RT, 35), color="muted", width=0.5, dash="dashed")
    c.curve([(0, TS), (RT, TA)], color="accent")
    c.point((0, TS), r"33\ \mathrm{°C}", pos="above right", color="accent", r=2.2)
    c.point((RCL, TCL), r"26.2\ \mathrm{°C}", pos="above right", color="accent", r=2.2)
    c.point((RT, TA), r"21\ \mathrm{°C}", pos="above right", color="accent", r=2.2)
