"""Fetch one step of overground walking from the public data set of Fukuchi, Fukuchi and Duarte (figshare, CC BY 4.0)
and write the extract of S14 Chapter 8 (sec:trd-walking): the force of the ground on one foot, its forward, upward and
sideways parts, against the time, for one stance at the walker's comfortable speed.

Source: C. A. Fukuchi, R. K. Fukuchi and M. Duarte, "A public data set of overground and treadmill walking kinematics
and kinetics of healthy individuals", figshare, version 6 (13 September 2026), doi:10.6084/m9.figshare.5722711.v6,
licence CC BY 4.0 (DataCite record of the DOI). The paper: PeerJ 6 (2018) e4640, doi:10.7717/peerj.4640.
Fetched on 2026-12-22.

The trial: subject 1 (a young adult, 74.3 kg), overground trial 2 at the comfortable speed (file WBDS01walkO02Cgrf.txt,
1.21 m/s in WBDSinfo.csv). The left foot lands on force plate 1 (FP1). The force files give the force of the plate on
the foot in newtons, sampled at 300 Hz (the paper): Fx along the walkway (the walker walks towards +x in this trial,
as the centre of pressure shows), Fy up, Fz sideways. The script keeps the frames from 3 before the contact (Fy above
20 N) to 3 after it, and writes the time from the first frame of the contact.

The ASCII archive WBDSascii.zip is 687 MB. The script does not download it: it reads the central directory of the zip
and the one member it needs by HTTP range requests (about 30 kB), and zipfile checks the CRC of the member. It also
downloads WBDSinfo.csv (0.6 MB) and checks its MD5 against the value that figshare gives. Both go to a cache outside
the repository. SHA256SUMS holds the checksums of the two extract files; if a new fetch gives other checksums, the data
on figshare have changed, and the script says so.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/walking-grf.
"""
import csv
import hashlib
import io
import os
import urllib.request
import zipfile

ZIP_URL = "https://ndownloader.figshare.com/files/68194516"       # WBDSascii.zip of version 6, 686 716 664 bytes
INFO_URL = "https://ndownloader.figshare.com/files/68504641"      # WBDSinfo.csv of version 6
INFO_MD5 = "35bc5abde86db7cd56532e2605adb138"                      # computed_md5 of figshare for WBDSinfo.csv
ZIP_SIZE = 686716664
MEMBER = "51subjs/WBDS01walkO02Cgrf.txt"
PLATE = 1                                                          # the left foot lands on FP1 in this trial
RATE = 300.0                                                       # samples each second (Fukuchi et al. 2018)
ON = 20.0                                                          # N: the foot is on the plate when Fy is above this
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "walking-grf")
OUT = os.path.join(HERE, "extract", "stance.csv")
OUT_W = os.path.join(HERE, "extract", "walker.csv")


class HttpFile(io.RawIOBase):
    """A read-only file over HTTP range requests, so that zipfile can read one member of a large archive."""

    def __init__(self, url, size):
        self.url, self.size, self.pos = url, size, 0

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else (self.pos + off if whence == 1 else self.size + off)
        return self.pos

    def readinto(self, b):
        if self.pos >= self.size or len(b) == 0:
            return 0
        end = min(self.pos + len(b), self.size) - 1
        req = urllib.request.Request(self.url, headers={**UA, "Range": f"bytes={self.pos}-{end}"})
        with urllib.request.urlopen(req, timeout=300) as r:
            if r.status != 206:
                raise RuntimeError(f"the server did not answer the range request (status {r.status})")
            total = int(r.headers["Content-Range"].split("/")[1])
            if total != self.size:
                raise RuntimeError(f"WBDSascii.zip has {total} bytes, not {self.size}: the file on figshare changed")
            data = r.read()
        b[:len(data)] = data
        self.pos += len(data)
        return len(data)


def n1(x):
    """A force to 0.1 N, without the sign of a negative zero."""
    s = f"{x:.1f}"
    return "0.0" if s == "-0.0" else s


def cached(name, get):
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        data = get()
        with open(path, "wb") as f:
            f.write(data)
    return open(path, "rb").read()


def get_info():
    with urllib.request.urlopen(urllib.request.Request(INFO_URL, headers=UA), timeout=300) as r:
        return r.read()


def get_member():
    z = zipfile.ZipFile(io.BufferedReader(HttpFile(ZIP_URL, ZIP_SIZE), buffer_size=1 << 16))
    return z.read(MEMBER)                              # zipfile checks the CRC-32 of the member


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    info = cached("WBDSinfo.csv", get_info)
    assert hashlib.md5(info).hexdigest() == INFO_MD5, "WBDSinfo.csv is not the file of version 6"
    row = next(r for r in csv.DictReader(io.StringIO(info.decode("utf-8"))) if r["FileName"] == MEMBER.split("/")[1])
    assert row["Subject"] == "1" and row["FP_LeftFoot"] == "FP4, FP1" and row["FP_RightFoot"] == "FP2", row
    mass, speed, height = float(row["Mass"]), float(row["GaitSpeed(m/s)"]), float(row["Height"]) / 100

    text = cached("WBDS01walkO02Cgrf.txt", get_member).decode("utf-8")
    lines = text.strip().splitlines()
    head = lines[0].split("\t")
    assert head[:8] == ["Time", "Fx1", "Fy1", "Fz1", "COPx1", "COPy1", "COPz1", "Ty1"], head[:8]
    col = {k: head.index(f"{k}{PLATE}") for k in ("Fx", "Fy", "Fz", "COPx")}
    data = [[float(s) for s in ln.split("\t")] for ln in lines[1:]]
    frames = [int(r[0]) for r in data]
    assert frames == list(range(1, len(data) + 1))
    on = [i for i, r in enumerate(data) if r[col["Fy"]] > ON]
    i0, i1 = on[0], on[-1]
    assert on == list(range(i0, i1 + 1)), "the contact on the plate is not one piece"
    # the walker walks towards +x: the centre of pressure moves forward along x during the stance
    assert data[i1 - 10][col["COPx"]] > data[i0 + 10][col["COPx"]] + 100
    # the right foot lands on FP2 near the end of this stance: from then on both feet are on the ground
    fy2 = head.index("Fy2")
    j0 = next(i for i, r in enumerate(data) if r[fy2] > ON)
    assert i0 < j0 < i1
    rows = []
    for i in range(i0 - 3, i1 + 4):
        r = data[i]
        t = (i - i0) / RATE
        rows.append((frames[i], f"{t:.4f}", n1(r[col["Fx"]]), n1(r[col["Fy"]]), n1(r[col["Fz"]])))
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["frame", "t_s", "forward_N", "up_N", "side_N"])
        w.writerows(rows)
    with open(OUT_W, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["subject", "trial", "foot", "plate", "mass_kg", "height_m", "speed_m_s", "rate_Hz",
                    "first_frame_on_plate", "last_frame_on_plate", "right_foot_lands_frame"])
        w.writerow([1, "WBDS01walkO02C", "left", f"FP{PLATE}", f"{mass:.1f}", f"{height:.3f}", f"{speed:.2f}",
                    f"{RATE:.0f}", frames[i0], frames[i1], frames[j0]])

    sums = {}
    for p in (OUT, OUT_W):
        sums["extract/" + os.path.basename(p)] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    text_sums = "".join(f"{d}  {n}\n" for n, d in sums.items())
    path = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(path):
        print("the extract is as before" if open(path).read() == text_sums else
              "the extract changed: check the data on figshare\n" + text_sums)
    else:
        with open(path, "w") as f:
            f.write(text_sums)
    fx = [float(r[2]) for r in rows]
    fy = [float(r[3]) for r in rows]
    print(f"{len(rows)} rows; on the plate from frame {frames[i0]} to {frames[i1]} ({(i1 - i0) / RATE:.3f} s); "
          f"largest up {max(fy):.1f} N, largest back {min(fx):.1f} N, largest forward {max(fx):.1f} N; "
          f"mass {mass} kg, speed {speed} m/s")


if __name__ == "__main__":
    main()
