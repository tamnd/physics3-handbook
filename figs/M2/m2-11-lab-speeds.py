"""M2, Chapter 11, fig:wsp-lab-speeds. The speed u_D from the Doppler shift against the speed u_circ = 2 pi r/T from
the circle, for the three runs of the simulated readings of lab:wsp-doppler-swing (_m2_11f.RUNS), with their
uncertainties: u_D from the scatter of five maxima and five minima and from the temperature, u_circ from 5 cm on the
length and 0.2 s on the time of ten turns. The line is u_D = u_circ."""

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _m2_11f import RUNS

ALT = ("Simulated readings, not a measurement: the speed from the Doppler shift against the speed from the circle, "
       "both from 4 to 8.5 metres per second, for three runs with periods 1.78, 1.46 and 1.19 seconds. The three "
       "points lie on the straight line where the two speeds are equal. Their error bars across are wide, about "
       "0.25 metres per second, and the error bars up and down are too small to see.")


@figure("m2-11-lab-speeds", size=(3.4, 2.7), alt=ALT)
def speeds(c):
    f = ph.Frame(c, (4.0, 8.5), (4.0, 8.5), box=(0, 0, 3.4, 3.4))
    f.axes("u_\\mathrm{circ}", "u_\\mathrm{D}", "m/s", "m/s", xticks=[4, 5, 6, 7, 8], yticks=[4, 5, 6, 7, 8], grid=False)
    f.curve(lambda x: x, 4.0, 8.5, color="muted", width=style.CTRL, dash="dashed")
    for R in RUNS:
        f.errorbars([R["uc"]], [R["ud"]], yerr=[R["dud"]], xerr=[R["duc"]])
        c.label(f(R["uc"], R["ud"]), "T = %.2f\\ \\mathrm{s}" % R["Tm"], pos="right", gap=24)
    for R in RUNS:
        assert abs(R["ud"] - R["uc"]) < 1.5 * R["duc"]
