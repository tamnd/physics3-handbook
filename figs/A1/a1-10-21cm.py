"""A1, Chapter 10, fig:mwy-21cm. The 21 cm line of hydrogen: (a) the flip of the spin of the electron that sends out
the photon, (b) a model of the spectrum of the line toward the galactic longitude l = 30 degrees.

(a) is a sketch, not to scale: the proton and the electron of an atom of hydrogen in its lowest state, first with their
spins the same way, then opposite. The difference of energy is h nu with nu = 1420.405751766 MHz (gould1994), that is
5.87e-6 eV, and the photon has the wavelength c / nu = 21.1 cm.

(b) is a model, not a measured spectrum. The line of sight toward l = 30 degrees crosses the disk of the arms of
fig:mwy-orbit (_a1_10.ARMS). The gas has a density of 0.25 between the arms and 1 more at the middle of an arm, falling
off as exp(-(d / 0.3 kpc)^2) with the distance d across the arm, out to R = 16 kpc. The gas at the distance s from the
Sun has the radial velocity of eq:mwy-radial-velocity for a flat rotation curve, v_r = R0 sin l (V0 / R - V0 / R0),
with R0 = 8.2 kpc and V0 = 230 km/s, and each bit of it gives a line of width (sigma) 6 km/s. The sum over s
(steps of 5 pc out to 22 kpc)
is the spectrum, scaled to its highest point. It has five peaks. The one at -32 km/s is the arm at R = 10.9 kpc,
beyond the orbit of the Sun; the one at 1 km/s is the gas near the Sun and the arm at 8.0 kpc; the highest, at
36 km/s, holds two arms at 6.7 kpc (near side) and 6.0 kpc (far side), whose velocities are close; the one at 84 km/s
is the arm that starts at 4.6 kpc, which the line of sight runs along; the last, at 110 km/s, is the gas near the
tangent point, where a long stretch of the line of sight has nearly the same velocity. The line ends at the terminal
velocity v_t = V0 (1 - sin l) = 115 km/s, the velocity of the tangent point (R = 4.1 kpc).
"""

import math

import numpy as np

from _a1_10 import R0, V0, arm_distance, not_to_scale
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L = math.radians(30)
S = np.linspace(0.0, 22.0, 4401)
XS, YS = -S * math.sin(L), -R0 + S * math.cos(L)
RS = np.hypot(XS, YS)
GAS = np.array([0.25 + (math.exp(-(arm_distance(x, y) / 0.3) ** 2) if math.isfinite(arm_distance(x, y)) else 0.0)
                for x, y in zip(XS, YS)]) * (RS <= 16.0)
VR = R0 * math.sin(L) * (V0 / RS - V0 / R0)
VS = np.linspace(-60.0, 140.0, 401)
SIG = 6.0
T = np.array([np.sum(GAS * np.exp(-0.5 * ((v - VR) / SIG) ** 2)) for v in VS])
T = T / T.max()
VT = V0 * (1 - math.sin(L))
assert abs(VT - 115.0) < 1e-9 and abs(VR.max() - VT) < 0.01 and abs(RS.min() - 4.1) < 0.01


def peaks() -> list[float]:
    """The velocities of the local maxima of the spectrum higher than 0.2."""
    return [float(VS[i]) for i in range(1, len(VS) - 1) if T[i] > T[i - 1] and T[i] >= T[i + 1] and T[i] > 0.2]


PEAKS = peaks()
assert [round(v) for v in PEAKS] == [-32, 1, 36, 84, 110], PEAKS
E_EV = 6.62607015e-34 * 1420.405751766e6 / 1.602176634e-19
assert abs(E_EV - 5.87e-6) < 0.005e-6 and abs(299792458 / 1420.405751766e6 - 0.2110) < 0.0001

ALT = ("Two panels. Left, a sketch: an atom of hydrogen drawn as a large proton and a small electron, each with an "
       "arrow for its spin. At the top both arrows point up, marked higher energy; below, the electron arrow points "
       "down, marked lower energy. An arrow leads from the top state to the bottom one, and a wavy photon of "
       "wavelength 21 centimetres leaves to the right. Right, a model spectrum toward galactic longitude 30 degrees: "
       "the brightness against the radial velocity from minus 60 to 140 kilometres per second. It has five peaks, "
       "near minus 32, 0, 36, 84 and 110 kilometres per second, from the spiral arms on the line of sight and from "
       "the tangent point, and it drops to nothing near a dashed line at 115 kilometres per second, marked v t.")

BOX = (3.0, 0.0, 5.5, 2.0)


def spin(c, p, up: bool, r: float, colour: str = "ink") -> None:
    """A particle at p of radius r with the arrow of its spin, up or down."""
    c.circle(p, r, fill="white", color=colour, width=style.CONSTR)
    h = 0.30 if up else -0.30
    c.arrow((p[0], p[1] - h), (p[0], p[1] + h), color=colour)


@figure("a1-10-21cm", size=(FULL, 2.4), alt=ALT)
def hi21cm(c):
    # (a) the flip
    for y, up, words in ((1.6, True, "higher energy"), (0.35, False, "lower energy")):
        spin(c, (0.3, y), True, 0.2)
        spin(c, (0.95, y), up, 0.1)
        c.text((0.62, y - 0.42), words, pos="below", gap=1, size="small")
    c.text((0.3, 1.6 + 0.32), "p", pos="above", gap=1, size="small")
    c.text((0.95, 1.6 + 0.32), "e", pos="above", gap=1, size="small")
    c.arrow((1.35, 1.45), (1.35, 0.55), color="ink")
    t = np.linspace(0, 1, 120)
    wave = np.stack([1.55 + 0.85 * t, 1.0 + 0.07 * np.sin(2 * math.pi * 4.5 * t)], axis=1)
    c.path(wave, color="accent", width=style.VECTOR, arrow="->")
    c.text((1.98, 1.1), "21 cm", pos="above", gap=2, color="accent")
    c.text((-0.2, 2.25), "(a)", pos="right")
    not_to_scale(c, (1.2, -0.45), "center")
    # (b) the model spectrum
    f = ph.Frame(c, (-60, 140), (0, 1.1), box=BOX)
    f.axes("v_r", "T", r"\mathrm{km/s}", "", xticks=[-50, 0, 50, 100], yticks=[0, 0.5, 1.0],
           yticklabels=["0", "", ""], over=(0.15, 0.1))
    f.curve((VS, T), color="ink", width=style.CURVE)
    c.path([f(VT, 0), f(VT, 0.75)], color="accent", width=style.CURVE, dash="dashed")
    c.label(f(VT, 0.75), r"v_\mathrm{t}", pos="above", gap=2, color="accent")
    c.text((BOX[0] - 0.4, 2.25), "(b)", pos="right")
    c.text(f(40, 1.1), "model, toward l = 30 degrees", pos="above", gap=6, size="small")
