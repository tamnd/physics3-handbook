// Command skychart computes the sky for a date, a time and a place: the altitude and the azimuth of the Sun, the
// Moon, the planets and the bright stars, the sunrise and the sunset, the sidereal time and the equation of time. It
// is the simulation skychart of A1, Chapter 1, and writes the data of the figures and the worked examples:
//
//	go run ./A1/skychart -out A1/skychart/out
//
// It writes sky.csv (the sky of the place at the instant), year.csv (the Sun through 2027), days.csv (the solar noon
// of the place and the phase of the Moon for each day of 2027), sun-events.csv (the sunrise, noon and sunset against
// the NOAA solar calculator) and summary.json. With no -out it prints the sky, with the solar noon of the date and the
// phase of the Moon at the instant in its first lines. It is also the simulation of A1, Chapter 2, for the noon
// shadow and the phases.
package main

import (
	"bufio"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"time"

	"github.com/tamnd/physics3-handbook/sims/A1/skychart/model"
)

const deg = math.Pi / 180

// Hanoi, Ho Chi Minh City and Sydney are the worked places of A1; Helsinki is near 60 degrees north.
var places = map[string][3]float64{
	"Hanoi":            {21.0285, 105.8542, 7},
	"Ho Chi Minh City": {10.8231, 106.6297, 7},
	"Sydney":           {-33.8688, 151.2093, 10},
	"Helsinki":         {60.1699, 24.9384, 2},
}

// Summary is the content of summary.json.
type Summary struct {
	Place          string             `json:"place"`
	Lat            float64            `json:"lat"`
	Lon            float64            `json:"lon"`
	TZ             float64            `json:"tz"`
	Local          string             `json:"local"`            // the instant of sky.csv, local time
	JD             float64            `json:"jd"`               // UT
	GMSTHours      float64            `json:"gmst_h"`           // Greenwich mean sidereal time
	LSTHours       float64            `json:"lst_h"`            // local mean sidereal time
	PoleAlt        float64            `json:"pole_alt"`         // the altitude of the north celestial pole, degrees
	PolarisAlt     float64            `json:"polaris_alt"`      // the altitude of Polaris at the instant
	PolarisDec     float64            `json:"polaris_dec"`      // its declination of the date
	PolarisAltHCMC float64            `json:"polaris_alt_hcmc"` // the altitude of Polaris from Ho Chi Minh City at the instant
	SiriusTransit  string             `json:"sirius_transit"`   // local time when Sirius crosses the meridian that night
	SiriusAlt      float64            `json:"sirius_alt"`       // its altitude then
	SiderealDay    float64            `json:"sidereal_day_s"`   // seconds of UT for 360 degrees of GMST
	DayDifference  float64            `json:"day_difference_s"` // 86400 s minus the sidereal day
	NoonAlt        map[string]float64 `json:"noon_alt"`         // altitude of the Sun at the solar noon of the solstices of 2027
	DayLength60    float64            `json:"day_length_60n_h"` // hours from sunrise to sunset at 60 N on 2027-06-21
	SunRatioHanoi  float64            `json:"sun_ratio_hanoi"`  // sin(noon altitude) in June over December, Hanoi
	NoonLocal      string             `json:"noon_local"`       // the solar noon of the date at the place, local time
	NoonDec        float64            `json:"noon_dec"`         // the declination of the Sun at that noon, degrees
	NoonAltDate    float64            `json:"noon_alt_date"`    // the altitude of the Sun at that noon, degrees
	MoonElong      float64            `json:"moon_elong"`       // the elongation of the Moon at the instant, degrees
	MoonPhase      float64            `json:"moon_phase"`       // its phase angle, degrees
	MoonLit        float64            `json:"moon_lit"`         // the lit fraction of its disk
	EqTimeMin      float64            `json:"eqtime_min"`       // the smallest equation of time of 2027, minutes
	EqTimeMinDate  string             `json:"eqtime_min_date"`
	EqTimeMax      float64            `json:"eqtime_max"`
	EqTimeMaxDate  string             `json:"eqtime_max_date"`
	NOAAMaxDiff    float64            `json:"noaa_max_diff_s"`   // the largest difference of a sunrise or a sunset from NOAA, s
	Refraction10   float64            `json:"refraction_10_deg"` // refraction at an apparent altitude of 10 degrees, degrees
	Refraction21   float64            `json:"refraction_21_deg"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "skychart:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("skychart", flag.ContinueOnError)
	fs.SetOutput(w)
	name := fs.String("place", "Hanoi", "a named place: Hanoi, Ho Chi Minh City, Sydney or Helsinki; -lat and -lon override it")
	lat := fs.Float64("lat", math.NaN(), "latitude, degrees, north positive")
	lon := fs.Float64("lon", math.NaN(), "longitude, degrees, east positive")
	tz := fs.Float64("tz", math.NaN(), "hours of the clock ahead of UTC")
	date := fs.String("date", "2027-01-01", "local date, YYYY-MM-DD")
	clock := fs.String("time", "20:00", "local time, HH:MM")
	noaa := fs.String("noaa", "../data/A1/noaa-solar/extract/sun-events.csv", "the NOAA extract, from the folder sims")
	out := fs.String("out", "", "output folder; with none, print the sky only")
	if err := fs.Parse(args); err != nil {
		return err
	}
	p, ok := places[*name]
	if !ok && (math.IsNaN(*lat) || math.IsNaN(*lon) || math.IsNaN(*tz)) {
		return fmt.Errorf("no place called %q: give -lat, -lon and -tz", *name)
	}
	for i, v := range []float64{*lat, *lon, *tz} {
		if !math.IsNaN(v) {
			p[i] = v
		}
	}
	switch {
	case p[0] < -90 || p[0] > 90:
		return fmt.Errorf("latitude %g is not between -90 and 90", p[0])
	case p[1] < -180 || p[1] > 360:
		return fmt.Errorf("longitude %g is not between -180 and 360", p[1])
	case p[2] < -12 || p[2] > 14:
		return fmt.Errorf("time zone %g is not between -12 and 14", p[2])
	}
	loc := time.FixedZone("", int(p[2]*3600))
	t, err := time.ParseInLocation("2006-01-02 15:04", *date+" "+*clock, loc)
	if err != nil {
		return err
	}
	sky := model.Sky(t, p[0], p[1])
	if *out == "" {
		writeDay(w, t, p)
		return writeSky(w, sky, t, p)
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	cmd := "# go run ./A1/skychart " + strings.Join(args, " ") + "\n"
	var b strings.Builder
	b.WriteString(cmd)
	if err := writeSky(&b, sky, t, p); err != nil {
		return err
	}
	if err := write(*out, "sky.csv", b.String()); err != nil {
		return err
	}
	s := Summary{Place: *name, Lat: p[0], Lon: p[1], TZ: p[2], Local: t.Format("2006-01-02 15:04"), JD: model.JD(t),
		GMSTHours: model.GMST(model.JD(t)) / 15, LSTHours: model.LST(model.JD(t), p[1]) / 15, NoonAlt: map[string]float64{}}
	s.PoleAlt, _ = model.AltAz(0, 90, p[0], model.LST(model.JD(t), p[1]))
	polaris, _ := model.FindStar("Polaris")
	pp := polaris.Place(t)
	s.PolarisAlt, _ = model.AltAz(pp.RA, pp.Dec, p[0], model.LST(model.JD(t), p[1]))
	s.PolarisDec = pp.Dec
	hcmc := places["Ho Chi Minh City"]
	s.PolarisAltHCMC, _ = model.AltAz(pp.RA, pp.Dec, hcmc[0], model.LST(model.JD(t), hcmc[1]))
	sirius, _ := model.FindStar("Sirius")
	tr := model.Transit(sirius, t, p[1])
	s.SiriusTransit = tr.In(loc).Format("2006-01-02 15:04:05")
	sp := sirius.Place(tr)
	s.SiriusAlt, _ = model.AltAz(sp.RA, sp.Dec, p[0], model.LST(model.JD(tr), p[1]))
	s.SiderealDay = 86400 * 360 / 360.98564736629
	s.DayDifference = 86400 - s.SiderealDay
	for _, c := range []string{"Hanoi", "Sydney"} {
		q := places[c]
		for _, m := range []time.Month{time.June, time.December} {
			d := 21
			if m == time.December {
				d = 22
			}
			_, noon, _ := model.SunEvents(2027, m, d, q[0], q[1], q[2])
			a, _ := model.SunAltAz(noon.T, q[0], q[1])
			s.NoonAlt[fmt.Sprintf("%s %s", c, m.String()[:3])] = a
		}
	}
	s.SunRatioHanoi = math.Sin(s.NoonAlt["Hanoi Jun"]*deg) / math.Sin(s.NoonAlt["Hanoi Dec"]*deg)
	r, _, st := model.SunEvents(2027, time.June, 21, 60, p[1], p[2])
	s.DayLength60 = st.T.Sub(r.T).Hours()
	s.Refraction10, s.Refraction21 = model.Refraction(10), model.Refraction(21)
	var noon time.Time
	noon, s.NoonDec, s.NoonAltDate = Noon(t, p)
	s.NoonLocal = noon.Format("2006-01-02 15:04:05")
	s.MoonElong, s.MoonPhase, s.MoonLit = model.MoonPhase(t)
	if err := write(*out, "days.csv", cmd+Days(2027, p)); err != nil {
		return err
	}

	year, lo, hi := Year(2027, p)
	s.EqTimeMin, s.EqTimeMinDate = lo.v, lo.date
	s.EqTimeMax, s.EqTimeMaxDate = hi.v, hi.date
	if err := write(*out, "year.csv", cmd+year); err != nil {
		return err
	}
	ev, maxDiff, err := CompareNOAA(*noaa)
	if err != nil {
		return err
	}
	s.NOAAMaxDiff = maxDiff
	if err := write(*out, "sun-events.csv", cmd+ev); err != nil {
		return err
	}
	js, err := json.MarshalIndent(s, "", "  ")
	if err != nil {
		return err
	}
	return write(*out, "summary.json", string(js)+"\n")
}

func writeSky(w io.Writer, sky []model.Body, t time.Time, p [3]float64) error {
	fmt.Fprintf(w, "# %s, latitude %.4f, longitude %.4f; GMST %.4f h, LST %.4f h\n", t.Format("2006-01-02 15:04 -07:00"),
		p[0], p[1], model.GMST(model.JD(t))/15, model.LST(model.JD(t), p[1])/15)
	fmt.Fprintln(w, "kind,name,ra_deg,dec_deg,alt_deg,az_deg,ha_deg,vmag")
	for _, b := range sky {
		v := ""
		if !math.IsNaN(b.V) {
			v = strconv.FormatFloat(b.V, 'f', 2, 64)
		}
		if _, err := fmt.Fprintf(w, "%s,%s,%.4f,%.4f,%.4f,%.4f,%.4f,%s\n", b.Kind, b.Name, b.RA, b.Dec, b.Alt, b.Az,
			b.HA, v); err != nil {
			return err
		}
	}
	return nil
}

// Noon returns the solar noon of the local date of t at the place p, in local time, with the declination and the
// altitude of the Sun at that instant.
func Noon(t time.Time, p [3]float64) (time.Time, float64, float64) {
	_, noon, _ := model.SunEvents(t.Year(), t.Month(), t.Day(), p[0], p[1], p[2])
	alt, _ := model.SunAltAz(noon.T, p[0], p[1])
	return noon.T.In(time.FixedZone("", int(p[2]*3600))), model.SunPlace(noon.T).Dec, alt
}

// writeDay prints the solar noon of the date and the phase of the Moon at the instant t, as two comment lines.
func writeDay(w io.Writer, t time.Time, p [3]float64) {
	noon, dec, alt := Noon(t, p)
	e, ph, k := model.MoonPhase(t)
	fmt.Fprintf(w, "# solar noon %s, the Sun at altitude %.4f, declination %.4f degrees\n", noon.Format("15:04:05"), alt,
		dec)
	fmt.Fprintf(w, "# Moon: elongation %.2f, phase angle %.2f degrees, lit fraction %.4f\n", e, ph, k)
}

// Days returns, for each day of the year y at the place p, the solar noon (local time), the declination and the
// altitude of the Sun at it, and the phase of the Moon at 20:00 local time.
func Days(y int, p [3]float64) string {
	var b strings.Builder
	b.WriteString("date,noon_local,noon_dec_deg,noon_alt_deg,moon_elong_deg,moon_phase_deg,moon_lit\n")
	loc := time.FixedZone("", int(p[2]*3600))
	for d := time.Date(y, 1, 1, 20, 0, 0, 0, loc); d.Year() == y; d = d.AddDate(0, 0, 1) {
		noon, dec, alt := Noon(d, p)
		e, ph, k := model.MoonPhase(d)
		fmt.Fprintf(&b, "%s,%s,%.4f,%.4f,%.3f,%.3f,%.4f\n", d.Format("2006-01-02"), noon.Format("15:04:05"), dec, alt,
			e, ph, k)
	}
	return b.String()
}

type extreme struct {
	v    float64
	date string
}

// Year returns the Sun through the year: the equation of time at 12:00 UT, the declination, the length of the day
// at four latitudes and the analemma (the Sun at 12:00 local mean time) at the place p, with the extremes of the
// equation of time.
func Year(y int, p [3]float64) (string, extreme, extreme) {
	var b strings.Builder
	b.WriteString("day,date,eqtime_min,dec_deg,day_eq_h,day_hanoi_h,day_sydney_h,day_60n_h,analemma_alt,analemma_az\n")
	lo, hi := extreme{v: math.Inf(1)}, extreme{v: math.Inf(-1)}
	lats := []float64{0, places["Hanoi"][0], places["Sydney"][0], 60}
	for d := time.Date(y, 1, 1, 12, 0, 0, 0, time.UTC); d.Year() == y; d = d.AddDate(0, 0, 1) {
		e := model.EquationOfTime(d)
		date := d.Format("2006-01-02")
		if e < lo.v {
			lo = extreme{e, date}
		}
		if e > hi.v {
			hi = extreme{e, date}
		}
		sun := model.SunPlace(d)
		fmt.Fprintf(&b, "%d,%s,%.4f,%.4f", d.YearDay(), date, e, sun.Dec)
		for _, la := range lats {
			r, _, s := model.SunEvents(y, d.Month(), d.Day(), la, 0, 0)
			switch {
			case r.OK && s.OK:
				fmt.Fprintf(&b, ",%.4f", s.T.Sub(r.T).Hours())
			default:
				fmt.Fprintf(&b, ",")
			}
		}
		lmt := d.Add(-time.Duration(p[1] / 15 * float64(time.Hour)))
		alt, az := model.SunAltAz(lmt, p[0], p[1])
		fmt.Fprintf(&b, ",%.4f,%.4f\n", alt, az)
	}
	return b.String(), lo, hi
}

// NOAARow is a row of data/A1/noaa-solar/extract/sun-events.csv.
type NOAARow struct {
	Place           string
	Lat, Lon, TZ    float64
	Year, Day       int
	Month           time.Month
	Rise, Noon, Set float64 // minutes after local midnight
	EqTime, Dec     float64
}

// ReadNOAA reads the NOAA extract.
func ReadNOAA(path string) ([]NOAARow, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	var rows []NOAARow
	sc := bufio.NewScanner(f)
	for sc.Scan() {
		ln := sc.Text()
		if strings.HasPrefix(ln, "#") || strings.HasPrefix(ln, "place,") || ln == "" {
			continue
		}
		c := strings.Split(ln, ",")
		if len(c) != 16 {
			return nil, fmt.Errorf("%s: a row with %d fields", path, len(c))
		}
		num := func(i int) float64 { v, e := strconv.ParseFloat(c[i], 64); err = errors.Join(err, e); return v }
		d, e := time.Parse("2006-01-02", c[4])
		err = errors.Join(err, e)
		rows = append(rows, NOAARow{c[0], num(1), num(2), num(3), d.Year(), d.Day(), d.Month(), num(6), num(7),
			num(8), num(14), num(15)})
		if err != nil {
			return nil, err
		}
	}
	return rows, sc.Err()
}

// minutes returns the minutes of t after the local midnight of the date.
func minutes(t time.Time, tz float64, y int, m time.Month, d int) float64 {
	loc := time.FixedZone("", int(tz*3600))
	return t.Sub(time.Date(y, m, d, 0, 0, 0, 0, loc)).Minutes()
}

// CompareNOAA computes the sunrise, the noon and the sunset of each row of the NOAA extract and returns the table
// and the largest difference of a sunrise or a sunset, in seconds.
func CompareNOAA(path string) (string, float64, error) {
	rows, err := ReadNOAA(path)
	if err != nil {
		return "", 0, err
	}
	var b strings.Builder
	b.WriteString("place,date,rise_min,noon_min,set_min,noaa_rise_min,noaa_noon_min,noaa_set_min,d_rise_s,d_noon_s,d_set_s\n")
	worst := 0.0
	for _, r := range rows {
		ri, no, se := model.SunEvents(r.Year, r.Month, r.Day, r.Lat, r.Lon, r.TZ)
		if !ri.OK || !se.OK {
			return "", 0, fmt.Errorf("%s %d-%d-%d: no sunrise or sunset", r.Place, r.Year, r.Month, r.Day)
		}
		m := [3]float64{minutes(ri.T, r.TZ, r.Year, r.Month, r.Day), minutes(no.T, r.TZ, r.Year, r.Month, r.Day),
			minutes(se.T, r.TZ, r.Year, r.Month, r.Day)}
		d := [3]float64{60 * (m[0] - r.Rise), 60 * (m[1] - r.Noon), 60 * (m[2] - r.Set)}
		worst = math.Max(worst, math.Max(math.Abs(d[0]), math.Abs(d[2])))
		fmt.Fprintf(&b, "%s,%d-%02d-%02d,%.3f,%.3f,%.3f,%.3f,%.3f,%.3f,%.1f,%.1f,%.1f\n", r.Place, r.Year, r.Month, r.Day,
			m[0], m[1], m[2], r.Rise, r.Noon, r.Set, d[0], d[1], d[2])
	}
	return b.String(), worst, nil
}

func write(dir, name, text string) error {
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
