"""B1, Chapter 6, fig:cok-egg-mass, Section 3 (large and small eggs). The hard-boiled (centre at 85 °C) and
soft-boiled (edge of the yolk at 63 °C) times of the model egg in water at 100 °C against its mass, from 45 g to 70 g,
from 4 °C (solid) and from 20 °C (dashed), from the full series eq:cok-sphere-series. The asserts check the table
of the text: hard 14.0 min at 45 g and 18.8 min at 70 g from 4 °C, and the ratio 1.4^(2/3) = 1.25."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_06 import YOLK, sphere_time, tau

TW = 100.0


def t_hard(m, t0):
    return tau(m) * sphere_time(0.0, (TW - 85) / (TW - t0)) / 60


def t_soft(m, t0):
    return tau(m) * sphere_time(YOLK, (TW - 63) / (TW - t0)) / 60


assert (round(t_hard(45, 4), 1), round(t_hard(70, 4), 1)) == (14.0, 18.8)
assert round(t_hard(70, 4) / t_hard(50, 4), 2) == round(1.4 ** (2 / 3), 2) == 1.25
MS = [45 + 25 * k / 50 for k in range(51)]

ALT = ("A graph of the cooking time in minutes, from 0 to 20, against the mass of the egg in grams, from 45 to 70. "
       "Two upper curves, hard, rise gently: from 14.0 to 18.8 minutes from 4 °C (solid) and from 13.0 to 17.4 "
       "minutes from 20 °C (dashed). Two lower curves, soft, rise from 3.9 to 5.3 minutes (solid) and from 3.1 to "
       "4.2 minutes (dashed).")


@figure("b1-06-egg-mass", size=(4.2, 2.5), aspect="auto", alt=ALT)
def egg_mass(c):
    ph.plot_frame(c, 45, 70, 0, 20, x="m", xunit="g", y="t", yunit="min", xticks=[45, 50, 55, 60, 65, 70],
                  yticks=[0, 5, 10, 15, 20])
    for f, col, name in ((t_hard, "series1", "hard"), (t_soft, "series2", "soft")):
        c.curve([(m, f(m, 4)) for m in MS], color=col)
        c.curve([(m, f(m, 20)) for m in MS], color=col, width=0.8, dash="dashed")
        c.text((52, f(52, 4)), name, pos="above left", color=col)
    c.label((70, t_hard(70, 4)), r"\text{4 °C}", pos="right", size="footnotesize")
    c.label((70, t_hard(70, 20)), r"\text{20 °C}", pos="right", size="footnotesize")
