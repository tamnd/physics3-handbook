"""Fetch a year of measured heat pumps from heatpumpmonitor.org: the annual coefficient of each system, the cooling of
the systems that also cool, and the daily readings of one system.

Source: Open Energy Monitor, heatpumpmonitor.org, an open list of heat pumps in homes with metered electricity in and
metered heat out. The data are under the Creative Commons Attribution 4.0 International licence. Fetched on
2026-12-23 for the year from 1 December 2025 to 30 November 2026 (the site counts the end month in full):

  annual.csv    each system that passes the rule below: its type, refrigerant and metering boundary, the heat out,
                the electrical energy in and their ratio, the days of data, the mean flow and outside temperatures,
                and the share of the Carnot coefficient that the site reckons for it
  cooling.csv   the systems of annual.csv that cooled at least 500 kWh in the year: the heat taken from the house,
                the electrical energy, their ratio and the mean outside and flow temperatures while cooling
  daily-372.csv system 372 (an air source heat pump with R290 and underfloor heating, Northumberland, England), one
                row a day in the year: the outside and flow temperatures, the heat, the electrical energy

The rule: the system is published and has no flag of bad data; it has at least 0.95 of the 365 days of data; at least
95 of each 100 readings of heat and of electricity are present; heat and electricity are both positive and their
ratio is above 1. The site gives the year totals; the extract keeps them as given, rounded to the digits shown.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/heatpumpmonitor.
"""
import csv
import datetime
import hashlib
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "heatpumpmonitor")
SITE = "https://heatpumpmonitor.org"
START, END, DAYS = "2025-12-01", "2026-11-01", 365
FIRST, LAST = datetime.date(2025, 12, 1), datetime.date(2026, 11, 30)
ONE = 372


def fetch(name: str, url: str) -> str:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return open(path, encoding="utf-8").read()


def write(name: str, comment: str, header: list[str], rows: list) -> str:
    out = os.path.join(HERE, "extract", name)
    with open(out, "w", newline="") as f:
        f.write("# " + comment + "\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return hashlib.sha256(open(out, "rb").read()).hexdigest()


def num(x):
    return None if x in (None, "") else float(x)


def r(x, d):
    return "" if x is None else f"{x:.{d}f}"


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    systems = {str(s["id"]): s for s in json.loads(fetch("public.json", SITE + "/system/list/public.json"))}
    stats = json.loads(fetch("stats.json", f"{SITE}/system/stats?start={START}&end={END}"))
    annual, cooling = [], []
    for key in sorted(stats, key=int):
        s, m = stats[key], systems.get(key)
        if m is None or m["data_flag"] or not m["published"]:
            continue
        heat, elec, days = num(s["combined_heat_kwh"]), num(s["combined_elec_kwh"]), num(s["combined_data_length"])
        if None in (heat, elec, days) or days / 86400 < 0.95 * DAYS:
            continue
        if (num(s["quality_heat"]) or 0) < 95 or (num(s["quality_elec"]) or 0) < 95:
            continue
        if heat <= 0 or elec <= 0 or heat / elec <= 1:
            continue
        annual.append((key, m["hp_type"], m["refrigerant"], f"H{m['metering_boundary_code']}", r(heat, 0), r(elec, 0),
                       f"{heat / elec:.3f}", r(days / 86400, 1), r(num(s["combined_flowT_mean"]), 1),
                       r(num(s["combined_outsideT_mean"]), 1), r(num(s["combined_prc_carnot"]), 1)))
        ch, ce = num(s["cooling_heat_kwh"]), num(s["cooling_elec_kwh"])
        if ch and ce and ch >= 500:
            cooling.append((key, m["hp_type"], r(ch, 0), r(ce, 0), f"{ch / ce:.3f}", r(num(s["cooling_outsideT_mean"]), 1),
                            r(num(s["cooling_flowT_mean"]), 1)))
    rows = list(csv.DictReader(fetch(f"daily-{ONE}.csv", f"{SITE}/system/stats/daily?id={ONE}").splitlines()))
    daily = []
    for d in rows:
        day = datetime.datetime.fromtimestamp(int(d["timestamp"]) + 43200, datetime.timezone.utc).date()
        if FIRST <= day <= LAST:
            daily.append((day.isoformat(), d["combined_outsideT_mean"], d["combined_flowT_mean"], d["combined_heat_kwh"],
                          d["combined_elec_kwh"]))
    # checks against the numbers that the book prints
    one = [a for a in annual if a[0] == str(ONE)][0]
    assert one[4:7] == ("19481", "4968", "3.921"), one
    assert len(daily) == 365, len(daily)
    sums = {
        "extract/annual.csv": write(
            "annual.csv", "heat pumps of heatpumpmonitor.org (CC BY 4.0), 1 Dec 2025 to 30 Nov 2026, by"
            " data/T1/heatpumpmonitor/fetch.py; energies in kWh, temperatures in degrees C, days, per cent of Carnot",
            ["id", "type", "refrigerant", "boundary", "heat_kWh", "elec_kWh", "cop", "days", "flow_C", "outside_C",
             "carnot_pc"], annual),
        "extract/cooling.csv": write(
            "cooling.csv", "the cooling of the systems of annual.csv that cooled 500 kWh or more, by"
            " data/T1/heatpumpmonitor/fetch.py; heat taken out and electricity in kWh, temperatures in degrees C",
            ["id", "type", "cool_kWh", "elec_kWh", "cop", "outside_C", "flow_C"], cooling),
        f"extract/daily-{ONE}.csv": write(
            f"daily-{ONE}.csv", f"system {ONE} of heatpumpmonitor.org (CC BY 4.0), one row a day, by"
            " data/T1/heatpumpmonitor/fetch.py; mean temperatures in degrees C, energies of the day in kWh",
            ["date", "outside_C", "flow_C", "heat_kWh", "elec_kWh"], daily),
    }
    path = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(path):
        old = dict(reversed(ln.split()) for ln in open(path) if ln.strip())
        for name, digest in sums.items():
            print(name, "is as before" if old.get(name) == digest else
                  f"changed: SHA-256 {digest}, before {old.get(name)}; the site adds data as it comes")
    else:
        with open(path, "w") as f:
            f.writelines(f"{d}  {n}\n" for n, d in sums.items())
    print(f"{len(annual)} systems, {len(cooling)} that cool, {len(daily)} days of system {ONE}")


if __name__ == "__main__":
    main()
