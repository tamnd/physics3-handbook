"""E3, front matter, fig:e3-chapter-graph. The five parts of E3, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that a chapter of the second part uses a chapter of the first. The program checks
the arrows against the list of chapter prerequisites below (docs/plan/volumes/E3.md): there is an arrow from part P to
part Q exactly when a chapter of Q uses a chapter of P, and each chapter uses only earlier chapters. Every chapter also
uses M2 and E1.
"""

from phb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", "Rays and images", ["1 What light is", "2 Reflection and refraction", "3 Lenses and mirrors",
                                        "4 Optical instruments"]),
    "II": ("Part II", "Light as a vector wave", ["5 Polarization", "6 The Fresnel equations"]),
    "III": ("Part III", "Interference", ["7 Interference", "8 Coherence", "9 Multiple-beam interference"]),
    "IV": ("Part IV", "Diffraction and spectra", ["10 Diffraction", "11 Fourier optics", "12 Gratings and spectroscopy"]),
    "V": ("Part V", "Light in matter", ["13 Light in matter"]),
}
PART_OF = {n: p for p, (_, _, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters of E3 that each chapter uses, from the plan of the volume.
USES = {2: [1], 3: [2], 4: [3], 5: [1], 6: [2, 5], 7: [1, 2], 8: [7], 9: [6, 7], 10: [7], 11: [3, 10], 12: [4, 10],
        13: [1, 2, 6]}
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("I", "IV"), ("I", "V"), ("II", "III"), ("II", "V"),
                         ("III", "IV")])
assert all(u < c for c, us in USES.items() for u in us)            # each chapter uses only earlier chapters

LINE, TOP, GAP = 0.62, 0.95, 0.45
XL, WL = 0.0, 8.0          # Parts I and II on the left, one above the other
XR, WR = 10.6, 8.0         # Parts III, IV and V on the right, one above the other


def height(p):
    return TOP + LINE * (len(PARTS[p][2]) + 1) + 0.15     # the name of the part, then one line for each chapter


H = max(height("I") + height("II") + GAP, height("III") + height("IV") + height("V") + 2 * GAP)
BOX = {}
y = H
for p in ("I", "II"):
    BOX[p] = (XL, y - height(p), XL + WL, y)
    y -= height(p) + GAP
y = H
for p in ("III", "IV", "V"):
    BOX[p] = (XR, y - height(p), XR + WR, y)
    y -= height(p) + GAP

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. On the left, "
       "one above the other, are Part I Rays and images, with Chapters 1 to 4, and Part II Light as a vector wave, "
       "with Chapters 5 and 6. On the right, one above the other, are Part III Interference, with Chapters 7 to 9, "
       "Part IV Diffraction and spectra, with Chapters 10 to 12, and Part V Light in matter, with Chapter 13. Arrows "
       "go from Part I to Parts II, III, IV and V, from Part II to Parts III and V, and from Part III to Part IV.")


def mid(p):
    return (BOX[p][1] + BOX[p][3]) / 2


@figure("e3-front-chapter-graph", size=(FULL, 3.0), alt=ALT)
def chapter_graph(c):
    for p, (part, name, chapters) in PARTS.items():
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        c.text((x0 + 0.2, y1 - 0.35), part, pos="right", color="accent")
        c.text((x0 + 0.2, y1 - 0.35 - LINE), name, pos="right", color="accent")
        first = y1 - TOP - 0.1 - LINE
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, first - LINE * i), ch, pos="right")
    gap = 0.08
    xm = XL + WL / 2
    c.arrow((xm, BOX["I"][1] - gap), (xm, BOX["II"][3] + gap), width=0.6)        # Part I to Part II
    xr = XR + WR / 2
    c.arrow((xr, BOX["III"][1] - gap), (xr, BOX["IV"][3] + gap), width=0.6)      # Part III to Part IV
    xa, xb = XL + WL + gap, XR - gap
    yi = BOX["I"][3]
    starts = {"III": yi - 1.2, "IV": yi - 2.0, "V": yi - 2.8}                    # Part I to Parts III, IV and V
    for p, ys in starts.items():
        c.arrow((xa, ys), (xb, mid(p) + (0.4 if p == "V" else 0.0)), width=0.6)
    yii = mid("II")
    c.arrow((xa, yii + 0.5), (xb, BOX["III"][1] + 0.6), width=0.6)              # Part II to Part III
    c.arrow((xa, yii - 0.5), (xb, mid("V") - 0.4), width=0.6)                    # Part II to Part V
