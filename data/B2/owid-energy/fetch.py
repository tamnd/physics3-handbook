"""Fetch the energy data of Our World in Data (OWID): primary energy by source, electricity and population by country
and year (B2 Chapter 1, Energy in numbers, and Chapter 13, Scenarios).

Sources, both of Our World in Data, under CC BY 4.0:

- The energy data set of the OWID catalog, https://catalog.ourworldindata.org/energy/owid_energy/owid_energy.csv,
  with its codebook owid_energy.codebook.csv beside it. It counts primary energy as "total energy supply", by physical
  energy content, the method of the Energy Institute Statistical Review of World Energy since its edition of 2025:
  fossil fuels by their heat of combustion, wind, solar and hydro electricity by the energy of the electricity they
  send out, and nuclear electricity by the heat of the reactor, about three times the electricity. Its years run to
  2025. The catalog file is not versioned, so the script checks a few values and SHA256SUMS keeps the hash of the
  extract.
- The last legacy file of the archived repository owid/energy-data, at commit e7897aed55b5 of 27 April 2026, which
  holds the last substitution count of Our World in Data: the electricity of wind, solar, hydro and nuclear is divided
  by the efficiency of a fossil power station of the same year, about 0.41. Its years run to 2024.

Fetched on 2026-12-28. The extract keeps:

- per-person.csv: nineteen countries, Africa and the world, 1965 to 2025, by physical energy content: the population,
  the total energy supply (TWh) and its value per person (kWh), the electricity generated (TWh) and its value per
  person (kWh), and the energy supply and the electricity of each source (TWh).
- countries.csv: every country with an ISO code in 2024 and 2025, with the population, the total energy supply (TWh)
  and its value per person (kWh), by physical energy content; a blank where OWID gives no value.
- substitution-2024.csv: the same places in 2024 by the substitution method of the legacy
  file: the population, the primary energy (TWh), its value per person (kWh), and the primary energy and the
  electricity of each source (TWh).

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/owid-energy.
"""
import csv
import hashlib
import io
import os
import urllib.request

CATALOG = "https://catalog.ourworldindata.org/energy/owid_energy/owid_energy.csv"
LEGACY = ("https://raw.githubusercontent.com/owid/energy-data/"
          "e7897aed55b514b8d16e0a3d8f1518789ac3de31/owid-energy-data.csv")
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "owid-energy")
FILES = ("per-person.csv", "countries.csv", "substitution-2024.csv")
PLACES = ("World", "Vietnam", "China", "India", "Indonesia", "Thailand", "Philippines", "Bangladesh", "Japan",
          "South Korea", "United States", "Brazil", "United Kingdom", "Germany", "France", "Norway", "Iceland",
          "Qatar", "Saudi Arabia", "Pakistan", "Africa")
SOURCES = ("coal", "oil", "gas", "nuclear", "hydro", "solar", "wind", "biofuels",
           "other_renewables_including_bioenergy")
ELEC = ("coal", "oil", "gas", "nuclear", "hydro", "solar", "wind", "bioenergy",
        "other_renewables_excluding_bioenergy")
OLD_SOURCES = ("coal", "oil", "gas", "nuclear", "hydro", "solar", "wind", "biofuel", "other_renewable")
OLD_ELEC = ("coal", "oil", "gas", "nuclear", "hydro", "solar", "wind", "biofuel", "other_renewable_exc_biofuel")


def get(url: str, name: str) -> list[dict]:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    return list(csv.DictReader(io.StringIO(open(path, encoding="utf-8").read())))


def num(r: dict, key: str, digits: int) -> str:
    v = r.get(key, "")
    return "" if v in ("", None) else f"{float(v):.{digits}f}"


def find(rows: list[dict], country: str, year: str) -> dict:
    hit = [r for r in rows if r["country"] == country and r["year"] == year]
    assert len(hit) == 1, (country, year, len(hit))
    return hit[0]


def write(name: str, comment: str, header: list[str], rows: list[list]) -> str:
    path = os.path.join(HERE, "extract", name)
    with open(path, "w", newline="") as f:
        f.write(f"# {comment}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    new = get(CATALOG, "owid_energy.csv")
    old = get(LEGACY, "owid-energy-data-e7897ae.csv")
    vn, w = find(new, "Vietnam", "2025"), find(old, "World", "2024")
    assert abs(float(vn["total_energy_twh"]) - 1305.26) < 0.05, vn["total_energy_twh"]
    assert abs(float(w["primary_energy_consumption"]) - 176737.09) < 0.05, w["primary_energy_consumption"]

    per = []
    for c in PLACES:
        for y in range(1965, 2026):
            r = find(new, c, str(y))
            per.append([c, y, num(r, "population", 0), num(r, "total_energy_twh", 3),
                        num(r, "total_energy_per_capita_kwh", 1), num(r, "electricity_generation_twh", 3),
                        num(r, "electricity_generation_per_capita_kwh", 1)]
                       + [num(r, f"{s}_energy_twh", 3) for s in SOURCES]
                       + [num(r, f"{s}_electricity_twh", 3) for s in ELEC])
    cty = [[r["country"], r["iso_code"], r["year"], num(r, "population", 0), num(r, "total_energy_twh", 3),
            num(r, "total_energy_per_capita_kwh", 1)]
           for r in new if r["year"] in ("2024", "2025") and len(r["iso_code"]) == 3]
    sub = []
    for c in PLACES:
        r = find(old, c, "2024")
        sub.append([c, 2024, num(r, "population", 0), num(r, "primary_energy_consumption", 3),
                    num(r, "energy_per_capita", 1)]
                   + [num(r, f"{s}_consumption", 3) for s in OLD_SOURCES]
                   + [num(r, f"{s}_electricity", 3) for s in OLD_ELEC])
    src = "Our World in Data, CC BY 4.0, by data/B2/owid-energy/fetch.py"
    sums = {
        FILES[0]: write(FILES[0], f"Energy by country and year, total energy supply (physical energy content), from"
                        f" the OWID catalog; {src}; energy in TWh, per person in kWh",
                        ["country", "year", "population", "energy_twh", "energy_per_person_kwh", "elec_twh",
                         "elec_per_person_kwh"] + [f"{s}_energy_twh" for s in SOURCES]
                        + [f"{s}_elec_twh" for s in ELEC], per),
        FILES[1]: write(FILES[1], f"Every country with an ISO code in 2024 and 2025, total energy supply (physical"
                        f" energy content), from the OWID catalog; {src}; energy in TWh, per person in kWh",
                        ["country", "iso_code", "year", "population", "energy_twh", "energy_per_person_kwh"], cty),
        FILES[2]: write(FILES[2], f"Primary energy in 2024, the last substitution count of Our World in Data,"
                        f" from the legacy file of owid/energy-data at commit e7897ae; {src}; energy in TWh,"
                        f" per person in kWh",
                        ["country", "year", "population", "energy_twh", "energy_per_person_kwh"]
                        + [f"{s}_energy_twh" for s in OLD_SOURCES] + [f"{s}_elec_twh" for s in OLD_ELEC], sub),
    }
    path = os.path.join(HERE, "SHA256SUMS")
    old_sums = {}
    if os.path.exists(path):
        old_sums = dict(reversed(line.split()) for line in open(path) if line.strip())
    same = all(old_sums.get(f"extract/{n}", d) == d for n, d in sums.items())
    if old_sums:
        print("the extract is as before" if same else "the extract changed; check the sources")
    if any(f"extract/{n}" not in old_sums for n in sums):
        with open(path, "w") as f:
            for n, d in sums.items():
                f.write(f"{old_sums.get(f'extract/{n}', d)}  extract/{n}\n")
    print(f"{len(per)} rows by year, {len(cty)} rows of countries, {len(sub)} rows by substitution")


if __name__ == "__main__":
    main()
