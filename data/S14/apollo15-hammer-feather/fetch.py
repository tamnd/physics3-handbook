"""Fetch the Apollo 15 hammer and feather sources and check the extract that S14 uses.

Sources:

- The Apollo 15 Lunar Surface Journal, edited by Eric M. Jones and Ken Glover, the chapter "The Hammer and the
  Feather" (a15.clsout3.html), at https://apollojournals.org/alsj/a15/a15.clsout3.html (also on the NASA site). The
  corrected transcript and commentary are copyright 1996 Eric M. Jones; the extract holds only facts that it gives
  (a count of frames, a frame rate, a length, a height, masses), not its text.
- The MPEG clip a15v_1672206.mpg (49 s, 320 x 240 pixels) of the Apollo 15 Video Library, digitized by Kipp Teague,
  at https://apollojournals.org/alsj/a15/a15v_1672206.mpg. NASA television of 2 August 1971; the Video Library says
  that its clips are in the public domain.

The numbers of extract/drop.csv were typed once by hand from the Journal, on 22 December 2026. The count of 36
frames is Joonas Helminen's, who stepped through this clip. The writer of S14 tried to read the frames of the clip
again and could not see the hammer clearly at 320 x 240 pixels, so the book uses the count of the Journal.

The script downloads the page and the clip to a cache outside the repository
($XDG_CACHE_HOME/physics3/apollo15-hammer-feather), checks the SHA-256 of the clip, checks that the words of each
passage are on the page (the page itself is revised from time to time, so its SHA-256 is not checked), reads the
frame rate of the clip with ffprobe if it is installed, and writes SHA256SUMS.

Run: python fetch.py
"""
import csv
import hashlib
import html
import os
import re
import shutil
import subprocess
import urllib.request

PAGE = "https://apollojournals.org/alsj/a15/a15.clsout3.html"
CLIP = "https://apollojournals.org/alsj/a15/a15v_1672206.mpg"
CLIP_SHA = "fe0282746d59f67235043ba49b14740e9cc95cf3a5f267fe69219be061885402"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3",
                   "apollo15-hammer-feather")
OUT = os.path.join(HERE, "extract")
AGENT = {"User-Agent": "physics3-handbook fetch.py"}

# The words of each value on the page, after the tags are removed.
WORDS = {
    "frames_release_to_impact": r"release\s+of\s+the\s+hammer\s+and\s+its\s+impact\s+is\s+36\s+frames",
    "frame_rate_per_s": r"framing\s+rate\s+is\s+30\s+frames\s+per\s+second,\s+giving\s+a\s+fall\s+time\s+of\s+1\.2",
    "hammer_length_m": r"length\s+of\s+the\s+hammer,\s+which\s+is\s+39\s+cm",
    "release_height_hammer_lengths": r"initial\s+height\s+of\s+2\.9\s+hammer\s+lengths\s+or\s+113\s+cm",
    "release_height_estimate_by_posture_m": r"estimates\s+the\s+height\s+as\s+120\s+cm",
    "hammer_mass_kg": r"1\.32-kg\s+aluminum\s+geological\s+hammer",
    "report_height_m": r"approximately\s+1\.6\s+m\)",
    "report_feather_mass_kg": r"0\.03-kg\s+falcon\s+feather",
    "similar_feather_mass_g": r"length,\s+31\.5\s+cm;\s+weight,\s+1\.19\s+g",
    "mission_time_start_of_clip": r"167:22:06\s+Scott:\s+Well,\s+in\s+my\s+left\s+hand,\s+I\s+have\s+a\s+feather",
}
ERROR = r"stated\s+height\s+-\s+1\.6\s+meters\s+-\s+from\s+which\s+the\s+hammer\s+and\s+feather\s+were\s+dropped\s+is\s+in\s+error"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def get(url, name):
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers=AGENT)
        with urllib.request.urlopen(req, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def text(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t))


def frame_rate(path):
    probe = shutil.which("ffprobe")
    if probe is None:
        return None
    out = subprocess.run([probe, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                          "-of", "csv=p=0", path], check=True, capture_output=True, text=True).stdout.strip()
    a, b = out.split("/")
    return float(a) / float(b)


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    page = text(get(PAGE, "a15.clsout3.html"))
    clip = get(CLIP, "a15v_1672206.mpg")
    assert sha(clip) == CLIP_SHA, "the clip changed: check it by hand before you update CLIP_SHA"
    with open(os.path.join(OUT, "drop.csv"), newline="", encoding="utf-8") as f:
        rows = {r["quantity"]: r["value"] for r in csv.DictReader(f)}
    assert sorted(rows) == sorted(WORDS)
    for q, w in WORDS.items():
        assert re.search(w, page), (q, w)
        print(f"{q} = {rows[q]}: found on the page")
    assert re.search(ERROR, page), "the note on the height of 1.6 m"
    rate = frame_rate(clip)
    if rate is not None:
        assert abs(rate - float(rows["frame_rate_per_s"])) < 0.05, rate
        print("frame rate of the clip", rate)
    t = int(rows["frames_release_to_impact"]) / float(rows["frame_rate_per_s"])
    h = float(rows["release_height_hammer_lengths"]) * float(rows["hammer_length_m"])
    print(f"fall time {t:.3f} s, height {h:.3f} m, g = 2h/t^2 = {2 * h / t ** 2:.3f} m/s^2")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{CLIP_SHA}  raw/a15v_1672206.mpg\n")
        f.write(f"{sha(os.path.join(OUT, 'drop.csv'))}  extract/drop.csv\n")
