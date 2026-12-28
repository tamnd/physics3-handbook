"""B1, Chapter 11, fig:wth-heat-index, Section 2 (humidity). The heat index of the US National Weather Service
(_b1_11.heat_index, the Rothfusz regression) against the temperature of the air, from 27 to 38 °C, for the relative
humidities 40, 60 and 80 %, with the line heat index = T for comparison. Each curve stops where the index passes
64 °C. The dot: Noi Bai at 13:00 on 5 July 2024, T = 34 °C, Td = 24 °C, so the relative humidity is 56 % and the
heat index 41 °C."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import heat_index, rel_humidity

RH13 = 100 * rel_humidity(34, 24)
HI13 = heat_index(34, RH13)
assert round(RH13) == 56 and round(HI13) == 41
assert round(heat_index(30, 70), 1) == 35.0 and round(heat_index(35, 60), 1) == 45.1


def line(rh):
    pts = [(27 + k / 10, heat_index(27 + k / 10, rh)) for k in range(111)]
    return [(t, h) for t, h in pts if h <= 64]


ALT = ("A graph of the heat index in degrees Celsius, from 25 to 65, against the air temperature from 27 to 38. A "
       "dashed straight line shows heat index equal to temperature. Three curves rise above it, labelled 40, 60 and "
       "80 percent; the higher the humidity, the steeper the curve. The 80 percent curve leaves the top of the graph "
       "near 36 degrees. A dot at 34 degrees and 41 is labelled 13:00.")


@figure("b1-11-heat-index", size=(4.6, 3.0), aspect="auto", alt=ALT)
def heat(c):
    ph.plot_frame(c, 27, 38, 25, 65, x="T", xunit="°C", y=r"\mathit{HI}", yunit="°C",
                  xticks=[28, 30, 32, 34, 36, 38], yticks=[30, 40, 50, 60], grid=False)
    c.segment((27, 27), (38, 38), color="muted", width=0.6, dash="dashed")
    c.label((37.0, 37.0), r"\mathit{HI} = T", pos="below right", halo=True)
    for rh, color in ((40, "ink"), (60, "accent"), (80, "ink")):
        pts = line(rh)
        c.curve(pts, color=color, width=1.0)
        c.label(pts[-1], rf"{rh}\,\%", pos="right" if rh == 40 else "above")
    c.point((34, HI13), r=1.7)
    c.text((34.25, HI13), "13:00", pos="right", halo=True)
