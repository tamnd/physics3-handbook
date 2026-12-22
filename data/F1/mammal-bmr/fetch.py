"""Fetch the basal metabolic rate, the body mass and the maximum length of life of mammals from AnAge (F1 Chapter 8).

Source: AnAge, the Database of Animal Ageing and Longevity, of the Human Ageing Genomic Resources (HAGR), Build 15
of 3 July 2023, https://genomics.senescence.info/species/ , as the file anage_data.txt in
https://genomics.senescence.info/species/dataset.zip . HAGR is under the licence CC BY 3.0.

The script keeps the mammals (class Mammalia) and writes two files:

- extract/bmr.csv: each mammal with both a metabolic rate and the body mass at which it was measured. AnAge gives
  the resting (basal) metabolic rate in watts and the body mass in grams, with the body temperature in kelvin
  where it is known; most of the values come from the compilations of resting metabolic rate that AnAge cites.
- extract/longevity.csv: each mammal with both a maximum length of life (in years) and an adult body mass (in
  grams), with the quality of the record of longevity (low, acceptable, high) and the size of the sample.

Run: python fetch.py           downloads dataset.zip, writes the two files and SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and writes nothing
The script needs only the Python standard library.
"""
import csv
import hashlib
import io
import json
import os
import sys
import urllib.request
import zipfile

URL = "https://genomics.senescence.info/species/dataset.zip"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("bmr.csv", "longevity.csv", "conditions.json")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def rows():
    req = urllib.request.Request(URL, headers={"User-Agent": "physics3-handbook data fetch"})
    with urllib.request.urlopen(req, timeout=300) as r:
        raw = r.read()
    z = zipfile.ZipFile(io.BytesIO(raw))
    text = z.read("anage_data.txt").decode("latin-1")
    rd = list(csv.reader(io.StringIO(text), delimiter="\t"))
    head = rd[0]
    out = [dict(zip(head, x)) for x in rd[1:] if len(x) == len(head)]
    return hashlib.sha256(raw).hexdigest(), out


def number(s):
    return float(s) if s.strip() else None


def main():
    zsha, recs = rows()
    mam = [r for r in recs if r["Class"] == "Mammalia"]
    bmr, lon = [], []
    for r in mam:
        name = f'{r["Genus"]} {r["Species"]}'
        w, m = number(r["Metabolic rate (W)"]), number(r["Body mass (g)"])
        if w is not None and m is not None:
            t = number(r["Temperature (K)"])
            bmr.append((name, r["Common name"], r["Order"], m, w, "" if t is None else t))
        y, a = number(r["Maximum longevity (yrs)"]), number(r["Adult weight (g)"])
        if y is not None and a is not None:
            lon.append((name, r["Common name"], r["Order"], a, y, r["Data quality"], r["Sample size"]))
    bmr.sort()
    lon.sort()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "bmr.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["species", "common_name", "order", "body_mass_g", "metabolic_rate_W", "temperature_K"])
        w.writerows(bmr)
    with open(os.path.join(OUT, "longevity.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["species", "common_name", "order", "adult_mass_g", "max_longevity_yr", "data_quality",
                    "sample_size"])
        w.writerows(lon)
    cond = {
        "source": "AnAge Build 15 (2023-07-03), Human Ageing Genomic Resources, CC BY 3.0",
        "url": URL,
        "sha256_of_dataset_zip": zsha,
        "bmr.csv": {
            "rows": len(bmr),
            "species": "genus and species",
            "body_mass_g": "the body mass at which the metabolic rate was measured, g",
            "metabolic_rate_W": "the resting (basal) metabolic rate, W",
            "temperature_K": "the body temperature, K, where AnAge gives it",
        },
        "longevity.csv": {
            "rows": len(lon),
            "adult_mass_g": "the adult body mass, g",
            "max_longevity_yr": "the maximum length of life on record, years",
            "data_quality": "the quality of the record of longevity that AnAge gives",
            "sample_size": "the size of the sample behind the record, as AnAge gives it",
        },
    }
    json.dump(cond, open(os.path.join(OUT, "conditions.json"), "w"), indent=1)
    open(os.path.join(OUT, "conditions.json"), "a").write("\n")
    return len(bmr), len(lon)


if __name__ == "__main__":
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    nb, nl = main()
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{nb} mammals with a metabolic rate, {nl} with a maximum length of life")
