"""E1, Chapter 10, fig:far-lab-setup. The lab: the time of fall of a magnet through a copper pipe, from the sound.

(a) A side view, not to scale: the pipe is shortened with a break mark. It stands on a clamp stand a few centimetres
above a ceramic tile; the pen taps the top as the magnet is let go, and the phone on the table records the sound.

(b) A simulated recording, computed, not a measurement: low noise everywhere (seeded, so the drawing does not change), a sharp decaying
burst at t = 0.3 s (the tap) and another at the landing (the click). The time between them is the time of fall of a
magnet at its terminal speed through a copper pipe 1.00 m long: v_t = 5336 (S/s) / (sigma w) with sigma = 4.9e7 S/m
for the copper of a plumbing pipe and w = 1.0 mm gives v_t = 0.109 m/s and T = 1.00 m / v_t = 9.2 s. (The magnet
reaches v_t within a few hundredths of a second, so the time of fall is L / v_t to the printed digits.)
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

# ------------------------------------------------------------------------------------------ (b) the recording
L = 1.00                       # m, the pipe
SIGMA, WALL = 4.9e7, 1.0e-3    # S/m and m, the copper and the wall
VT = 5336 / (SIGMA * WALL)     # m/s
T = L / VT                     # s, the time of fall
T_TAP = 0.3
T_CLICK = T_TAP + T
assert f"{VT:.3f}" == "0.109" and f"{T:.1f}" == "9.2" and T_CLICK < 10

TS = np.linspace(0.0, 10.0, 4001)
NOISE = 0.02 * np.random.default_rng(10).standard_normal(TS.size)


def burst(t, t0, amp, decay=0.05, freq=45.0):
    """A sharp sound that starts at t0 and dies away."""
    u = np.clip(t - t0, 0.0, None)
    return np.where(t >= t0, amp * np.exp(-u / decay) * np.sin(2 * np.pi * freq * u + 1.2), 0.0)


SOUND = NOISE + burst(TS, T_TAP, 0.75) + burst(TS, T_CLICK, 0.6)
assert np.abs(SOUND).max() < 1.0 and np.abs(NOISE).max() < 0.2

# ------------------------------------------------------------------------------------------ (a) the set-up
PR = 0.13                      # the half width of the pipe
P0, P1 = 0.35, 3.3             # its foot and its top
BR0, BR1 = 1.7, 1.85           # the break
SX = 0.95                      # the rod of the clamp stand

ALT = ("Two panels. (a) A copper pipe stands upright in a clamp, a few centimetres above a ceramic tile, with a phone "
       "on the table beside it. A pen taps the top of the pipe as the magnet is let go there; the pipe is 1 m long. "
       "(b) A simulated recording, not a measurement, of sound against time from 0 to 10 seconds, with small noise. A sharp burst marks the tap "
       "at 0.3 seconds, and another marks the click of the landing 9.2 seconds later.")


def zigzag(y, x0, x1):
    """The points of a break mark across the pipe at the height y."""
    xs = np.linspace(x0, x1, 5)
    return [(x, y + (0.04 if i % 2 else -0.04)) for i, x in enumerate(xs)]


@figure("e1-10-lab-setup", size=(FULL, 2.9), panels=2, share=False, ratios=(1.0, 1.6), alt=ALT)
def lab_setup(a, b):
    # the table, the tile and the phone
    a.segment((-1.7, 0.0), (1.6, 0.0), color="ink", width=style.CURVE)
    a.polygon([(-0.45, 0.0), (0.45, 0.0), (0.45, 0.08), (-0.45, 0.08)], fill=tint("muted", 0.75), color="ink",
              width=style.CTRL)
    a.rounded_rect(-1.55, 0.0, -0.85, 0.09, 0.03, fill=tint("ink", 0.25), color="ink", width=style.CTRL)
    # the clamp stand: base, rod, arm and jaws
    a.polygon([(SX - 0.4, 0.0), (SX + 0.4, 0.0), (SX + 0.4, 0.08), (SX - 0.4, 0.08)], fill=tint("muted", 0.45),
              color="ink", width=style.CTRL)
    a.segment((SX, 0.08), (SX, 2.6), color="ink", width=1.6 * style.CURVE)
    a.segment((SX, 2.35), (PR + 0.08, 2.35), color="ink", width=1.6 * style.CURVE)
    for s in (-1, 1):
        a.polygon([(s * (PR + 0.08), 2.2), (s * PR, 2.2), (s * PR, 2.5), (s * (PR + 0.08), 2.5)],
                  fill=tint("muted", 0.45), color="ink", width=style.CTRL)
    # the pipe, in two pieces with a break
    for y0, y1 in ((P0, BR0), (BR1, P1)):
        a.polygon([(-PR, y0), (PR, y0), (PR, y1), (-PR, y1)], fill=tint("muted", 0.45), color="ink",
                  width=style.CTRL)
    for y in (BR0, BR1):
        a.path(zigzag(y, -PR - 0.05, PR + 0.05), color="ink", width=style.CTRL)
    # the magnet above the mouth, the pen and its tap
    a.polygon([(-0.07, P1 + 0.08), (0.07, P1 + 0.08), (0.07, P1 + 0.2), (-0.07, P1 + 0.2)],
              fill=tint("accent", style.REGION), color="ink", width=style.CTRL)
    a.polygon([(-0.07, P1 + 0.2), (0.07, P1 + 0.2), (0.07, P1 + 0.32), (-0.07, P1 + 0.32)], fill="white",
              color="ink", width=style.CTRL)
    pen = [(PR + 0.02, P1 - 0.02), (PR + 0.1, P1 + 0.02), (1.0, P1 + 0.5), (0.95, P1 + 0.58), (PR + 0.07, P1 + 0.07)]
    a.polygon(pen, fill=tint("muted", 0.6), color="ink", width=style.CTRL)
    for d in ((0.18, -0.12), (0.24, -0.02), (0.16, -0.2)):
        a.segment((PR + 0.06 + 0.4 * d[0], P1 + 0.4 * d[1]), (PR + 0.06 + d[0], P1 + d[1]), color="ink",
                  width=style.CTRL)
    ph.dimension(a, (-PR - 0.35, P0), (-PR - 0.35, P1), r"1\ \mathrm{m}", offset=0)
    a.text((PR + 0.32, P1 - 0.15), "tap", pos="right", size="small")
    a.text((1.0, P1 + 0.55), "pen", pos="right", size="small")
    a.text((-0.07, P1 + 0.26), "magnet", pos="left", size="small")
    a.text((PR, 1.1), "pipe", pos="right", size="small")
    a.text((0.0, 0.0), "tile", pos="below", size="small")
    a.text((-1.2, 0.09), "phone", pos="above", size="small")
    a.caption = "the set-up"

    f = ph.Frame(b, (0, 10), (-1.0, 1.0), box=(0, 0, 5.0, 2.6))
    f.axes("t", r"\text{sound}", "s", xticks=range(0, 11, 2), yticks=(), grid=False)
    f.curve((TS, SOUND), color="ink", width=style.CTRL)
    b.arrow(f(T_TAP, 0.88), f(T_CLICK, 0.88), color="ink", both=True, label=r"9.2\ \mathrm{s}", pos="above")
    b.text(f(T_TAP + 0.15, 0.5), "tap", pos="right", size="small")
    b.text(f(T_CLICK - 0.15, 0.5), "click", pos="left", size="small")
    b.caption = "the recording"
