"""A1, Chapter 12, fig:bbg-scale-factor. The scale factor a(t) of four models of the universe, each with a = 1 today
and the same Hubble constant today, H0 = 67.4 km/s/Mpc (planck2020), against the time since the Big Bang.

Each curve is the Friedmann equation integrated (figs/A1/_a1_12b.py): t(a) = (1/H0) integral da / (a E(a)).
- Matter and dark energy, the model of Planck 2018 results VI (planck2020): Omega_m = 0.315, Omega_Lambda = 0.685,
  Omega_r = 9.1e-5. Age 13.79 Gyr. It speeds up later, and leaves the frame (a = 2.5) at 29 Gyr.
- Matter only (Einstein-de Sitter, Omega_m = 1): a = (t / t0)^(2/3), age t0 = 2 / (3 H0) = 9.67 Gyr.
- Empty (Omega = 0): a = H0 t, age 1/H0 = 14.51 Gyr.
- Closed, matter only with Omega_m = 2: a cycloid, a = 1 - cos(theta), H0 t = theta - sin(theta). Age
  (pi/2 - 1)/H0 = 8.28 Gyr; it stops growing at a = 2 at pi/H0 = 45.6 Gyr and falls back to a = 0 at 2 pi/H0 =
  91.2 Gyr, past the right edge.
The program checks the integrals against these formulas.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_04 import legend
from _a1_12b import CLOSED, EMPTY, MATTER, PLANCK, T_HUBBLE, age, history

T_END, A_TOP = 50.0, 2.5
MODELS = [(PLANCK, "series1", "solid", "matter and dark energy"),
          (MATTER, "series2", "dashed", "matter only"),
          (EMPTY, "series3", "dotted", "empty"),
          (CLOSED, "series4", "dash dot", r"closed, $\Omega_\mathrm{m} = 2$")]
AGES = [age(m) for m, *_ in MODELS]


def inside(model):
    """The curve (t, a) of a model, cut where it leaves the top of the frame."""
    t, a = history(model, T_END, n=600)
    if a.max() > A_TOP:
        k = int(np.argmax(a > A_TOP))
        tk = t[k - 1] + (A_TOP - a[k - 1]) * (t[k] - t[k - 1]) / (a[k] - a[k - 1])
        t, a = np.append(t[:k], tk), np.append(a[:k], A_TOP)
    return t, a


CURVES = [inside(m) for m, *_ in MODELS]
T_TOP = history(CLOSED, 200, n=600)[0][np.argmax(history(CLOSED, 200, n=600)[1])]

assert [round(x, 2) for x in AGES] == [13.79, 9.67, 14.51, 8.28]
assert abs(AGES[1] - 2 / 3 * T_HUBBLE) < 1e-6 and abs(AGES[2] - T_HUBBLE) < 1e-6
assert abs(AGES[3] - (math.pi / 2 - 1) * T_HUBBLE) < 1e-6 and abs(T_TOP - math.pi * T_HUBBLE) < 0.01
tm, am = CURVES[1]
assert np.allclose(am[1:-1], (tm[1:-1] / AGES[1]) ** (2 / 3), rtol=1e-6)
tc, ac = history(CLOSED, 200, n=600)
th = np.arccos(1 - ac[: len(ac) // 2])
assert np.allclose(tc[: len(ac) // 2], T_HUBBLE * (th - np.sin(th)), atol=1e-6)
assert abs(tc[-1] - 2 * math.pi * T_HUBBLE) < 0.01
assert round(CURVES[0][0][-1]) == 29 and abs(ac.max() - 2) < 1e-9

ALT = ("A graph of the scale factor a, from 0 to 2.5, against the time since the Big Bang, from 0 to 50 billion "
       "years, for four models that all have a = 1 today. A dot on each curve marks today. The model of the "
       "Planck satellite, with matter and dark energy, reaches a = 1 at 13.8 billion years and then curves upward "
       "ever faster. The model with matter only reaches a = 1 at 9.7 billion years and bends over. The empty model "
       "is a straight line through a = 1 at 14.5 billion years. The closed model with twice the matter reaches "
       "a = 1 at 8.3 billion years, stops growing at a = 2 at 46 billion years and starts to fall back.")


@figure("a1-12-scale-factor", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def scale_factor(c):
    f = ph.Frame(c, (0, T_END), (0, A_TOP), box=(0, 0, 4.0, 2.4))
    f.axes("t", "a", "Gyr", "", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 0.5, 1, 1.5, 2, 2.5],
           over=(0.2, 0.15))
    for (model, col, dash, _), (t, a), t0 in zip(MODELS, CURVES, AGES):
        f.curve((t, a), color=col, dash=dash, width=style.CURVE)
        c.point(f(t0, 1.0), color=col, r=2.0)
    c.path([f(AGES[0], 0), f(AGES[0], 1)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(AGES[0], 0.12), "today", pos="right", gap=2, color="muted")
    c.text(f(T_TOP, 2.0), "turns back at 46 Gyr", pos="above", gap=3, color="series4")
    legend(c, f(27, 0.95), [(name, col, dash, style.CURVE) for _, col, dash, name in MODELS], step=0.2,
           length=0.35)
