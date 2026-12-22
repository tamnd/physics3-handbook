"""B1, Chapter 6, fig:cok-egg-profile, Section 3 (a soft yolk and a hard one). The temperature across the model egg
of 60 g in water at 100 °C, from 4 °C, against the distance r from the centre, from eq:cok-sphere-series, at the
soft-boiled time (edge of the yolk at 63 °C, 4.78 min) and the hard-boiled time (centre at 85 °C, 16.93 min). The
dashed line marks the edge of the yolk at 0.70 R, the dotted lines 63 °C and 85 °C."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_06 import YOLK, radius, sphere, sphere_time, tau

TAU = tau(60.0)
R = 100 * radius(60.0)
T0, TW = 4.0, 100.0
S_SOFT = sphere_time(YOLK, (TW - 63) / (TW - T0))
S_HARD = sphere_time(0.0, (TW - 85) / (TW - T0))
assert (round(TAU * S_SOFT / 60, 2), round(TAU * S_HARD / 60, 2)) == (4.78, 16.93)

ALT = ("A graph of the temperature in degrees Celsius, from 0 to 100, against the distance from the centre in "
       "centimetres, from 0 to 2.43, the surface. A dashed vertical line at about 1.7 centimetres marks the edge of "
       "the yolk. The lower curve, at 4.8 minutes, rises from about 20 °C at the centre through 63 °C at the "
       "dashed line to 100 °C at the surface. The upper curve, at 16.9 minutes, rises from 85 °C at the centre to "
       "100 °C at the surface. Dotted horizontal lines mark 63 °C and 85 °C.")


@figure("b1-06-egg-profile", size=(4.5, 2.5), aspect="auto", alt=ALT)
def egg_profile(c):
    ph.plot_frame(c, 0, R, 0, 100, x="r", xunit="cm", y="T", yunit="°C",
                  xticks=[0, 0.5, 1.0, 1.5, 2.0, R], xticklabels=["0", "0.5", "1", "1.5", "2", "R"],
                  yticks=[0, 20, 40, 60, 80, 100])
    for s, col, name in ((S_SOFT, "series2", r"\text{4.8 min}"), (S_HARD, "series1", r"\text{16.9 min}")):
        pts = [(R * k / 100, TW + (T0 - TW) * sphere(k / 100, s)) for k in range(101)]
        c.curve(pts, color=col)
        c.label(pts[12], name, pos="above" if s == S_HARD else "below right", color=col, size="footnotesize")
    for y in (63, 85):
        c.segment((0, y), (R, y), color="muted", width=0.5, dash="dotted")
    c.label((0, 63), r"\text{63 °C}", pos="above right", size="footnotesize")
    c.segment((YOLK * R, 0), (YOLK * R, 100), color="ink", width=0.6, dash="dashed")
    c.text((YOLK * R, 30), "yolk edge", pos="left", size="footnotesize")
