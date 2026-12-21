"""M2, front matter, fig:m2-series-map. Where this book sits in the series: what it takes from M1, Math 3.0 A1 and F2,
what it shares with E1 (the oscillator of Chapters 1 to 3 is the circuit with a coil and a capacitor of the chapter
on inductance and AC circuits), and the books that start from it, with the idea that each one takes. The list follows
the section "Ideas shared with other books" and docs/plan/volumes/M2.md, section 3.1.
"""

from phb.figlib import FULL, figure, tint

LEFT = [("M1", "Mechanics", "springs, energy"), ("A1", "Math 3.0", "eigenvalues"), ("F2", "Measurement", "fits")]
RIGHT = [("M3", "Analytical mechanics", "normal modes"), ("M5", "Fluids", "water waves"),
         ("M6", "Acoustics", "sound"), ("E3", "Optics", "interference"), ("Q1", "Modern physics", "wave packets")]
# The units are about inches, so that the labels of 9 pt fit in the boxes. Each outer box has two lines: the book,
# and the idea that it shares with M2.
WL, WC, WR, WE, H = 1.0, 1.55, 1.45, 1.7, 0.42
XL, XC, XR = 0.0, 1.65, 3.85
XE = XC + WC / 2 - WE / 2
YE = -1.0

ALT = ("A map of boxes joined by arrows. In the middle is M2 Oscillations and waves. Three arrows come into it from "
       "the left: from M1 Mechanics (springs, energy), from Math 3.0 A1 (eigenvalues) and from F2 Measurement (fits). "
       "Five arrows go out to the right: to M3 Analytical mechanics (normal modes), M5 Fluids (water waves), M6 "
       "Acoustics (sound), E3 Optics (interference) and Q1 Modern physics (wave packets). Below M2 a double arrow "
       "joins it to E1 Electricity and magnetism, with the words the LC circuit.")


def node(c, x, y, w, title, idea=None, hot=False):
    c.rounded_rect(x, y - H / 2, x + w, y + H / 2, 0.06, color="accent" if hot else "ink", width=0.6,
                   fill=tint("accent", 0.85) if hot else "white")
    if idea is None:
        c.text((x + w / 2, y), title)
    else:
        c.text((x + w / 2, y + 0.085), title)
        c.text((x + w / 2, y - 0.085), idea, color="muted")


@figure("m2-front-series-map", size=(FULL, 2.6), alt=ALT)
def series_map(c):
    node(c, XC, 0.0, WC, "M2 Oscillations and waves", hot=True)
    for i, (code, name, idea) in enumerate(LEFT):
        y = (1 - i) * 0.6
        node(c, XL, y, WL, f"{code} {name}", idea)
        c.arrow((XL + WL + 0.04, y), (XC - 0.04, (1 - i) * 0.1), width=0.6)
    for i, (code, name, idea) in enumerate(RIGHT):
        y = (2 - i) * 0.5
        node(c, XR, y, WR, f"{code} {name}", idea)
        c.arrow((XC + WC + 0.04, (2 - i) * 0.06), (XR - 0.04, y), width=0.6)
    node(c, XE, YE, WE, "E1 Electricity and magnetism", "the LC circuit")
    c.path([(XC + WC / 2, -H / 2 - 0.04), (XC + WC / 2, YE + H / 2 + 0.04)], arrow="<->", width=0.6)
    c.view(-0.05, 5.35, -1.3, 1.3)
