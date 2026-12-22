"""Q1, Chapter 4, fig:pho-led-fit. The turn-on voltages at 1 mA of the six LEDs of the simulated sample record of
lab:pho-led-planck (not a measurement) against the frequency at their peaks, with the least-squares line and a line
of the exact slope h/e through the mean of the points."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_04b import H_E, LED_FIT, LED_NU, LEDS, VON  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the turn-on voltage in volts, from 1.6 to 3.2, against the frequency from 4.5 to 7.5 times 10 to "
       "the 14 hertz. Six dots rise from left to right, the first three close together near 1.8 to 1.9 volts and "
       "the last three at 2.41, 2.61 and 3.00 volts. A solid line labelled fit, h = 7.47 times 10 to the minus 34 "
       "J s, passes near the dots. A dashed line labelled slope h over e is less steep and lies above the first "
       "three dots and below the last three. The dots are labelled red, orange, yellow, green, blue and violet.")

A, B = LED_FIT[0], LED_FIT[1]
MX, MY = sum(LED_NU) / 6, sum(VON) / 6
SLOPE = H_E * 1e14
POS = ((4.75, 1.73), (4.97, 1.79), (5.26, 1.86), "left", "below right", "below right")


def exact(x: float) -> float:
    return MY + SLOPE * (x - MX)


assert all(exact(x) > v for x, v in zip(LED_NU[:3], VON[:3], strict=True))
assert all(exact(x) < v for x, v in zip(LED_NU[3:], VON[3:], strict=True))


@figure("q1-04-led-fit", size=(FULL, 2.6), alt=ALT)
def led_fit(c):
    g = ph.Frame(c, (4.5, 7.5), (1.6, 3.2), box=(0, 0, 5.0, 2.4))
    g.axes(r"\nu", r"V_\mathrm{on}", r"10^{14}\ Hz", "V", xticks=[4.5, 5, 5.5, 6, 6.5, 7, 7.5],
           yticks=[1.6, 2.0, 2.4, 2.8, 3.2])
    g.curve(lambda x: A + B * x, 4.5, 7.5, color="accent", n=2)
    g.curve(exact, 4.5, 7.5, color="ink", width=style.VECTOR, dash="dashed", n=2)
    c.text(g(6.25, A + B * 6.25), r"fit, $h = 7.47 \times 10^{-34}$ J s", pos="above left", gap=6)
    c.text(g(7.0, exact(7.0)), "slope $h/e$", pos="below right", gap=6)
    for (name, _, _), x, v, pos in zip(LEDS, LED_NU, VON, POS, strict=True):
        g.point(x, v, color="ink", r=2.0)
        if isinstance(pos, tuple):
            c.text(g(*pos), name, pos="center")
        else:
            c.text(g(x, v), name, pos=pos, gap=4)
