"""F2, Chapter 2, fig:ins-certificate. A calibration certificate of a digital caliper, drawn, not a real one.

A table gives, at the nominal lengths 0, 25, 50, 100 and 150 mm, the reading of the caliper on a gauge block, the error
of indication (reading minus nominal length) and its expanded uncertainty U = 0.02 mm with k = 2. The row at 25 mm has
the error +0.03 mm (asserted). Arrows lead from that row to the correction C = -0.03 mm, minus the error, and to
u(C) = U/k = 0.01 mm (asserted), as in @ex:ins-certificate.
"""

from phb.figlib import FULL, figure, style, tint

NOMINAL = (0, 25, 50, 100, 150)
READING = {0: 0.00, 25: 25.03, 50: 50.02, 100: 100.01, 150: 149.99}
ERROR = {n: READING[n] - n for n in NOMINAL}
U, K = 0.02, 2
MARKED = 25
C = -ERROR[MARKED]
UC = U / K
assert round(ERROR[MARKED], 2) == 0.03 and round(C, 2) == -0.03 and round(UC, 2) == 0.01


def num(x, d=2, sign=False):
    s = f"{x:+.{d}f}" if sign else f"{x:.{d}f}"
    return "0.00" if s in ("+0.00", "-0.00") else s


ALT = ("A drawn calibration certificate of a digital caliper, not a real one. Under its title, a table has five "
       "columns: the nominal length in millimetres, the reading of the caliper, the error of indication, the expanded "
       "uncertainty U and the coverage factor k. The rows are 0 mm, reading 0.00, error 0.00; 25 mm, reading 25.03, "
       "error +0.03; 50 mm, reading 50.02, error +0.02; 100 mm, reading 100.01, error +0.01; and 150 mm, reading "
       "149.99, error -0.01; each row has U = 0.02 mm and k = 2. The row at 25 mm is shaded. One arrow leads from it "
       "to a box with the correction C = -0.03 mm, and a second arrow leads from it to a box with u(C) = U/k = 0.01 "
       "mm.")

HEAD = (("nominal", "length (mm)"), ("reading", "(mm)"), ("error of", "indication (mm)"), ("U", "(mm)"), ("k", ""))
CW = (1.0, 0.75, 1.15, 0.5, 0.3)          # the widths of the columns
RH = 0.24                                 # the height of a row


@figure("f2-02-certificate", size=(FULL, 2.5), alt=ALT)
def certificate(c):
    x0, top = 0.15, 2.05
    w = sum(CW)
    nrow = len(NOMINAL)
    # the sheet
    c.polygon([(0, 0.0), (w + 0.3, 0.0), (w + 0.3, 2.65), (0, 2.65)], color="ink", width=style.VECTOR)
    c.text((x0, 2.48), "Calibration certificate: digital caliper", pos="right")
    c.text((x0, 2.24), "drawn, not a real certificate", pos="right", color="mutedtext")
    xs = [x0 + sum(CW[:j]) for j in range(len(CW) + 1)]
    hb = top - 2 * RH                     # the bottom of the two lines of the head
    # the shaded row
    i = NOMINAL.index(MARKED)
    yb = hb - (i + 1) * RH
    c.region([(xs[0], yb), (xs[-1], yb), (xs[-1], yb + RH), (xs[0], yb + RH)], color="accent", k=0.8)
    c.segment((xs[0], top), (xs[-1], top), color="ink", width=style.AXIS)
    c.segment((xs[0], hb), (xs[-1], hb), color="ink", width=style.AXIS)
    for r in range(1, nrow):
        c.segment((xs[0], hb - r * RH), (xs[-1], hb - r * RH), color="muted", width=style.CONSTR)
    c.segment((xs[0], hb - nrow * RH), (xs[-1], hb - nrow * RH), color="ink", width=style.AXIS)
    for j, (h1, h2) in enumerate(HEAD):
        xm = (xs[j] + xs[j + 1]) / 2
        if h1 in ("U", "k"):
            c.label((xm, top - RH / 2), h1, pos="center")
        else:
            c.text((xm, top - RH / 2), h1, pos="center")
        if h2:
            c.text((xm, top - 1.5 * RH), h2, pos="center")
    for r, n in enumerate(NOMINAL):
        y = hb - (r + 0.5) * RH
        cells = (str(n), num(READING[n]), num(ERROR[n], sign=True), num(U), str(K))
        for j, s in enumerate(cells):
            c.label(((xs[j] + xs[j + 1]) / 2, y), s, pos="center")
    # the boxes of the correction and its standard uncertainty
    yr = yb + RH / 2
    bx, bw = w + 0.6, 1.65
    c.rounded_rect(bx, 1.55, bx + bw, 1.95, 0.05, color="accent", width=style.VECTOR, fill=tint("accent", 0.9))
    c.label((bx + bw / 2, 1.75), rf"C = {num(C)}\ \mathrm{{mm}}", pos="center", color="accent")
    c.rounded_rect(bx, 0.55, bx + bw, 0.95, 0.05, color="accent", width=style.VECTOR, fill=tint("accent", 0.9))
    c.label((bx + bw / 2, 0.75), rf"u(C) = U/k = {num(UC)}\ \mathrm{{mm}}", pos="center", color="accent")
    c.arrow((xs[-1] + 0.05, yr + 0.04), (bx - 0.03, 1.75), color="accent")
    c.arrow((xs[-1] + 0.05, yr - 0.04), (bx - 0.03, 0.75), color="accent")
    c.text(((xs[0] + xs[-1]) / 2, 0.15), "error = reading minus nominal length", pos="center", color="mutedtext")
