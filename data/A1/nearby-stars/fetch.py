"""Fetch the stars within 10 parsecs of the Sun, and the Hipparcos parallaxes of some bright stars, for A1 chapter 6.

Source 1: "The 10 parsec sample in the Gaia era", by C. Reyle et al., A&A 650, A201 (2021), catalogue J/A+A/650/A201
of the CDS, table tablea1, in the version of 25 August 2023. The authors built it from the Gaia Catalogue of Nearby
Stars (GCNS) of Gaia EDR3 and from the literature. Fetched on 2026-12-22 from the VizieR mirror at the Harvard-Smithsonian
Center for Astrophysics, because the CDS server did not answer.

Source 2: "Hipparcos, the new reduction of the raw data", by F. van Leeuwen, A&A 474, 653 (2007), catalogue I/311/hip2
of the CDS, for the parallaxes; and "The Hipparcos and Tycho catalogues", ESA SP-1200 (1997), catalogue I/239/hip_main,
for the V magnitude, the HD number and the spectral type of the same stars. Same mirror.

Extract 1, extract/nearby-stars.csv: every star, white dwarf and brown dwarf of the 10 pc sample, one row each, without
the planets. Each row has the number of the system, the name of the object, its common name, its type (* a star of the
main sequence earlier than M, LM a low-mass star, WD a white dwarf, BD a brown dwarf; a ? marks a candidate), the right
ascension and declination of J2000 in degrees, the parallax and its error in milliarcseconds (mas), the bibcode of
the parallax, the V and Gaia G magnitudes where the catalogue has them, and the spectral type. The parallax of a
companion that has none of its own is the parallax of its primary; the column plx_ref then reads FROM:<primary>.

Extract 2, extract/hipparcos-stars.csv: the Hipparcos parallaxes of three groups of stars, the 22 stars of the sky with
V magnitude 1.5 or brighter (group bright), the stars of Orion of the figure fig:tel-orion (group orion) and the seven
stars of the Big Dipper (group dipper). Each row has the group, the HIP and HD numbers, the proper name, the right
ascension and declination in degrees (ICRS, epoch 1991.25), the parallax and its error in mas, the V magnitude of
Hipparcos and the spectral type. The script checks each star by its HD number.

Run: python3 -I fetch.py [DIR]  (standard library only). The downloads go to DIR, by default
$XDG_CACHE_HOME/physics3/nearby-stars. The script writes the two extracts and compares them with SHA256SUMS.
"""
import csv
import hashlib
import os
import sys
import urllib.parse
import urllib.request

MIRROR = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nearby-stars")

TEN = ("tablea1.tsv", {"-source": "J/A+A/650/A201/tablea1", "-out.max": "unlimited", "-sort": "-plx",
                       "-out": "Seq,Sys,Name,ObjType,ObjName,plx,e_plx,r_plx,SpType,Vmag,Gmag,Common,_RA.icrs,_DE.icrs"})

# group, HIP, HD, proper name (IAU Working Group on Star Names)
HIP_STARS = [
    ("bright", 32349, 48915, "Sirius"), ("bright", 30438, 45348, "Canopus"), ("bright", 69673, 124897, "Arcturus"),
    ("bright", 71683, 128620, "Rigil Kentaurus"), ("bright", 91262, 172167, "Vega"),
    ("bright", 24608, 34029, "Capella"), ("bright", 24436, 34085, "Rigel"), ("bright", 37279, 61421, "Procyon"),
    ("bright", 7588, 10144, "Achernar"), ("bright", 27989, 39801, "Betelgeuse"), ("bright", 68702, 122451, "Hadar"),
    ("bright", 97649, 187642, "Altair"), ("bright", 21421, 29139, "Aldebaran"), ("bright", 80763, 148478, "Antares"),
    ("bright", 65474, 116658, "Spica"), ("bright", 37826, 62509, "Pollux"), ("bright", 113368, 216956, "Fomalhaut"),
    ("bright", 62434, 111123, "Mimosa"), ("bright", 102098, 197345, "Deneb"), ("bright", 60718, 108248, "Acrux"),
    ("bright", 49669, 87901, "Regulus"), ("bright", 33579, 52089, "Adhara"),
    ("orion", 27989, 39801, "Betelgeuse"), ("orion", 24436, 34085, "Rigel"), ("orion", 25336, 35468, "Bellatrix"),
    ("orion", 27366, 38771, "Saiph"), ("orion", 26207, 36861, "Meissa"), ("orion", 25930, 36486, "Mintaka"),
    ("orion", 26311, 37128, "Alnilam"), ("orion", 26727, 37742, "Alnitak"), ("orion", 26241, 37043, "Hatysa"),
    ("dipper", 54061, 95689, "Dubhe"), ("dipper", 53910, 95418, "Merak"), ("dipper", 58001, 103287, "Phecda"),
    ("dipper", 59774, 106591, "Megrez"), ("dipper", 62956, 112185, "Alioth"), ("dipper", 65378, 116656, "Mizar"),
    ("dipper", 67301, 120315, "Alkaid"),
]


def get(name: str, query: dict) -> list[dict]:
    """Download one VizieR table (once) into RAW and return its rows as dicts of stripped strings."""
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        url = MIRROR + urllib.parse.urlencode(query, safe=",")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    lines = [ln.rstrip("\n").split("\t") for ln in open(path, encoding="utf-8")
             if not ln.startswith("#") and ln.strip()]
    head = [h.strip() for h in lines[0]]
    assert lines[2][0].startswith("---"), "not a VizieR tsv table"
    return [dict(zip(head, (x.strip() for x in r))) for r in lines[3:]]


def write(name: str, comment: str, head: list, rows: list):
    """Write one extract and compare it with its line of SHA256SUMS (or add the line)."""
    out = os.path.join(HERE, "extract", name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", newline="") as f:
        f.write(f"# {comment}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    digest = hashlib.sha256(open(out, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    lines = open(sums).read().splitlines() if os.path.exists(sums) else []
    old = [ln.split()[0] for ln in lines if ln.endswith("extract/" + name)]
    if old:
        print(f"{name} is as before" if old[0] == digest else
              f"{name} changed: SHA-256 {digest}, before {old[0]}; check the catalogue")
    else:
        with open(sums, "a") as f:
            f.write(f"{digest}  extract/{name}\n")


def ten_parsecs():
    rows = [r for r in get(*TEN) if r["ObjType"] != "Planet"]
    assert len(rows) == 477, len(rows)
    rows.sort(key=lambda r: (-float(r["plx"]), int(r["Seq"])))
    first = rows[0]
    assert first["ObjName"] == "Proxima Cen" and abs(float(first["plx"]) - 768.07) < 0.01, first
    sirius = [r for r in rows if r["ObjName"] == "alf CMa A"][0]
    assert sirius["Vmag"] == "-1.460" and abs(float(sirius["plx"]) - 379.21) < 0.01, sirius
    out = [(r["Sys"], r["ObjName"], r["Common"], r["ObjType"], f"{float(r['_RA.icrs']):.5f}",
            f"{float(r['_DE.icrs']):.5f}", f"{float(r['plx']):.4f}", r["e_plx"] and f"{float(r['e_plx']):.4f}",
            r["r_plx"], r["Vmag"] and f"{float(r['Vmag']):.3f}", r["Gmag"] and f"{float(r['Gmag']):.3f}",
            r["SpType"]) for r in rows]
    write("nearby-stars.csv", "The 10 parsec sample (Reyle et al. 2021, A&A 650, A201; CDS J/A+A/650/A201, version"
          " of 2023-08-25), by data/A1/nearby-stars/fetch.py; without the planets; J2000; parallax in mas",
          ["sys", "name", "common", "type", "ra_deg", "dec_deg", "plx_mas", "e_plx_mas", "plx_ref", "vmag", "gmag",
           "sptype"], out)
    within = sum(float(r["plx"]) >= 100 for r in rows)
    systems = len({r["Sys"] for r in rows})
    print(f"10 pc sample: {len(rows)} objects in {systems} systems; {within} have a parallax of 100 mas or more")


def hipparcos():
    hips = ",".join(str(h) for h in sorted({s[1] for s in HIP_STARS}))
    new = {int(r["HIP"]): r for r in get("hip2.tsv", {"-source": "I/311/hip2", "-out": "HIP,Plx,e_Plx,RArad,DErad",
                                                      "HIP": hips, "-out.max": "unlimited"})}
    old = {int(r["HIP"]): r for r in get("hip_main.tsv", {"-source": "I/239/hip_main", "-out": "HIP,HD,Vmag,SpType",
                                                          "HIP": hips, "-out.max": "unlimited"})}
    out = []
    for group, hip, hd, name in HIP_STARS:
        n, o = new[hip], old[hip]
        assert int(o["HD"]) == hd, (name, hip, o["HD"])
        out.append((group, hip, hd, name, f"{float(n['RArad']):.5f}", f"{float(n['DErad']):.5f}",
                    f"{float(n['Plx']):.2f}", f"{float(n['e_Plx']):.2f}", f"{float(o['Vmag']):.2f}", o["SpType"]))
    write("hipparcos-stars.csv", "Hipparcos new reduction (van Leeuwen 2007; CDS I/311/hip2) for the parallax, and"
          " Hipparcos catalogue (ESA 1997; CDS I/239) for V, HD and the spectral type, by"
          " data/A1/nearby-stars/fetch.py; ICRS positions of epoch 1991.25 in degrees; parallax in mas",
          ["group", "hip", "hd", "name", "ra_deg", "dec_deg", "plx_mas", "e_plx_mas", "vmag", "sptype"], out)
    for g in ("bright", "orion", "dipper"):
        print(f"{g}: {sum(r[0] == g for r in out)} stars")


def main():
    os.makedirs(RAW, exist_ok=True)
    ten_parsecs()
    hipparcos()


if __name__ == "__main__":
    main()
