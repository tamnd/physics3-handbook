"""Write the extract of the tallest mountain on each of eleven bodies of the solar system, and check it (F1 Chapter 11).

Source: the English Wikipedia, "List of tallest mountains in the Solar System", revision 1392363404 of 19 December
2026. Its table gives, for each body, the tallest peaks with the height from the base to the peak, which is not the
height above a datum or above the sea; each row cites the paper or the mission team that measured it. The extract
keeps the tallest peak of eleven bodies: the eight bodies of `data/F1/nasa-planets` that have a peak in the list
(Mercury, Venus, the Earth, the Moon, Mars, Io, Titan and Pluto) and three small bodies (Vesta, Ceres and Iapetus).

Where the list gives a range, `height_km` is its lower end and `low_km` and `high_km` are its ends; where it gives
"at most", the kind is `upper`; where it gives "approx." or "~", the kind is `approx`. The mass and the radius of
the eight large bodies are in `data/F1/nasa-planets`. For the three small bodies, `bodies.csv` gives the mass, the
mean radius, the mean density and the three axes of the infobox of each article: "4 Vesta" revision 1392863929, "Ceres (dwarf
planet)" revision 1391999983 and "Iapetus (moon)" revision 1390220728. For Vesta and Ceres the radius is half of the
mean diameter.

Run: python fetch.py            writes extract/peaks.csv, extract/bodies.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check    checks the extract against SHA256SUMS and the tables, and writes nothing
     python fetch.py --source   reads the four revisions from Wikipedia and checks that each value is in its row
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("peaks.csv", "bodies.csv", "conditions.json")
WIKI = "https://en.wikipedia.org/w/index.php?title={}&oldid={}&action=raw"
LIST = ("List_of_tallest_mountains_in_the_Solar_System", 1392363404)

# body, peak, height in km, low end, high end (empty if the list gives one value), kind, origin
PEAKS = [
    ("Mercury", "Caloris Montes", 3.0, None, None, "upper", "impact"),
    ("Venus", "Maxwell Montes", 6.4, None, None, "value", "tectonic"),
    ("Earth", "Mauna Kea and Mauna Loa", 10.2, None, None, "value", "volcanic"),
    ("Moon", "Southern Farside Mountain", 7.0, None, None, "value", "impact"),
    ("Mars", "Olympus Mons", 21.9, 21.9, 26.0, "range", "volcanic"),
    ("Vesta", "Rheasilvia central peak", 20.0, 20.0, 22.0, "range", "impact"),
    ("Ceres", "Ahuna Mons", 4.0, None, None, "value", "cryovolcanic"),
    ("Io", "Boosaule Montes South", 17.5, 17.5, 18.2, "range", "tectonic"),
    ("Titan", "Mithrim Montes", 3.3, None, None, "upper", "tectonic"),
    ("Iapetus", "equatorial ridge", 20.0, None, None, "approx", "uncertain"),
    ("Pluto", "Tenzing Montes T2", 6.2, None, None, "approx", "tectonic"),
]

# body, mass in kg, mean radius in km, mean density in kg/m^3, the three axes in km, article, revision
BODIES = [
    ("Vesta", 2.59028e20, 261.385, 3460, (569.24, 554.48, 452.46), "4_Vesta", 1392863929),
    ("Ceres", 9.38392e20, 469.72, 2162, (966.42, 962.00, 891.86), "Ceres_(dwarf_planet)", 1391999983),
    ("Iapetus", 1.8056591e21, 734.3, 1089, (1493.4, 1491.4, 1424.2), "Iapetus_(moon)", 1390220728),
]

# the text of each value as the source writes it, for --source
SOURCE_TEXT = {
    "Mercury": "|3|km", "Venus": "|6.4|km", "Earth": "|10.2|km", "Moon": "|7|km", "Mars": "|21.9-26|km",
    "Vesta": "20-22|km", "Ceres": "|4|km", "Io": "|17.5|to|18.2|km", "Titan": "|3.3|km", "Iapetus": "|20|km",
    "Pluto": "|6.2|km",
}
BODY_TEXT = {
    "Vesta": ["2.59028|0.00006|e=20", "522.77|0.1|u=km", "3.460|0.005", "569.24&thinsp;×&thinsp;554.48&thinsp;×&thinsp;452.46"],
    "Ceres": ["9.38392|0.00005|e=20", "939.44|0.015|u=km", "2.1616|0.0025", "966.42 × 962.00 × 891.86"],
    "Iapetus": ["1.8056591|0.0000544|e=21", "734.3|2.8|u=km", "1.0887|0.0127", "1493.4 × 1491.4 × 1424.2"],
}

CONDITIONS = {
    "source": "English Wikipedia, List of tallest mountains in the Solar System, revision 1392363404; "
              "infoboxes of 4 Vesta (1392863929), Ceres (dwarf planet) (1391999983), Iapetus (moon) (1390220728)",
    "peaks.csv": {
        "body": "the body on which the mountain stands",
        "peak": "the name of the tallest peak in the list (ASCII spelling)",
        "height_km": "height from the base to the peak, in km; the lower end where the list gives a range",
        "low_km": "lower end of the range, in km; empty if the list gives one value",
        "high_km": "upper end of the range, in km; empty if the list gives one value",
        "kind": "value, range, upper (the list gives at most this height) or approx (the list marks it approximate)",
        "origin": "the origin that the list gives: impact, tectonic, volcanic, cryovolcanic or uncertain",
    },
    "bodies.csv": {
        "body": "a small body that is not in data/F1/nasa-planets",
        "mass_kg": "mass, in kg",
        "radius_km": "mean radius, in km; for Vesta and Ceres half of the mean diameter",
        "density_kg_m3": "mean density, in kg/m^3, rounded to 1 kg/m^3",
        "axis_a_km, axis_b_km, axis_c_km": "the three axes of the shape, the longest first, in km",
    },
    "rows": {"peaks.csv": len(PEAKS), "bodies.csv": len(BODIES)},
}


def num(x):
    return "" if x is None else f"{x:g}"


def peaks() -> str:
    lines = ["body,peak,height_km,low_km,high_km,kind,origin"]
    for body, peak, h, lo, hi, kind, origin in PEAKS:
        lines.append(f"{body},{peak},{num(h)},{num(lo)},{num(hi)},{kind},{origin}")
    return "\n".join(lines) + "\n"


def bodies() -> str:
    lines = ["body,mass_kg,radius_km,density_kg_m3,axis_a_km,axis_b_km,axis_c_km"]
    for body, m, r, rho, (a, b, c), _, _ in BODIES:
        lines.append(f"{body},{m:.8g},{r:g},{rho},{a:.2f},{b:.2f},{c:.2f}")
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(PEAKS) == 11 and len({r[0] for r in PEAKS}) == 11
    for body, peak, h, lo, hi, kind, origin in PEAKS:
        assert (kind == "range") == (lo is not None) == (hi is not None)
        assert lo is None or (lo == h and hi > lo)
        assert 1 < h < 30 and kind in ("value", "range", "upper", "approx")
    for body, m, r, rho, (a, b, c), _, _ in BODIES:
        assert a >= b >= c and c < 2 * r < a
        dens = m / (4 / 3 * 3.141592653589793 * (r * 1e3) ** 3)
        assert abs(dens / rho - 1) < 0.03, (body, dens)


def wiki(title, rev):
    req = urllib.request.Request(WIKI.format(title, rev), headers={"User-Agent": "Mozilla/5.0 (data check)"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8")


ANCHOR = {
    "Mercury": "|Mercury]]", "Venus": "|Venus]]", "Earth": "|Earth]]", "Moon": "|Moon]]", "Mars": "|Mars]]",
    "Vesta": "|Vesta]]", "Ceres": "|Ceres]]", "Io": "|Io]]", "Titan": "|Titan]]", "Iapetus": "|Iapetus]]",
    "Pluto": "[[Pluto]]",
}


def source():
    text = wiki(*LIST)
    start = text.index("{|")
    at = [text.index(ANCHOR[r[0]], start) for r in PEAKS]
    assert at == sorted(at), at
    ends = at[1:] + [len(text)]
    bad = [r[0] for r, i, j in zip(PEAKS, at, ends) if SOURCE_TEXT[r[0]] not in text[i:j]]
    for body, _, _, _, _, title, rev in BODIES:
        t = wiki(title, rev)
        bad += [f"{body}:{s}" for s in BODY_TEXT[body] if s not in t]
    print("source ok" if not bad else f"not found: {', '.join(bad)}")
    return not bad


if __name__ == "__main__":
    checks()
    if "--source" in sys.argv:
        sys.exit(0 if source() else 1)
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "peaks.csv")).read() == peaks(), "peaks.csv differs from the table"
        assert open(os.path.join(OUT, "bodies.csv")).read() == bodies(), "bodies.csv differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "peaks.csv"), "w").write(peaks())
    open(os.path.join(OUT, "bodies.csv"), "w").write(bodies())
    with open(os.path.join(OUT, "conditions.json"), "w") as f:
        json.dump(CONDITIONS, f, indent=1)
        f.write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{len(PEAKS)} peaks, {len(BODIES)} small bodies")
