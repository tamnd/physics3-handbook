"""A1, Chapter 1: the shared drawings and the data of the figures of The sky from your window.

The house sky style of A1 (docs/plan/volumes/A1.md): a white sky; ink stars whose area grows with their brightness; a
thick ink horizon over hatched ground; the celestial equator dashed in ink; the ecliptic dashed in the accent; the Sun
an accent disk with rays; north up and east left on a map of the sky to the south (the figure says so); and the words
"not to scale" on each drawing that is not.

The data: the bright stars of the Bright Star Catalogue (data/A1/bright-stars, J2000) and the output of the simulation
sims/A1/skychart (sky.csv, year.csv, sun-events.csv). The angles are in degrees, the azimuth from north through east.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import style

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "sims", "A1", "skychart", "out")
STARS = os.path.join(ROOT, "data", "A1", "bright-stars", "extract", "bright-stars.csv")

# The obliquity of the ecliptic in 2027 (IAU 2006 precession, Capitaine et al. 2003), in degrees.
OBLIQUITY = 23.436

# The places of the chapter: (latitude, longitude) in degrees, north and east positive.
PLACES = {
    "Hanoi": (21.0285, 105.8542),
    "Ho Chi Minh City": (10.8231, 106.6297),
    "Ca Mau": (9.1769, 105.1524),
    "Ha Giang": (22.8233, 104.9836),
    "Sydney": (-33.8688, 151.2093),
    "Helsinki": (60.1699, 24.9384),
}

# The widths of the lines of a sky drawing, in points.
HORIZON = 1.2     # the horizon: thick ink
CIRCLE = 0.5      # the equator, the meridian and other circles of the sky
BACKW = 0.4       # the half of a circle behind a sphere


# ---------------------------------------------------------------------------------------------- data
def rows(path: str) -> list[dict]:
    """The rows of a CSV file with a header row, as maps from the column name to the value: a float where the value
    is a number, else the string. Lines that start with # are comments."""
    with open(path, newline="", encoding="utf-8") as fh:
        lines = [line for line in fh if not line.lstrip().startswith("#")]
    out = []
    for r in csv.DictReader(lines):
        d = {}
        for k, v in r.items():
            v = (v or "").strip()
            try:
                d[k.strip()] = float(v)
            except ValueError:
                d[k.strip()] = v
        out.append(d)
    return out


def stars() -> list[dict]:
    """The bright stars: hr, bayer, name, ra_deg, dec_deg, pmra_cosdec, pmdec, vmag, bv (J2000)."""
    return rows(STARS)


def star_by_name(name: str) -> dict:
    for s in stars():
        if s["name"] == name:
            return s
    raise KeyError(name)


def sky() -> list[dict]:
    """sims/A1/skychart/out/sky.csv: the Sun, the Moon and the bright stars over Hanoi at 20:00 on 1 January 2027."""
    return rows(os.path.join(OUT, "sky.csv"))


def year() -> list[dict]:
    """sims/A1/skychart/out/year.csv: one row a day of 2027 (equation of time, declination of the Sun, day lengths,
    the analemma over Hanoi)."""
    return rows(os.path.join(OUT, "year.csv"))


def sun_events() -> list[dict]:
    """sims/A1/skychart/out/sun-events.csv: sunrise, noon and sunset against the NOAA calculator."""
    return rows(os.path.join(OUT, "sun-events.csv"))


# ---------------------------------------------------------------------------------------------- astronomy
def altaz(ha: float, dec: float, lat: float) -> tuple[float, float]:
    """The altitude and the azimuth (from north through east) of a point of hour angle ha and declination dec, seen
    from latitude lat. All in degrees."""
    h, d, p = (math.radians(v) for v in (ha, dec, lat))
    sa = math.sin(d) * math.sin(p) + math.cos(d) * math.cos(p) * math.cos(h)
    alt = math.asin(max(-1.0, min(1.0, sa)))
    y = -math.cos(d) * math.sin(h)
    x = math.sin(d) * math.cos(p) - math.cos(d) * math.sin(p) * math.cos(h)
    return math.degrees(alt), math.degrees(math.atan2(y, x)) % 360


def sun_radec(lam: float, eps: float = OBLIQUITY) -> tuple[float, float]:
    """The right ascension and the declination of the Sun at ecliptic longitude lam (degrees)."""
    l, e = math.radians(lam), math.radians(eps)
    dec = math.asin(math.sin(e) * math.sin(l))
    ra = math.atan2(math.cos(e) * math.sin(l), math.cos(l))
    return math.degrees(ra) % 360, math.degrees(dec)


def day_length(lat: float, dec: float, h0: float = -0.833) -> float:
    """The length of the day in hours: the Sun's centre above the altitude h0 (degrees; -0.833 for refraction and
    the radius of the Sun, 0 for the geometric day). 24 or 0 when the Sun does not set or rise."""
    p, d, h = (math.radians(v) for v in (lat, dec, h0))
    c = (math.sin(h) - math.sin(p) * math.sin(d)) / (math.cos(p) * math.cos(d))
    if c <= -1:
        return 24.0
    if c >= 1:
        return 0.0
    return 2 * math.degrees(math.acos(c)) / 15


J2000 = 2451545.0


def jd(year: int, month: int, day: int, hour: float = 0.0, minute: float = 0.0, tz: float = 7.0) -> float:
    """The Julian date (UT) of a clock time in the zone UTC + tz hours (UTC+7 in Vietnam), Gregorian calendar."""
    h = hour + minute / 60 - tz
    if month <= 2:
        year, month = year - 1, month + 12
    a = year // 100
    b = 2 - a + a // 4
    return (math.floor(365.25 * (year + 4716)) + math.floor(30.6001 * (month + 1)) + day + b - 1524.5) + h / 24


def gmst(t: float) -> float:
    """The Greenwich mean sidereal time in degrees at the Julian date t (UT), Meeus formula 12.4, as skychart."""
    c = (t - J2000) / 36525
    return (280.46061837 + 360.98564736629 * (t - J2000) + c * c * (0.000387933 - c / 38710000)) % 360


def lst(t: float, lon: float) -> float:
    """The local mean sidereal time in degrees at the longitude lon (east positive)."""
    return (gmst(t) + lon) % 360


def _rz(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])


def _ry(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]])


def precess(ra: float, dec: float, t: float) -> tuple[float, float]:
    """The right ascension and the declination of the date t (Julian date) of a point at (ra, dec) of J2000, with the
    IAU 1976 precession (zeta, z, theta of Meeus 21.3), as skychart. Good for some thousands of years either way."""
    c = (t - J2000) / 36525
    zeta = math.radians((2306.2181 * c + 0.30188 * c * c + 0.017998 * c ** 3) / 3600)
    z = math.radians((2306.2181 * c + 1.09468 * c * c + 0.018203 * c ** 3) / 3600)
    th = math.radians((2004.3109 * c - 0.42665 * c * c - 0.041833 * c ** 3) / 3600)
    r, d = math.radians(ra), math.radians(dec)
    u = np.array([math.cos(d) * math.cos(r), math.cos(d) * math.sin(r), math.sin(d)])
    v = _rz(z) @ _ry(-th) @ _rz(zeta) @ u
    return math.degrees(math.atan2(v[1], v[0])) % 360, math.degrees(math.asin(max(-1.0, min(1.0, v[2]))))


def star_place(s: dict, t: float) -> tuple[float, float]:
    """The right ascension and the declination of the date t of a star of the catalogue (a row of stars()): its
    proper motion from J2000, then the precession. skychart adds the annual aberration, at most 20 arcseconds."""
    yr = (t - J2000) / 365.25
    dec = s["dec_deg"] + s["pmdec"] * yr / 3600
    ra = s["ra_deg"] + s["pmra_cosdec"] * yr / 3600 / math.cos(math.radians(s["dec_deg"]))
    return precess(ra, dec, t)


def star_altaz(s: dict, t: float, lat: float, lon: float) -> tuple[float, float]:
    """The altitude and the azimuth of a star of the catalogue at the Julian date t (UT) from (lat, lon)."""
    ra, dec = star_place(s, t)
    return altaz(lst(t, lon) - ra, dec, lat)


def sun_place(t: float) -> tuple[float, float]:
    """The right ascension and the declination of the Sun at the Julian date t, by the low-accuracy formulas of
    Meeus, chapter 25 (good to about 0.01 degree)."""
    c = (t - J2000) / 36525
    L0 = 280.46646 + 36000.76983 * c + 0.0003032 * c * c
    M = math.radians(357.52911 + 35999.05029 * c - 0.0001537 * c * c)
    C = ((1.914602 - 0.004817 * c - 0.000014 * c * c) * math.sin(M) + (0.019993 - 0.000101 * c) * math.sin(2 * M)
         + 0.000289 * math.sin(3 * M))
    om = math.radians(125.04 - 1934.136 * c)
    lam = math.radians(L0 + C - 0.00569 - 0.00478 * math.sin(om))
    eps = math.radians(23.439291 - 0.0130042 * c + 0.00256 * math.cos(om))
    ra = math.degrees(math.atan2(math.cos(eps) * math.sin(lam), math.cos(lam))) % 360
    return ra, math.degrees(math.asin(math.sin(eps) * math.sin(lam)))


def sun_altaz(t: float, lat: float, lon: float) -> tuple[float, float]:
    """The altitude and the azimuth of the centre of the Sun at the Julian date t (UT) from (lat, lon), no refraction."""
    ra, dec = sun_place(t)
    return altaz(lst(t, lon) - ra, dec, lat)


def vec(alt: float, az: float) -> np.ndarray:
    """The unit vector of a direction of the sky in the frame of the observer: x east, y north, z up."""
    a, z = math.radians(alt), math.radians(az)
    return np.array([math.cos(a) * math.sin(z), math.cos(a) * math.cos(z), math.sin(a)])


def eq_vec(ha: float, dec: float, lat: float) -> np.ndarray:
    """The unit vector, in the frame of the observer (x east, y north, z up), of hour angle ha and declination dec."""
    return vec(*altaz(ha, dec, lat))


# ---------------------------------------------------------------------------------------------- maps of the sky
def south_map(alt: float, az: float) -> tuple[float, float]:
    """A map of the sky to the south, in degrees: x = az - 180 (east, az 90, on the left), y = alt."""
    return az - 180.0, alt


def north_map(alt: float, az: float) -> tuple[float, float]:
    """A map of the sky to the north, in degrees: x from -180 to 180 with north at 0 (west on the left), y = alt."""
    return (az + 180.0) % 360 - 180.0, alt


def dome(alt: float, az: float, R: float = 1.0) -> tuple[float, float]:
    """The all-sky map of a dome, looking up with north at the top: the zenith at the centre, the horizon a circle
    of radius R, and east on the left (as the sky looks when you lie on your back, head to the north)."""
    r = R * (90.0 - alt) / 90.0
    z = math.radians(az)
    return -r * math.sin(z), r * math.cos(z)


# ---------------------------------------------------------------------------------------------- drawing
def star_r(mag: float) -> float:
    """The radius in points of the dot of a star of magnitude mag: the area grows with the brightness. Sirius
    (-1.46) gets 3.4 pt, a star of magnitude 2 gets 2.0 pt, one of magnitude 4.5 the least, 0.7 pt."""
    return max(0.7, min(3.4, 0.7 + 0.53 * (4.5 - mag)))


def star(c, p, mag: float, label: str | None = None, pos="auto", color: str = "ink"):
    """A star at p: an ink dot whose area grows with its brightness, with an optional name (words, through the
    sidecar). Give the name with c.text yourself if it needs a gap or a halo."""
    c.point(p, color=color, r=star_r(mag))
    if label:
        c.text(p, label, pos=pos, gap=star_r(mag) + 1.8)


def horizon(c, x0: float, x1: float, y: float = 0.0, depth: float = 0.12, gap: float = 0.14):
    """The horizon from x0 to x1 at height y: a thick ink line over hatched ground."""
    c.path([(x0, y), (x1, y)], color="ink", width=HORIZON)
    k = max(1, int((x1 - x0) / gap))
    for i in range(k + 1):
        s = x0 + (x1 - x0) * i / k
        c.path([(s, y), (s - 0.7 * depth, y - depth)], color="muted", width=style.CONSTR)


def ground_disc(c, center, r: float, gap: float = 0.14):
    """The ground of a sphere drawing seen from outside (a disk in the plane of the horizon) is drawn by the caller;
    this draws short hatches under the line of the horizon from x - r to x + r at the height of center."""
    horizon(c, center[0] - r, center[0] + r, center[1], gap=gap)


def sun(c, p, r: float = 0.13, rays: int = 8, ray: float = 0.09, color: str = "accent"):
    """The Sun at p: an accent disk of radius r with short rays."""
    p = np.asarray(p, float)
    c.circle(p, r, color=color, width=style.VECTOR, fill=color)
    for i in range(rays):
        a = 2 * math.pi * i / rays
        u = np.array([math.cos(a), math.sin(a)])
        c.path([p + (r + 0.035) * u, p + (r + 0.035 + ray) * u], color=color, width=style.VECTOR)


def equator(c, pts, **kw):
    """The celestial equator through pts: dashed ink."""
    kw.setdefault("width", CIRCLE)
    return c.path(pts, color="ink", dash="dashed", **kw)


def ecliptic(c, pts, **kw):
    """The ecliptic through pts: dashed accent."""
    kw.setdefault("width", style.VECTOR)
    return c.path(pts, color="accent", dash="dashed", **kw)


def not_to_scale(c, p, pos="center"):
    """The words "not to scale" at p, in grey."""
    c.text(p, "not to scale", pos=pos, color="muted")


def compass(c, p, south: bool = True, size: float = 0.25):
    """The directions of a map of the sky: on a map to the south (south=True) east is on the left and west on the
    right; on a map to the north, west is on the left and east on the right. Draws E and W at the ends of a short
    line through p."""
    p = np.asarray(p, float)
    a, b = ("E", "W") if south else ("W", "E")
    c.path([p - (size, 0), p + (size, 0)], color="muted", width=style.CONSTR, arrow="<->")
    c.text(p - (size, 0), a, pos="left", gap=1.5, color="muted")
    c.text(p + (size, 0), b, pos="right", gap=1.5, color="muted")


# ---------------------------------------------------------------------------------------------- spheres in space
def circle3(center, normal, r: float, n: int = 181) -> np.ndarray:
    """The points of the circle in space of centre `center`, radius r, in the plane with normal `normal`."""
    nrm = np.asarray(normal, float)
    nrm = nrm / np.linalg.norm(nrm)
    a = np.cross(nrm, [0.0, 0.0, 1.0]) if abs(nrm[2]) < 0.9 else np.cross(nrm, [1.0, 0.0, 0.0])
    a /= np.linalg.norm(a)
    b = np.cross(nrm, a)
    t = np.linspace(0, 2 * math.pi, n)
    return np.asarray(center, float) + r * (np.outer(np.cos(t), a) + np.outer(np.sin(t), b))


def front_back(c, pts, center=(0.0, 0.0, 0.0), color: str = "ink", width: float = CIRCLE, dash: str = "solid",
               back_dash: str = "dotted", back_color: str = "muted", back_width: float = BACKW):
    """Draw a curve on a sphere in space (on a canvas with a camera): the parts on the near side of the centre as
    asked, the parts on the far side thin, grey and dotted. Gives back the projected points."""
    if c.camera is None:
        raise ValueError("front_back needs a canvas with a camera: @figure(..., view=(azimuth, elevation))")
    pts = np.asarray(pts, float)
    near = c.camera.depth(pts) >= c.camera.depth(np.asarray(center, float)) - 1e-9
    start = 0
    for i in range(1, len(pts) + 1):
        if i == len(pts) or near[i] != near[start]:
            piece = pts[start:min(i + 1, len(pts))]
            if len(piece) >= 2:
                if near[start]:
                    c.path(piece, color=color, width=width, dash=dash)
                else:
                    c.path(piece, color=back_color, width=back_width, dash=back_dash)
            start = i
    return c.P(pts)


def outline(c, R: float = 1.0, center=(0.0, 0.0, 0.0), color: str = "ink", width: float = style.VECTOR):
    """The outline of a sphere of radius R in space: a circle on the page about the projected centre."""
    if c.camera is None:
        raise ValueError("outline needs a canvas with a camera")
    p = c.camera.project(np.asarray(center, float))
    c.circle((float(p[0]), float(p[1])), R, color=color, width=width)
