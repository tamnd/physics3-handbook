"""S14, Chapter 10, fig:frc-braking (sec:frc-roads), the still of the moving figure frc-braking. A car at 70 mph
(31.29 m/s) stops on a level road in four cases (CASES of _s14_10b): dry road with the wheels rolling at the static
limit (mu_s = 1.0) or locked (mu_k = 0.7), and wet road rolling (mu_s = 0.6) or locked (mu_k = 0.4), the values of
rubber on concrete in Table 6.1 of ling2016 (the middle of each wet range). Each bar is the thinking distance of the
Highway Code, 21 m (grey), and the braking distance v^2 / (2 mu g) (shaded): 49.9, 71.3, 83.2 and 124.8 m, so the
stopping distances are 70.9, 92.3, 104.2 and 145.8 m, written at the end of each bar.
Above them, a fifth bar gives the stopping distance of the Highway Code at 70 mph, 21 m + 75 m = 96 m. A key at the
top left names the two parts.
"""

from _s14_03b import HC_BRAKE, HC_MPH, HC_STOP
from _s14_10b import BRAKE, CASES, STOP, T70

from phb.figlib import figure, style
from phb.figlib import physics as ph

HC96 = HC_STOP[HC_MPH.index(70)]
assert HC96 == T70 + HC_BRAKE[HC_MPH.index(70)]
assert HC96 == 96 and [f"{s:.1f}" for s in STOP] == ["70.9", "92.3", "104.2", "145.8"]
ROWS = ["Highway Code", r"dry, rolling, $\mu_s = 1.0$", r"dry, locked, $\mu_k = 0.7$", r"wet, rolling, $\mu_s = 0.6$",
        r"wet, locked, $\mu_k = 0.4$"]
assert [mu for _, mu in CASES] == [1.0, 0.7, 0.6, 0.4]

ALT = ("A bar chart of the stopping distance of a car at 70 mph, one bar under the other. The top bar is marked "
       "Highway Code and has a total of 96 m. The four bars below it are the four cases: dry road with rolling "
       "wheels, coefficient 1.0; dry road with locked wheels, 0.7; wet road with rolling wheels, 0.6; wet road with "
       "locked wheels, 0.4. Each bar has a grey part, the thinking distance, of the same length in each bar, and a "
       "shaded part, the braking distance. The totals of the four cases are written at the ends: 70.9, 92.3, 104.2 "
       "and 145.8 m. A key at the top names the thinking distance and the braking distance. An axis under the bars "
       "gives the distance x from 0 to 150 m.")

H = 0.56


def row_y(i):
    return 4.35 - 0.95 * i


@figure("s14-10-braking", size=(4.7, 2.6), aspect="auto", alt=ALT)
def braking(c):
    f = ph.Frame(c, (0, 165), (0.25, 6.3))
    f.axes("x", "", "m", "", xticks=range(0, 151, 25), yticks=[], over=(3, 0), grid=False)
    brakes = [float(HC_BRAKE[HC_MPH.index(70)])] + BRAKE
    stops = [float(HC96)] + STOP
    for i, (words, b, s) in enumerate(zip(ROWS, brakes, stops)):
        y = row_y(i)
        c.polygon([f(0, y), f(T70, y), f(T70, y + H), f(0, y + H)], color="ink", width=style.CTRL, fill="muted!55")
        c.polygon([f(T70, y), f(s, y), f(s, y + H), f(T70, y + H)], color="ink", width=style.CTRL, fill="accent!60")
        c.text(f(0, y + H / 2), words, pos="left", gap=4)
        total = f"{s:.0f}" if i == 0 else f"{s:.1f}"
        c.label(f(s, y + H / 2), rf"{total}\,\mathrm{{m}}", pos="right", gap=3)
    for k, (fill, words) in enumerate((("muted!55", "thinking distance"), ("accent!60", "braking distance"))):
        x, y = 92 * k, 5.55
        c.polygon([f(x, y), f(x + 5, y), f(x + 5, y + 0.35), f(x, y + 0.35)], color="ink", width=style.CTRL,
                  fill=fill)
        c.text(f(x + 5, y + 0.175), words, pos="right", gap=4)
