"""B1, Chapter 4, fig:bdy-exr-lab-cal, exr:bdy-lab-height. The calibration of the step lab (lab:bdy-step-test) for
the model person of 70 kg: metabolic power against heart rate, a straight line through rest (68 per minute,
1.0 MET, 81.3 W) and the brisk walk (112 per minute, 4.8 MET, 390.4 W), from eq:bdy-met. Hollow dots: stepping on a
step of 0.25 m (124 per minute, 474.7 W) and of 0.20 m (114 per minute, 404.5 W). All heart rates are simulated."""

from phb.figlib import figure
from phb.figlib import physics as ph

M = 70.0
REST, WALK = (68, 1.162 * 1.0 * M), (112, 1.162 * 4.8 * M)
SLOPE = (WALK[1] - REST[1]) / (WALK[0] - REST[0])
STEPS = [(124, "0.25 m"), (114, "0.20 m")]
assert round(REST[1], 1) == 81.3 and round(WALK[1], 1) == 390.4 and round(SLOPE, 3) == 7.025
assert round(REST[1] + SLOPE * 56, 1) == 474.7 and round(SLOPE * 46) == 323


def power(f):
    return REST[1] + SLOPE * (f - REST[0])


ALT = ("A graph of the metabolic power in watts, from 0 to 500, against the heart rate per minute, from 60 to 130. "
       "A straight line rises through two solid dots: rest at 68 per minute and 81 watts, and walk at 112 per "
       "minute and 390 watts. Two hollow dots on the line, beyond the walk, are labelled 0.20 metre at 114 per "
       "minute and 404 watts, and 0.25 metre at 124 per minute and 475 watts.")


@figure("b1-04-exr-lab-cal", size=(4.0, 2.6), aspect="auto", alt=ALT)
def lab_cal(c):
    ph.plot_frame(c, 60, 132, 0, 520, x="f_\\mathrm{H}", xunit="1/min", y=r"P_\mathrm{m}", yunit="W",
                  xticks=[60, 80, 100, 120], yticks=[0, 100, 200, 300, 400, 500])
    c.curve([(62, power(62)), (128, power(128))], color="accent")
    c.point(REST, r"\text{rest}", pos="above left", color="ink", r=2.0)
    c.point(WALK, r"\text{walk}", pos="above left", color="ink", r=2.0)
    for f, lab in STEPS:
        c.point((f, power(f)), rf"{lab[:4]}\ \mathrm{{m}}", pos="below right", color="ink", hollow=True, r=2.2)
