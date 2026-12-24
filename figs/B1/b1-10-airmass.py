"""B1, Chapter 10, fig:col-airmass, Section 2 (the path through the air), ex:col-sunset. The spectrum above the air
from data/B1/solar-g173 (etr, averaged over bins of 5 nm), and the model spectra after one and after forty air
masses, etr exp(-tau m) with tau of eq:col-tau (_b1_10.tau). Logarithmic vertical axis from 1e-4 to 10
W/(m^2 nm); the curve after forty air masses is drawn only where it is above 1e-4."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_10 import SUN, tau

ALT = ("A graph with a logarithmic vertical axis, from ten to the minus four to ten, of the power of sunlight for "
       "each nanometre, against the wavelength from 350 to 1000 nanometres. The dashed curve labelled above the "
       "air runs between about 1 and 2, and falls to about 0.75 at 1000. The curve labelled m = 1 lies just under "
       "it, about a third lower at the violet end. The curve labelled m = 40 starts at the bottom of the graph near "
       "440 nanometres, rises steeply, and levels off above 800 nanometres at a little over half of the curve above "
       "the air.")


def binned(lo=350, hi=1000, step=5):
    out = []
    x = lo
    while x < hi:
        vals = [r[1] for r in SUN if x <= r[0] < x + step]
        out.append((x + step / 2, sum(vals) / len(vals)))
        x += step
    return out


ETR = binned()
assert round(math.exp(-40 * tau(450)), 6) == 0.000133


def lg(v):
    return math.log10(v)


@figure("b1-10-airmass", size=(4.8, 2.8), aspect="auto", alt=ALT)
def airmass(c):
    ph.plot_frame(c, 350, 1020, -4, 1.3, x=r"\lambda", xunit="nm", y=r"E_\lambda", yunit=r"W/(m^2\,nm)",
                  xticks=[400, 500, 600, 700, 800, 900, 1000], yticks=[-4, -3, -2, -1, 0, 1],
                  yticklabels=[r"10^{-4}", r"10^{-3}", r"10^{-2}", r"10^{-1}", "1", "10"], grid=True)
    c.curve([(x, lg(v)) for x, v in ETR], color="ink", width=0.8, dash="dashed")
    c.curve([(x, lg(v * math.exp(-tau(x)))) for x, v in ETR], color="ink", width=1.0)
    c.curve([(x, lg(v * math.exp(-40 * tau(x)))) for x, v in ETR if v * math.exp(-40 * tau(x)) > 1e-4],
            color="accent", width=1.2)
    c.text((380, 0.45), "above the air", pos="above right", halo=True)
    c.label((400, -0.35), "m = 1", pos="below right", halo=True)
    c.label((560, -2.0), "m = 40", pos="right", halo=True)
