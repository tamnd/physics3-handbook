"""Fetch the split times of the men's 100 m final of Berlin 2009 and write the extract.

Source: R. Graubner and E. Nixdorf, Biomechanical Analysis of the Sprint and Hurdles Events at the 2009 IAAF World
Championships in Athletics, New Studies in Athletics 26:1/2 (2011) 19-53. The IAAF published the issue at
https://worldathletics.org/news/news/iaaf-new-studies-in-athletics-issue-122011- ; the script reads a copy of the
article at the URL below. Fetched on 2026-12-18.

The script downloads the PDF to a cache outside the repository ($XDG_CACHE_HOME/physics3/berlin-2009-100m), checks
its SHA-256, converts it to text with pdftotext (poppler-utils, -layout), and reads four tables:

- Table 3: the place, the mark and the reaction time of each finalist, with the wind and the date of the race;
- Table 4: the 20 m split times of the eight finalists from video at 50 frames per second;
- Table A: the 10 m split times of the three medallists from the laser systems;
- Table D: the top speed of the three medallists and where they reached it.

The text of the article (Note on Measurement Accuracy) gives an uncertainty of 0.01 s to 0.02 s for each time. The
extract uses 0.02 s.

Run: python fetch.py  (needs pdftotext). It prints the checks and writes extract/splits_10m.csv,
extract/splits_20m.csv and extract/race.json, then SHA256SUMS.
"""
import hashlib
import json
import os
import re
import subprocess
import urllib.request

URL = "http://www.meathathletics.ie/devathletes/pdf/Biomechanics%20of%20Sprints.pdf"
SHA = "1f1b7e4e9cf38fd57de354e68d683411d886358bdb0d96172779ae6704d5da24"
NAME = "graubner-nixdorf-2011.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "berlin-2009-100m")
OUT = os.path.join(HERE, "extract")
U_TIME = 0.02  # s, the uncertainty of each time in the extract
NUM = r"(\d+\.\d+)"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def get():
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    assert sha(path) == SHA, "the PDF changed: check the tables by hand before you update SHA"
    return path


def section(text, start, end):
    """The text from the line that holds start to the first line after it that holds end."""
    i = text.index(start)
    return text[i:text.index(end, i + len(start))]


def table3(text):
    s = section(text, "Table 3:", "Figure 2:")
    wind = float(re.search(r"Wind:\s*" + NUM, s).group(1))
    date = re.search(r"(\d+ \w+ \d{4})", s).group(1)
    rows = re.findall(r"^\s*(\d)\s+([A-Z][a-z]+ [A-Z][a-z]+) \((\w{3})\)\s+" + NUM + r"[^\d]+" + NUM + r"\s+(\d)\s*$",
                      s, re.M)
    assert len(rows) == 8, rows
    return wind, date, [{"place": int(p), "athlete": n, "country": c, "mark_s": float(m), "reaction_s": float(r),
                         "lane": int(lane)} for p, n, c, m, r, lane in rows]


def table4(text):
    s = section(text, "Table 4:", "Table 5:")
    rows = re.findall(r"^\s*([A-Z][a-z]+)\s+" + r"\s+".join([NUM] * 10) + r"\s*$", s, re.M)
    assert len(rows) == 8, rows
    return {r[0]: [float(x) for x in r[1:7]] for r in rows}


def table_a(text):
    s = section(text, "Table A:", "Table B:")
    rows = re.findall(r"^\s*([A-Z][a-z]+)\s+" + r"\s+".join([NUM] * 10) + r"\s*$", s, re.M)
    assert len(rows) == 3, rows
    return {r[0]: [float(x) for x in r[1:]] for r in rows}


def table_b(text):
    s = section(text, "Table B:", "Table C:")
    rows = re.findall(r"^\s*([A-Z][a-z]+)\s+" + r"\s+".join([NUM] * 10) + r"\s*$", s, re.M)
    return {r[0]: [float(x) for x in r[1:]] for r in rows}


def table_d(text):
    s = section(text, "Table D:", "Figure A:")
    rows = re.findall(r"^\s*([A-Z][a-z]+)\s+" + r"\s+".join([NUM] * 4) + r"\s*$", s, re.M)
    assert len(rows) == 3, rows
    return {r[0]: dict(zip(("v99_m_s", "x_v99_m", "vmax_m_s", "x_vmax_m"), map(float, r[1:]))) for r in rows}


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    pdf = get()
    text = subprocess.run(["pdftotext", "-layout", pdf, "-"], check=True, capture_output=True, text=True).stdout
    wind, date, final = table3(text)
    t20 = table4(text)
    t10 = table_a(text)
    dt10 = table_b(text)
    top = table_d(text)
    rt = {f["athlete"].split()[-1]: f["reaction_s"] for f in final}
    mark = {f["athlete"].split()[-1]: f["mark_s"] for f in final}
    # Checks: the 100 m times are the marks; Table 4 gives its reaction times as Table 3; the intervals of Table B
    # are the differences of Table A to 0.01 s (the first one is the time at 10 m); the two methods agree at 20 m
    # to the 0.02 s of the article.
    for a, row in t20.items():
        assert abs(row[0] - rt[a]) < 1e-9 and abs(row[5] - mark[a]) < 1e-9, a
    for a, row in t10.items():
        assert abs(row[-1] - mark[a]) < 1e-9, a
        d = [row[0]] + [row[k] - row[k - 1] for k in range(1, 10)]
        assert max(abs(x - y) for x, y in zip(d, dt10[a])) <= 0.0151, (a, d, dt10[a])
        assert abs(row[1] - t20[a][1]) <= 0.02 + 1e-9, a
        print(f"{a:8s} RT {rt[a]:.3f} s  t10 {row[0]:.2f} s  t100 {row[-1]:.2f} s  "
              f"20 m: laser {row[1]:.2f} s, video {t20[a][1]:.2f} s  vmax {top[a]['vmax_m_s']:.2f} m/s")
    order = [f["athlete"].split()[-1] for f in final]
    with open(os.path.join(OUT, "splits_10m.csv"), "w") as f:
        f.write("athlete,reaction_s," + ",".join(f"t{d}_s" for d in range(10, 101, 10)) + "\n")
        for a in order:
            if a in t10:
                f.write(f"{a},{rt[a]:.3f}," + ",".join(f"{x:.2f}" for x in t10[a]) + "\n")
    with open(os.path.join(OUT, "splits_20m.csv"), "w") as f:
        f.write("place,athlete,lane,reaction_s," + ",".join(f"t{d}_s" for d in range(20, 101, 20)) + "\n")
        for fin in final:
            a = fin["athlete"].split()[-1]
            f.write(f"{fin['place']},{a},{fin['lane']},{rt[a]:.3f}," + ",".join(f"{x:.2f}" for x in t20[a][1:]) + "\n")
    info = {"race": "100 m men, final, IAAF World Championships in Athletics, Berlin", "date": date,
            "wind_m_s": wind, "uncertainty_time_s": U_TIME,
            "times": "from the gun; the 10 m splits from laser distance measurement (Table A), the 20 m splits from "
                     "video at 50 frames per second (Table 4)",
            "finalists": final, "top_speed": top,
            "source": "Graubner and Nixdorf 2011, New Studies in Athletics 26:1/2, 19-53, Tables 3, 4, A and D",
            "source_sha256": SHA}
    json.dump(info, open(os.path.join(OUT, "race.json"), "w"), indent=1)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{SHA}  raw/{NAME}\n")
        for nm in ("race.json", "splits_10m.csv", "splits_20m.csv"):
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
