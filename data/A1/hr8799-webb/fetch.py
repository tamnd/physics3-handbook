"""Fetch the image of the planets of HR 8799 taken by the James Webb Space Telescope (NIRCam, ESA/Webb image
weic2504a, released 17 March 2025), and turn it into a small grey grid, for A1 Chapter 13 (fig:exo-hr8799).

Source, fetched on 2026-12-24:
   The image page https://esawebb.org/images/weic2504a/ (credit, licence note and size, 718 x 718 pixels) and its
   "Fullsize Original", the TIFF file https://esawebb.org/media/archives/images/original/weic2504a.tif (LZW, lossless,
   266 994 bytes). Its SHA-256 is checked. The licence is quoted in LICENSE.md.

What the script does (needs pillow):
- Grey value: the luma of pillow, L = 0.299 R + 0.587 G + 0.114 B (0 to 255). The colours of the picture stand for
  the filters at 4.1, 4.3 and 4.6 micrometres; the grey is the brightness of a picture made for show, not a
  calibrated intensity.
- Grid: the mean of each block of 3 x 3 pixels, rounded; the pixel left over at the right and at the bottom is
  dropped, so the grid has 239 x 239 pixels. Grid pixel (I, J) has its centre at x = 3 J + 1, y = 3 I + 1 of the
  image, from the top left.
- The image already carries the labels b, c, d and e, the name of the star and the star symbol that marks where
  the coronagraph hides the star; they stay in the grid.
- Format as in data/A1/jwst-images: a comment line (#) with the credit, then row,first_col,hex, one line per row
  with two hex digits per pixel (first_col is always 0).

Run: python -I fetch.py  (needs pillow). The cache is $XDG_CACHE_HOME/physics3/hr8799-webb.
"""
import hashlib
import os
import socket
import sys
import urllib.request

from PIL import Image

URL = "https://esawebb.org/media/archives/images/original/weic2504a.tif"
NAME = "weic2504a.tif"
SHA = "5dbd9a616b13f15c101ffe8f2858f4a6ca0ac873dfacd985cb61bcc7335275f8"
CREDIT = ("Credit: NASA, ESA, CSA, STScI, W. Balmer (JHU), L. Pueyo (STScI), M. Perrin (STScI). weic2504a, "
          "https://esawebb.org/images/weic2504a/, CC BY 4.0. Made grey and averaged in blocks of 3 x 3 pixels.")
BLOCK = 3
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "hr8799-webb")
OUT = os.path.join(HERE, "extract", "hr8799-weic2504a.csv")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def get() -> str:
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        with urllib.request.urlopen(urllib.request.Request(URL, headers=UA), timeout=300) as r:
            data = r.read()
        with open(path, "wb") as f:
            f.write(data)
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    if got != SHA:
        raise SystemExit(f"{path}: SHA-256 {got}, expected {SHA}")
    return path


def main() -> None:
    Image.MAX_IMAGE_PIXELS = 4_000_000
    with Image.open(get()) as im:
        if im.size != (718, 718):
            raise SystemExit(f"size {im.size}")
        grey = im.convert("RGB").convert("L")
        w, h = grey.size
        px = grey.load()
        nx, ny = w // BLOCK, h // BLOCK
        rows = []
        for i in range(ny):
            line = []
            for j in range(nx):
                s = sum(px[BLOCK * j + a, BLOCK * i + b] for a in range(BLOCK) for b in range(BLOCK))
                line.append(min(255, int(s / BLOCK**2 + 0.5)))
            rows.append(line)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write("# " + CREDIT + "\n")
        f.write("row,first_col,hex\n")
        for i, line in enumerate(rows):
            f.write(f"{i},0,{bytes(line).hex()}\n")
    flat = sorted(v for line in rows for v in line)
    print(f"{w} x {h} pixels -> grid {nx} x {ny}; grey median {flat[len(flat) // 2]}, largest {flat[-1]}")
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            sha, name = line.split()
            with open(os.path.join(HERE, name), "rb") as g:
                ok = hashlib.sha256(g.read()).hexdigest() == sha
            print(f"{name}: {'OK' if ok else 'differs from SHA256SUMS'}")


if __name__ == "__main__":
    sys.exit(main())
