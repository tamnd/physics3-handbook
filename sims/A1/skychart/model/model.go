// Package model is the model of the simulation skychart of A1: time, sidereal time, the rotation from the
// equatorial frame to the horizon frame, the Sun and the planets from the elements of JPL, the Moon from the
// low-precision series of the Astronomical Almanac, the stars of the Bright Star Catalogue with precession, and
// the rising and setting of the Sun. The command in the folder above writes the data of the figures with it, and
// a WebAssembly bundle of A1 can run it in the moving figures of the site (docs/plan/52-webassembly.md).
package model

import (
	"errors"
	"math"
	"time"
)

const (
	deg = math.Pi / 180
	// J2000 is the Julian date of 2000 January 1, 12:00 TT.
	J2000 = 2451545.0
	// DeltaT is TT - UT in seconds for the 2020s (IERS Bulletin A gives 69.1 to 69.2 s). The Sun, the Moon and the
	// planets are computed in TT; the sidereal time in UT.
	DeltaT = 69.2
	// LightDay is the speed of light in au per day: 299792458 m/s * 86400 s / 149597870700 m.
	LightDay = 299792458.0 * 86400 / 149597870700
	// Obliquity0 is the obliquity of the ecliptic of J2000 (IAU 2006), 84381.406 arcseconds.
	Obliquity0 = 84381.406 / 3600
	// SunAltitude is the altitude of the centre of the Sun at sunrise and sunset: 34 arcminutes of refraction at the
	// horizon and 16 arcminutes of radius, below the horizon.
	SunAltitude = -0.833
	// EarthRadius is the equatorial radius of the Earth in km (IAU 2015 nominal).
	EarthRadius = 6378.1
)

// Vec is a vector in a frame with three perpendicular axes.
type Vec [3]float64

// Mat is a 3 x 3 matrix that acts on a Vec from the left.
type Mat [3][3]float64

// Apply returns m v.
func (m Mat) Apply(v Vec) Vec {
	var r Vec
	for i := range 3 {
		r[i] = m[i][0]*v[0] + m[i][1]*v[1] + m[i][2]*v[2]
	}
	return r
}

// Mul returns m n.
func (m Mat) Mul(n Mat) Mat {
	var r Mat
	for i := range 3 {
		for j := range 3 {
			r[i][j] = m[i][0]*n[0][j] + m[i][1]*n[1][j] + m[i][2]*n[2][j]
		}
	}
	return r
}

// T returns the transpose of m, which is its inverse when m is a rotation.
func (m Mat) T() Mat {
	var r Mat
	for i := range 3 {
		for j := range 3 {
			r[i][j] = m[j][i]
		}
	}
	return r
}

// Norm returns the length of v.
func (v Vec) Norm() float64 { return math.Sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2]) }

// Sub returns v - w.
func (v Vec) Sub(w Vec) Vec { return Vec{v[0] - w[0], v[1] - w[1], v[2] - w[2]} }

// RotX, RotY and RotZ turn a vector by the angle a (radians) about an axis, counter-clockwise as seen from the tip
// of the axis.
func RotX(a float64) Mat {
	c, s := math.Cos(a), math.Sin(a)
	return Mat{{1, 0, 0}, {0, c, -s}, {0, s, c}}
}

// RotY turns a vector about the y axis.
func RotY(a float64) Mat {
	c, s := math.Cos(a), math.Sin(a)
	return Mat{{c, 0, s}, {0, 1, 0}, {-s, 0, c}}
}

// RotZ turns a vector about the z axis.
func RotZ(a float64) Mat {
	c, s := math.Cos(a), math.Sin(a)
	return Mat{{c, -s, 0}, {s, c, 0}, {0, 0, 1}}
}

// Unit returns the unit vector of the longitude lon and the latitude lat (degrees) of a frame: right ascension and
// declination in an equatorial frame, ecliptic longitude and latitude in an ecliptic frame.
func Unit(lon, lat float64) Vec {
	return Vec{math.Cos(lat*deg) * math.Cos(lon*deg), math.Cos(lat*deg) * math.Sin(lon*deg), math.Sin(lat * deg)}
}

// Angles returns the longitude in [0, 360) and the latitude of v, in degrees. The latitude comes from atan2, which
// keeps its precision near the poles, where asin does not.
func Angles(v Vec) (lon, lat float64) {
	lon = math.Atan2(v[1], v[0]) / deg
	if lon < 0 {
		lon += 360
	}
	return lon, math.Atan2(v[2], math.Hypot(v[0], v[1])) / deg
}

// JD returns the Julian date of the instant t (UTC, taken as UT1; the two differ by less than 0.9 s).
func JD(t time.Time) float64 {
	return J2000 + float64(t.Sub(time.Date(2000, 1, 1, 12, 0, 0, 0, time.UTC)))/float64(24*time.Hour)
}

// Time returns the instant of the Julian date jd (UT).
func Time(jd float64) time.Time {
	return time.Date(2000, 1, 1, 12, 0, 0, 0, time.UTC).Add(time.Duration((jd - J2000) * float64(24*time.Hour)))
}

// GMST returns the Greenwich mean sidereal time in degrees, in [0, 360), at the Julian date jd (UT), by formula 12.4
// of Meeus (Astronomical Algorithms, 1998), from the IAU 1982 expression.
func GMST(jd float64) float64 {
	t := (jd - J2000) / 36525
	g := 280.46061837 + 360.98564736629*(jd-J2000) + t*t*(0.000387933-t/38710000)
	g = math.Mod(g, 360)
	if g < 0 {
		g += 360
	}
	return g
}

// LST returns the local mean sidereal time in degrees at the longitude lon (degrees, east positive).
func LST(jd, lon float64) float64 {
	return math.Mod(GMST(jd)+lon+720, 360)
}

// Horizon returns the rotation from the equatorial frame of the date (x toward the vernal equinox, z toward the
// north celestial pole) to the horizon frame (x east, y north, z the zenith) of an observer at the latitude lat for
// the local sidereal time lst (degrees). It turns the sky by -lst about the pole, so that x points to the meridian
// on the equator, and then tilts the pole down to the altitude lat over the north point.
func Horizon(lat, lst float64) Mat {
	s, c := math.Sin(lat*deg), math.Cos(lat*deg)
	// the columns are the meridian point of the equator, the east point and the north celestial pole
	tilt := Mat{{0, 1, 0}, {-s, 0, c}, {c, 0, s}}
	return tilt.Mul(RotZ(-lst * deg))
}

// AltAz returns the altitude and the azimuth (degrees, the azimuth from north through east) of a point of right
// ascension ra and declination dec (degrees, of the date) for an observer at the latitude lat at the local sidereal
// time lst.
func AltAz(ra, dec, lat, lst float64) (alt, az float64) {
	return HorizonAngles(Horizon(lat, lst).Apply(Unit(ra, dec)))
}

// HorizonAngles returns the altitude and the azimuth of a vector of the horizon frame.
func HorizonAngles(v Vec) (alt, az float64) {
	az = math.Atan2(v[0], v[1]) / deg
	if az < 0 {
		az += 360
	}
	return math.Atan2(v[2], math.Hypot(v[0], v[1])) / deg, az
}

// RaDec returns the right ascension and the declination (degrees, of the date) of the point of altitude alt and
// azimuth az, the inverse of AltAz.
func RaDec(alt, az, lat, lst float64) (ra, dec float64) {
	h := Vec{math.Cos(alt*deg) * math.Sin(az*deg), math.Cos(alt*deg) * math.Cos(az*deg), math.Sin(alt * deg)}
	return Angles(Horizon(lat, lst).T().Apply(h))
}

// HourAngle returns the hour angle lst - ra in degrees, in (-180, 180]: positive to the west of the meridian.
func HourAngle(ra, lst float64) float64 {
	h := math.Mod(lst-ra+540, 360) - 180
	if h == -180 {
		h = 180
	}
	return h
}

// Precession returns the rotation from the mean equatorial frame of J2000 to the mean equatorial frame of the
// Julian date jd (TT), with the angles zeta, z and theta of the IAU 1976 precession (Meeus, formulas 21.3).
func Precession(jd float64) Mat {
	t := (jd - J2000) / 36525
	zeta := (2306.2181*t + 0.30188*t*t + 0.017998*t*t*t) / 3600
	z := (2306.2181*t + 1.09468*t*t + 0.018203*t*t*t) / 3600
	theta := (2004.3109*t - 0.42665*t*t - 0.041833*t*t*t) / 3600
	return RotZ(z * deg).Mul(RotY(-theta * deg)).Mul(RotZ(zeta * deg))
}

// Obliquity returns the mean obliquity of the ecliptic of the Julian date jd (TT) in degrees (IAU 2006, to t^2).
func Obliquity(jd float64) float64 {
	t := (jd - J2000) / 36525
	return Obliquity0 + (-46.836769*t-0.0001831*t*t)/3600
}

// Elements are the Keplerian elements of a planet and their rates per Julian century, from Table 1 of "Approximate
// Positions of the Planets" (E. M. Standish, JPL), for the mean ecliptic and equinox of J2000, valid from 1800 to
// 2050: a (au), e, I, L (mean longitude), Peri (longitude of the perihelion) and Node (degrees).
type Elements struct {
	Name                         string
	A, E, I, L, Peri, Node       float64
	DA, DE, DI, DL, DPeri, DNode float64
}

// Planets are the elements of Table 1. "Earth" is the barycentre of the Earth and the Moon.
var Planets = []Elements{
	{"Mercury", 0.38709927, 0.20563593, 7.00497902, 252.25032350, 77.45779628, 48.33076593,
		0.00000037, 0.00001906, -0.00594749, 149472.67411175, 0.16047689, -0.12534081},
	{"Venus", 0.72333566, 0.00677672, 3.39467605, 181.97909950, 131.60246718, 76.67984255,
		0.00000390, -0.00004107, -0.00078890, 58517.81538729, 0.00268329, -0.27769418},
	{"Earth", 1.00000261, 0.01671123, -0.00001531, 100.46457166, 102.93768193, 0.0,
		0.00000562, -0.00004392, -0.01294668, 35999.37244981, 0.32327364, 0.0},
	{"Mars", 1.52371034, 0.09339410, 1.84969142, -4.55343205, -23.94362959, 49.55953891,
		0.00001847, 0.00007882, -0.00813131, 19140.30268499, 0.44441088, -0.29257343},
	{"Jupiter", 5.20288700, 0.04838624, 1.30439695, 34.39644051, 14.72847983, 100.47390909,
		-0.00011607, -0.00013253, -0.00183714, 3034.74612775, 0.21252668, 0.20469106},
	{"Saturn", 9.53667594, 0.05386179, 2.48599187, 49.95424423, 92.59887831, 113.66242448,
		-0.00125060, -0.00050991, 0.00193609, 1222.49362201, -0.41897216, -0.28867794},
	{"Uranus", 19.18916464, 0.04725744, 0.77263783, 313.23810451, 170.95427630, 74.01692503,
		-0.00196176, -0.00004397, -0.00242939, 428.48202785, 0.40805281, 0.04240589},
	{"Neptune", 30.06992276, 0.00859048, 1.77004347, -55.12002969, 44.96476227, 131.78422574,
		0.00026291, 0.00005105, 0.00035372, 218.45945325, -0.32241464, -0.00508664},
}

// Planet returns the elements of the planet called name.
func Planet(name string) (Elements, bool) {
	for _, p := range Planets {
		if p.Name == name {
			return p, true
		}
	}
	return Elements{}, false
}

// Kepler solves E - e sin(E) = M for the eccentric anomaly E (radians) by Newton's method.
func Kepler(m, e float64) float64 {
	m = math.Remainder(m, 2*math.Pi)
	ea := m + e*math.Sin(m)
	for range 50 {
		d := (ea - e*math.Sin(ea) - m) / (1 - e*math.Cos(ea))
		ea -= d
		if math.Abs(d) < 1e-15 {
			break
		}
	}
	return ea
}

// Helio returns the position of the planet at the Julian date jd (TT) in au, in the frame of the mean ecliptic and
// equinox of J2000 with the Sun at the origin.
func (p Elements) Helio(jd float64) Vec {
	t := (jd - J2000) / 36525
	a, e := p.A+p.DA*t, p.E+p.DE*t
	inc, l := (p.I+p.DI*t)*deg, (p.L+p.DL*t)*deg
	peri, node := (p.Peri+p.DPeri*t)*deg, (p.Node+p.DNode*t)*deg
	ea := Kepler(l-peri, e)
	orb := Vec{a * (math.Cos(ea) - e), a * math.Sqrt(1-e*e) * math.Sin(ea), 0}
	// the orbit plane turned by the argument of the perihelion, the inclination and the node
	return RotZ(node).Mul(RotX(inc)).Mul(RotZ(peri - node)).Apply(orb)
}

// EclipticToEquator returns the rotation from the ecliptic frame to the equatorial frame of the same equinox, for
// the obliquity eps (degrees).
func EclipticToEquator(eps float64) Mat { return RotX(eps * deg) }

// Place is the position of a body on the sky for a geocentric observer, in degrees.
type Place struct {
	RA2000, Dec2000 float64 // astrometric, of J2000: corrected for the time that light takes, not for aberration
	RA, Dec         float64 // of the date: precessed, with the annual aberration, without nutation
	Dist            float64 // au
}

// earthVel returns the velocity of the Earth (barycentre of the Earth and the Moon) in au per day, ecliptic J2000.
func earthVel(jd float64) Vec {
	earth, _ := Planet("Earth")
	return earth.Helio(jd + 0.05).Sub(earth.Helio(jd - 0.05)).scale(10)
}

func (v Vec) scale(k float64) Vec { return Vec{k * v[0], k * v[1], k * v[2]} }
func (v Vec) add(w Vec) Vec       { return Vec{v[0] + w[0], v[1] + w[1], v[2] + w[2]} }

// place turns a geocentric ecliptic J2000 direction (au) into a Place, at the Julian date jd (TT).
func place(jd float64, geo Vec) Place {
	eq := EclipticToEquator(Obliquity0)
	var p Place
	p.Dist = geo.Norm()
	p.RA2000, p.Dec2000 = Angles(eq.Apply(geo))
	// annual aberration to first order: the direction of the light moves by the velocity of the Earth over c
	u := geo.scale(1 / p.Dist).add(earthVel(jd).scale(1 / LightDay))
	p.RA, p.Dec = Angles(Precession(jd).Apply(eq.Apply(u)))
	return p
}

// SunPlace returns the place of the Sun at the instant t (UTC).
func SunPlace(t time.Time) Place {
	jd := JD(t) + DeltaT/86400
	earth, _ := Planet("Earth")
	return place(jd, earth.Helio(jd).scale(-1))
}

// PlanetPlace returns the place of the planet called name at the instant t (UTC), with the time that its light
// takes to reach the Earth.
func PlanetPlace(name string, t time.Time) (Place, error) {
	p, ok := Planet(name)
	if !ok || name == "Earth" {
		return Place{}, errors.New("skychart: no planet called " + name)
	}
	jd := JD(t) + DeltaT/86400
	earth, _ := Planet("Earth")
	e := earth.Helio(jd)
	geo := p.Helio(jd).Sub(e)
	for range 3 {
		geo = p.Helio(jd - geo.Norm()/LightDay).Sub(e)
	}
	return place(jd, geo), nil
}

// MoonEcliptic returns the geocentric ecliptic longitude and latitude of the Moon (degrees, mean equinox of the
// date) and its horizontal parallax (degrees) at the Julian date jd (TT), by the low-precision formulas of the
// Astronomical Almanac (section D), good to about 0.3 degree in longitude and 0.2 degree in latitude.
func MoonEcliptic(jd float64) (lon, lat, par float64) {
	t := (jd - J2000) / 36525
	s := func(a, b float64) float64 { return math.Sin((a + b*t) * deg) }
	c := func(a, b float64) float64 { return math.Cos((a + b*t) * deg) }
	lon = 218.32 + 481267.881*t + 6.29*s(135.0, 477198.87) - 1.27*s(259.3, -413335.36) + 0.66*s(235.7, 890534.22) +
		0.21*s(269.9, 954397.74) - 0.19*s(357.5, 35999.05) - 0.11*s(186.5, 966404.03)
	lat = 5.13*s(93.3, 483202.02) + 0.28*s(228.2, 960400.89) - 0.28*s(318.3, 6003.15) - 0.17*s(217.6, -407332.21)
	par = 0.9508 + 0.0518*c(135.0, 477198.87) + 0.0095*c(259.3, -413335.36) + 0.0078*c(235.7, 890534.22) +
		0.0028*c(269.9, 954397.74)
	lon = math.Mod(lon, 360)
	if lon < 0 {
		lon += 360
	}
	return lon, lat, par
}

// MoonPlace returns the geocentric place of the Moon at the instant t (UTC). The series is of the date, so RA2000
// and Dec2000 are left at the place of the date turned back by the precession. Dist is in au.
func MoonPlace(t time.Time) Place {
	jd := JD(t) + DeltaT/86400
	lon, lat, par := MoonEcliptic(jd)
	v := EclipticToEquator(Obliquity(jd)).Apply(Unit(lon, lat))
	var p Place
	p.RA, p.Dec = Angles(v)
	p.RA2000, p.Dec2000 = Angles(Precession(jd).T().Apply(v))
	p.Dist = EarthRadius / math.Sin(par*deg) * 1000 / 149597870700
	return p
}

// MoonPhase returns the phase of the Moon at the instant t (UTC), for the centre of the Earth: the elongation, the
// angle Sun-Earth-Moon (degrees, 0 at new moon); the phase angle, the angle Sun-Moon-Earth (degrees, 0 at full
// moon); and the lit fraction of the disk, (1 + cos phase)/2. The phase angle follows from the elongation and the
// two distances in the triangle of the three bodies.
func MoonPhase(t time.Time) (elong, phase, lit float64) {
	s, m := SunPlace(t), MoonPlace(t)
	c := Unit(s.RA, s.Dec)
	d := Unit(m.RA, m.Dec)
	cosE := c[0]*d[0] + c[1]*d[1] + c[2]*d[2]
	elong = math.Acos(math.Max(-1, math.Min(1, cosE))) / deg
	phase = math.Atan2(s.Dist*math.Sin(elong*deg), m.Dist-s.Dist*cosE) / deg
	lit = (1 + math.Cos(phase*deg)) / 2
	return elong, phase, lit
}

// Topocentric moves a geocentric place of the date to the place seen by an observer on the surface of a round
// Earth at the latitude lat, for the local sidereal time lst. It matters for the Moon (up to 1 degree) and hardly
// for the rest.
func Topocentric(p Place, lat, lst float64) Place {
	r := p.Dist * 149597870700 / 1000 // km
	obs := Unit(lst, lat).scale(EarthRadius)
	q := Unit(p.RA, p.Dec).scale(r).Sub(obs)
	p.RA, p.Dec = Angles(q)
	p.Dist = q.Norm() * 1000 / 149597870700
	return p
}

// Star is a star of the extract data/A1/bright-stars: J2000 position (degrees), proper motion (arcseconds per
// year, in right ascension times cos(dec) and in declination), V magnitude and colour B-V.
type Star struct {
	HR          int
	Bayer, Name string
	RA, Dec     float64
	PMRA, PMDec float64
	V, BV       float64
}

// Place returns the place of the star at the instant t (UTC): the proper motion from J2000, then the precession to
// the date and the annual aberration.
func (s Star) Place(t time.Time) Place {
	jd := JD(t) + DeltaT/86400
	yr := (jd - J2000) / 365.25
	dec := s.Dec + s.PMDec*yr/3600
	ra := s.RA + s.PMRA*yr/3600/math.Cos(s.Dec*deg)
	u := Unit(ra, dec)
	var p Place
	p.RA2000, p.Dec2000 = Angles(u)
	ecl := EclipticToEquator(Obliquity0)
	u = u.add(ecl.Apply(earthVel(jd)).scale(1 / LightDay))
	p.RA, p.Dec = Angles(Precession(jd).Apply(u))
	return p
}

// FindStar returns the star with the proper name or the Bayer name name.
func FindStar(name string) (Star, bool) {
	for _, s := range Stars {
		if s.Name == name || s.Bayer == name {
			return s, true
		}
	}
	return Star{}, false
}

// EquationOfTime returns the equation of time at the instant t in minutes: apparent solar time minus mean solar
// time. The hour angle of the true Sun at Greenwich is GMST - RA of the Sun; the hour angle of the mean Sun is the
// time of day (UT) minus 12 h.
func EquationOfTime(t time.Time) float64 {
	t = t.UTC()
	sun := SunPlace(t)
	ut := float64(t.Sub(time.Date(t.Year(), t.Month(), t.Day(), 0, 0, 0, 0, time.UTC))) / float64(time.Hour)
	d := math.Mod(GMST(JD(t))-sun.RA-(15*ut-180)+540, 360) - 180
	return 4 * d
}

// Event is the time of a sunrise, a solar noon or a sunset, with the azimuth of the Sun.
type Event struct {
	T  time.Time
	Az float64
	OK bool
}

// SunEvents returns the sunrise, the solar noon and the sunset of the local date (year, month, day) for a place at
// the latitude lat and the longitude lon (degrees, east positive) whose clock is tz hours ahead of UTC. The noon is
// the instant when the hour angle of the Sun is zero; the rise and set are the instants when the centre of the Sun
// is at SunAltitude. Each is found by a few steps that use the place of the Sun at the instant itself. OK is false
// when the Sun does not rise or does not set that day.
func SunEvents(year int, month time.Month, day int, lat, lon, tz float64) (rise, noon, set Event) {
	loc := time.FixedZone("", int(tz*3600))
	start := time.Date(year, month, day, 0, 0, 0, 0, loc)
	// the solar noon: move t until the hour angle of the Sun is zero
	t := start.Add(time.Duration((12 - lon/15 + tz) * float64(time.Hour)))
	for range 10 {
		sun := SunPlace(t)
		h := HourAngle(sun.RA, LST(JD(t), lon))
		dt := -h / 360 * 24 // hours: the hour angle of the Sun grows by about 360 degrees a day
		t = t.Add(time.Duration(dt * float64(time.Hour)))
		if math.Abs(dt) < 1e-6 {
			break
		}
	}
	noon = Event{T: t, Az: azSun(t, lat, lon), OK: true}
	event := func(sign float64) Event {
		u := noon.T
		for range 20 {
			sun := SunPlace(u)
			cosH := (math.Sin(SunAltitude*deg) - math.Sin(lat*deg)*math.Sin(sun.Dec*deg)) /
				(math.Cos(lat*deg) * math.Cos(sun.Dec*deg))
			if math.Abs(cosH) > 1 {
				return Event{}
			}
			want := sign * math.Acos(cosH) / deg
			h := HourAngle(sun.RA, LST(JD(u), lon))
			dt := (want - h) / 360 * 24
			u = u.Add(time.Duration(dt * float64(time.Hour)))
			if math.Abs(dt) < 1e-6 {
				return Event{T: u, Az: azSun(u, lat, lon), OK: true}
			}
		}
		return Event{}
	}
	return event(-1), noon, event(1)
}

func azSun(t time.Time, lat, lon float64) float64 {
	sun := SunPlace(t)
	_, az := AltAz(sun.RA, sun.Dec, lat, LST(JD(t), lon))
	return az
}

// SunAltAz returns the altitude and the azimuth of the centre of the Sun (no refraction) at the instant t for a
// place at the latitude lat and the longitude lon.
func SunAltAz(t time.Time, lat, lon float64) (alt, az float64) {
	sun := SunPlace(t)
	return AltAz(sun.RA, sun.Dec, lat, LST(JD(t), lon))
}

// Refraction returns the refraction in degrees for a star seen at the apparent altitude alt (degrees), by the
// formula of G. G. Bennett (1982) for 10 degrees Celsius and 101 kPa: R = cot(alt + 7.31/(alt + 4.4)) arcminutes.
func Refraction(alt float64) float64 {
	if alt >= 90 {
		return 0
	}
	return 1 / math.Tan((alt+7.31/(alt+4.4))*deg) / 60
}

// Body is one line of the sky.
type Body struct {
	Kind, Name  string
	RA, Dec     float64 // of the date, topocentric for the Moon
	Alt, Az, HA float64
	V           float64 // V magnitude of a star; NaN for the rest
}

// Sky returns the Sun, the Moon, the planets from Mercury to Saturn and the stars for the instant t and the place.
func Sky(t time.Time, lat, lon float64) []Body {
	lst := LST(JD(t), lon)
	var bs []Body
	add := func(kind, name string, p Place, v float64) {
		alt, az := AltAz(p.RA, p.Dec, lat, lst)
		bs = append(bs, Body{kind, name, p.RA, p.Dec, alt, az, HourAngle(p.RA, lst), v})
	}
	add("sun", "Sun", SunPlace(t), math.NaN())
	add("moon", "Moon", Topocentric(MoonPlace(t), lat, lst), math.NaN())
	for _, n := range []string{"Mercury", "Venus", "Mars", "Jupiter", "Saturn"} {
		pl, _ := PlanetPlace(n, t)
		add("planet", n, pl, math.NaN())
	}
	for _, st := range Stars {
		n := st.Name
		if n == "" {
			n = st.Bayer
		}
		add("star", n, st.Place(t), st.V)
	}
	return bs
}

// Transit returns the instant near t (within half a day) when the star crosses the meridian of the longitude lon.
func Transit(s Star, t time.Time, lon float64) time.Time {
	for range 10 {
		p := s.Place(t)
		h := HourAngle(p.RA, LST(JD(t), lon))
		dt := -h / 360.9856 * 24
		t = t.Add(time.Duration(dt * float64(time.Hour)))
		if math.Abs(dt) < 1e-7 {
			break
		}
	}
	return t
}
