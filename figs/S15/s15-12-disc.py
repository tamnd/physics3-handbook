"""S15, Chapter 12, fig:amo-disc (01, ex:amo-disc). (a) The solid disc of ex:amo-disc seen face on, turning
counterclockwise about an axle through its centre, seen end on: mass 2.0 kg, radius 0.15 m, 30 rad/s. (b) Its
angular momentum L against the time t while a steady torque stops it: a straight line from L = 0.675 kg m^2/s at
t = 0 down to zero at t = 3.0 s, and zero after. The slope of the line is the net torque, -0.225 N m (DISC_* of
_s15_12a.py).
"""

from _s15_12a import DISC_DT, DISC_L, DISC_M, DISC_R, DISC_TAU, DISC_W, axis_mark, turn_arrow, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{DISC_M:.1f}" == "2.0" and f"{DISC_R:.2f}" == "0.15" and f"{DISC_W:.0f}" == "30"
assert f"{DISC_L:.3f}" == "0.675" and f"{DISC_DT:.1f}" == "3.0" and f"{DISC_TAU:.3f}" == "-0.225"

ALT = ("Two panels. (a) A solid disc seen face on, with an axle through its centre seen end on, a small circle with a "
       "dot. The disc is labelled 2.0 kg, and its radius is marked 0.15 m. A curved arrow in colour beside the rim, "
       "labelled omega = 30 rad/s, turns counterclockwise. (b) A graph of the angular momentum L in kilogram metres "
       "squared per second, from 0 to 0.8, against the time t in seconds, from 0 to 4. A straight line in colour "
       "falls from 0.675 at t = 0 to zero at t = 3, and stays at zero after. A label on the line reads delta L over "
       "delta t = tau net.")

S = 6.0                                      # (a) drawing units for each metre


@figure("s15-12-disc", size=(4.6, 2.0), panels=2, ratios=(0.8, 1.3), alt=ALT)
def disc(a, b):
    a.caption = "the disc"
    b.caption = "the stop"

    # (a) the disc, face on
    r = DISC_R * S
    a.circle((0.0, 0.0), r, color="ink", width=style.CURVE, fill="light")
    ph.dimension(a, (0.0, 0.0), (-r, 0.0), r"0.15\ \mathrm{m}", offset=-0.12)
    a.label((0.0, 0.0), r"2.0\ \mathrm{kg}", pos="below", gap=9.0)
    turn_arrow(a, (0.0, 0.0), r + 0.17, 20, 160, color="accent")
    a.label(tuple((r + 0.17) * unit(90)), r"\omega = 30\ \mathrm{rad/s}", pos="above", gap=2.5, color="accent")
    axis_mark(a, (0.0, 0.0), 0.05)

    # (b) L against t
    f = ph.Frame(b, (0, 4.0), (0, 0.8), box=(0, 0, 2.6, 1.45))
    f.axes("t", "L", "s", r"kg\,m^2/s", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.2, 0.4, 0.6, 0.8], grid=False,
           over=(0.15, 0.12))
    f.curve(([0.0, DISC_DT, 4.0], [DISC_L, 0.0, 0.0]))
    f.point(0.0, DISC_L, r=2.0)
    b.label(tuple(f(1.6, DISC_L * (1 - 1.6 / DISC_DT))), r"\Delta L/\Delta t = \tau_{\mathrm{net}}",
            pos="above right", gap=3.0)
