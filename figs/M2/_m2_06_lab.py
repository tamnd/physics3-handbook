"""M2, Chapter 6: the simulated readings of lab:weq-pulse-speed, which the lab figures share.

These are simulated readings, not a measurement. A real run of the lab should replace them (the doubt issue of
the chapter asks for one). They were computed once and rounded as a reader would write them down, and the table of
06-weq-pulse-speed.md prints the same numbers.

The rope has mu = 0.080 kg/m, from the kitchen scale (0.400 kg for 5.00 m). A water bag of mass M from 1 to 5 kg
hangs from the end that goes over the broom handle. The luggage scale at the door reads the tension of the level part
in kilograms; friction at the handle makes it read about 4 percent less than M. F_T = (reading) g, rounded to 0.1 N.
Each speed is GAP over the time between the passes of the crest at A and B: the mean number of frames of five
pulses, rounded to 0.1 frame, divided by FPS. It has a random error of 1.5 percent, and is rounded to 0.1 m/s.
v^2 is the square of the printed speed, rounded to 1 m^2/s^2. The fit of v^2 against F_T (least squares, equal weights) gives the slope 12.61 m/kg and the intercept 0.6 m^2/s^2, so mu = 0.0793 kg/m.
"""

from __future__ import annotations

import numpy as np

from phb.figlib import physics as ph

G = 9.81                    # m/s^2, \const{g} of the book
MU_WEIGHED = 0.400 / 5.00   # kg/m, the rope on the kitchen scale
SIG_V = 0.015               # the random error of each speed, as a fraction
SPAN = 4.0                  # m, from the luggage scale to the broom handle
GAP = 2.00                  # m, between the two marks A and B
FPS = 240                   # frames per second

M = np.array([1.0, 2.0, 3.0, 4.0, 5.0])              # kg, the water bag
READ = np.array([0.96, 1.91, 2.88, 3.86, 4.80])      # kg, the luggage scale
FRAMES = np.array([43.6, 31.0, 25.7, 22.0, 19.6])    # the mean number of frames from A to B
V = np.round(GAP * FPS / FRAMES, 1)                  # m/s
FT = np.round(READ * G, 1)                           # N
V2 = np.round(V ** 2)                                # m^2/s^2
SIG_V2 = 2 * SIG_V * V2                              # m^2/s^2, the error bar of each v^2

FIT = ph.linear_fit(FT, V2)
SLOPE, INTER, S_SLOPE, S_INTER = FIT.slope, FIT.intercept, FIT.slope_err, FIT.intercept_err
RES = V2 - FIT(FT)
MU_FIT = 1 / SLOPE
S_MU = S_SLOPE / SLOPE ** 2
FT_MG = np.array([9.8, 19.6, 29.4, 39.2, 49.1])     # N, the weight Mg of each load, rounded half up
FIT_MG = ph.linear_fit(FT_MG, V2)                   # the fit with F_T = Mg, for the exercise
MU_MG = 1 / FIT_MG.slope

assert all(abs(FT_MG - M * G) <= 0.05 + 1e-9)
assert list(V) == [11.0, 15.5, 18.7, 21.8, 24.5]
assert list(FT) == [9.4, 18.7, 28.3, 37.9, 47.1]
assert list(V2) == [121, 240, 350, 475, 600]
assert abs(SLOPE - 12.61) < 5e-3 and abs(S_SLOPE - 0.21) < 5e-3
assert abs(INTER - 0.6) < 0.05 and abs(S_INTER - 6.5) < 0.05
assert abs(MU_FIT - 0.0793) < 5e-5 and abs(S_MU - 0.0013) < 5e-5
assert abs(MU_MG - 0.0823) < 5e-5 and abs(FIT_MG.slope - 12.15) < 5e-3
assert all(abs(RES) < SIG_V2)
# each printed speed is within about two random errors of sqrt(F_T/mu) for the rope on the scale
assert all(abs(V / np.sqrt(FT / MU_WEIGHED) - 1) < 2 * SIG_V)
