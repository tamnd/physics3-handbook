"""B1, Chapter 7, fig:bol-latent, Section 2 (the latent heat from the data). The latent heat of vaporisation of
water L_v = h_v - h_l against the temperature along the saturation curve from 0.01 °C to 149.58 °C, from the 241
rows of data/B1/water-properties (NIST WebBook, IAPWS-95), through _b1_07. The dashed line is 2256 kJ/kg, the value
at 100 °C; the shaded band from 70 °C to 120 °C is the range of boiling points of the chapter. The asserts check the
values that the text prints and that L_v stays within 4 percent of 2256 kJ/kg in the band."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_07 import L_V, LV0, SAT, T_C, latent

assert (round(L_V[0]), round(L_V[-1]), round(T_C[-1], 1)) == (2501, 2115, 149.6)
assert [round(latent(t)) for t in (25.0, 30.0, 100.0)] == [2442, 2430, 2256]
ROW = next(r for r in SAT if r["T_C"] == 99.726)
assert round(ROW["h_v_kJ_kg"] - ROW["h_l_kJ_kg"], 1) == 2257.1
assert max(abs(latent(70 + 0.5 * k) / LV0 - 1) for k in range(101)) < 0.04

ALT = ("A graph of the latent heat of vaporisation of water in kilojoules per kilogram, from 2100 to 2550, against "
       "the temperature in degrees Celsius, from 0 to 150. A nearly straight line falls from about 2501 at 0 °C to "
       "about 2115 at 150 °C, bending down a little at the hot end. A dashed horizontal line marks 2256, and it "
       "meets the curve at 100 °C. A shaded band covers the temperatures from 70 °C to 120 °C.")


@figure("b1-07-latent", size=(4.2, 2.4), aspect="auto", alt=ALT)
def latent_heat(c):
    c.region([(70, 2100), (120, 2100), (120, 2550), (70, 2550)], color="accent", k=0.88)
    ph.plot_frame(c, 0, 150, 2100, 2550, x="T", xunit="°C", y=r"L_\mathrm{v}", yunit="kJ/kg",
                  xticks=[0, 25, 50, 75, 100, 125, 150], yticks=[2100, 2200, 2300, 2400, 2500])
    c.segment((0, LV0), (150, LV0), color="muted", width=0.8, dash="dashed")
    c.curve(list(zip(T_C, L_V)), color="accent", width=1.4)
    c.point((100, LV0), color="accent", r=1.8)
    c.text((5, LV0), "2256 kJ/kg", pos="below right")
