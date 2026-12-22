"""Q1, Chapter 4, fig:pho-wave-energy. The energy that one atom of a potassium surface would collect from a wave
in the time t, if the wave shared its energy equally among the atoms: E = I a t, with the area a = n^(-2/3) per
atom (density 862 kg/m^3, molar mass 39.10 g/mol), for four intensities. The electron could leave at the work
function, 2.30 eV. The strip below 3 ns is the upper limit of the delay that Lawrence and Beams (1928) found."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_04 import E, WF  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

N = 862 / 39.10e-3 * 6.02214076e23
A = N ** (-2 / 3)
assert f"{N:.3e}" == "1.328e+28" and f"{A:.2e}" == "1.78e-19"
T_UP = {i: WF["K"] * E / (i * A) for i in (1e3, 1.0, 1e-3, 1e-6)}
assert [f"{t:.2e}" for t in T_UP.values()] == ["2.07e-03", "2.07e+00", "2.07e+03", "2.07e+06"]
assert f"{T_UP[1e-6] / 86400:.0f}" == "24"
X0, X1, Y0, Y1 = -10, 8, -10, 2


def logk(i: float, x: float) -> float:
    """log10 of the energy (eV) collected in the time 10^x s at the intensity i."""
    return math.log10(i * A / E) + x


ALT = ("A plot on logarithmic scales of the energy collected by one atom, from 10 to the minus 10 to 10 to the 2 "
       "electronvolts, against the time from 10 to the minus 10 to 10 to the 8 seconds. Four parallel straight "
       "lines rise to the right, labelled with the intensities 1000, 1, 0.001 and 0.000001 watts per square "
       "metre, from left to right. A horizontal dashed line at 2.30 electronvolts is labelled phi. The lines "
       "cross it at 0.002 seconds, 2 seconds, 2000 seconds and 2 million seconds, about 24 days, marked by dots. "
       "A narrow shaded strip at the left edge covers the times below 3 nanoseconds, and all four lines are far "
       "below the dashed line inside it.")


@figure("q1-04-wave-energy", size=(FULL, 2.8), alt=ALT)
def wave_energy(c):
    g = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0, 0, 7.6, 3.6))
    ticks = [-9, -6, -3, 0, 3, 6]
    g.axes("t", "E", "s", "eV", xticks=ticks, yticks=[-9, -6, -3, 0],
           xticklabels=[rf"10^{{{t}}}" for t in ticks], yticklabels=[rf"10^{{{t}}}" for t in (-9, -6, -3, 0)])
    xs = math.log10(3e-9)
    c.region([g(X0, Y0), g(xs, Y0), g(xs, Y1), g(X0, Y1)], color="muted", k=0.8)
    yphi = math.log10(WF["K"])
    c.segment(g(X0, yphi), g(X1, yphi), color="ink", width=style.CTRL, dash="dashed")
    c.label(g(X1, yphi), r"\phi", pos="right")
    names = {1e3: r"10^{3}", 1.0: r"1", 1e-3: r"10^{-3}", 1e-6: r"10^{-6}"}
    for k, (i, t) in enumerate(T_UP.items()):
        xa = max(X0, Y0 - math.log10(i * A / E))
        xb = min(X1, Y1 - math.log10(i * A / E))
        g.curve(lambda x, i=i: logk(i, x), xa, xb, color=f"series{k + 1}", width=style.VECTOR, n=2)
        g.point(math.log10(t), yphi, color=f"series{k + 1}", r=2.0)
        yl = -4.5
        c.label(g(yl - math.log10(i * A / E), yl), names[i], pos="right", size="footnotesize",
                color=f"series{k + 1}")
    c.text(g(3.6, -9.2), r"intensity in $\mathrm{W/m^2}$", pos="right", size="footnotesize")
