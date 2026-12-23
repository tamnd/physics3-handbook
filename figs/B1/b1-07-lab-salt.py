"""B1, Chapter 7, fig:bol-lab-salt, lab:bol-salt. The sample record of the salt lab: the temperature at which salt
water starts to freeze against the salt by mass. The solid curve is Bodnar's fit (bodnar1993) and the dashed curve
the ideal model 2 K_f b, as in fig:bol-freezing, through _b1_07. The dots are SIMULATED readings at 5, 10, 15 and
20 %, made up for the sample record (no kit measured them); the open circle is the simulated reading of crushed ice
with salt in excess, drawn at the eutectic 23.2 %. The line marks the eutectic at -21.2 °C."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_07 import THETA_E, W_E, bodnar_t, ideal_t

READ = [(5, -2.8), (10, -7.0), (15, -10.9), (20, -16.8)]
EXCESS = -20.6
assert round(W_E, 1) == 23.2 and THETA_E == 21.2
assert all(abs(t - bodnar_t(w)) < 0.5 for w, t in READ)
assert round(EXCESS + THETA_E, 1) == 0.6

ALT = ("A graph of the freezing temperature of salt water in degrees Celsius, from 0 down to -25, against the "
       "salt by mass in percent, from 0 to 25. A solid curve falls from 0 °C at no salt, bending down, to a "
       "horizontal line at -21.2 °C, which it meets at 23.2 %; the meeting is labelled eutectic point. A dashed "
       "curve runs close to the solid one. Four dots lie near the solid curve, at 5, 10, 15 and 20 %, at -2.8, "
       "-7.0, -10.9 and -16.8 °C. An open circle at 23.2 % and -20.6 °C sits a little above the line. At the top "
       "right a dot explains the dots, simulated readings, and an open circle explains the open circle, salt in "
       "excess.")


@figure("b1-07-lab-salt", size=(4.4, 2.8), aspect="auto", alt=ALT)
def lab_salt(c):
    ph.plot_frame(c, 0, 25, -25, 0, x="w", xunit=r"\%", y="T", yunit="°C", xticks=[0, 5, 10, 15, 20, 25],
                  yticks=[-25, -20, -15, -10, -5, 0], grid=False)
    ws = [W_E * k / 200 for k in range(201)]
    c.segment((0, -THETA_E), (25, -THETA_E), color="muted", width=0.8)
    c.curve([(w, ideal_t(w)) for w in ws], color="muted", width=1.0, dash="dashed")
    c.curve([(w, bodnar_t(w)) for w in ws], color="accent", width=1.4)
    c.text((W_E, -THETA_E - 0.3), "eutectic point", pos="below left")
    for pt in READ:
        c.point(pt, color="ink", r=2.0)
    c.point((W_E, EXCESS), color="ink", r=2.0, hollow=True)
    c.point((13.0, -2.5), color="ink", r=2.0)
    c.text((13.5, -2.5), "simulated readings", pos="right")
    c.point((13.0, -5.0), color="ink", r=2.0, hollow=True)
    c.text((13.5, -5.0), "salt in excess", pos="right")
