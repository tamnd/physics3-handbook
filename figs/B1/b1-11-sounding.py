"""B1, Chapter 11, fig:wth-sounding, Section 3 (rising air). Two soundings of the air over Hanoi (IGRA 2, through
_b1_11.SOUNDINGS). (a) 15 July 2024, 00 UTC (7:00 local): the temperature against the height up to 18 km, with the
US Standard Atmosphere 1976 (dashed) for comparison; the coldest point, the tropopause, is -81.9 °C at 17.8 km.
(b) 5 July 2024, 12 UTC (19:00 local), the lowest 2 km: the temperature and the dew point of the sounding (dots),
with the dry lapse rate drawn from the ground temperature 31.0 °C and the dew line from the ground dew point
25.0 °C (eq:wth-dry-lapse, eq:wth-dew-lapse). At 930 hPa (688 m) the sounding gives 24.4 °C; the dry line gives
24.3 °C."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import GAMMA_D, SOUNDINGS, STANDARD, dew_lapse

JUL15 = [(z / 1000, t) for p, z, t, td in SOUNDINGS["2024-07-15T00"] if z <= 18500]
TROP = min(JUL15, key=lambda q: q[1])
assert round(TROP[1], 1) == -81.9 and round(TROP[0], 1) == 17.8
EVE = SOUNDINGS["2024-07-05T12"]
LOW = [lev for lev in EVE if lev[1] <= 2000]
G0 = EVE[0]
assert (G0[0], G0[2], G0[3]) == (1004.0, 31.0, 25.0)
L930 = [lev for lev in EVE if lev[0] == 930.0][0]
DRY930 = G0[2] - GAMMA_D * (L930[1] - G0[1]) / 1000
assert round(L930[1]) == 688 and L930[2] == 24.4 and round(DRY930, 1) == 24.3
GD = dew_lapse(25.0, 28.0)
STD = [(z, t) for z, t in STANDARD if z <= 16.3]

ALT = ("Two graphs side by side. Left: height in kilometres, from 0 to 18, against temperature from minus 90 to 40 "
       "degrees Celsius. A solid line for the air over Hanoi on 15 July 2024 slopes up to the left from about 28 at "
       "the ground to a dot at about minus 82 at almost 18 kilometres, labelled tropopause. A dashed line "
       "for the standard atmosphere starts at 15, slopes up to minus 56.5 at 11 kilometres and goes straight up. "
       "Right: height in kilometres from 0 to 2 against temperature from 15 to 35, for the evening of 5 July 2024. "
       "Dots for the temperature lie along a sloping line labelled dry rate from 31 at the ground; dots for the dew "
       "point lie close to a nearly upright dashed line from 25, until about 0.7 kilometres. Higher up, near 1.5 "
       "kilometres, the temperature dots lie right of the dry line and the dew point dots left of the dashed line.")


@figure("b1-11-sounding", size=(5.3, 3.0), panels=2, cols=2, share=False, aspect="auto", alt=ALT)
def sounding(a, b):
    ph.plot_frame(a, -90, 40, 0, 18, x="T", xunit="°C", y="z", yunit="km", xticks=[-80, -40, 0, 40],
                  yticks=[0, 5, 10, 15], grid=False)
    a.curve([(t, z) for z, t in STD], color="ink", width=0.8, dash="dashed")
    a.curve([(t, z) for z, t in JUL15], color="accent", width=1.0)
    a.point((TROP[1], TROP[0]), r=1.5)
    a.text((TROP[1], TROP[0]), "tropopause", pos="right", halo=True)
    a.text((8, 9.0), "Hanoi", pos="right", halo=True)
    a.text((-8, 2.0), "standard", pos="left", halo=True)
    a.caption = "15 July 2024, 7:00"
    ph.plot_frame(b, 15, 35, 0, 2.0, x="T", xunit="°C", y="z", yunit="km", xticks=[15, 20, 25, 30, 35],
                  yticks=[0, 0.5, 1, 1.5, 2], yticklabels=["0", "0.5", "1", "1.5", "2"], grid=False)
    z0 = G0[1] / 1000
    b.segment((G0[2], z0), (15.5, z0 + (G0[2] - 15.5) / GAMMA_D), color="accent", width=0.9)
    b.segment((G0[3], z0), (G0[3] - GD * (1.9 - z0), 1.9), color="ink", width=0.8, dash="dashed")
    for p, z, t, td in LOW:
        b.point((t, z / 1000), r=1.5, color="accent")
        if td is not None:
            b.point((td, z / 1000), r=1.5, hollow=True)
    b.text((G0[2] - GAMMA_D * 0.3 + 0.8, 0.3), "dry rate", pos="right", halo=True)
    b.text((G0[3] - GD * 1.7 + 0.5, 1.7), "dew line", pos="right", halo=True)
    b.caption = "5 July 2024, 19:00"
