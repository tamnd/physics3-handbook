"""Write how often two falling helium atoms arrive close together, Jeltes and others (2007).

Source: T. Jeltes and others, "Comparison of the Hanbury Brown-Twiss effect for bosons and fermions", Nature 445,
402-405 (2007), doi:10.1038/nature05513, free as arXiv:cond-mat/0612278. The paper has no table. The points were read on
2026-12-29 from figure 2 of the arXiv version, a picture of 252 by 320 pixels without loss. Each entry below is the
centre of one dot in pixels, found by moving a disc over the picture until it fits best. MARKS hold the places of the
marks of the axes. The reading adds less than 0.005 mm to the distance and less than 0.0005 to the ratio. The error bars
of the picture are about 0.007 to each side, for all points.

Run: python3 -I fetch.py           writes extract/pairs.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "extract/pairs.csv"
OUT = os.path.join(HERE, NAME)
HEAD = "# Jeltes and others (2007), Nature 445, 402: pairs of falling helium atoms, read from figure 2\n"

ZERO, MM = 41.0, 67.0  # place of the distance 0, and pixels for 1 mm
ONE = {"4He": 78.0, "3He": 138.2}  # height of the ratio 1
UNIT = 1436.0  # pixels for a ratio of 1
BOSONS = [
    (49.4, 41.9), (55.5, 37.4), (61.2, 33.9), (67.2, 57.4), (73.2, 47.4), (78.8, 60.2), (85.2, 58.3), (90.8, 84.4),
    (96.7, 67.4), (102.8, 81.2), (108.5, 78.6), (114.7, 83.2), (120.2, 82.7), (126.5, 85.4), (132.3, 94.2),
    (138.1, 70.9), (143.9, 85.2), (150.0, 72.4), (155.9, 77.4), (161.9, 65.4), (167.8, 70.9), (173.5, 63.2),
    (179.6, 81.7), (185.5, 95.9), (191.8, 76.3), (197.2, 77.4), (203.1, 84.9), (209.1, 63.2), (215.0, 80.9),
    (220.9, 61.9), (226.9, 85.2), (232.7, 78.2), (238.7, 67.7), (244.8, 64.1),
]
FERMIONS = [
    (49.5, 219.6), (55.7, 223.2), (61.2, 223.9), (67.4, 206.2), (73.4, 197.4), (79.3, 173.7), (85.3, 169.7),
    (90.7, 175.9), (97.3, 175.5), (103.0, 169.7), (108.8, 145.4), (114.9, 157.9), (120.6, 152.9), (126.6, 136.4),
    (132.6, 157.7), (138.4, 146.9), (144.2, 142.2), (150.3, 116.2), (156.1, 138.2), (162.2, 154.7), (168.0, 159.7),
    (173.8, 129.7), (179.7, 142.2), (185.8, 142.1), (191.6, 140.8), (197.6, 154.4), (203.4, 145.7), (209.5, 131.4),
    (215.5, 129.6), (221.1, 144.7), (227.1, 151.7), (233.0, 147.7), (239.0, 129.2), (244.9, 147.7),
]


def rows():
    out = []
    for name, points in (("4He", BOSONS), ("3He", FERMIONS)):
        out += [(name, f"{(x - ZERO) / MM:.3f}", f"{1 + (ONE[name] - y) / UNIT:.4f}") for x, y in points]
    return out


def text():
    return HEAD + "\n".join(["isotope,distance_mm,ratio"] + [",".join(r) for r in rows()]) + "\n"


def main():
    t = text()
    digest = hashlib.sha256(t.encode()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv:
        assert open(OUT, encoding="utf-8").read() == t, "the extract differs from the table of this script"
        assert open(sums, encoding="utf-8").read() == f"{digest}  {NAME}\n", "SHA256SUMS differs"
        print("ok")
        return
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(t)
    with open(sums, "w", encoding="utf-8") as f:
        f.write(f"{digest}  {NAME}\n")
    print(f"wrote {len(rows())} points")


if __name__ == "__main__":
    main()
