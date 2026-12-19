"""M1, Chapter 8, fig:slip-then-roll. A bowling ball sent down a slope with no spin slips, then rolls.

The program sims/M1/slip-roll moves a solid sphere (m = 7 kg, R = 0.11 m, I = 2/5 m R^2) down a slope of 10 degrees,
with mu_k = 0.10 and g = 9.81 m/s^2. It starts with v0 = 3.0 m/s and no spin. While v > omega R, kinetic friction acts
up the slope: v grows at g (sin(theta) - mu_k cos(theta)) = 0.74 m/s^2 and omega R at (5/2) mu_k g cos(theta)
= 2.42 m/s^2. They meet at t* = v0 / (g (3.5 mu_k cos(theta) - sin(theta))) = 1.79 s, at 4.32 m/s. Then the ball rolls
with dv/dt = (5/7) g sin(theta) = 1.22 m/s^2 (it needs mu_s >= (2/7) tan(theta) = 0.050). (a) v and omega R against
t, in the colours of fig:skid-to-roll. (b) The kinetic energy of translation and of rotation, and the energy lost to
friction, mu_k m g cos(theta) times the 2.68 m that the contact point slides: 18.1 J, all of it before t*. The
figure reads sims/M1/slip-roll/out and checks it against the formulas.
"""

import json
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "M1", "slip-roll", "out")

ALT = ("Two graphs against the time from 0 to 3 s, with a dotted line at t* = 1.79 s. Left: the speed v starts at "
       "3 m/s and rises slowly, the line omega R starts at 0 and rises fast; they meet at t*, and after t* they are "
       "one line that rises at a slope between the two. Right: the kinetic energy of translation rises from 31.5 J, "
       "the kinetic energy of rotation rises from zero, and the energy lost to friction rises to 18.1 J at t* and "
       "then stays level.")


@figure("m1-08-slip-then-roll", size=(FULL, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def slip_then_roll(a, b):
    with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
        run = json.load(fh)
    assert run["m"] == 7 and run["r"] == 0.11 and run["theta_deg"] == 10 and run["mu_k"] == 0.1 and run["v0"] == 3
    ts = run["t_star"]
    assert abs(ts - run["exact_t"]) < 1e-9 and round(ts, 2) == 1.79 and round(run["v_star"], 2) == 4.32
    assert round(run["slide"], 2) == 2.68 and round(run["loss"], 1) == 18.1 and run["max_energy"] < 1e-6

    m = ph.read_table(os.path.join(OUT, "motion.csv"))
    t = m["t"]

    # (a) v and omega R
    ph.plot_frame(a, 0, 3, 0, 6, x="t", xunit="s", y="v", yunit="m/s", xticks=[0, 1, 2, 3], yticks=[0, 2, 4, 6])
    a.segment((ts, 0), (ts, 6), color="muted", width=style.CONSTR, dash="dotted")
    a.label((ts, 6), "t^*", pos="above right")
    a.curve(list(zip(t, m["v"], strict=True)), color="series1")
    a.curve(list(zip(t, m["wr"], strict=True)), color="series2", dash="dashed")
    a.label((0.6, 3 + 0.6 * 0.737), "v", pos="above", color="series1")
    a.label((0.9, 0.9 * 2.415), r"\omega R", pos="right", color="series2")
    a.caption = "speed and spin"

    # (b) the energies
    ph.plot_frame(b, 0, 3, 0, 125, x="t", xunit="s", y="E", yunit="J", xticks=[0, 1, 2, 3],
                  yticks=[0, 25, 50, 75, 100, 125])
    b.region([(0, 0), (ts, 0), (ts, 125), (0, 125)], color="muted", k=0.9)
    b.segment((ts, 0), (ts, 125), color="muted", width=style.CONSTR, dash="dotted")
    b.label((ts, 125), "t^*", pos="above right")
    b.curve(list(zip(t, m["kt"], strict=True)), color="series1")
    b.curve(list(zip(t, m["kr"], strict=True)), color="series2", dash="dashed")
    b.curve(list(zip(t, m["loss"], strict=True)), color="ink", dash="dotted")
    b.label((2.5, float(m["kt"][250])), r"K_\mathrm{tr}", pos="above left", color="series1")
    b.label((2.5, float(m["kr"][250])), r"K_\mathrm{rot}", pos="above left", color="series2")
    b.label((2.5, float(m["loss"][250])), "lost to friction", pos="below", math=False, size="footnotesize")
    b.caption = "energies"
