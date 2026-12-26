"""B1, Chapter 11, fig:wth-day, Section 2 (humidity). One day of humidity at Noi Bai, 5 July 2024, from the METAR
reports (_b1_11), against the local hour: (a) the saturation pressure p_s(T) at the temperature of the air and the
vapour pressure p_v = p_s(Td) at the dew point, both from the Magnus formula eq:wth-magnus; (b) the relative humidity
p_v / p_s(T) (eq:wth-rh). The vapour pressure hardly changes all day while p_s(T) climbs in the afternoon, so the
relative humidity falls from 94 % at dawn to 53 % at 13:30-14:30."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import hours, local_span, magnus, rel_humidity

DAY = local_span("2024-07-05T00:00", "2024-07-05T23:59")
H = hours(DAY, "2024-07-05T00:00")
RH = [100 * rel_humidity(r["T"], r["Td"]) for r in DAY]
assert round(max(RH)) == 94 and round(min(RH)) == 53
LOW = [r["local"].strftime("%H:%M") for r, v in zip(DAY, RH) if round(v) == 53]
assert LOW == ["13:30", "14:00", "14:30"]
PV = [magnus(r["Td"]) for r in DAY]
assert 29.0 < min(PV) and max(PV) < 36.0

ALT = ("Two graphs against the local hour of 5 July 2024, from 0 to 24. Top: pressure in hectopascals, from 20 to "
       "60. The saturation pressure at the air temperature starts near 38, climbs to about 56 in the early "
       "afternoon and falls to about 40 by midnight. The vapour pressure of the air stays between about 30 and 36 all "
       "day. Bottom: the relative humidity in percent, from 40 to 100. It is about 90 at night and dawn, falls to "
       "about 53 between 13 and 15 hours, and climbs back to about 84 by midnight.")


@figure("b1-11-day", size=(5.0, 3.4), panels=2, cols=1, share=False, aspect="auto", alt=ALT)
def day(a, b):
    ph.plot_frame(a, 0, 24, 20, 60, x="t", xunit="h", y="p", yunit="hPa", xticks=[0, 6, 12, 18, 24],
                  yticks=[20, 30, 40, 50, 60], grid=False)
    a.curve(list(zip(H, [magnus(r["T"]) for r in DAY])), color="accent", width=1.0)
    a.curve(list(zip(H, PV)), color="ink", width=1.0)
    a.label((3.0, 39.0), r"p_\mathrm{s}(T)", pos="above")
    a.label((17.5, 31.0), r"p_\mathrm{v} = p_\mathrm{s}(T_\mathrm{d})", pos="below")
    a.caption = "the two pressures"
    ph.plot_frame(b, 0, 24, 40, 100, x="t", xunit="h", y=r"\varphi", yunit=r"\%", xticks=[0, 6, 12, 18, 24],
                  yticks=[40, 60, 80, 100], grid=False)
    b.curve(list(zip(H, RH)), color="ink", width=1.0)
    b.caption = "the relative humidity"
