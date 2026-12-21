"""Fetch the surface currents of the Gulf Stream from OSCAR and write the extract of F3 Chapter 6.

Source: OSCAR (Ocean Surface Current Analysis Real-time), third-degree resolution, version 2009, of Earth & Space
Research (ESR), served by the ERDDAP server of the NOAA CoastWatch West Coast node as the data set jplOscar
(https://coastwatch.pfeg.noaa.gov/erddap/griddap/jplOscar). The method is in Bonjean and Lagerloef (2002). OSCAR
computes the currents of the top 30 m of the ocean (the data set gives the depth 15 m) from the height of the sea
surface measured by satellites (the geostrophic part), from the wind (the Ekman part) and from the temperature of
the surface (a buoyancy part), on a grid of 1/3 degree, as a mean over 5 days.

The query: the zonal and meridional currents u and v of the map of 2 July 2012 (the time 2012-07-02T00:00:00Z of the
data set), from 30 to 44 degrees north and from 284 to 304 degrees east (76 to 56 degrees west): 43 latitudes and
61 longitudes, 2623 points. The map has a cyclonic eddy south of the Gulf Stream, centred near 36.33 N, 62.33 W.

The script keeps the answer of the server in a cache outside the repository, rounds the currents to 1e-4 m/s
(0.1 mm/s, far below the error of the analysis), turns the longitude to degrees east from -180 to 180 and writes
extract/oscar-gulf-stream.csv, with an empty field where the point is on land. SHA256SUMS holds the checksum of the
extract. If a new fetch gives another checksum, the data set on the server has changed, and the script says so.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/ocean-currents.
"""
import csv
import hashlib
import io
import math
import os
import urllib.parse
import urllib.request

SERVER = "https://coastwatch.pfeg.noaa.gov/erddap/griddap/jplOscar.csv"
BOX = "[(2012-07-02T00:00:00Z)][(15.0)][(44.0):(30.0)][(284.0):(304.0)]"
QUERY = "?u" + BOX + ",v" + BOX
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "ocean-currents")
OUT = os.path.join(HERE, "extract", "oscar-gulf-stream.csv")


def fetch() -> str:
    path = os.path.join(RAW, "oscar-2012-07-02.csv")
    if not os.path.exists(path):
        url = SERVER + urllib.parse.quote(QUERY, safe="?,=")
        req = urllib.request.Request(url, headers={"User-Agent": "physics3-handbook data fetch"})
        with urllib.request.urlopen(req, timeout=120) as r:
            text = r.read().decode("utf-8")
        os.makedirs(RAW, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    with open(path, encoding="utf-8") as f:
        return f.read()


def rows(text: str):
    reader = csv.reader(io.StringIO(text))
    head = next(reader)
    assert head == ["time", "depth", "latitude", "longitude", "u", "v"], head
    units = next(reader)
    assert units[4:] == ["meter/sec", "meter/sec"], units
    out = []
    for r in reader:
        assert r[0] == "2012-07-02T00:00:00Z" and float(r[1]) == 15.0, r[:2]
        lat, lon = round(float(r[2]), 4), round(float(r[3]) - 360.0, 4)
        u, v = float(r[4]), float(r[5])
        if math.isnan(u) or math.isnan(v):
            out.append((lat, lon, "", ""))
        else:
            out.append((lat, lon, f"{u:.4f}", f"{v:.4f}"))
    return out


def main():
    data = rows(fetch())
    lats = sorted({r[0] for r in data})
    lons = sorted({r[1] for r in data})
    assert len(lats) == 43 and len(lons) == 61 and len(data) == 43 * 61, (len(lats), len(lons), len(data))
    data.sort(key=lambda r: (r[0], r[1]))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["lat_deg", "lon_deg", "u_m_per_s", "v_m_per_s"])
    for lat, lon, u, v in data:
        w.writerow([f"{lat:.4f}", f"{lon:.4f}", u, v])
    text = buf.getvalue()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums, encoding="utf-8").read().split()[0]
        if old != digest:
            print("the extract changed: the data set on the server is not the one of SHA256SUMS")
    print(digest, "extract/oscar-gulf-stream.csv", len(data), "points")


if __name__ == "__main__":
    main()
