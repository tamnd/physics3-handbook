"""Fetch one month of hourly sea level at Boston and write the extract.

Source: NOAA Center for Operational Oceanographic Products and Services (CO-OPS), station 8443970, Boston,
Massachusetts. The product is the verified hourly height, in metres above mean sea level (the station datum MSL),
with times in UTC, for January 2025. The data come from the CO-OPS data API
(https://api.tidesandcurrents.noaa.gov/api/prod/). Fetched on 2026-12-18.

Run: python fetch.py  (standard library only). It writes extract/hourly.csv (time in UTC, height in m, sigma in m)
and SHA256SUMS. The API answer goes to a cache outside the repository ($XDG_CACHE_HOME/physics3/boston-tide-2025).
"""
import csv
import hashlib
import io
import os
import urllib.request

STATION = "8443970"
BEGIN, END = "20250101", "20250131"
URL = ("https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?product=hourly_height&application=physics3"
       f"&begin_date={BEGIN}&end_date={END}&datum=MSL&station={STATION}&time_zone=gmt&units=metric&format=csv")
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "boston-tide-2025")
OUT = os.path.join(HERE, "extract")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def get():
    path = os.path.join(RAW, f"{STATION}-{BEGIN}-{END}.csv")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    raw = get()
    rows = list(csv.reader(io.StringIO(open(raw).read())))
    head = [c.strip() for c in rows[0]]
    assert head[:3] == ["Date Time", "Water Level", "Sigma"], head
    data = [(r[0].strip(), float(r[1]), float(r[2])) for r in rows[1:] if r[1].strip()]
    assert len(data) == 31 * 24, len(data)
    with open(os.path.join(OUT, "hourly.csv"), "w") as f:
        f.write("time_utc,height_m,sigma_m\n")
        for t, h, s in data:
            f.write(f"{t},{h:.3f},{s:.3f}\n")
    hs = [h for _, h, _ in data]
    print(f"{len(data)} hours, height from {min(hs):.3f} m to {max(hs):.3f} m")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{sha(raw)}  raw/{STATION}-{BEGIN}-{END}.csv\n")
        f.write(f"{sha(os.path.join(OUT, 'hourly.csv'))}  extract/hourly.csv\n")
