"""Fetch the mass, the radius, the density and the orbit of the Sun, the planets and the large moons (F1 Chapters 2, 4
and 11).

Source: the fact sheets of the NASA Space Science Data Coordinated Archive (NSSDCA), Goddard Space Flight Center, by
David R. Williams: the Planetary Fact Sheet (Metric) for the eight planets, the Moon and Pluto; the Jovian Satellite
Fact Sheet for Io, Europa, Ganymede and Callisto; the Saturnian Satellite Fact Sheet for Titan; and the Sun Fact Sheet
for the Sun. The script reads the HTML tables of the four pages and keeps, for each body, the body that it orbits, the
mass in kg, the mean radius in km, the mean density in kg/m^3, the semi-major axis of its orbit in km and the orbital
period in days.

For the planets, the Moon and Pluto the radius is half of the diameter of the Planetary Fact Sheet, which is the
diameter at the equator. For the moons of Jupiter and Saturn it is the mean radius of the satellite sheet, and for
the Sun the volumetric mean radius. For the planets and Pluto the orbit is the "Distance from Sun" of the sheet, which
the notes of the sheet give as the semi-major axis; for the Moon and the other moons it is the orbit about the planet.
The Sun has no orbit in the table.

Run: python fetch.py           writes extract/planets.csv and SHA256SUMS
     python fetch.py --check   checks extract/planets.csv against SHA256SUMS and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import html
import math
import os
import re
import sys
import urllib.request

BASE = "https://nssdc.gsfc.nasa.gov/planetary/factsheet/"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "planets.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
PLANETS = ["Mercury", "Venus", "Earth", "Moon", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]


def page(name):
    """The text of a fact sheet: tags removed, one cell or line on each line."""
    req = urllib.request.Request(BASE + name, headers={"User-Agent": "physics3-handbook data fetch"})
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read().decode("latin-1")
    t = re.sub(r"<[^>]+>", "\n", raw)
    t = html.unescape(t).replace("\xa0", " ")
    return [ln.strip() for ln in t.split("\n") if ln.strip()]


def number(s):
    return float(s.replace(",", "").rstrip(".*"))


def planetary():
    lines = page("index.html")
    rows = {}
    for key, label in [("mass", "Mass"), ("diameter", "Diameter"), ("density", "Density"),
                       ("distance", "Distance from Sun"), ("period", "Orbital Period")]:
        k = lines.index(label)
        while not lines[k].endswith(")"):      # the unit of the row ends with ")": (10, 24, kg) or (km)
            k += 1
        cells = lines[k + 1:k + 11]
        assert all(re.match(r"^[0-9.,]+\*?$", x) for x in cells), (label, cells)
        rows[key] = [number(x) for x in cells]
    out = []
    for i, name in enumerate(PLANETS):
        parent = "Earth" if name == "Moon" else "Sun"
        out.append((name, parent, rows["mass"][i] * 1e24, rows["diameter"][i] / 2, rows["density"][i],
                    rows["distance"][i] * 1e6, rows["period"][i]))
    return out


def satellites(sheet, parent, names):
    """The bulk table (mass in 1e20 kg, mean radius in km, density) and the orbit table (semi-major axis in 1e3 km,
    period in days) of a satellite sheet. Each moon has two rows that start with its name: bulk first, orbit second."""
    lines = page(sheet)
    out = []
    for name in names:
        starts = [i for i, ln in enumerate(lines) if ln.startswith(name + " (")]
        bulk, orbit = starts[0], starts[1]
        mass, radius, density = (number(x) for x in lines[bulk + 1:bulk + 4])
        a = number(lines[orbit + 1])
        rev = lines[orbit + 2:orbit + 4]
        period = number(rev[1])
        out.append((name, parent, mass * 1e20, radius, density, a * 1e3, period))
    return out


def sun():
    lines = page("sunfact.html")

    def value(label):
        k = next(i for i, ln in enumerate(lines) if ln.startswith(label))
        while not lines[k].endswith(")"):      # the unit of the row ends with ")": (10, 24, kg) or (km)
            k += 1
        return number(lines[k + 1])

    return [("Sun", "", value("Mass (10") * 1e24, value("Volumetric mean radius"), value("Mean density"), None, None)]


def write():
    rows = sun() + planetary() + satellites("joviansatfact.html", "Jupiter", ["Io", "Europa", "Ganymede", "Callisto"])
    rows += satellites("saturniansatfact.html", "Saturn", ["Titan"])
    got = {r[0]: r for r in rows}

    def near(row, want):
        return all(math.isclose(x, y, rel_tol=1e-9) for x, y in zip(row[2:2 + len(want)], want))

    assert near(got["Sun"], (1.9884e30, 695700, 1408)), got["Sun"]
    assert near(got["Earth"], (5.97e24, 6378, 5514, 149.6e6, 365.2)), got["Earth"]
    assert near(got["Jupiter"], (1898e24,)) and near(got["Moon"], (0.073e24, 1737.5, 3340, 0.384e6)), got["Moon"]
    assert near(got["Ganymede"], (1481.9e20, 2631.2, 1940, 1070.4e3, 7.154553)), got["Ganymede"]
    assert near(got["Titan"], (1345.5e20, 2575, 1880, 1221.87e3, 15.945421)), got["Titan"]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# NSSDCA fact sheets of the Sun, the planets and the large moons (D. R. Williams), by data/F1/nasa-planets/fetch.py.\n")
        fh.write("# mass in kg; radius in km (planets, Moon, Pluto: half the equatorial diameter; moons: mean radius; Sun: volumetric mean);\n")
        fh.write("# density in kg/m^3; a: semi-major axis of the orbit about the parent in km; period: orbital period in days.\n")
        fh.write("body,parent,mass_kg,radius_km,density_kg_m3,a_km,period_d\n")
        for name, parent, mass, radius, density, a, period in rows:
            a_s = "" if a is None else f"{a:.6g}"
            p_s = "" if period is None else f"{period:.9g}"
            fh.write(f"{name},{parent},{mass:.5g},{radius:.6g},{density:.5g},{a_s},{p_s}\n")
    with open(OUT, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    with open(SUMS, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"{digest}  extract/planets.csv\n")
    print(f"wrote {OUT} ({len(rows)} rows), SHA-256 {digest}")


def check():
    with open(SUMS, encoding="utf-8") as fh:
        want = fh.read().split()[0]
    with open(OUT, "rb") as fh:
        got = hashlib.sha256(fh.read()).hexdigest()
    if got != want:
        sys.exit(f"extract/planets.csv has the SHA-256 {got}, not {want}")
    print("extract/planets.csv agrees with SHA256SUMS")


if __name__ == "__main__":
    check() if "--check" in sys.argv[1:] else write()
