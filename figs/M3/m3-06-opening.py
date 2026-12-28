"""M3, Chapter 6, fig:sml-opening. (a) A molecule of CO2 in its three kinds of vibration, with the arrows of one
instant: the symmetric stretch (-1, 0, 1), the antisymmetric stretch (1, -2 mO/mC, 1) along the line, and the bend,
the same shape across the line. Each is marked with its measured wave number from data/F3/co2-vibrations. (b) The
emission of a black body at 288 K per unit of wave number, in units of its peak (near 565 cm^-1), from 0 to 2600
cm^-1, with the three wave numbers marked and the band from 600 to 750 cm^-1 shaded (15.6 % of the emission)."""

import numpy as np

import _m3_06 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) Three drawings of a straight molecule O, C, O. In the top one the two oxygen atoms have arrows "
       "pointing outwards, marked 1333 per centimetre. In the middle one the oxygen atoms have short arrows to the "
       "right and the carbon a long arrow to the left, marked 2349 per centimetre. In the bottom one the oxygen atoms "
       "have short arrows down and the carbon a long arrow up, marked 667 per centimetre. (b) A graph of the heat "
       "given off at 288 kelvin against wave number from 0 to 2600 per centimetre. It rises to a peak near 565, "
       "then falls slowly. A shaded band from 600 to 750 lies just to the right of the peak, with the line at 667 "
       "inside it. Lines at 1333 and 2349 lie further out on the falling tail, where the curve is low.")


def wn(nu):
    return rf"{nu:.0f}\,\mathrm{{cm^{{-1}}}}"


@figure("m3-06-opening", size=(FULL, 2.5), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def opening(a, b):
    mode_a = (1.0, -2 * k.MO / k.MC, 1.0)
    k.molecule(a, at=(0, 4.0), shift=(-1, 0, 1))
    a.label((0, 4.0 - k.RAD[1]), wn(k.S_STRETCH), pos="below", gap=4)
    k.molecule(a, at=(0, 2.0), shift=mode_a)
    a.label((0, 2.0 - k.RAD[1]), wn(k.A_STRETCH), pos="below", gap=4)
    k.molecule(a, at=(0, 0.0), shift=tuple(-s for s in mode_a), across=True)
    a.label((0, -k.RAD[1]), wn(k.BEND), pos="below", gap=4)
    a.view(-1.9, 1.9, -0.9, 4.6)
    a.caption = "the three vibrations"
    f = ph.Frame(b, (0, 2600), (0, 1.2), box=(0, 0, 3.4, 2.1))
    f.axes("", "", xticks=[0, 500, 1000, 1500, 2000, 2500], yticks=[], grid=False)
    lo, hi = 600, 750
    xs = np.linspace(lo, hi, 60)
    b.region([f(lo, 0), *f.pts(xs, k.planck(xs)), f(hi, 0)], color="accent")
    f.curve(lambda x: k.planck(x), 1, 2600, color="ink", width=style.CURVE, n=400)
    for nu in (k.BEND, k.S_STRETCH, k.A_STRETCH):
        b.segment(f(nu, 0), f(nu, 1.08), color="accent", width=style.CTRL, dash="dashed")
        b.label(f(nu, 1.08), rf"{nu:.0f}", pos="above", color="accent", gap=2)
    b.text(f(2600, 0) + (0, -0.42), "wave number (cm$^{-1}$)", pos="left")
    b.text(f(0, 1.2), "emission at 288 K", pos="above right", gap=2)
    b.caption = "the heat of the ground"
