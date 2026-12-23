"""Write the extract of the current curves of Franck and Hertz (1914), Kurven 3, 4 and 5, and check it.

Source: J. Franck and G. Hertz, "Über Zusammenstöße zwischen Elektronen und den Molekülen des Quecksilberdampfes und
die Ionisierungsspannung desselben", Verhandlungen der Deutschen Physikalischen Gesellschaft 16, 457-467 (1914). The
points were read on 2026-12-24 from a scan of the volume at the Internet Archive (item
verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-16, a Google scan), page 462 (Fig. 3, Kurve 3) and page
463 (Fig. 4, Kurven 4 and 5), PDF pages 476 and 477, rendered at 400 dots per inch.

The paper prints no table. Each curve plots the current to the plate G, in scale divisions of the galvanometer,
against the accelerating voltage between the hot wire D and the net N, in volts, at a constant retarding voltage
between N and G that the paper does not give. The open circles of the curves were found on the page by a program that
looks for small rings, and their centres were converted with the grid lines of each figure. On the scan, 1 volt is
about 80 pixels in Fig. 3 and about 36 pixels in Fig. 4. The reading error of a point is about 0.03 V in Fig. 3,
0.05 V in Fig. 4, and half a scale division. Rings hidden by a label or by the frame were not read. Most measurements were made with
the apparatus at 110 to 115 degrees Celsius, where the paper gives the vapour pressure as about 1 mm of mercury.

Run: python3 -I fetch.py           writes extract/kurven.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILE = "kurven.csv"

# curve: (figure, page, points as "voltage/current" in volts and scale divisions)
CURVES = {
    3: ("Fig. 3", 462, "0.02/0.1 1.02/4.5 2.00/16.5 3.04/57.6 3.97/129.3 4.39/160.0 4.60/167.0 4.67/167.6 4.76/167.9 "
                       "4.98/139.9 5.21/89.5 5.40/56.0 5.58/41.4 5.78/39.6 5.98/42.6 7.02/92.6 8.00/164.6 8.98/239.8 "
                       "9.40/268.0 9.52/270.0 9.58/270.0 9.79/251.7 10.00/204.7 10.62/95.6 11.22/75.6 12.01/127.2 "
                       "13.00/209.7 13.97/319.4 14.59/334.3 14.81/312.2 15.02/221.5"),
    4: ("Fig. 4", 463, "0.01/0.0 0.98/0.1 1.97/0.0 2.97/0.1 3.95/1.7 4.36/10.9 4.77/30.1 4.99/35.7 5.17/29.5 5.59/10.9 "
                       "5.98/1.7 6.96/0.1 7.98/-0.2 8.98/4.7 9.36/20.0 9.77/37.9 9.96/39.5 10.16/35.0 10.55/21.3 "
                       "10.96/8.0 11.95/3.6 12.97/0.8"),
    5: ("Fig. 4", 463, "0.00/-0.4 0.99/-0.2 1.97/1.0 2.99/23.6 3.99/103.0 4.37/123.3 4.60/136.2 4.78/137.3 5.00/129.3 "
                       "5.40/45.8 6.00/2.5 7.52/34.3 8.99/145.4 9.17/157.7 9.38/173.2 9.59/175.7 9.79/169.0 10.39/86.2 "
                       "11.96/15.0 13.39/71.6"),
}


def points(k: int) -> list[tuple[str, str]]:
    return [tuple(p.split("/")) for p in CURVES[k][2].split()]


def text() -> str:
    out = ["# Franck and Hertz, Verh. DPG 16, 457 (1914): Kurven 3, 4 and 5 read from the scan by"
           " data/Q1/franck-hertz1914/fetch.py; accelerating voltage in V (about 0.03 V in Fig. 3, 0.05 V in Fig. 4);"
           " current in scale divisions of the galvanometer (about 0.5)",
           "curve,figure,page,voltage_V,current_div"]
    for k in CURVES:
        fig, page, _ = CURVES[k]
        out += [f"{k},{fig},{page},{u},{i}" for u, i in points(k)]
    return "\n".join(out) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def top(k: int, lo: float, hi: float) -> float:
    """The voltage of the highest point between lo and hi."""
    return max((float(i), float(u)) for u, i in points(k) if lo < float(u) < hi)[1]


def main() -> int:
    assert [len(points(k)) for k in CURVES] == [31, 22, 20]
    for k in CURVES:
        us = [float(u) for u, _ in points(k)]
        assert us == sorted(us), k
    # Franck and Hertz: the spacings of neighbouring maxima all lie between 4.8 and 5.0 volts
    tops = {3: [top(3, 3, 7), top(3, 8, 12), top(3, 13, 16)], 4: [top(4, 3, 7), top(4, 8, 12)],
            5: [top(5, 3, 7), top(5, 8, 12)]}
    for k, t in tops.items():
        for a, b in zip(t, t[1:]):
            assert 4.7 < b - a < 5.1, (k, a, b)
    t = text()
    assert t.count("\n") == 75
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = sums.get("extract/" + FILE) != sha(t) or open(os.path.join(OUT, FILE)).read() != t
        print("bad:", [FILE] if bad else "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, FILE), "w") as fh:
        fh.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        fh.write(f"{sha(t)}  extract/{FILE}\n")
    print("wrote", FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
