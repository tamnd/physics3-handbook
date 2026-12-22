"""A1, Chapter 5, fig:spc-kirchhoff-cases. Kirchhoff's three kinds of spectra, a sketch not to scale. Top: a hot dense
body gives a continuous spectrum. Middle: a hot thin gas seen against a dark sky gives bright lines. Bottom: a cooler
thin gas in front of a hot dense body gives dark lines in the continuous spectrum, at the same wavelengths. The gas is
hydrogen, and its lines are the four visible Balmer lines of the NIST ASD (data/Q1/nist-h-lines), in air.
"""

import numpy as np

from _a1_05 import h_lines, not_to_scale, sun
from _a1_05 import wl_colour_b as wl_colour

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LINES = [r["obs_wl_nm"] for r in h_lines("Balmer") if r["n_upper"] <= 6]
assert [round(w) for w in LINES] == [656, 486, 434, 410]

X0, X1 = 4.6, 9.8          # the strips, from 380 nm to 700 nm
H = 0.55                   # the height of a strip
ROWS = (4.25, 2.45, 0.65)  # the bottom of each strip

ALT = ("A sketch, not to scale, in three rows, each with a source on the left and its spectrum as a coloured strip "
       "from 380 nm to 700 nm on the right. Top row: a hot dense body, drawn as a sun, gives a continuous strip of "
       "all the colours from violet to red. Middle row: a hot thin gas, a cloud, gives four bright coloured lines on "
       "a pale strip, at 410, 434, 486 and 656 nm. Bottom row: the hot body seen through a cooler cloud of the same "
       "gas gives the continuous strip crossed by four dark lines at the same four wavelengths.")


def cloud(c, p, kind):
    """A cloud of thin gas at p: a tinted ellipse with a few dots of gas in it."""
    t = np.linspace(0, 2 * np.pi, 73)
    pts = np.stack([p[0] + 0.75 * np.cos(t), p[1] + 0.42 * np.sin(t)], axis=1)
    c.region(pts, color="accent" if kind == "hot" else "muted", k=0.8 if kind == "hot" else 0.85, edge="muted",
             width=style.CTRL)
    for dx, dy in ((-0.4, 0.1), (-0.15, -0.2), (0.1, 0.18), (0.35, -0.08), (0.5, 0.17), (-0.05, 0.02)):
        c.point((p[0] + dx, p[1] + dy), r=0.9, color="ink")


def continuous(c, g, y):
    for w in np.arange(380.0, 700.01, 0.5):
        c.segment(g(w, y), g(w, y + H), color=wl_colour(w), width=1.0)


@figure("a1-05-kirchhoff-cases", size=(FULL, 3.0), alt=ALT)
def kirchhoff_cases(c):
    g = ph.Frame(c, (380, 700), (0, 1), box=(X0, 0, X1, 1))
    yc = [y + H / 2 for y in ROWS]
    # top: a hot dense body
    sun(c, (0.9, yc[0]), r=0.32)
    c.text((0.9, yc[0] - 0.55), "hot dense body", pos="below", gap=1)
    c.arrow((1.5, yc[0]), (X0 - 0.2, yc[0]), color="muted", width=style.CTRL)
    continuous(c, g, ROWS[0])
    c.text(g(380, ROWS[0] + H), "continuous spectrum", pos="above right", gap=1.5)
    # middle: a hot thin gas against a dark sky
    cloud(c, (2.2, yc[1]), "hot")
    c.text((2.2, yc[1] - 0.45), "hot thin gas", pos="below", gap=1)
    c.arrow((3.05, yc[1]), (X0 - 0.2, yc[1]), color="muted", width=style.CTRL)
    c.region([g(380, ROWS[1]), g(700, ROWS[1]), g(700, ROWS[1] + H), g(380, ROWS[1] + H)], color="ink", k=0.92)
    for w in LINES:
        c.segment(g(w, ROWS[1]), g(w, ROWS[1] + H), color=wl_colour(w), width=2.2)
    c.text(g(380, ROWS[1] + H), "bright lines", pos="above right", gap=1.5)
    # bottom: the hot body seen through a cooler gas
    sun(c, (0.9, yc[2]), r=0.32)
    cloud(c, (2.6, yc[2]), "cool")
    c.text((0.9, yc[2] - 0.55), "hot body", pos="below", gap=1)
    c.text((2.6, yc[2] - 0.45), "cooler thin gas", pos="below", gap=1)
    c.arrow((1.5, yc[2]), (X0 - 0.2, yc[2]), color="muted", width=style.CTRL)
    continuous(c, g, ROWS[2])
    for w in LINES:
        c.segment(g(w, ROWS[2]), g(w, ROWS[2] + H), color="ink", width=1.8)
    c.text(g(380, ROWS[2] + H), "dark lines", pos="above right", gap=1.5)
    # the wavelength axis under the strips
    y0 = ROWS[2] - 0.12
    c.path([g(380, 0) + (0, y0), g(700, 0) + (0.25, y0)], color="ink", width=style.AXIS, arrow="->")
    for w in (400, 450, 500, 550, 600, 650, 700):
        c.tick(g(w, 0) + (0, y0), (0, 1))
        c.label(g(w, 0) + (0, y0), str(w), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(g(700, 0) + (0.25, y0), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)
    not_to_scale(c, (0.9, 5.3), pos="center")
