"""B1, Chapter 3, fig:bnc-drag-test, Section 1 (measuring e). The height h_1 of the bounce of a ping-pong ball dropped
from h_0 = 305 mm onto steel, against e. With no air h_1 = e^2 h_0 (eq:e-from-heights). With the drag of a ball of
terminal speed v_t = 8.38 m/s the ball reaches the steel at v^2 = v_t^2 (1 - exp(-2 g h_0 / v_t^2)) (eq:bnc-fall-drag),
leaves it at v' = e v, and rises to h_1 = v_t^2 / (2 g) ln(1 + v'^2 / v_t^2) (eq:bnc-rise-drag); g = 9.81 m/s^2. The
shaded band is the ITTF range of 240 to 260 mm. The dashed lines go from 250 mm to the two curves and down to the e
axis: e = 0.905 with no air and 0.941 with the drag. The asserts check these, the speeds of ex:bnc-pingpong-test, and
the range of e that the band means, 0.887 to 0.923 with no air and 0.921 to 0.960 with the drag."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, VT, H0 = 9.81, 8.38, 0.305
V = math.sqrt(VT ** 2 * (1 - math.exp(-2 * G * H0 / VT ** 2)))


def h_air(e):
    """The height of the bounce in mm with the drag."""
    vp = e * V
    return 1000 * VT ** 2 / (2 * G) * math.log(1 + vp * vp / VT ** 2)


def h_none(e):
    return 1000 * H0 * e * e


def e_air(h):
    """The e that gives a bounce to h mm with the drag."""
    return VT * math.sqrt(math.exp(2 * G * h / 1000 / VT ** 2) - 1) / V


def e_none(h):
    return math.sqrt(h / 1000 / H0)


assert abs(V - 2.395) < 5e-4 and abs(VT ** 2 - 70.22) < 0.005 and abs(2 * G * H0 / VT ** 2 - 0.0852) < 5e-5
assert round(e_none(250), 3) == 0.905 and round(e_air(250), 3) == 0.941
assert round(e_none(240), 3) == 0.887 and round(e_none(260), 3) == 0.923
assert round(e_air(240), 3) == 0.921 and round(e_air(260), 3) == 0.960
assert abs(h_air(e_air(250)) - 250) < 1e-9 and abs(h_air(1.0) - 281.0) < 0.05

ALT = ("A graph of the bounce height h 1 in millimetres, from 200 to 310, against e from 0.85 to 1. Two rising lines, "
       "close to straight: the upper one, marked no air, goes from about 220 to 305, and the lower one, marked drag, "
       "goes from about 205 to 281. A grey band runs across from 240 to 260. A dashed line at 250 meets the upper line "
       "at a dot and the lower line at a dot. Dashed lines go down from the dots to the e axis and are labelled 0.905 "
       "and 0.941.")


@figure("b1-03-drag-test", size=(4.1, 2.4), aspect="auto", alt=ALT)
def drag_test(c):
    ph.plot_frame(c, 0.85, 1.0, 200, 310, x="e", y="h_1", yunit="mm", xticks=[0.85, 0.9, 0.95, 1.0],
                  yticks=[200, 225, 250, 275, 300])
    c.region([(0.85, 240), (1.0, 240), (1.0, 260), (0.85, 260)], color="muted")
    es = [0.85 + 0.15 * k / 150 for k in range(151)]
    c.curve([(e, h_none(e)) for e in es], color="series2")
    c.curve([(e, h_air(e)) for e in es], color="series1")
    c.text((0.985, h_none(0.985)), "no air", pos="above left", color="series2")
    c.text((0.985, h_air(0.985)), "drag", pos="below right", color="series1")
    e1, e2 = e_none(250), e_air(250)
    c.segment((0.85, 250), (e2, 250), color="ink", width=0.6, dash="dashed")
    for e, col, pos in ((e1, "series2", "left"), (e2, "series1", "right")):
        c.segment((e, 250), (e, 200), color="ink", width=0.6, dash="dashed")
        c.point((e, 250), color=col, r=2.0)
        c.label((e, 208), f"{e:.3f}", pos=pos, color=col)
