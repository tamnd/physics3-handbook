"""Write the extract of the risk of death of a pedestrian against the impact speed, and check it (B1 Chapter 12).

Source: D. C. Richards, "Relationship between speed and risk of fatal injury: pedestrians and car occupants", Road
Safety Web Publication No. 16, Department for Transport, London, September 2010 (Transport Research Laboratory), in
the National Archives at ARCHIVE below; the copy read is MIRROR below, with the SHA-256 of the PDF.

The report prints its tables as text in a PDF, so there is no data file to download. The numbers below were typed from
it. The sample: 197 pedestrians hit by the front of a car in Great Britain from 2000 to 2009, of all ages (with some of
unknown age), 66 of them killed, from the On the Spot (OTS) study and the police fatal files. Richards weighted the
sample to the national casualties of 2005 to 2007 and fitted a logistic curve, P = 1 / (1 + exp(-z)) with
z = B0 + B1 v and v the impact speed in km/h.

- risk.csv: Table A2.2, page 38: the risk at 20 to 70 mph from the logistic fit, with its 95 percent range, and the
  estimate of the Bayesian method of the same appendix.
- fit.csv: the two coefficients of the logistic fit, Appendix 2, page 36.
- weights.csv: Table 2.2, page 9: the national casualties (mean of 2005 to 2007), the sample and the weights.
- studies.csv: Table 4.1, page 25: the risk at 30 and 40 mph from three samples fitted in the same way.

Run: python3 -I fetch.py           writes the four files of extract/, then SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
     python3 -I fetch.py --pdf     downloads the report to $XDG_CACHE_HOME/physics3/pedestrian-risk and checks its hash
The script needs only the Python standard library.
"""
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract")
ARCHIVE = ("http://webarchive.nationalarchives.gov.uk/20121105134522/http://assets.dft.gov.uk/publications/"
           "pgr-roadsafety-research-rsrr-theme5-researchreport16-pdf/rswp116.pdf/")
MIRROR = ("https://ukr-resources-4.s3.eu-west-2.amazonaws.com/wp-content/uploads/2018/12/08181404/"
          "Relationship_between_Speed_and.pdf")
PDF_SHA256 = "5c7cbad132157e80bed47646244ed9c418667109eb0b086d61070a5027642f87"
MPH = 1.609344  # km/h in one mile per hour

B0, B1 = -7.850, 0.1095  # z = B0 + B1 v, v in km/h

# impact speed (mph), Bayes estimate, logistic estimate, lower and upper end of the 95 percent range (Table A2.2)
RISK = [
    (20, 0.008, 0.013, 0.003, 0.054),
    (30, 0.055, 0.071, 0.025, 0.190),
    (40, 0.303, 0.309, 0.078, 0.702),
    (50, 0.783, 0.723, 0.164, 0.972),
    (60, 0.982, 0.938, 0.291, 0.998),
    (70, 0.999, 0.989, 0.455, 1.000),
]

# severity, national casualties (mean of 2005 to 2007), percent, casualties in the sample, weight (Table 2.2)
WEIGHTS = [
    ("fatal", 347, 2.4, 66, 5.26),
    ("serious", 3171, 21.7, 74, 42.9),
    ("slight", 11116, 76.0, 57, 195.0),
]

# study, country, years, ages, risk at 30 mph and at 40 mph in percent (Table 4.1)
STUDIES = [
    ("Ashton and Mackay", "GB", "1970s", "all", 9, 50),
    ("Ashton and Mackay", "GB", "1970s", "15+", 14, 60),
    ("OTS and police fatal files", "GB", "2000-2009", "all", 7, 31),
    ("OTS and police fatal files", "GB", "2000-2009", "15+", 9, 33),
    ("GIDAS (Rosen and Sander)", "DE", "1999-2007", "15+", 7, 25),
]

HEAD = ("# Typed from Richards (2010), Relationship between speed and risk of fatal injury, DfT Road Safety Web "
        "Publication 16, by data/B1/pedestrian-risk/fetch.py; ")


def logistic(v_kmh: float) -> float:
    return 1.0 / (1.0 + math.exp(-(B0 + B1 * v_kmh)))


def files() -> dict:
    out = {}
    lines = [HEAD + "Table A2.2 (page 38); pedestrians hit by the front of a car, Great Britain 2000-2009, all ages, "
             "197 in the sample, 66 killed; risk of death as a fraction; the range is 95 percent",
             "v_mph,v_kmh,bayes,logistic,lower95,upper95"]
    for mph, bayes, lo, a, b in RISK:
        lines.append(f"{mph},{mph * MPH:.2f},{bayes:.3f},{lo:.3f},{a:.3f},{b:.3f}")
    out["risk.csv"] = lines
    out["fit.csv"] = [HEAD + "Appendix 2 (page 36); P = 1/(1 + exp(-z)), z = b0 + b1 v, v the impact speed in km/h",
                      "b0,b1_per_kmh", f"{B0:.3f},{B1:.4f}"]
    lines = [HEAD + "Table 2.2 (page 9); pedestrian casualties with the front of cars in Great Britain, mean of "
             "2005-07, and the OTS and police fatal file sample", "severity,national,percent,sample,weight"]
    for row in WEIGHTS:
        lines.append("{},{},{:.1f},{},{}".format(*row))
    out["weights.csv"] = lines
    lines = [HEAD + "Table 4.1 (page 25); risk of death in percent at an impact speed of 30 mph (48.28 km/h) and "
             "40 mph (64.37 km/h), each sample weighted and fitted in the same way", "study,country,years,ages,"
             "risk_30mph_pct,risk_40mph_pct"]
    for row in STUDIES:
        lines.append("{},{},{},{},{},{}".format(*row))
    out["studies.csv"] = lines
    return {k: "\n".join(v) + "\n" for k, v in out.items()}


def sha(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    for mph, _, lo, a, b in RISK:
        assert abs(logistic(mph * MPH) - lo) < 0.0015, "the fit gives the logistic column"
        assert a < lo < b or (b == 1.0 and a < lo), "the estimate lies in its range"
    assert sum(r[1] for r in WEIGHTS) == 14634 and sum(r[3] for r in WEIGHTS) == 197
    for _, nat, pct, n, w in WEIGHTS:
        assert abs(nat / 14634 * 100 - pct) < 0.06 and abs(nat / n - w) / w < 0.002
    ots = [s for s in STUDIES if s[0].startswith("OTS") and s[3] == "all"][0]
    assert ots[4] == round(100 * RISK[1][2]) and ots[5] == round(100 * RISK[2][2])


def pdf():
    base = os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache"))
    cache = os.path.join(base, "physics3", "pedestrian-risk")
    os.makedirs(cache, exist_ok=True)
    path = os.path.join(cache, "rswp116.pdf")
    if not os.path.exists(path):
        req = urllib.request.Request(MIRROR, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    print("the report is as before" if sha(path) == PDF_SHA256 else "the report changed; check the tables again")


if __name__ == "__main__":
    checks()
    if "--pdf" in sys.argv:
        pdf()
        sys.exit(0)
    sums = os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv:
        want = dict(reversed(ln.split()) for ln in open(sums) if ln.strip())
        bad = []
        for name, text in files().items():
            path = os.path.join(EXTRACT, name)
            if open(path).read() != text or sha(path) != want.get("extract/" + name):
                bad.append(name)
        print("ok" if not bad else "changed: " + ", ".join(bad))
        sys.exit(1 if bad else 0)
    os.makedirs(EXTRACT, exist_ok=True)
    with open(sums, "w") as f:
        for name, text in sorted(files().items()):
            path = os.path.join(EXTRACT, name)
            open(path, "w").write(text)
            f.write(f"{sha(path)}  extract/{name}\n")
    print(f"{len(RISK)} speeds, {len(WEIGHTS)} severities, {len(STUDIES)} samples")
