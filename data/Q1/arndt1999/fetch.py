"""Write the extract of the interference pattern of C60 molecules of Arndt and co-workers (1999) and check it.

Source: M. Arndt, O. Nairz, J. Vos-Andreae, C. Keller, G. van der Zouw and A. Zeilinger, "Wave-particle duality of
C60 molecules", Nature 401, 680-682 (1999), doi 10.1038/44348. The paper gives no table. The points of its Figure 2
were read from the vector drawing of the figure in the PDF on 2026-12-28: the centre of each plotted circle, turned
into position and counts with the ticks of the axes. The scan step of 2 um (Nairz, Arndt and Zeilinger, Am. J. Phys.
71, 319, 2003, doi 10.1119/1.1531580) fixes the scale of positions; the positions are rounded to it.

Figure 2a: the counts in 50 s against the position of the detecting laser 1.25 m behind the grating, with the
grating in the beam. The counts are read from the drawing to about 1 count; they are kept to 0.1 and are not whole
numbers. Figure 2b: the counts in 1 s with the grating out of the beam; these are whole numbers. The setup holds the
numbers of the apparatus stated in the text of the paper.

Run: python3 -I fetch.py           writes extract/pattern.csv, extract/beam.csv, extract/setup.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

# Figure 2a: position (um), counts in 50 s
PATTERN = [
    (-140, 260.8), (-138, 261.3), (-136, 295.4), (-134, 218.6), (-132, 252.2), (-130, 253.7), (-128, 250.7),
    (-126, 237.7), (-124, 233.6), (-122, 249.2), (-120, 228.1), (-118, 281.9), (-116, 266.8), (-114, 239.7),
    (-112, 247.2), (-110, 237.7), (-108, 261.8), (-106, 277.3), (-104, 279.9), (-102, 303.5), (-100, 281.9),
    (-98, 319.5), (-96, 286.4), (-94, 262.3), (-92, 277.3), (-90, 331.6), (-88, 260.3), (-86, 280.4), (-84, 315.5),
    (-82, 328.6), (-80, 309.0), (-78, 292.9), (-76, 340.6), (-74, 311.0), (-72, 343.6), (-70, 356.2), (-68, 333.6),
    (-66, 435.0), (-64, 385.3), (-62, 363.2), (-60, 348.2), (-58, 360.7), (-56, 365.2), (-54, 379.8), (-52, 380.3),
    (-50, 375.8), (-48, 411.4), (-46, 445.1), (-44, 508.4), (-42, 508.4), (-40, 543.0), (-38, 516.9), (-36, 555.1),
    (-34, 550.1), (-32, 602.3), (-30, 592.8), (-28, 636.5), (-26, 633.4), (-24, 546.6), (-22, 579.7), (-20, 498.8),
    (-18, 560.6), (-16, 453.1), (-14, 478.3), (-12, 594.8), (-10, 677.1), (-8, 693.7), (-6, 865.0), (-4, 977.0),
    (-2, 1045.8), (0, 1241.7), (2, 1031.2), (4, 1013.2), (6, 924.8), (8, 845.9), (10, 694.2), (12, 559.1),
    (14, 477.7), (16, 526.5), (18, 454.6), (20, 458.2), (22, 547.6), (24, 545.0), (26, 589.8), (28, 559.6),
    (30, 619.4), (32, 536.5), (34, 570.2), (36, 610.4), (38, 456.2), (40, 491.3), (42, 473.7), (44, 463.2),
    (46, 493.3), (48, 409.9), (50, 432.0), (52, 434.6), (54, 376.3), (56, 382.8), (58, 363.7), (60, 357.2),
    (62, 339.1), (64, 391.4), (66, 337.1), (68, 340.1), (70, 325.1), (72, 303.5), (74, 329.1), (76, 343.6),
    (78, 324.0), (80, 323.6), (82, 285.4), (84, 316.5), (86, 293.4), (88, 286.4), (90, 279.9), (92, 258.8),
    (94, 272.8), (96, 325.6), (98, 340.1), (100, 300.4), (102, 254.2), (104, 226.1), (106, 289.9), (108, 268.3),
    (110, 264.3), (112, 247.7), (114, 261.3), (116, 303.0), (118, 279.4), (120, 249.2), (122, 254.7), (124, 219.1),
    (126, 250.7), (128, 230.1), (130, 248.7), (132, 216.1), (134, 234.1), (136, 222.6), (138, 222.1), (140, 275.3),
]

# Figure 2b: position (um), counts in 1 s, grating out of the beam
BEAM = [
    (-70, 3), (-68, 4), (-66, 6), (-64, 10), (-62, 3), (-60, 6), (-58, 3), (-56, 6), (-54, 3), (-52, 16), (-50, 8),
    (-48, 11), (-46, 9), (-44, 12), (-42, 8), (-40, 12), (-38, 3), (-36, 2), (-34, 6), (-32, 7), (-30, 7), (-28, 4),
    (-26, 7), (-24, 13), (-22, 17), (-20, 7), (-18, 7), (-16, 16), (-14, 6), (-12, 26), (-10, 40), (-8, 74),
    (-6, 127), (-4, 134), (-2, 198), (0, 168), (2, 198), (4, 141), (6, 119), (8, 82), (10, 55), (12, 39), (14, 34),
    (16, 6), (18, 3), (20, 6), (22, 13), (24, 6), (26, 10), (28, 5), (30, 12), (32, 5), (34, 10), (36, 3), (38, 2),
    (40, 5), (42, 5), (44, 8), (46, 6), (48, 5), (50, 11), (52, 10), (54, 13), (56, 8), (58, 2), (60, 1), (62, 8),
    (64, 7), (66, 14), (68, 7), (70, 3), (72, 7), (74, 12), (76, 2), (78, 8), (80, 1),
]

# quantity, value, unit
SETUP = [
    ("oven temperature", "900 to 1000", "K"),
    ("width of each collimation slit", "10", "um"),
    ("distance between the collimation slits", "1.04", "m"),
    ("second slit to grating", "0.1", "m"),
    ("grating period", "100", "nm"),
    ("nominal slit width of the grating", "50", "nm"),
    ("grating to detecting laser", "1.25", "m"),
    ("waist of the detecting laser", "8", "um"),
    ("most probable velocity", "220", "m/s"),
    ("de Broglie wavelength at the most probable velocity", "2.5", "pm"),
    ("full width at half maximum of the velocity distribution", "60", "percent"),
    ("velocity distribution", "v^3 exp(-((v - v0)/vm)^2)", ""),
    ("v0 of the velocity distribution", "166", "m/s"),
    ("vm of the velocity distribution", "92", "m/s"),
    ("slit width from the fit with a spread of widths", "38", "nm"),
    ("full width at half maximum of the spread of slit widths", "18", "nm"),
    ("measuring time per point, Figure 2a", "50", "s"),
    ("measuring time per point, Figure 2b", "1", "s"),
]


def table(head: str, cols: str, rows) -> str:
    return "\n".join([head, cols] + [",".join(str(x) for x in r) for r in rows]) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(PATTERN) == 141 and [x for x, _ in PATTERN] == list(range(-140, 141, 2))
    assert len(BEAM) == 76 and [x for x, _ in BEAM] == list(range(-70, 81, 2))
    assert max(PATTERN, key=lambda r: r[1]) == (0, 1241.7)
    assert max(y for _, y in BEAM) == 198 and sum(y for _, y in BEAM) == 1881
    files = {
        "pattern.csv": table("# M. Arndt et al., Nature 401, 680 (1999), Figure 2a, read from the drawing: the counts of"
                             " C60 molecules in 50 s against the position of the detector 1.25 m behind the grating,"
                             " written by data/Q1/arndt1999/fetch.py; position in um, counts in 50 s",
                             "position_um,counts_50s", [(x, f"{y:.1f}") for x, y in PATTERN]),
        "beam.csv": table("# M. Arndt et al., Nature 401, 680 (1999), Figure 2b, read from the drawing: the counts in"
                          " 1 s with the grating out of the beam, written by data/Q1/arndt1999/fetch.py; position in"
                          " um, counts in 1 s", "position_um,counts_1s", BEAM),
        "setup.csv": table("# M. Arndt et al., Nature 401, 680 (1999): the apparatus and the velocities, written by"
                           " data/Q1/arndt1999/fetch.py", "quantity,value,unit", SETUP),
    }
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f, t in files.items()
               if sums.get("extract/" + f) != sha(t) or open(os.path.join(OUT, f)).read() != t]
        print("bad:", bad or "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f, t in files.items():
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        fh.write("".join(f"{sha(t)}  extract/{f}\n" for f, t in files.items()))
    print("wrote", ", ".join(files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
