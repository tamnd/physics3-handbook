"""E2, Chapter 7, fig:nse-lab-spectra. Three spectra of the simulated sample record of lab:nse-johnson-kb
(_e2_07.lab_spectrum, the same seeds as the table: the wire 101, 100 kohm 104 and 1 Mohm 107, here to 20 kHz), as
the root of the density in nV/sqrt Hz, from 20 Hz to 20 kHz on log scales. The bins of 1 Hz are averaged in 30
groups a decade, equal in width on the log scale, leaving out the bins within 3 Hz of a multiple of 50 Hz. The lines
of hum of the wire at 50 to 350 Hz are drawn as sticks from the curve to the bin that holds them. The wire rises
below about 100 Hz with the 1/f noise of the chip; 1 Mohm falls to half its excess near 9.4 kHz, the corner of
1 Mohm with the true 17 pF. The strip is the band of the analysis, 400 Hz to 1.6 kHz.
"""

import math

from _e2_02 import log_ticks
from _e2_07lab import C_TRUE, HI_LAB, LO_LAB, T_ROOM_TRUE, lab_spectrum

from phb.figlib import FILL, FULL, figure, style, tint
from phb.figlib import physics as ph

FMAX = 20000
LG0, LG1 = math.log10(20), math.log10(FMAX)
RUNS = [("wire", 0.0, 101), ("100k", 99.7e3, 104), ("1M", 996.2e3, 107)]
SPEC = {name: lab_spectrum(r, T_ROOM_TRUE, seed, fmax=FMAX) for name, r, seed in RUNS}


def quiet(f: int) -> bool:
    return min(f % 50, 50 - f % 50) > 3


def groups(s: list[float]) -> list[tuple[float, float]]:
    """(log10 f, log10 sqrt(S) in nV) for the groups of 30 a decade from 20 Hz to FMAX."""
    out = []
    n = round((LG1 - LG0) * 30)
    for j in range(n):
        lo, hi = 10 ** (LG0 + j / 30), 10 ** (LG0 + (j + 1) / 30)
        fs = [f for f in range(math.ceil(lo), math.floor(hi) + 1) if f < hi and quiet(f) and f <= FMAX]
        if fs:
            m = sum(s[f - 1] for f in fs) / len(fs)
            out.append((sum(math.log10(f) for f in fs) / len(fs), math.log10(math.sqrt(m) / 1e-9)))
    return out


CURVES = {name: groups(s) for name, s in SPEC.items()}
STICKS = [(n * 50, math.log10(math.sqrt(SPEC["wire"][n * 50 - 1]) / 1e-9)) for n in range(1, 8)]
CORNER = 1 / (2 * math.pi * 996.2e3 * C_TRUE)
assert abs(CORNER - 9.40e3) < 0.02e3
assert abs(STICKS[0][1] - math.log10(43)) < 0.05 and all(lg > 1.0 for _, lg in STICKS)


def at(name: str, lg: float) -> float:
    pts = CURVES[name]
    return min(pts, key=lambda p: abs(p[0] - lg))[1]


assert abs(at("wire", 3.5) - math.log10(9.37)) < 0.03          # the floor, 9.37 nV/sqrt Hz
assert abs(at("1M", 3.0) - math.log10(128)) < 0.03 and at("wire", LG0) > math.log10(15)
NAMES = {2: r"100\ \mathrm{Hz}", 3: r"1\ \mathrm{kHz}", 4: r"10\ \mathrm{kHz}"}
Y0, Y1 = 0.7, 2.4

ALT = ("A graph of three noise spectra, in nanovolts per root hertz on a logarithmic scale from 5 to 250, against "
       "the frequency from 20 hertz to 20 kilohertz, also logarithmic. The lowest, the wire, is flat at about 9 "
       "above 1 kilohertz and rises to about 20 at 20 hertz; seven thin spikes stand above it at 50 to 350 hertz, "
       "the tallest about 43 at 50 hertz. The middle curve, 100 kilohms, is flat near 42. The top curve, 1 megohm, "
       "is flat near 128 up to a few kilohertz and falls above about 9 kilohertz to near 55 at 20 kilohertz. A "
       "shaded strip from 400 hertz to 1.6 kilohertz marks the band of the analysis.")


@figure("e2-07-lab-spectra", size=(FULL, 2.3), alt=ALT)
def lab_spectra(c):
    f = ph.Frame(c, (LG0, LG1), (Y0, Y1), box=(0, 0, 3.9, 1.85))
    lo, hi = math.log10(LO_LAB), math.log10(HI_LAB)
    c.path([f(lo, Y0), f(hi, Y0), f(hi, Y1), f(lo, Y1)], color=None, closed=True, fill=tint("accent", 0.85),
           layer=FILL)
    f.axes("f", r"\sqrt{S_V}", "", r"nV/\sqrt{Hz}", xticks=[], yticks=[1, math.log10(30), 2],
           yticklabels=["10", "30", "100"], grid=False)
    log_ticks(c, f, 2, 4, Y0, NAMES)
    for fr in (20, 30, 40, 50, 60, 70, 80, 90, 20000):
        c.tick(f(math.log10(fr), Y0), (0, 1), length=1.6)
    for fr, lg in STICKS:
        c.segment(f(math.log10(fr), at("wire", math.log10(fr))), f(math.log10(fr), lg), color="muted",
                  width=style.CTRL)
    for name, col in (("wire", "ink"), ("100k", "ink"), ("1M", "accent")):
        pts = CURVES[name]
        c.path([f(x, y) for x, y in pts], color=col, width=style.CURVE if col == "accent" else style.CTRL)
    c.label(f(LG1, at("wire", LG1)), r"\mathrm{wire}", pos="right", size="footnotesize")
    c.label(f(LG1, at("100k", LG1)), r"100\ \mathrm{k}\Omega", pos="right", size="footnotesize")
    c.label(f(LG1, at("1M", LG1)), r"1\ \mathrm{M}\Omega", pos="right", size="footnotesize", color="accent")
    c.text(f((lo + hi) / 2, Y1 - 0.1), "band", pos="center", size="footnotesize")
    c.text(f(math.log10(150), 1.75), "hum", pos="center", size="footnotesize", color="muted")
