"""Q1, Chapter 2, fig:fst-opening. The time-of-flight tube of Bertozzi (1964), to scale along its length, with the
place of an electron of 15 MeV after 2.0e-8 s by Newton and by the measurement.

By Newton, v = c sqrt(2K/(m c^2)) = 7.66 c, so the electron is 46 m from the pickup, far past the end of the 8.4 m
tube. By the measurement (data/Q1/bertozzi1964), v = 3.00e8 m/s, so it is at 6.0 m. The program checks these numbers.
"""

import math

from _q1_02 import C, L_PATH, MEC2, beta_newton, runs

from phb.figlib import FULL, figure, style

T = 2.0e-8
K15 = runs()[-1]
X_NEWTON = beta_newton(15.0 / MEC2) * C * T
X_MEASURED = K15["v"] * T
assert K15["K"] == 15.0
assert f"{beta_newton(15.0 / MEC2):.2f}" == "7.66" and f"{X_NEWTON:.0f}" == "46" and f"{X_MEASURED:.1f}" == "6.0"

ALT = ("A side view of the flight path of an electron experiment of 1964, drawn to scale along its length. On the "
       "left an accelerator sends a short burst of electrons to the right. The burst passes a first pickup, flies "
       "8.4 m along an empty tube and stops in an aluminium disc at the right end. Cables from the pickup and from "
       "the disc go to an oscilloscope, whose screen shows two pulses a short time apart. Below the tube, two marks"
       " show where an electron of 15 MeV would be after 2.0e-8 s according to Newton and according to the "
       "measurement: the Newton mark is far past the end of the tube, and the measured mark is near 6 m.")

YT = 1.3                       # the axis of the tube
R = 0.14                       # the half height of the tube in the drawing


@figure("q1-02-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    # the accelerator
    c.polygon([(-2.2, YT - 0.4), (-0.3, YT - 0.4), (-0.3, YT + 0.4), (-2.2, YT + 0.4)], color="ink",
              fill="#E5E7EB", width=style.VECTOR)
    c.text((-1.25, YT), "accelerator", pos="center", size="footnotesize")
    # the tube
    c.polygon([(-0.3, YT - R), (L_PATH, YT - R), (L_PATH, YT + R), (-0.3, YT + R)], color="ink", fill="#F3F4F6",
              width=style.VECTOR)
    # the burst
    for dx in (0.15, 0.25, 0.35):
        c.point((dx - 0.1, YT), color="series1", r=1.4)
    c.arrow((0.5, YT), (1.2, YT), color="series1", width=style.VECTOR)
    # the pickup
    c.polygon([(-0.05, YT - R - 0.1), (0.05, YT - R - 0.1), (0.05, YT + R + 0.1), (-0.05, YT + R + 0.1)],
              color="ink", fill="ink", width=style.CTRL)
    c.text((0.0, YT - R - 0.12), "pickup", pos="below", size="footnotesize")
    # the disc
    c.polygon([(L_PATH, YT - R - 0.15), (L_PATH + 0.14, YT - R - 0.15), (L_PATH + 0.14, YT + R + 0.15),
               (L_PATH, YT + R + 0.15)], color="ink", fill="#9CA3AF", width=style.CTRL)
    c.text((L_PATH + 0.2, YT), "aluminium disc", pos="right", size="footnotesize")
    # the oscilloscope and its cables
    ox0, ox1, oy0, oy1 = 3.3, 5.3, 2.05, 3.05
    c.polygon([(ox0, oy0), (ox1, oy0), (ox1, oy1), (ox0, oy1)], color="ink", fill="#E5E7EB", width=style.VECTOR)
    c.polygon([(ox0 + 0.12, oy0 + 0.12), (ox1 - 0.12, oy0 + 0.12), (ox1 - 0.12, oy1 - 0.12),
               (ox0 + 0.12, oy1 - 0.12)], color="ink", fill="#ECFDF5", width=style.CTRL)
    base = oy0 + 0.3
    trace = [(ox0 + 0.2, base)]
    for xc in (ox0 + 0.7, ox0 + 1.35):
        trace += [(xc - 0.05, base), (xc, base + 0.45), (xc + 0.05, base)]
    trace.append((ox1 - 0.2, base))
    c.path(trace, color="series1", width=style.VECTOR)
    c.text(((ox0 + ox1) / 2, oy1), "oscilloscope", pos="above", size="footnotesize")
    c.path([(0.0, YT + R + 0.1), (0.0, 2.55), (ox0, 2.55)], color="muted", width=style.CTRL)
    c.path([(L_PATH + 0.07, YT + R + 0.15), (L_PATH + 0.07, 2.55), (ox1, 2.55)], color="muted", width=style.CTRL)
    # the scale of length and the two marks
    ys = 0.35
    c.path([(0, ys), (L_PATH + 1.6, ys)], color="ink", width=style.AXIS, arrow="->")
    for m in range(0, 9, 2):
        c.tick((m, ys), (0, 1))
        c.label((m, ys), rf"{m}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((L_PATH + 1.6, ys), r"x\;(\mathrm{m})", pos="right", gap=3)
    c.segment((L_PATH, ys + 0.12), (L_PATH, ys - 0.12), color="ink", width=style.CTRL)
    c.label((L_PATH, ys + 0.1), r"8.4", pos="above", size="footnotesize")
    c.point((X_MEASURED, ys), color="series5", r=3.0)
    c.text((X_MEASURED, ys + 0.1), "measured", pos="above", size="footnotesize", color="series5")
    c.arrow((L_PATH + 0.4, ys - 0.45), (L_PATH + 1.6, ys - 0.45), color="muted", width=style.VECTOR)
    c.text((L_PATH + 0.35, ys - 0.45), "Newton: 46 m", pos="left", size="footnotesize", color="muted")
    c.label((-0.25, ys), r"t = 2.0 \times 10^{-8}\ \mathrm{s}", pos="left", size="footnotesize")
