"""F2, Chapter 2, fig:ins-three-readings. One coin read by three instruments, and the intervals behind the readings.

The coin is 23.25 mm across, the reading of the caliper. The ruler, with marks every millimetre, shows the edge of the
coin between the marks for 23 mm and 24 mm, nearer to 23, so its reading is 23 mm (asserted). The phone rounds to whole
millimetres and shows 23 mm. Behind a reading that rounds to the step d lies the interval from r - d/2 to r + d/2:
22.5 mm to 23.5 mm for the ruler and the phone (1 mm wide), 23.245 mm to 23.255 mm for the caliper (0.01 mm wide).
One canvas holds the four parts, so that the line of (d) can run under all three instruments.
"""

import math

from phb.figlib import FULL, figure, style, tint

D = 23.25                                   # the coin, mm
READ = {"ruler": 23.0, "caliper": 23.25, "phone": 23.0}
STEP = {"ruler": 1.0, "caliper": 0.01, "phone": 1.0}
assert 23 < D < 24 and abs(D - 23) < abs(D - 24) and round(D) == READ["ruler"] == READ["phone"]
INT = {k: (READ[k] - STEP[k] / 2, READ[k] + STEP[k] / 2) for k in READ}
assert INT["ruler"] == INT["phone"] == (22.5, 23.5)
assert math.isclose(INT["caliper"][0], 23.245) and math.isclose(INT["caliper"][1], 23.255)
assert math.isclose((INT["ruler"][1] - INT["ruler"][0]) / (INT["caliper"][1] - INT["caliper"][0]), 100)

ALT = ("Four parts. (a) A coin lying against a ruler with a mark at each millimetre and numbers every 5 mm from 0 to "
       "25; its left edge is at 0 and its right edge between the marks for 23 mm and 24 mm, nearer to 23. (b) A "
       "digital caliper with the coin between its jaws and a display that shows 23.25 mm. (c) A phone whose screen "
       "shows the coin on a grid and the reading 23 mm. (d) A line of length from 22.4 mm to 23.6 mm with three "
       "shaded bars, one for each instrument: the ruler and the phone from 22.5 mm to 23.5 mm, and the caliper a "
       "thin bar from 23.245 mm to 23.255 mm.")

K = 0.055                                   # inches per millimetre for the ruler and the caliper
YT = 1.45                                   # the base line of the three instruments
YC = YT - 0.42                              # the line of the captions of (a) to (c)


def coin(c, cx, cy, r):
    c.circle((cx, cy), r, color="ink", width=style.VECTOR, fill=tint("accent", 0.8))
    c.circle((cx, cy), 0.82 * r, color="muted", width=style.CONSTR)


@figure("f2-02-opening", size=(FULL, 3.0), alt=ALT)
def opening(c):
    # (a) the ruler, with the coin standing against it at the zero
    x0 = 0.1
    c.polygon([(x0 - 0.08, YT - 0.3), (x0 + 26.5 * K, YT - 0.3), (x0 + 26.5 * K, YT), (x0 - 0.08, YT)],
              color="ink", width=style.VECTOR, fill=tint("muted", 0.93))
    for mm in range(0, 27):
        n = 0.12 if mm % 5 == 0 else 0.06
        c.segment((x0 + mm * K, YT), (x0 + mm * K, YT - n), color="ink", width=style.AXIS)
        if mm % 5 == 0:
            c.label((x0 + mm * K, YT - 0.12), str(mm), pos="below", size="footnotesize", gap=0.8, tick=True)
    coin(c, x0 + D / 2 * K, YT + D / 2 * K + 0.005, D / 2 * K)
    c.text((x0 + 13 * K, YC), "(a) ruler")
    # (b) the caliper: a beam, a fixed jaw, a sliding jaw with its display
    xb = 2.0
    xa, xz = xb, xb + D * K
    yc = YT + 0.55
    c.polygon([(xa - 0.2, YT + 1.2), (xz + 1.0, YT + 1.2), (xz + 1.0, YT + 1.35), (xa - 0.2, YT + 1.35)],
              color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    c.polygon([(xa - 0.1, YT + 1.2), (xa, YT + 1.2), (xa, YT - 0.15), (xa - 0.1, YT - 0.02)], color="ink",
              width=style.VECTOR, fill=tint("muted", 0.8))
    c.polygon([(xz, YT + 1.2), (xz + 0.1, YT + 1.2), (xz + 0.1, YT - 0.02), (xz, YT - 0.15)], color="ink",
              width=style.VECTOR, fill=tint("muted", 0.8))
    c.rounded_rect(xz + 0.1, YT + 0.6, xz + 0.95, YT + 1.1, 0.05, color="ink", width=style.VECTOR)
    c.rounded_rect(xz + 0.16, YT + 0.7, xz + 0.89, YT + 1.0, 0.02, color="ink", width=style.AXIS,
                   fill=tint("muted", 0.92))
    c.text((xz + 0.525, YT + 0.85), "23.25 mm")
    coin(c, (xa + xz) / 2, yc, (xz - xa) / 2)
    c.text((xb + 0.9, YC), "(b) caliper")
    # (c) the phone, with the coin on a grid
    xp = 4.42
    c.rounded_rect(xp, YT - 0.25, xp + 0.85, YT + 1.3, 0.09, color="ink", width=style.VECTOR)
    c.rounded_rect(xp + 0.07, YT - 0.13, xp + 0.78, YT + 1.18, 0.03, color="ink", width=style.AXIS)
    g0, g1, gy0, gy1 = xp + 0.1, xp + 0.75, YT + 0.3, YT + 1.1
    for i in range(1, 7):
        c.segment((g0 + 0.1 * i - 0.025, gy0), (g0 + 0.1 * i - 0.025, gy1), color="light", width=style.GRID)
    for i in range(1, 8):
        c.segment((g0, gy0 + 0.1 * i), (g1, gy0 + 0.1 * i), color="light", width=style.GRID)
    coin(c, xp + 0.425, YT + 0.7, 0.27)
    c.text((xp + 0.425, YT + 0.08), "23 mm")
    c.text((xp + 0.425, YC), "(c) phone")
    # (d) the intervals on one line of length
    L0, L1, X0, X1, Y0 = 22.4, 23.6, 1.15, 4.75, 0.0

    def X(v):
        return X0 + (v - L0) * (X1 - X0) / (L1 - L0)

    c.path([(X(L0), Y0), (X(L1) + 0.12, Y0)], color="ink", width=style.AXIS, arrow="->")
    for t in (22.5, 23.0, 23.5):
        c.tick((X(t), Y0), (0, 1))
        c.label((X(t), Y0), f"{t:.1f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X(L1) + 0.12, Y0), r"L\;(\mathrm{mm})", pos="right", gap=3)
    for i, key in enumerate(("ruler", "caliper", "phone")):
        y = Y0 + 0.66 - 0.2 * i
        lo, hi = INT[key]
        c.path([(X(lo), y - 0.06), (X(hi), y - 0.06), (X(hi), y + 0.06), (X(lo), y + 0.06)], color="accent",
               width=style.CTRL, closed=True, fill=tint("accent", 0.7))
        c.text((X(L0) - 0.05, y), key, pos="left")
    c.helper((X(D), Y0), (X(D), Y0 + 0.78))
    c.text((X(L0) - 0.05, Y0 - 0.3), "(d) the intervals", pos="left")
