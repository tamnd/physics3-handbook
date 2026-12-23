"""S14, Chapter 11, fig:drg-lab-fit (sec:drg-cases-lab). The mean terminal speeds of the four stacks of
lab:drg-paper-cases (SIMULATED, MEAN_P of _s14_11b) against their masses 0.50 to 2.00 g, with half the range of the
five drops as error bars. (a) v_t against m, with the dashed line through the origin and the point of one case:
the other points fall below it more and more. (b) v_t^2 against m, from the printed means, with the uncertainty
2 v_t dv: the best line through the origin (accent, slope 1963 m^2/(s^2 kg)) and the steepest and least steep
lines through the origin and all the error bars (dashed, 2029 and 1924). The masses are in grams on the axes.
"""

from _s14_11b import HALF, K, K_HI, K_LO, MASS, MEAN_P, VT2, VT2_U

from phb.figlib import figure, style
from phb.figlib import physics as ph

MG = [m * 1e3 for m in MASS]             # g
assert f"{K:.0f} {K_HI:.0f} {K_LO:.0f}" == "1963 2029 1924"

ALT = ("Two graphs against the mass m in grams, from 0 to 2.2. (a) The terminal speed v t in metres per second, "
       "from 0 to 2.5: four dots with short error bars at 0.5, 1.0, 1.5 and 2.0 g, near 1.0, 1.4, 1.7 and 2.0 m/s. "
       "A dashed straight line from the origin through the first dot passes above the other three, further above "
       "at larger mass. (b) The square of the terminal speed in square metres per square second, from 0 to 4.5: "
       "four dots with error bars near 1.0, 2.0, 3.0 and 3.9. A solid straight line from the origin passes "
       "through all of them. Two dashed lines from the origin open a narrow wedge around it.")


def mass_axis(f, yt, fmt):
    xt = [0, 0.5, 1.0, 1.5, 2.0]
    f.axes("m", "", "g", "", xticks=xt, yticks=yt, xticklabels=["0", "0.5", "1.0", "1.5", "2.0"],
           yticklabels=[fmt.format(y) if y else "0" for y in yt], over=(0.1, 0.06))


@figure("s14-11-lab-fit", size=(5.1, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def lab_fit(a, b):
    f = ph.Frame(a, (0, 2.2), (0, 2.5))
    mass_axis(f, [0, 0.5, 1.0, 1.5, 2.0, 2.5], "{:.1f}")
    a.label(f(0, 2.5) + (0, 0.06), r"v_t\ (\mathrm{m/s})", pos="right", gap=4)
    k1 = MEAN_P[0] / MG[0]
    f.curve(lambda x: k1 * x, 0, 2.2 if k1 * 2.2 <= 2.5 else 2.5 / k1, color="ink", width=style.CTRL,
            dash="dashed")
    f.errorbars(MG, MEAN_P, yerr=HALF, r=1.8, color="accent")

    g = ph.Frame(b, (0, 2.2), (0, 4.5))
    mass_axis(g, [0, 1, 2, 3, 4], "{:.0f}")
    b.label(g(0, 4.5) + (0, 0.06), r"v_t^2\ (\mathrm{m^2/s^2})", pos="right", gap=4)
    for k in (K_HI, K_LO):
        g.curve(lambda x, k=k: k * x * 1e-3, 0, 2.2, color="ink", width=style.CTRL, dash="dashed")
    g.curve(lambda x: K * x * 1e-3, 0, 2.2, color="accent")
    g.errorbars(MG, VT2, yerr=VT2_U, r=1.8, color="accent")
