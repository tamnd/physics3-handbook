"""E4, Chapter 3, fig:fim-lab. The oil capacitor: the set-up from the side, and the simulated readings with their
weighted least-squares line.

(a) The set-up from the side, the plates seen edge on: to scale in height (1 unit = 1 cm), not across, where the
gaps of 2 mm are drawn GAP = 1.4 units wide so that they can be seen. Three plates of foil 15 cm high stand in a
narrow box; the two outer ones are taped to stiff plastic sheets (grey), and the middle one is foil wrapped round a
thin sheet. Pieces of straw (small circles, as wide as the gap) hold the gaps near the top and the bottom. The oil
(light accent) stands at the height h = 7.5 cm of the fourth reading, measured up from the lower edge of the foil.
The tab of the middle plate is one terminal; the tabs of the two outer plates are joined by a strip of foil that
passes behind it, the other terminal. The leads run to the meter, whose display shows the reading of the table at
that level, 423 pF.
(b) The readings, computed by lab_readings of _e4_03d (the code of the chapter, seed 31), are those of the table of
the text: C_L from the five readings 14, 14, 14, 13 and 15 pF, 14.0 pF, and C = 220, 290, 356, 423, 487, 561, 627 pF
at h = 0 to 15 cm in steps of 2.5 cm (asserted). Each reading has the error sqrt(1^2 + (206 x 1.96/150)^2) = 2.9 pF,
from 1 pF of the meter and 1 mm of the level. The weighted least-squares line (ph.linear_fit) meets f = 0 at
220.5(20) pF and has the slope 405.9(33) pF, with chi^2 = 3.2 for 5 degrees of freedom, and eps_r = 1 +
405.9/(220.5 - 14.0) = 2.97 (all asserted). At this scale the error bars, 2.9 pF of 700, are no longer than the dots
are wide. The grey band at the bottom, from 0 to C_L, is the capacitance of the leads.
"""

import math

import numpy as np

from _e4_03d import IRON, OIL, lab_readings
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

LEADS, HS, CS = lab_readings()
assert list(LEADS) == [14, 14, 14, 13, 15]
assert list(HS) == [0, 25, 50, 75, 100, 125, 150]
assert list(CS) == [220, 290, 356, 423, 487, 561, 627]
CL = LEADS.mean()
assert f"{CL:.1f}" == "14.0"
H_PLATE = 15.0                                   # cm
GAP_MM = 2.0
FS = HS / (10 * H_PLATE)
SIG = math.hypot(1.0, 206.0 * (2.96 - 1) * 1.0 / 150.0)
assert f"{SIG:.1f}" == "2.9"
FIT = ph.linear_fit(FS, CS, yerr=SIG)
assert f"{FIT.intercept:.1f}" == "220.5" and f"{FIT.intercept_err:.1f}" == "2.0"
assert f"{FIT.slope:.1f}" == "405.9" and f"{FIT.slope_err:.1f}" == "3.3"
assert f"{FIT.chi2:.1f}" == "3.2" and FIT.dof == 5
assert f"{1 + FIT.slope / (FIT.intercept - CL):.2f}" == "2.97"

# (a) the set-up: x across (not to scale), y up in cm
GAP = 1.4
XP = (-GAP, 0.0, GAP)
SHEET = 0.35
BOX = (-6.4, 6.4, -1.0, 18.0)
K_DRAW = 3                                       # the reading drawn: h = 7.5 cm
H_OIL = HS[K_DRAW] / 10
TAB, STRIP = 19.6, 17.0
METER = (8.4, 14.8, 7.6, 14.6)

ALT = ("(a) The set-up seen from the side. A narrow box, open at the top, holds three upright plates of foil, "
       "seen edge on, with two narrow gaps between them, held by small circles of straw near the top and the "
       "bottom of each gap; the outer two plates are backed by grey plastic sheets. The box is filled with oil, "
       "light accent, up to the height h, marked on the right from the lower edge of the foil; a dimension on "
       "the left marks the plates 15 cm high, and the left gap is marked 2 mm. A tab rises from the middle "
       "plate, and a strip of foil joins the tabs of the two outer plates, passing behind it. Two leads run over"
       " the rim of the box from the middle tab and from the strip to the meter at the right, whose display "
       "reads 423 pF. (b) The capacitance C in picofarads, from 0 to 700, against the filled fraction f from 0 "
       "to 1. Seven dots with error bars no longer than the dots lie on a rising accent line that meets f = 0 at"
       " 220.5 pF, marked by a larger accent dot over the first reading, and has the slope 405.9 pF. A grey band"
       " along the bottom, up to 14.0 pF, is the capacitance of the leads.")


@figure("e4-03-lab", size=(FULL, 2.5), panels=2, share=False, ratios=(1.0, 1.15), alt=ALT)
def lab(a, b):
    # (a) the set-up from the side
    a.view(-10.6, 15.2, -2.2, 22.0)
    x0, x1, y0, y1 = BOX
    a.polygon([(x0, y0), (x1, y0), (x1, H_OIL), (x0, H_OIL)], fill=OIL, color=None, layer=0)
    a.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color="ink", width=style.CURVE)
    a.segment((x0, H_OIL), (x1, H_OIL), color="accent", width=style.CTRL)
    for s in (-1, 1):
        xs = s * GAP
        a.polygon([(xs, 0), (xs + s * SHEET, 0), (xs + s * SHEET, H_PLATE), (xs, H_PLATE)], fill=IRON,
                  color="muted", width=style.CONSTR)
    for xc in (-GAP / 2, GAP / 2):
        for yc in (1.2, H_PLATE - 1.2):
            a.circle((xc, yc), GAP / 2 - 0.08, color="ink", width=style.CONSTR, fill="white")
    for x in XP:
        a.segment((x, 0), (x, H_PLATE), color="ink", width=style.CURVE)
    # the tabs: the middle one up to the lead, the outer two joined by a strip behind it
    a.segment((0, H_PLATE), (0, TAB), color="ink", width=style.VECTOR)
    for s in (-1, 1):
        a.segment((s * GAP, H_PLATE), (s * GAP, STRIP), color="ink", width=style.VECTOR)
        a.segment((s * GAP, STRIP), (s * 0.3, STRIP), color="ink", width=style.VECTOR)
    # the meter and the leads
    mx0, mx1, my0, my1 = METER
    a.rounded_rect(mx0, my0, mx1, my1, 0.6, color="ink", width=style.VECTOR, fill=tint("muted", 0.88))
    a.rounded_rect(mx0 + 0.6, my1 - 3.2, mx1 - 0.6, my1 - 0.7, 0.2, color="ink", width=style.CONSTR, fill="white")
    a.text(((mx0 + mx1) / 2, my1 - 1.95), f"{CS[K_DRAW]:.0f} pF", size="footnotesize")
    a.text(((mx0 + mx1) / 2, my0), "meter", pos="below", size="footnotesize")
    t1, t2 = (mx0 + 1.4, my1), (mx1 - 1.4, my1)
    for t in (t1, t2):
        a.point(t, r=1.6)
    lead1 = [(0, TAB), (1.5, 21.0), (7.4, 21.2), (t2[0], 18.0), t2]
    lead2 = [(GAP, STRIP), (2.8, 18.8), (7.0, 18.9), (t1[0] - 0.3, 16.8), t1]
    a.path(lead1, color="ink", width=style.VECTOR, smooth=True)
    a.path(lead2, color="ink", width=style.VECTOR, smooth=True)
    a.text((7.4, 21.2), "leads", pos="above", size="footnotesize")
    # the marks
    ph.dimension(a, (x0, 0), (x0, H_PLATE), f"{H_PLATE:g}\\ \\mathrm{{cm}}", offset=1.0)
    ph.dimension(a, (x1, H_OIL), (x1, 0), "h", offset=1.0)
    a.segment((x1 - 0.2, 0), (x1, 0), color="muted", width=style.CONSTR)
    ph.dimension(a, (-GAP, 16.0), (0, 16.0))
    a.label((-GAP, 16.0), f"{GAP_MM:g}\\ \\mathrm{{mm}}", pos="left", size="footnotesize", halo=True)
    a.text(((x0 + XP[0] - SHEET) / 2, 3.0), "oil", size="footnotesize")
    a.caption = "the set-up"

    # (b) the readings
    f = ph.Frame(b, (0.0, 1.0), (0.0, 700.0), box=(0, 0, 2.7, 2.0))
    f.axes("f", "C", "", "pF", xticks=[0, 0.25, 0.5, 0.75, 1.0], xticklabels=["0", "0.25", "0.5", "0.75", "1"],
           yticks=[0, 200, 400, 600], grid=False, over=0.15)
    b.polygon([f(0, 0), f(1, 0), f(1, CL), f(0, CL)], fill=tint("muted", 0.7), color=None, layer=0)
    b.label(f(1.0, CL), f"C_\\mathrm{{L}} = {CL:.1f}\\ \\mathrm{{pF}}", pos="above left", size="footnotesize")
    f.fit_line(FIT, 0.0, 1.0)
    f.errorbars(FS, CS, yerr=SIG, r=1.5)
    f.point(0.0, FIT.intercept, color="accent", r=2.0)
    b.label(f(0.0, FIT.intercept), f"{FIT.intercept:.1f}\\ \\mathrm{{pF}}", pos="below right",
            size="footnotesize", color="accent")
    b.text(f(0.55, FIT(0.55)), f"slope {FIT.slope:.1f} pF", pos="below right", size="footnotesize",
           color="accent", halo=True)
    b.caption = "the readings"
