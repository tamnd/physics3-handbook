"""Q1, Chapter 2, fig:fst-energy-scales. The scales of energy of the volume on one log axis of energy, from 0.01 eV
to 10 TeV, with marks at the powers of 1000.

Above the axis: k_B T at 300 K (0.026 eV), visible light (1.65 to 3.26 eV, 750 to 380 nm), the binding of hydrogen
(13.6 eV), X-rays (10 to 100 keV), a nuclear gamma ray (1 MeV), the binding energy of a nucleon (8 MeV) and the
protons of the Large Hadron Collider (6.8 TeV). Below: the rest energies of the electron and the proton. The labels
above stand at heights that fall from left to right, so that no leader line crosses a label. The program checks the
numbers of the alt text.
"""

import math

from _q1_02 import MEC2, MPC2

from phb.figlib import FULL, figure, style

K_B = 1.380649e-23
E = 1.602176634e-19
HC_EV_NM = 6.62607015e-34 * 299792458.0 / E * 1e9
KT = K_B * 300 / E
VIS = (HC_EV_NM / 750, HC_EV_NM / 380)
assert f"{KT:.3f}" == "0.026" and f"{VIS[0]:.2f}" == "1.65" and f"{VIS[1]:.2f}" == "3.26"
assert f"{MEC2:.3f}" == "0.511" and f"{MPC2:.0f}" == "938"

U = 0.62                                   # drawing units per decade
H = 0.36                                   # the step of the heights of the labels

ABOVE = [  # (energy in eV, label, level, anchor)
    (KT, "thermal at 300 K: 0.026 eV", 6, "right"),
    (math.sqrt(VIS[0] * VIS[1]), "visible light: 1.65 to 3.26 eV", 5, "right"),
    (13.6, "hydrogen bound: 13.6 eV", 4, "right"),
    (10 ** 4.5, "X-rays: 10 to 100 keV", 3, "right"),
    (1e6, "a gamma ray of a nucleus: 1 MeV", 2, "right"),
    (8e6, "the binding of a nucleon: 8 MeV", 1, "right"),
    (6.8e12, "LHC protons: 6.8 TeV", 4, "left"),
]
BELOW = [(MEC2 * 1e6, "electron: 0.511 MeV", "left"), (MPC2 * 1e6, "proton: 938 MeV", "right")]
MARKS = {-2: "0.01 eV", 1: "10 eV", 4: "10 keV", 7: "10 MeV", 10: "10 GeV", 13: "10 TeV"}

ALT = ("A horizontal log axis of energy from 0.01 eV to 10 TeV, with marks at each power of 1000: 0.01 eV, 10 eV, 10"
       " keV, 10 MeV, 10 GeV and 10 TeV. Labels above the axis: thermal energy at 300 K, 0.026 eV; visible light, a "
       "band from 1.65 to 3.26 eV; hydrogen bound, 13.6 eV; X-rays, a band from 10 to 100 keV; a gamma ray of a "
       "nucleus, 1 MeV; the binding of a nucleon, 8 MeV; the protons of the Large Hadron Collider, 6.8 TeV. Labels "
       "below the axis mark the rest energies of the electron, 0.511 MeV, and of the proton, 938 MeV.")


def x(ev: float) -> float:
    return (math.log10(ev) + 2) * U


@figure("q1-02-energy-scales", size=(FULL, 2.4), alt=ALT)
def scales(c):
    c.path([(x(1e-2) - 0.2, 0), (x(1e13) + 0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    for k in range(-2, 14):
        c.tick((x(10.0 ** k), 0), (0, 1), length=1.8 if k not in MARKS else 3.5)
    for k, lab in MARKS.items():
        c.text((x(10.0 ** k), -0.08), lab, pos="below", size="footnotesize")
    for lo, hi, col in ((VIS[0], VIS[1], "#C9B6E4"), (1e4, 1e5, "#BFD3EE")):
        c.polygon([(x(lo), -0.07), (x(hi), -0.07), (x(hi), 0.07), (x(lo), 0.07)], color="ink",
                  width=style.CTRL, fill=col)
    for ev, lab, lev, side in ABOVE:
        top = 0.1 + lev * H
        c.segment((x(ev), 0.08), (x(ev), top), color="muted", width=style.CTRL)
        c.text((x(ev), top), lab, pos="above " + side, size="footnotesize")
    for ev, lab, side in BELOW:
        c.segment((x(ev), -0.08), (x(ev), -0.62), color="accent", width=style.CTRL)
        c.point((x(ev), 0), color="accent", r=2.2)
        c.text((x(ev), -0.62), lab, pos="below " + side, size="footnotesize", color="accent")
