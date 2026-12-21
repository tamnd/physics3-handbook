"""E1, Chapter 13, fig:emw-comet. The two tails of a comet, and the ratio beta of the push of sunlight to the pull
of the Sun on a grain.

(a) A sketch, not to scale: a parabolic orbit r = 2q/(1 + cos phi) about the Sun, the comet after perihelion. The
ion tail points straight away from the Sun; the dust tail bends from that direction back along the orbit.
(b) beta = 3 L_sun/(16 pi G M_sun c rho s) (eq:emw-beta) for rho = 1000 kg/m^3, with L_sun = 4 pi au^2 x 1361 W/m^2
(kopp2011). The part below s = 0.5 um, where the grain is smaller than the wavelength of light, is dashed.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

AU = 1.495978707e11
GM = 1.32712440018e20
C = 299792458.0
G = 6.67430e-11
L_SUN = 4 * math.pi * AU ** 2 * 1361.0
RHO = 1000.0
BS = 3 * L_SUN / (16 * math.pi * GM * C * RHO)      # beta times s, in m
assert abs(L_SUN - 3.83e26) < 0.01e26
assert abs(BS - 0.574e-6) < 0.002e-6
assert G > 0


def beta(s_um):
    return BS / (s_um * 1e-6)


Q = 0.8                     # perihelion distance in drawing units


def orbit(phi):
    r = 2 * Q / (1 + math.cos(phi))
    return np.array([r * math.cos(phi), r * math.sin(phi)])


ALT = ("Two panels. In the first, a sketch: the Sun as a disc on the left, a curved orbit drawn dashed around it, and "
       "a comet on the orbit with an arrow along the orbit for its motion. A thin straight line, labelled ion tail, "
       "goes from the comet straight away from the Sun. A broad shaded tail, labelled dust tail, starts in the same "
       "direction and bends back along the orbit. In the second, a graph on log scales of beta against the radius s "
       "of the grain from 0.1 to 100 micrometres: a falling straight line, with beta equal to 0.57 at 1 micrometre "
       "and 0.057 at 10 micrometres, dashed below 0.5 micrometre. A dashed horizontal line marks beta equal to 1.")


@figure("e1-13-comet", size=(FULL, 2.4), panels=2, alt=ALT)
def comet(a, b):
    a.view(-1.2, 3.2, -1.0, 3.0)
    a.circle((0, 0), 0.22, color="ink", width=style.VECTOR)
    a.region([(0.22 * math.cos(t), 0.22 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)], color="ink",
             k=0.75)
    a.text((0, -0.22), "Sun", pos="below", size="small")
    a.curve([orbit(p) for p in np.linspace(-1.6, 1.75, 120)], color="muted", width=style.CONSTR, dash="dashed")
    phi = 0.9
    p = orbit(phi)
    v = orbit(phi + 0.01) - orbit(phi - 0.01)
    v = v / np.linalg.norm(v)
    u = p / np.linalg.norm(p)                                  # away from the Sun
    ion = p + 2.0 * u
    a.segment(p, ion, color="ink", width=style.VECTOR)
    a.text(ion, "ion tail", pos="right", size="small")
    t = np.linspace(0, 1, 40)
    outer = np.array([p + 1.8 * s * u - 1.4 * s ** 2 * v for s in t])
    inner = np.array([p + 1.6 * s * u - 0.5 * s ** 2 * v for s in t])
    a.region(list(outer) + list(inner[::-1]), color="series1", k=0.7)
    a.text(outer[-1], "dust tail", pos="above left", size="small")
    a.arrow(p + 0.08 * v, p + 0.6 * v, color="ink", width=style.CTRL)
    a.point(p, r=2.6)
    a.caption = "two tails"

    b.view(-0.9, 4.3, -0.7, 3.2)
    fr = ph.Frame(b, (-1, 2), (-2.5, 1), box=(0, 0, 3.3, 2.6))
    fr.axes("s\\;(\\mu\\mathrm{m})", "\\beta", "", "", xticks=(-1, 0, 1, 2), yticks=(-2, -1, 0, 1),
            xticklabels=("0.1", "1", "10", "100"), yticklabels=("0.01", "0.1", "1", "10"))
    lb = lambda x: math.log10(beta(10 ** x))  # noqa: E731
    fr.curve(lb, -1, math.log10(0.5), color="series1", dash="dashed")
    fr.curve(lb, math.log10(0.5), 2, color="series1")
    b.segment(fr(-1, 0), fr(2, 0), color="ink", width=style.CTRL, dash="dashed")
    b.text(fr(2, 0), "push = pull", pos="above left", size="small")
    b.caption = "push over pull"
