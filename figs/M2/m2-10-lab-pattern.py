"""M2, Chapter 10, fig:dsp-lab-pattern. Simulated readings, not a measurement. How to read the wavelength in
lab:dsp-ripples: a computed picture of the bright lines under the dish at 20 Hz (spacing on the paper lambda H/(H -
s) = 1.21 cm / 0.978 = 1.237 cm), seen from above, with a ruler on the paper. Ten spaces along a line from the tip
span 12.4 cm on the paper. Not a photograph."""

import math

from phb.figlib import FULL, figure, style, tint

from _m2_10d import LAMP, RECORD, SURF

ALT = ("Simulated readings, not a measurement: a view from above of the bright lines that the ripples make on the "
       "paper under the dish, computed, not a photograph. Circles of bright lines spread from the tip of the straw "
       "at the left. A ruler with centimetre marks lies along the bottom. A bracket marks ten spaces between bright "
       "lines along a line from the tip, which span 12.4 centimetres on the paper.")

LAM = dict(RECORD)[20] * 100                 # cm, the ripples of 20 Hz
SP = LAM * LAMP / (LAMP - SURF)              # cm, the spacing on the paper
TIPX, TIPY = 0.0, 4.0
R0 = 3.0                                     # first counted line, cm from the tip


@figure("m2-10-lab-pattern", size=(FULL, 2.0), alt=ALT)
def pattern(c):
    c.polygon([(-1.0, -1.9), (21.0, -1.9), (21.0, 7.6), (-1.0, 7.6)], fill=tint("muted", 0.92), color="mutedtext",
              width=style.CONSTR)
    for j in range(1, 17):
        r = j * SP
        pts = []
        for i in range(181):
            t = math.radians(-90 + i)
            x, y = TIPX + r * math.cos(t), TIPY + r * math.sin(t)
            if 0.0 <= y <= 7.5 and x <= 20.9:
                pts.append((x, y))
        if len(pts) > 1:
            c.path(pts, color="accent", width=style.CTRL)
    c.point((TIPX, TIPY), color="ink", r=2.0)
    c.text((TIPX, TIPY), "tip", pos="left", gap=4)
    # The ruler.
    c.polygon([(-0.5, -1.7), (20.5, -1.7), (20.5, -0.2), (-0.5, -0.2)], fill="white", color="ink", width=style.CTRL)
    for i in range(21):
        h = 0.5 if i % 5 == 0 else 0.3
        c.path([(i, -0.2), (i, -0.2 - h)], color="ink", width=style.AXIS)
    for i in (0, 5, 10, 15, 20):
        c.label((i, -0.75), f"{i}", pos="below", gap=1, size="small")
    # Ten spaces from the first counted line.
    j0 = math.ceil(R0 / SP)
    xa, xb = TIPX + j0 * SP, TIPX + (j0 + 10) * SP
    c.path([(xa, TIPY), (xb, TIPY)], color="ink", width=style.CTRL, dash="dotted")
    c.brace((xa, TIPY + 0.4), (xb, TIPY + 0.4), "", amplitude=4.0)
    c.text(((xa + xb) / 2, TIPY + 1.0), "10 spaces", pos="above", gap=2)
    c.label(((xa + xb) / 2, TIPY - 0.2), f"{10 * SP:.1f}\\ \\mathrm{{cm}}", pos="below", gap=2)
    assert f"{10 * SP:.1f}" == "12.4"
