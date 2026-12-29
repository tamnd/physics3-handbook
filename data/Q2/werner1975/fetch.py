"""Write the counts behind a neutron interferometer against a magnetic field on one path, Werner and others (1975).

Source: S. A. Werner, R. Colella, A. W. Overhauser and C. F. Eagen, "Observation of the Phase Shift of a Neutron Due to
Precession in a Magnetic Field", Physical Review Letters 35, 1053-1055 (1975), doi:10.1103/PhysRevLett.35.1053.
The paper has no table. The points were read on 2026-12-28 from figure 3, enlarged to 612 dots per inch. The marks of
the field axis are slightly uneven, so each place was compared with the two marks next to it. The reading adds about
0.5 G to the field and about 10 to the counts.

Run: python3 -I fetch.py           writes extract/counts.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "extract/counts.csv"
OUT = os.path.join(HERE, NAME)
HEAD = "# Werner and others (1975), Phys. Rev. Lett. 35, 1053: neutrons with a magnet on one path, read from figure 3\n"

# field in the gap in gauss, count of C2 minus count of C3 in about 40 minutes
POINTS = [
    (-9.6, 2411), (-4.2, 2332), (2.0, 2495), (7.2, 2743), (13.2, 2868), (20.3, 3079), (25.5, 3166), (30.9, 2938),
    (36.6, 3111), (41.9, 2959), (47.9, 2649), (54.6, 2586), (61.0, 2466), (67.7, 2351), (73.0, 2669), (79.7, 2827),
    (85.4, 3028), (92.3, 2968), (97.8, 3030), (104.1, 2789), (110.9, 2585), (118.9, 2590), (125.5, 2625),
    (133.4, 2657), (139.8, 2749), (146.9, 2826), (154.0, 2853), (161.0, 2786), (165.9, 2856), (174.2, 2682),
]


def text():
    return HEAD + "\n".join(["gap_field_G,count_difference"] + [f"{b},{n}" for b, n in POINTS]) + "\n"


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
    print(f"wrote {len(POINTS)} points")


if __name__ == "__main__":
    main()
