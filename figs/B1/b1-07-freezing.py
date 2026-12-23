"""B1, Chapter 7, fig:bol-freezing, Section 5 (salt water). The temperature at which salt water starts to freeze
against the salt by mass, from 0 to the eutectic at 23.2 % and -21.2 °C: Bodnar's fit of the measurements
(bodnar1993), w = 1.78 theta - 0.0442 theta^2 + 0.000557 theta^3, inverted by bisection (solid), and the ideal model
theta = 2 K_f b with K_f = R T_f^2 / L_f = 1.857 K kg/mol (dashed), through _b1_07. Below -21.2 °C (the horizontal
line) ice and salt are both solid. The asserts check the values that the text prints."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_07 import K_F, THETA_E, W_E, bodnar_t, ideal_t

assert round(K_F, 3) == 1.857 and round(W_E, 1) == 23.2
WS = (5, 10, 15, 20)
assert [round(bodnar_t(w), 2) for w in WS] == [-3.03, -6.61, -11.03, -16.71]
assert [round(ideal_t(w), 2) for w in WS] == [-3.35, -7.06, -11.22, -15.89]
assert round(bodnar_t(W_E - 1e-9), 1) == -THETA_E

ALT = ("A graph of the freezing temperature of salt water in degrees Celsius, from 0 down to -25, against the "
       "salt by mass in percent, from 0 to 25. A solid curve falls from 0 °C at no salt, bending down, to a dot "
       "at 23.2 % and -21.2 °C, labelled eutectic point under the dot. A dashed curve starts at the same place "
       "and runs close to the solid one, a little below it up to about 16 % and above it beyond. A horizontal "
       "line at -21.2 °C runs across the plot. The region above the solid curve is labelled salt water, the "
       "region between the curve and the line ice and salt water, and the strip below the line ice and salt.")


@figure("b1-07-freezing", size=(4.4, 2.8), aspect="auto", alt=ALT)
def freezing(c):
    ph.plot_frame(c, 0, 25, -25, 0, x="w", xunit=r"\%", y="T", yunit="°C", xticks=[0, 5, 10, 15, 20, 25],
                  yticks=[-25, -20, -15, -10, -5, 0], grid=False)
    ws = [W_E * k / 200 for k in range(201)]
    c.segment((0, -THETA_E), (25, -THETA_E), color="ink", width=0.8)
    c.curve([(w, ideal_t(w)) for w in ws], color="muted", width=1.0, dash="dashed")
    c.curve([(w, bodnar_t(w)) for w in ws], color="accent", width=1.4)
    c.point((W_E, -THETA_E), color="accent", r=2.0)
    c.text((W_E, -THETA_E - 0.3), "eutectic point", pos="below left")
    c.text((17.0, -5.0), "salt water", pos="center")
    c.text((7.5, -14.0), "ice and salt water", pos="center")
    c.text((7.0, -23.1), "ice and salt", pos="center")
