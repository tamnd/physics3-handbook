"""E3, Chapter 11, exercise figure for the dark ground. A cosine grating and its three dots, with a stop.

(a) The transmission t = 1/2 + (1/2) cos(2 pi x'/d) over three periods, against x'/d from 0 to 3 (the grating of
fig:fop-gratings (a)).

(b) Its dots in the Fourier plane as stems against f_x d, in the style of fig:fop-gratings: the transform of t has
the field 1/2 at f_x = 0 and 1/4 at f_x = +-1/d, so the irradiance, in units of the middle dot, is 1 there and
0.25 at f_x d = +-1 (asserted from the Fourier coefficients of t on 4000 samples a period; no other dot). The
axis says I/I_0, the irradiance. A small black square on the middle stem, marked "stop", is the stop that blocks
the middle dot. The image is not drawn; the exercise asks for it.
"""

import numpy as np

from _e3_11 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

_x = (np.arange(4000) + 0.5) / 4000
_c = np.array([np.mean((0.5 + 0.5 * np.cos(2 * np.pi * _x)) * np.exp(2j * np.pi * m * _x)) for m in range(4)])
DOTS = np.abs(_c) ** 2 / abs(_c[0]) ** 2
assert abs(abs(_c[0]) - 0.5) < 1e-12 and abs(abs(_c[1]) - 0.25) < 1e-12
assert abs(DOTS[1] - 0.25) < 1e-12 and max(DOTS[2:]) < 1e-20

ALT = ("Two panels. (a) The transmission of a grating over three periods, a smooth cosine between 0 and 1, "
       "against x' over d from 0 to 3. (b) Its dots in the Fourier plane as stems against f x times d: a stem of "
       "height 1 at 0 and stems of height 0.25 at minus 1 and 1. A small black square sits on the middle stem, "
       "marked stop.")


@figure("e3-11-exr-dark-ground", size=(W(0.75), 1.75), panels=2, share=False, aspect="auto", alt=ALT)
def exr_dark_ground(a, b):
    fa = ph.Frame(a, (0.0, 3.0), (0.0, 1.2), box=(0.0, 0.0, 2.0, 1.3))
    fa.axes(r"x'/d", "t", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False, over=0.15)
    xs = np.linspace(0.0, 3.0, 601)
    fa.curve((xs, 0.5 + 0.5 * np.cos(2 * np.pi * xs)), color="accent", width=style.CURVE)
    a.caption = "the grating"
    fb = ph.Frame(b, (-1.6, 1.6), (0.0, 1.2), box=(0.0, 0.0, 2.0, 1.3))
    fb.axes(r"f_x d", r"I/I_0", xticks=[-1, 0, 1], yticks=[0, 0.5, 1], grid=False, over=0.15)
    for m in (-1, 0, 1):
        v = float(DOTS[abs(m)])
        b.segment(fb(m, 0.0), fb(m, v), color="accent", width=style.CURVE)
        b.point(fb(m, v), color="accent", r=1.8)
    b.label(fb(1, DOTS[1]), "0.25", pos="above", gap=2.5)
    cx, cy = fb(0.0, 0.62)
    h = 0.13
    b.polygon([(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h)], fill="ink", color=None)
    b.text((cx + h, cy), "stop", pos="right", gap=3)
    b.caption = "the three dots"
