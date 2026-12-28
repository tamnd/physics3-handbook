"""B2, Chapter 1, fig:enu-lab-kit, Section 6 (home lab). The kit of the home lab, not to scale: the electricity meter
of the home at its first simulated reading of the sample record, 4826.4 kWh, and a plug-in meter between a socket and
a kettle that shows a simulated 1800 W and 0.12 kWh, one boil of the kettle in the sample record."""

from phb.figlib import figure  # noqa: E402

ALT = ("A drawing, not to scale. At the left, a box labelled meter of the home with a display that reads 4826.4 kW h. "
       "At the right, a wall socket, a plug-in meter with a display that reads 1800 W and 0.12 kW h, and a kettle "
       "joined to the meter by a cord. A note says the readings are simulated.")


@figure("b2-01-lab-kit", size=(4.4, 2.0), aspect="equal", alt=ALT)
def lab_kit(c):
    # the meter of the home
    c.rounded_rect(0, 0, 1.4, 1.6, 0.08, color="ink", width=0.8)
    c.rounded_rect(0.15, 0.85, 1.25, 1.3, 0.04, color="ink", width=0.6)
    c.label((0.7, 1.075), "4826.4\\ \\mathrm{kW\\,h}", pos="center")
    c.circle((0.7, 0.4), 0.12, color="ink", width=0.6)
    c.segment((0.45, 0), (0.45, -0.3), color="ink", width=0.8)
    c.segment((0.95, 0), (0.95, -0.3), color="ink", width=0.8)
    c.text((0.7, 1.68), "meter of the home", pos="above")
    # the socket, the plug-in meter and the kettle
    c.rounded_rect(2.0, 0.55, 2.5, 1.25, 0.05, color="ink", width=0.8)
    c.circle((2.25, 1.0), 0.05, color="ink", width=0.6)
    c.circle((2.25, 0.8), 0.05, color="ink", width=0.6)
    c.text((2.25, 1.33), "socket", pos="above")
    c.rounded_rect(2.5, 0.45, 3.5, 1.35, 0.06, color="ink", width=0.8)
    c.rounded_rect(2.58, 0.72, 3.42, 1.27, 0.03, color="ink", width=0.6)
    c.label((3.0, 1.08), "1800\\ \\mathrm{W}", pos="center")
    c.label((3.0, 0.9), "0.12\\ \\mathrm{kW\\,h}", pos="center")
    c.text((3.0, 1.43), "plug-in meter", pos="above")
    c.curve([(3.5, 0.6), (3.65, 0.3), (3.75, 0.2), (3.9, 0.25)], color="ink", width=0.8, smooth=True)
    c.path([(3.9, 0), (4.5, 0), (4.4, 0.75), (4.0, 0.75), (3.9, 0)], color="ink", width=0.8)
    c.path([(4.45, 0.6), (4.65, 0.55), (4.6, 0.2), (4.48, 0.15)], color="ink", width=0.8)
    c.segment((4.0, 0.75), (4.05, 0.9), color="ink", width=0.8)
    c.segment((4.05, 0.9), (4.35, 0.9), color="ink", width=0.8)
    c.segment((4.35, 0.9), (4.4, 0.75), color="ink", width=0.8)
    c.text((4.2, 1.0), "kettle", pos="above")
    c.text((2.3, -0.25), "simulated readings", pos="right")
