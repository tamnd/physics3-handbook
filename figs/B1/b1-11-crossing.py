"""B1, Chapter 11, fig:wth-crossing, Section 3 (rising air). Two straight lines against the height z: the temperature
of a rising parcel, which falls at the dry lapse rate 9.76 K/km (eq:wth-dry-lapse), and its dew point, which falls at
1.9 K/km (eq:wth-dew-lapse, _b1_11.dew_lapse at Td = 24 °C in a layer at 27 °C), for air at 32 °C with the dew point
24 °C at the ground (ex:wth-cloud-base). They meet at 1.02 km, the cloud base; the rule eq:wth-cloud-base gives
125 m/K x 8 K = 1000 m. Above the base the parcel no longer cools at the dry rate (dotted)."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import GAMMA_D, cloud_base, dew_lapse

T0, TD0 = 32.0, 24.0
GD = dew_lapse(TD0)
ZC = (T0 - TD0) / (GAMMA_D - GD)
TC = T0 - GAMMA_D * ZC
assert round(GD, 1) == 1.9 and round(ZC, 2) == 1.02 and cloud_base(T0, TD0) == 1000
assert round(1000 / (GAMMA_D - GD)) == 127

ALT = ("A graph of the height in kilometres, from 0 to 2, against the temperature in degrees Celsius, from 10 to 35. "
       "A steep solid line, labelled temperature of the parcel, falls from 32 at the ground. A nearly upright line, "
       "labelled dew point of the parcel, falls slowly from 24. They meet at a dot at about 1 kilometre and 22 "
       "degrees, where a dashed horizontal line is labelled cloud base. Above the dot the steep line goes on "
       "dotted.")


@figure("b1-11-crossing", size=(4.6, 3.0), aspect="auto", alt=ALT)
def crossing(c):
    ph.plot_frame(c, 10, 35, 0, 2.0, x="T", xunit="°C", y="z", yunit="km", xticks=[10, 15, 20, 25, 30, 35],
                  yticks=[0, 0.5, 1, 1.5, 2], yticklabels=["0", "0.5", "1", "1.5", "2"], grid=False)
    c.segment((10, ZC), (35, ZC), color="light", width=0.6, dash="dashed")
    c.text((31.0, ZC), "cloud base", pos="above", halo=True)
    c.segment((T0, 0), (TC, ZC), color="accent", width=1.1)
    c.segment((TC, ZC), (T0 - GAMMA_D * 1.95, 1.95), color="accent", width=0.9, dash="dotted")
    c.segment((TD0, 0), (TD0 - GD * 1.95, 1.95), color="ink", width=1.0)
    c.point((TC, ZC), r=1.8)
    c.text((T0 - GAMMA_D * 0.5 + 1.2, 0.5), "temperature of the parcel", pos="right", halo=True)
    c.text((TD0 - GD * 0.4, 0.4), "dew point of the parcel", pos="left", halo=True)
