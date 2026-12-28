"""Fetch the weather of 2024 at Hanoi: the half-hourly reports of the airport of Noi Bai and four soundings of the
air over Hanoi (B1 Chapter 11, Weather at home).

Sources, both of the National Centers for Environmental Information (NCEI) of NOAA:

- The Integrated Surface Database (ISD), "global-hourly" files, served by the NOAA Open Data Dissemination program at
  https://noaa-global-hourly-pds.s3.amazonaws.com/2024/48820099999.csv. Station 48820 (USAF 488200, WBAN 99999) is
  Noi Bai International Airport, ICAO VVNB, at 21.221 N, 105.807 E, 11.9 m above sea level, about 20 km north of the
  centre of Hanoi. The file holds the METAR reports of the airport, two in each hour.
- The Integrated Global Radiosonde Archive, version 2 (IGRA 2), file
  https://www.ncei.noaa.gov/data/integrated-global-radiosonde-archive/access/data-por/VMM00048820-data.txt.zip.
  Station VMM00048820 is the sounding station of Hanoi (Lang), at 21.03 N, 105.80 E, 5 m above sea level.

Fetched on 2026-12-24. The extract keeps:

- noibai-2024.csv: every report of 2024, with the time in UTC (Vietnam is UTC + 7 h), the temperature and the dew
  point (°C, whole degrees as the METAR gives them), the pressure QNH (hPa), the wind direction (degrees, blank when
  variable), the mean wind and the gust (m/s), the cover and the base (m) of the lowest layer of cloud, and the
  present weather of the report (METAR codes, such as -RA for light rain). QNH is the pressure of the station brought
  down to sea level with the standard atmosphere; at 11.9 m it differs from the sea-level pressure by less than
  0.1 hPa. The cloud base is the METAR height in hundreds of feet, times 30.48 m. The cloud and the weather come from
  the observed part of the METAR, before any forecast group (TEMPO, BECMG, NOSIG).
- hanoi-soundings.csv: four soundings, at 00 UTC on 23 January 2024 (after a cold surge), at 00 UTC and 12 UTC on
  5 July 2024 (a clear summer day with small cumulus) and at 00 UTC on 15 July 2024 (summer), every level from the
  ground up to 70 hPa, with the type of the level (IGRA codes: 10 standard, 20 other, 21 surface, 22 tropopause),
  the pressure (hPa), the geopotential height (m, standard levels only), the temperature and the dew point (°C).

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/hanoi-weather.
"""
import csv
import hashlib
import io
import os
import re
import urllib.request
import zipfile

ISD = "https://noaa-global-hourly-pds.s3.amazonaws.com/2024/48820099999.csv"
IGRA = ("https://www.ncei.noaa.gov/data/integrated-global-radiosonde-archive/access/data-por/"
        "VMM00048820-data.txt.zip")
SOUNDINGS = ("2024-01-23T00", "2024-07-05T00", "2024-07-05T12", "2024-07-15T00")
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "hanoi-weather")
FILES = ("noibai-2024.csv", "hanoi-soundings.csv")
KT = 0.514444  # m/s in one knot
TREND = re.compile(r" (TEMPO|BECMG|NOSIG|RMK)\b")
CLOUD = re.compile(r" (FEW|SCT|BKN|OVC|VV)(\d{3})(CB|TCU)?\b")
GUST = re.compile(r" (?:\d{3}|VRB)\d{2,3}G(\d{2,3})KT\b")
WX = re.compile(r"^(\+|-|VC)?(MI|BC|PR|DR|BL|SH|TS|FZ)?(DZ|RA|SN|SG|PL|GR|GS|UP|BR|FG|FU|VA|DU|SA|HZ|PO|SQ|FC|SS|DS)*$")


def get(url: str, name: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    return open(path, "rb").read()


def value(field: str, scale: float = 10.0):
    v = field.split(",")[0]
    return None if v.lstrip("+-") in ("9999", "99999") else int(v) / scale


def fmt(x, digits: int = 1) -> str:
    return "" if x is None else f"{x:.{digits}f}"


def surface() -> list[tuple]:
    text = get(ISD, "48820099999-2024.csv").decode("utf-8")
    rows = []
    for r in csv.DictReader(io.StringIO(text)):
        assert r["STATION"] == "48820099999" and r["REPORT_TYPE"] == "FM-15", (r["STATION"], r["REPORT_TYPE"])
        metar = r["REM"]
        k = metar.find("METAR VVNB ")
        if k < 0:
            continue
        body = metar[k + 11:].rstrip("=")
        m = TREND.search(body)
        obs = body[:m.start()] if m else body
        wind = r["WND"].split(",")
        wdir = None if wind[0] == "999" else int(wind[0])
        speed = None if wind[3] == "9999" else int(wind[3]) / 10
        g = GUST.search(obs)
        gust = round(int(g.group(1)) * KT, 1) if g else None
        q = r["MA1"].split(",")[0] if r["MA1"] else "99999"
        qnh = None if q == "99999" else int(q) / 10
        cl = CLOUD.search(obs)
        cover, base = (cl.group(1) + (cl.group(3) or ""), round(int(cl.group(2)) * 30.48)) if cl else ("", None)
        if not cl and ("CAVOK" in obs or " NSC" in obs or " SKC" in obs or " CLR" in obs):
            cover = "NSC"
        wx = " ".join(t for t in obs.split()[2:] if WX.match(t) and len(t) >= 2 and not t.isdigit())
        rows.append((r["DATE"][:16], fmt(value(r["TMP"]), 0), fmt(value(r["DEW"]), 0), fmt(qnh),
                     "" if wdir is None else str(wdir), fmt(speed), fmt(gust), cover,
                     "" if base is None else str(base), wx))
    return rows


def soundings() -> list[tuple]:
    data = zipfile.ZipFile(io.BytesIO(get(IGRA, "VMM00048820-data.txt.zip")))
    rows, cur = [], None
    with data.open("VMM00048820-data.txt") as fh:
        for raw in io.TextIOWrapper(fh, encoding="ascii"):
            if raw[0] == "#":
                key = f"{raw[13:17]}-{raw[18:20]}-{raw[21:23]}T{raw[24:26]}"
                cur = key if key in SOUNDINGS else None
                if raw[13:17] > "2024":
                    break
                continue
            if cur is None:
                continue
            kind, p, gph, t, dpd = raw[0:2], int(raw[9:15]), int(raw[16:21]), int(raw[22:27]), int(raw[34:39])
            if p < 7000 or t <= -8888:
                continue
            td = None if dpd <= -8888 else (t - dpd) / 10
            rows.append((cur, kind, fmt(p / 100), "" if gph <= -8888 else str(gph), fmt(t / 10), fmt(td)))
    return rows


def write(name: str, comment: str, header: list[str], rows: list[tuple]) -> str:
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
    srf = surface()
    assert len(srf) > 16000 and srf[0][0] == "2024-01-01T00:00", (len(srf), srf[0])
    assert ("2024-09-07T11:00", "27", "24", "985.0") == srf[[r[0] for r in srf].index("2024-09-07T11:00")][:4]
    snd = soundings()
    assert {r[0] for r in snd} == set(SOUNDINGS), {r[0] for r in snd}
    sums = {
        FILES[0]: write(FILES[0], "METAR reports of Noi Bai (VVNB, ISD 48820099999) in 2024, from NOAA NCEI ISD"
                        " global-hourly, by data/B1/hanoi-weather/fetch.py; time in UTC, T and Td in degC, QNH in"
                        " hPa, wind direction in degrees, wind and gust in m/s, cover and base in m of the lowest"
                        " cloud layer, present weather in METAR codes",
                        ["time_utc", "T_C", "Td_C", "qnh_hPa", "wind_dir_deg", "wind_m_s", "gust_m_s",
                         "cloud_cover", "cloud_base_m", "weather"], srf),
        FILES[1]: write(FILES[1], "Soundings of Hanoi (IGRA 2, VMM00048820) from NOAA NCEI, by"
                        " data/B1/hanoi-weather/fetch.py; time in UTC, IGRA level type, p in hPa, geopotential"
                        " height in m, T and Td in degC",
                        ["time_utc", "level_type", "p_hPa", "gph_m", "T_C", "Td_C"], snd),
    }
    path = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(path):
        old = dict(reversed(line.split()) for line in open(path) if line.strip())
    same = all(old.get(f"extract/{n}", d) == d for n, d in sums.items())
    print("the extract is as before" if same else "the extract changed; check the sources")
    if any(f"extract/{n}" not in old for n in sums):
        with open(path, "w") as f:
            for n, d in sums.items():
                f.write(f"{old.get(f'extract/{n}', d)}  extract/{n}\n")
    print(f"{len(srf)} reports of Noi Bai, {len(snd)} levels in {len(SOUNDINGS)} soundings")


if __name__ == "__main__":
    main()
