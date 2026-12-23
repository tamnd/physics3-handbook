"""B1, Chapter 8, fig:srf-gamma-temperature, Section 1 (the surface tension of water). The surface tension of liquid
water on the saturation curve against the temperature from 0 °C to 100 °C, from data/B1/water-properties
(extract/water-surface.csv, NIST WebBook with the IAPWS 2014 formula) through _b1_08. The dots mark 0 °C, 20 °C and
100 °C, and the dashed line joins the end points, with the slope -1.67e-4 N/(m K) of the text. The asserts in
_b1_08 check the three values and the slope that the text prints."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_08 import SURF, gamma

ALT = ("A graph of the surface tension of water in newtons per metre, from 0.056 to 0.078, against the temperature "
       "in degrees Celsius, from 0 to 100. A solid curve falls from 0.0756 at 0 °C to 0.0589 at 100 °C, bending "
       "down a little. Dots on the curve at 0 °C, 20 °C and 100 °C are labelled 0.0756, 0.0727 and 0.0589. A dashed "
       "straight line joins the two end dots and lies a little under the curve.")

PTS = [(r["T_C"], r["gamma_N_m"]) for r in SURF if r["T_C"] <= 100.0]
G0, G20, G100 = gamma(0.0), gamma(20.0), gamma(100.0)


@figure("b1-08-gamma-temperature", size=(4.4, 2.6), aspect="auto", alt=ALT)
def gamma_temperature(c):
    ph.plot_frame(c, 0, 100, 0.056, 0.078, x="T", xunit="°C", y=r"\gamma", yunit="N/m",
                  xticks=[0, 20, 40, 60, 80, 100], yticks=[0.056, 0.060, 0.064, 0.068, 0.072, 0.076],
                  yticklabels=["0.056", "0.060", "0.064", "0.068", "0.072", "0.076"], grid=False)
    c.segment((0.0, G0), (100.0, G100), color="muted", width=0.8, dash="dashed")
    c.curve([(0.0, G0)] + PTS + [(100.0, G100)], color="accent", width=1.4)
    c.point((0.0, G0), color="ink", r=1.8)
    c.text((1.5, G0), "0.0756", pos="above right")
    c.point((20.0, G20), color="ink", r=1.8)
    c.text((20.5, G20), "0.0727", pos="above right")
    c.point((100.0, G100), color="ink", r=1.8)
    c.text((98.5, G100), "0.0589", pos="below left")
