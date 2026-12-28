"""Fetch the sources of the fizeau-1851 data set, check them and write the extract.

H. Fizeau, "Sur les hypotheses relatives a l'ether lumineux, et sur une experience qui parait demontrer que le
mouvement des corps change la vitesse avec laquelle la lumiere se propage dans leur interieur", Comptes rendus
hebdomadaires des seances de l'Academie des sciences 33, 349-355 (1851).

The PDF is a scan of the printed pages without a text layer, kept by the Academie des sciences. Fetched 2026-12-28.
The values are typed by eye:
  page 352: two glass tubes, 5.3 mm wide inside and 1.487 m long; the water is driven by compressed air, at a
  pressure that could pass two atmospheres; its speed is the volume that flows in one second divided by the cross
  section of a tube.
  page 353: the shift is noticeable at 2 m/s and well measurable from 4 to 7 m/s. At 7.059 m/s the mean of nineteen
  fairly concordant observations gave 0.23 fringe for the simple shift, so 0.46 for the double shift. For an ether
  fixed to the molecules of the body (full drag) the double shift would be 0.92, for a free ether zero, and for the
  partial drag of Fresnel 0.40.
  page 354: air moving at 25 m/s gave no sensible shift; full drag would give a double shift of 0.82, and the drag
  of Fresnel 0.000465.

A. A. Michelson and E. W. Morley, "Influence of motion of the medium on the velocity of light", American Journal
of Science 31, 377-386 (1886). The scan is the file MichelsonMorley1886.djvu of Wikimedia Commons, transcribed and
proofread on Wikisource. Fetched 2026-12-28. The values are typed from pages 383 to 385 of the journal:
  the axis speed is 1.165 times the mean speed, from the profile v = (1 - x^2)^0.165;
  three series: l = 3.022 m at 8.72 m/s, and l = 6.151 m at 7.65 m/s and at 5.67 m/s; their double shifts reduced
  to a tube of 10 m and 1 m/s are 0.1858, 0.1838 and 0.1800, with the weighted mean 0.1840;
  for water x = 0.434 with a possible error of 0.02, against (n^2 - 1)/n^2 = 0.437;
  air at 25 m/s gave about 1/100 of a fringe, smaller than the probable error.

The script checks the SHA-256 of both scans, that the double shift is twice the simple one, that the ratios of
Fizeau's predictions give the drag coefficients 0, 0.435 and 1, that 0.437 is 1 - 1/1.333^2, that Fizeau's two
predictions for air fit an index near 1.0003, and that the profile of Michelson and Morley gives the factor 1.165.
Then it writes extract/fizeau1851.csv, extract/michelson-morley-1886.csv and SHA256SUMS.

Run: python3 -I fetch.py  (standard library only). The scans go to a cache outside the repository,
$XDG_CACHE_HOME/physics3/fizeau-1851.
"""
import csv
import hashlib
import os
import urllib.request

SOURCES = [
    ("CR1851_p349.pdf", "https://www.academie-sciences.fr/pdf/dossiers/Fizeau/Fizeau_pdf/CR1851_p349.pdf",
     "4ee44aa7c2588302e57aa375a33e5abaac2ef0363235ba36a58b8b60868b7202"),
    ("MichelsonMorley1886.djvu", "https://upload.wikimedia.org/wikipedia/commons/b/b0/MichelsonMorley1886.djvu",
     "ff676a028377f8c1afe54385e7eca7303b9aa6b0775b4f36a9c6b45b94b81aa5"),
]
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "fizeau-1851")

# quantity, value, unit, page of the Comptes rendus 33
FIZEAU = [
    ("tube_length", 1.487, "m", 352),
    ("tube_inner_diameter", 5.3, "mm", 352),
    ("water_speed", 7.059, "m/s", 353),
    ("observations", 19, "", 353),
    ("simple_shift_observed", 0.23, "fringe", 353),
    ("double_shift_observed", 0.46, "fringe", 353),
    ("double_shift_full_drag", 0.92, "fringe", 353),
    ("double_shift_fresnel", 0.40, "fringe", 353),
    ("double_shift_free_ether", 0.0, "fringe", 353),
    ("air_speed", 25.0, "m/s", 354),
    ("air_double_shift_full_drag", 0.82, "fringe", 354),
    ("air_double_shift_fresnel", 0.000465, "fringe", 354),
]
# series, tube length in m, axis speed in m/s, double shift reduced to 10 m and 1 m/s; American Journal of Science 31
MM_SERIES = [(1, 3.022, 8.72, 0.1858), (2, 6.151, 7.65, 0.1838), (3, 6.151, 5.67, 0.1800)]
MM_MEAN = 0.1840
MM_X, MM_X_ERR, MM_FRESNEL = 0.434, 0.02, 0.437
MM_AXIS_FACTOR, MM_PROFILE_POWER = 1.165, 0.165


def fetch():
    os.makedirs(RAW, exist_ok=True)
    for name, url, sha in SOURCES:
        path = os.path.join(RAW, name)
        if not os.path.exists(path):
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
            with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
        print(name, "sha256", digest)
        if digest != sha:
            print("the file differs from the one the values were typed from: check the values by eye")
    print("the scans have no checked text layer: the typed values are checked by eye against the pages")


def check_numbers():
    v = {q: x for q, x, _, _ in FIZEAU}
    assert abs(2 * v["simple_shift_observed"] - v["double_shift_observed"]) < 1e-12
    full = v["double_shift_full_drag"]
    assert round(v["double_shift_observed"] / full, 2) == 0.50
    f_fresnel = v["double_shift_fresnel"] / full
    assert round(f_fresnel, 3) == 0.435
    f_water = 1 - 1 / 1.333 ** 2
    assert round(f_water, 3) == 0.437 == MM_FRESNEL
    assert abs(f_fresnel - f_water) < 0.005
    f_air = v["air_double_shift_fresnel"] / v["air_double_shift_full_drag"]
    n_air = 1 / (1 - f_air) ** 0.5
    assert 1.00025 < n_air < 1.00032, n_air
    # the double shift of eq. lrt-fizeau-shift, 8 L n^2 f w / (lambda c), for full drag at 530 nm
    full_530 = 8 * v["tube_length"] * 1.333 ** 2 * v["water_speed"] / (530e-9 * 2.998e8)
    assert abs(full_530 / full - 1) < 0.03, full_530
    # Michelson and Morley: the mean of (1 - x^2)^k over the disc is 1/(1 + k)
    k, steps = MM_PROFILE_POWER, 200000
    mean = sum(2 * ((i + 0.5) / steps) * (1 - ((i + 0.5) / steps) ** 2) ** k for i in range(steps)) / steps
    assert round(1 / mean, 3) == MM_AXIS_FACTOR, 1 / mean
    assert min(s[3] for s in MM_SERIES) <= MM_MEAN <= max(s[3] for s in MM_SERIES)
    assert abs(MM_X - MM_FRESNEL) < MM_X_ERR
    print("the shifts, the drag coefficients 0.50, 0.435 and 0.437, the index of air", round(n_air, 5),
          "and the factor 1.165 agree with the printed values")


def main():
    fetch()
    check_numbers()
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", "fizeau1851.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["quantity", "value", "unit", "page"])
        for row in FIZEAU:
            w.writerow(row)
    with open(os.path.join(HERE, "extract", "michelson-morley-1886.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["series", "tube_length_m", "axis_speed_m_s", "double_shift_10m_1ms"])
        for row in MM_SERIES:
            w.writerow(row)
        w.writerow(["weighted_mean", "", "", MM_MEAN])
    names = ["extract/fizeau1851.csv", "extract/michelson-morley-1886.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for name, _, sha in SOURCES:
            f.write(sha + "  " + name + "\n")  # the sources, kept in the cache
        for n in names:
            f.write(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() + "  " + n + "\n")
    print("wrote", ", ".join(names), "and SHA256SUMS")


if __name__ == "__main__":
    main()
