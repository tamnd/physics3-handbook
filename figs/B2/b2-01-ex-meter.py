"""B2, Chapter 1, fig:enu-ex-meter, exr:enu-lab-home. The meter of the model home of the lab at 6:00 on 1 June (the
first reading of the sample record, 4826.4 kWh) and at 6:00 on 1 July (5130.6 kWh). Both readings are simulated."""

from phb.figlib import figure  # noqa: E402

READ = (("6:00, 1 June", "4826.4"), ("6:00, 1 July", "5130.6"))
assert round(float(READ[1][1]) - float(READ[0][1]), 1) == 304.2

ALT = ("Two drawings of the same electricity meter side by side. The left one, labelled 6:00, 1 June, reads "
       "4826.4 kW h. The right one, labelled 6:00, 1 July, reads 5130.6 kW h. A note says the readings are "
       "simulated.")


@figure("b2-01-ex-meter", size=(3.6, 1.9), aspect="equal", alt=ALT)
def ex_meter(c):
    for i, (when, value) in enumerate(READ):
        x = 2.0 * i
        c.rounded_rect(x, 0, x + 1.4, 1.3, 0.08, color="ink", width=0.8)
        c.rounded_rect(x + 0.12, 0.65, x + 1.28, 1.08, 0.04, color="ink", width=0.6)
        c.label((x + 0.7, 0.865), f"{value}\\ \\mathrm{{kW\\,h}}", pos="center")
        c.circle((x + 0.7, 0.3), 0.11, color="ink", width=0.6)
        c.text((x + 0.7, 1.38), when, pos="above")
    c.text((1.7, -0.08), "simulated readings", pos="below")
