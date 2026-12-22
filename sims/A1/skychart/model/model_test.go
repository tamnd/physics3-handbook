package model

import (
	"bufio"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"testing"
	"time"
)

const dataDir = "../../../../data"

// sep returns the angle between two directions on the sky, in degrees.
func sep(ra1, dec1, ra2, dec2 float64) float64 {
	u, v := Unit(ra1, dec1), Unit(ra2, dec2)
	c := u.Sub(v).Norm()
	return 2 * math.Asin(c/2) / deg
}

// The change of frame is a rotation: its matrix is orthogonal with determinant 1, and it keeps the length of every
// vector.
func TestHorizonIsARotation(t *testing.T) {
	for lat := -90.0; lat <= 90; lat += 7.5 {
		for lst := 0.0; lst < 360; lst += 37 {
			m := Horizon(lat, lst)
			p := m.Mul(m.T())
			for i := range 3 {
				for j := range 3 {
					want := 0.0
					if i == j {
						want = 1
					}
					if math.Abs(p[i][j]-want) > 1e-15 {
						t.Fatalf("lat %g, lst %g: (M M^T)[%d][%d] = %.3e", lat, lst, i, j, p[i][j])
					}
				}
			}
			det := m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) +
				m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
			if math.Abs(det-1) > 1e-15 {
				t.Fatalf("lat %g, lst %g: det = %.17g", lat, lst, det)
			}
			v := Vec{0.3, -1.7, 2.2}
			if math.Abs(m.Apply(v).Norm()-v.Norm()) > 1e-14 {
				t.Fatalf("lat %g, lst %g: the length changes", lat, lst)
			}
		}
	}
}

// The altitude of the north celestial pole equals the latitude, and the altitude of the south pole is minus the
// latitude, to 1e-9 degree, at every sidereal time. The pole is due north of a northern observer.
func TestPoleAltitudeIsLatitude(t *testing.T) {
	worst := 0.0
	for lat := -90.0; lat <= 90.0001; lat += 0.25 {
		for lst := 0.0; lst < 360; lst += 13 {
			n, az := AltAz(0, 90, lat, lst)
			s, _ := AltAz(123, -90, lat, lst)
			worst = math.Max(worst, math.Max(math.Abs(n-lat), math.Abs(s+lat)))
			if lat > 0 && lat < 90 && math.Abs(math.Remainder(az, 360)) > 1e-9 {
				t.Fatalf("lat %g: the pole is at azimuth %g", lat, az)
			}
		}
	}
	t.Logf("largest error %.2e degree", worst)
	if worst > 1e-9 {
		t.Errorf("the altitude of the pole differs from the latitude by %.2e degree", worst)
	}
}

// A star on the meridian, south of the zenith, is at the altitude 90 - lat + dec, due south.
func TestMeridianAltitude(t *testing.T) {
	for _, lat := range []float64{21.0285, 10.8231, 60, -33.8688} {
		for dec := -60.0; dec <= 60; dec += 10 {
			if dec >= lat {
				continue
			}
			alt, az := AltAz(77, dec, lat, 77)
			if math.Abs(alt-(90-lat+dec)) > 1e-9 || math.Abs(az-180) > 1e-9 {
				t.Errorf("lat %g, dec %g: alt %g az %g, want %g and 180", lat, dec, alt, az, 90-lat+dec)
			}
		}
	}
}

// RaDec undoes AltAz.
func TestRoundTrip(t *testing.T) {
	for _, lat := range []float64{-80, -33.8688, 0, 21.0285, 66} {
		for ra := 5.0; ra < 360; ra += 50 {
			for dec := -85.0; dec <= 85; dec += 17 {
				alt, az := AltAz(ra, dec, lat, 200)
				r, d := RaDec(alt, az, lat, 200)
				if sep(r, d, ra, dec) > 1e-10 {
					t.Fatalf("lat %g, ra %g, dec %g: back to %g, %g", lat, ra, dec, r, d)
				}
			}
		}
	}
}

// Examples 12.a and 12.b of Meeus: 1987 April 10 at 0h UT, GMST 13h10m46.3668s; at 19h21m00s UT, 8h34m57.0896s.
func TestGMSTMeeus(t *testing.T) {
	hms := func(h, m, s float64) float64 { return 15 * (h + m/60 + s/3600) }
	for _, c := range []struct {
		t    time.Time
		want float64
	}{
		{time.Date(1987, 4, 10, 0, 0, 0, 0, time.UTC), hms(13, 10, 46.3668)},
		{time.Date(1987, 4, 10, 19, 21, 0, 0, time.UTC), hms(8, 34, 57.0896)},
	} {
		if g := GMST(JD(c.t)); math.Abs(g-c.want) > 1e-5 {
			t.Errorf("%v: GMST %.7f degrees, want %.7f", c.t, g, c.want)
		}
	}
}

// The sidereal day is 23 h 56 min 4.09 s, 3 min 55.91 s shorter than the solar day.
func TestSiderealDay(t *testing.T) {
	t0 := time.Date(2027, 1, 1, 13, 0, 0, 0, time.UTC)
	g0 := GMST(JD(t0))
	day := 86164.0905 * float64(time.Second)
	g1 := GMST(JD(t0.Add(time.Duration(day))))
	if d := math.Remainder(g1-g0, 360); math.Abs(d) > 1e-5 {
		t.Errorf("after one sidereal day GMST moved by %.2e degree", d)
	}
	if d := 86400 - 86400*360/360.98564736629; math.Abs(d-235.909) > 1e-3 {
		t.Errorf("the difference of the days is %.4f s", d)
	}
}

// horizonsRow is a row of data/A1/horizons-sky/extract/geocentric-2027.csv.
type horizonsRow struct {
	body                   string
	jd                     float64
	ra, dec, appRA, appDec float64
}

func readHorizons(t *testing.T) []horizonsRow {
	f, err := os.Open(filepath.Join(dataDir, "A1/horizons-sky/extract/geocentric-2027.csv"))
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	var rows []horizonsRow
	sc := bufio.NewScanner(f)
	for sc.Scan() {
		c := strings.Split(sc.Text(), ",")
		if len(c) != 7 || c[0] == "body" {
			continue
		}
		var v [5]float64
		for i, k := range []int{1, 3, 4, 5, 6} {
			if v[i], err = strconv.ParseFloat(c[k], 64); err != nil {
				t.Fatal(err)
			}
		}
		rows = append(rows, horizonsRow{c[0], v[0], v[1], v[2], v[3], v[4]})
	}
	if len(rows) != 35 {
		t.Fatalf("%d rows of Horizons, want 35", len(rows))
	}
	return rows
}

// The Sun, the Moon and the planets agree with JPL Horizons (DE441) within the errors of their models: the elements
// of Table 1 of JPL give the Sun within 0.01 degree, the inner planets within 0.05 degree and Jupiter and Saturn
// within 0.3 degree; the series of the Almanac gives the Moon within 0.4 degree. The places of the date also hold
// the nutation (up to 0.005 degree), which skychart leaves out.
func TestBodiesAgainstHorizons(t *testing.T) {
	tol := map[string]float64{"Sun": 0.01, "Moon": 0.4, "Mercury": 0.05, "Venus": 0.05, "Mars": 0.05,
		"Jupiter": 0.3, "Saturn": 0.3}
	worst := map[string]float64{}
	for _, r := range readHorizons(t) {
		at := Time(r.jd)
		var p Place
		switch r.body {
		case "Sun":
			p = SunPlace(at)
		case "Moon":
			p = MoonPlace(at)
		default:
			var err error
			if p, err = PlanetPlace(r.body, at); err != nil {
				t.Fatal(err)
			}
		}
		d := math.Max(sep(p.RA2000, p.Dec2000, r.ra, r.dec), sep(p.RA, p.Dec, r.appRA, r.appDec))
		worst[r.body] = math.Max(worst[r.body], d)
		if d > tol[r.body]+0.005 {
			t.Errorf("%s at JD %.4f: %.4f degree from Horizons, want at most %g", r.body, r.jd, d, tol[r.body])
		}
	}
	t.Logf("largest separations from Horizons (degrees): %v", worst)
}

// The heliocentric orbit of Mars from the elements agrees with the vectors of Horizons in data/M1/horizons-mars
// (2019 to 2025) within 0.02 degree in direction and 2e-4 au in distance, the errors that JPL gives for the elements
// (40 arcseconds and 25 000 km).
func TestMarsAgainstHorizons(t *testing.T) {
	f, err := os.Open(filepath.Join(dataDir, "M1/horizons-mars/extract/mars.csv"))
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	mars, _ := Planet("Mars")
	sc := bufio.NewScanner(f)
	n, worstA, worstR := 0, 0.0, 0.0
	for sc.Scan() {
		c := strings.Split(sc.Text(), ",")
		if c[0] == "jd_tdb" {
			continue
		}
		var v [4]float64
		for i, k := range []int{0, 2, 3, 4} {
			v[i], _ = strconv.ParseFloat(c[k], 64)
		}
		want := Vec{v[1], v[2], v[3]}
		got := mars.Helio(v[0])
		lw, bw := Angles(want)
		lg, bg := Angles(got)
		worstA = math.Max(worstA, sep(lg, bg, lw, bw))
		worstR = math.Max(worstR, math.Abs(got.Norm()-want.Norm()))
		n++
	}
	t.Logf("%d rows: direction within %.4f degree, distance within %.2e au", n, worstA, worstR)
	if n != 439 || worstA > 0.02 || worstR > 2e-4 {
		t.Errorf("%d rows: direction within %.4f degree, distance within %.2e au", n, worstA, worstR)
	}
}

// Example 21.b of Meeus: Theta Persei, at 2h44m11.986s and +49 13 42.48 (J2000), with the proper motion of
// +0.03425 s and -0.0895 arcseconds a year, is at 2h46m11.331s and +49 20 54.54 on 2028 November 13.19 TD.
func TestPrecessionMeeus(t *testing.T) {
	jd := 2462088.69
	yr := (jd - J2000) / 365.25
	ra := 15*(2+44.0/60+11.986/3600) + 15*0.03425*yr/3600
	dec := 49 + 13.0/60 + 42.48/3600 - 0.0895*yr/3600
	r, d := Angles(Precession(jd).Apply(Unit(ra, dec)))
	wantR, wantD := 15*(2+46.0/60+11.331/3600), 49+20.0/60+54.54/3600
	if math.Abs(r-wantR) > 2e-5 || math.Abs(d-wantD) > 2e-5 {
		t.Errorf("ra %.6f dec %.6f, want %.6f and %.6f", r, d, wantR, wantD)
	}
}

// Kepler's equation is solved to round-off for any eccentricity below 1.
func TestKepler(t *testing.T) {
	for _, e := range []float64{0, 0.0167, 0.2056, 0.5, 0.9, 0.97} {
		for m := -3.0; m <= 3; m += 0.25 {
			ea := Kepler(m, e)
			if d := math.Abs(math.Remainder(ea-e*math.Sin(ea)-m, 2*math.Pi)); d > 1e-13 {
				t.Errorf("e %g, M %g: residual %.2e", e, m, d)
			}
		}
	}
}

// Bennett's refraction is 34.5 arcminutes at the horizon, 5.3 at 10 degrees and nothing at the zenith.
func TestRefraction(t *testing.T) {
	for _, c := range [][2]float64{{0, 34.5}, {10, 5.3}, {45, 1.0}, {90, 0}} {
		if r := Refraction(c[0]) * 60; math.Abs(r-c[1]) > 0.1 {
			t.Errorf("at %g degrees: %.2f arcminutes, want %g", c[0], r, c[1])
		}
	}
}

// The table of stars in stars.go is the extract data/A1/bright-stars.
func TestStarsMatchTheExtract(t *testing.T) {
	f, err := os.Open(filepath.Join(dataDir, "A1/bright-stars/extract/bright-stars.csv"))
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	sc := bufio.NewScanner(f)
	i := 0
	for sc.Scan() {
		c := strings.Split(sc.Text(), ",")
		if strings.HasPrefix(c[0], "#") || c[0] == "hr" {
			continue
		}
		if i >= len(Stars) {
			t.Fatalf("the extract has more than %d stars", len(Stars))
		}
		s := Stars[i]
		got := []string{strconv.Itoa(s.HR), s.Bayer, s.Name, strconv.FormatFloat(s.RA, 'f', 4, 64),
			strconv.FormatFloat(s.Dec, 'f', 4, 64), strconv.FormatFloat(s.PMRA, 'f', 3, 64),
			strconv.FormatFloat(s.PMDec, 'f', 3, 64), strconv.FormatFloat(s.V, 'f', 2, 64),
			strconv.FormatFloat(s.BV, 'f', 2, 64)}
		if strings.Join(got, ",") != sc.Text() {
			t.Errorf("star %d: %v, the extract has %s", i, got, sc.Text())
		}
		i++
	}
	if i != len(Stars) {
		t.Errorf("the extract has %d stars, stars.go %d", i, len(Stars))
	}
}

// The phase of the Moon agrees with JPL Horizons (data/A1/horizons-moon, every 6 hours of 2026 and 2027): the
// elongation within 0.5 degree and the lit fraction within 0.005, the errors that the series of the Almanac allows.
// The phase angle and the elongation add to nearly 180 degrees, and the lit fraction is (1 + cos phase)/2.
func TestMoonPhaseAgainstHorizons(t *testing.T) {
	f, err := os.Open(filepath.Join(dataDir, "A1/horizons-moon/extract/moon-sun.csv"))
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	n := 0
	var worstE, worstK float64
	sc := bufio.NewScanner(f)
	for sc.Scan() {
		c := strings.Split(sc.Text(), ",")
		if len(c) != 12 || c[0] != "year" {
			continue
		}
		var v [4]float64
		for i, k := range []int{1, 9, 10, 11} {
			if v[i], err = strconv.ParseFloat(c[k], 64); err != nil {
				t.Fatal(err)
			}
		}
		e, ph, k := MoonPhase(Time(v[0]))
		worstE = math.Max(worstE, math.Abs(e-v[2]))
		worstK = math.Max(worstK, math.Abs(k-v[1]/100))
		if math.Abs(e-v[2]) > 0.5 || math.Abs(k-v[1]/100) > 0.005 {
			t.Errorf("JD %.2f: elongation %.3f, lit %.4f; Horizons %.3f, %.4f", v[0], e, k, v[2], v[1]/100)
		}
		if math.Abs(e+ph-180) > 0.2 || math.Abs(k-(1+math.Cos(ph*deg))/2) > 1e-12 {
			t.Errorf("JD %.2f: elongation %.3f and phase angle %.3f", v[0], e, ph)
		}
		n++
	}
	if n != 2921 {
		t.Fatalf("%d rows of Horizons for 2026 and 2027, want 2921", n)
	}
	t.Logf("largest differences from Horizons: elongation %.3f degree, lit fraction %.4f", worstE, worstK)
}
