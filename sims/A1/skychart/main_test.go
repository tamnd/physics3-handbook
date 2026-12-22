package main

import (
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
	"time"

	"github.com/tamnd/physics3-handbook/sims/A1/skychart/model"
)

const dataDir = "../../../data"

// The sunrise, the solar noon and the sunset agree with the NOAA solar calculator within 1 minute, for Hanoi,
// Sydney and Helsinki at the equinoxes and solstices of 2027. The equation of time agrees within 0.1 min and the
// declination of the Sun within 0.01 degree.
func TestSunAgainstNOAA(t *testing.T) {
	rows, err := ReadNOAA(filepath.Join(dataDir, "A1/noaa-solar/extract/sun-events.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if len(rows) != 12 {
		t.Fatalf("%d rows, want 12", len(rows))
	}
	worst := 0.0
	for _, r := range rows {
		ri, no, se := model.SunEvents(r.Year, r.Month, r.Day, r.Lat, r.Lon, r.TZ)
		if !ri.OK || !se.OK {
			t.Fatalf("%s %v: no sunrise or sunset", r.Place, r.Month)
		}
		got := []float64{minutes(ri.T, r.TZ, r.Year, r.Month, r.Day), minutes(no.T, r.TZ, r.Year, r.Month, r.Day),
			minutes(se.T, r.TZ, r.Year, r.Month, r.Day)}
		for i, want := range []float64{r.Rise, r.Noon, r.Set} {
			d := math.Abs(got[i] - want)
			worst = math.Max(worst, d)
			if d > 1 {
				t.Errorf("%s %d-%02d-%02d event %d: %.2f min, NOAA %.2f min", r.Place, r.Year, r.Month, r.Day, i,
					got[i], want)
			}
		}
		if e := model.EquationOfTime(no.T); math.Abs(e-r.EqTime) > 0.1 {
			t.Errorf("%s %v: equation of time %.3f min, NOAA %.3f", r.Place, r.Month, e, r.EqTime)
		}
		if d := model.SunPlace(no.T).Dec; math.Abs(d-r.Dec) > 0.01 {
			t.Errorf("%s %v: declination %.4f, NOAA %.4f", r.Place, r.Month, d, r.Dec)
		}
	}
	t.Logf("largest difference from NOAA: %.1f s", 60*worst)
}

// The equation of time of 2027 runs from about -14.2 min in mid-February to about +16.4 min early in November, and
// changes sign four times.
func TestEquationOfTime(t *testing.T) {
	_, lo, hi := Year(2027, places["Hanoi"])
	if lo.v < -14.4 || lo.v > -14.0 || lo.date < "2027-02-08" || lo.date > "2027-02-15" {
		t.Errorf("smallest %.2f min on %s", lo.v, lo.date)
	}
	if hi.v < 16.2 || hi.v > 16.6 || hi.date < "2027-10-30" || hi.date > "2027-11-06" {
		t.Errorf("largest %.2f min on %s", hi.v, hi.date)
	}
	signs, prev := 0, model.EquationOfTime(time.Date(2027, 1, 1, 12, 0, 0, 0, time.UTC))
	for d := 1; d < 365; d++ {
		e := model.EquationOfTime(time.Date(2027, 1, 1+d, 12, 0, 0, 0, time.UTC))
		if (e > 0) != (prev > 0) {
			signs++
		}
		prev = e
	}
	if signs != 4 {
		t.Errorf("the equation of time changes sign %d times in 2027", signs)
	}
}

// The command writes its files and the worked examples of the chapter: the pole at the latitude of Hanoi, Polaris
// within its 0.63 degree of the pole, Sirius on the meridian on the night of 1 January 2027, the noon Sun at the
// solstices in Hanoi and Sydney, and the long day at 60 degrees north.
func TestCommandWritesOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir, "-noaa", filepath.Join(dataDir, "A1/noaa-solar/extract/sun-events.csv")},
		io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"sky.csv", "year.csv", "days.csv", "sun-events.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Fatal(err)
		}
	}
	b, _ := os.ReadFile(filepath.Join(dir, "summary.json"))
	var s Summary
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	check := func(name string, got, want, tol float64) {
		if math.Abs(got-want) > tol {
			t.Errorf("%s: %.4f, want %.4f within %g", name, got, want, tol)
		}
	}
	check("pole", s.PoleAlt, 21.0285, 1e-9)
	check("Polaris", s.PolarisAlt, 21.0285, 0.7)
	check("Polaris, Ho Chi Minh City", s.PolarisAltHCMC, 10.8231, 0.7)
	check("sidereal day", s.SiderealDay, 86164.0905, 1e-3)
	// in June the noon Sun of Hanoi is north of the zenith, at 90 - (dec - lat)
	check("noon, Hanoi, June", s.NoonAlt["Hanoi Jun"], 90-(23.44-21.0285), 0.01)
	check("noon, Hanoi, December", s.NoonAlt["Hanoi Dec"], 90-21.0285-23.44, 0.01)
	check("noon, Sydney, June", s.NoonAlt["Sydney Jun"], 90-33.8688-23.44, 0.01)
	check("noon, Sydney, December", s.NoonAlt["Sydney Dec"], 90-33.8688+23.44, 0.01)
	check("day at 60 N", s.DayLength60, 18.8, 0.1)
	check("NOAA", s.NOAAMaxDiff/60, 0, 1)
	if !strings.HasPrefix(s.SiriusTransit, "2027-01-0") {
		t.Errorf("Sirius crosses the meridian at %s", s.SiriusTransit)
	}
	check("Sirius at the meridian", s.SiriusAlt, 90-21.0285-16.75, 0.1)
	// the noon of 1 January 2027 in Hanoi: the equation of time is -3.3 min at 05:00 UT and the longitude is 0.854
	// degree east of 105, 3.42 min of time, so the noon is at 12:00 + 3.3 min - 3.4 min, a few seconds before 12:00;
	// the Sun is then at 90 - 21.03 - 23.0 degrees
	if !strings.HasPrefix(s.NoonLocal, "2027-01-01 11:59:") {
		t.Errorf("noon in Hanoi at %s", s.NoonLocal)
	}
	check("noon altitude", s.NoonAltDate, 90-21.0285+s.NoonDec, 1e-3)
	// the Moon on 1 January 2027 at 20:00 in Hanoi (13:00 UT), from data/A1/horizons-moon: lit 0.3302 at 12:00 UT
	// and 0.3069 at 18:00 UT, so about 0.326 at 13:00, a waning crescent two days after the last quarter
	check("lit fraction", s.MoonLit, 0.326, 0.006)
	check("elongation and phase angle", s.MoonElong+s.MoonPhase, 180, 0.2)
	for _, bad := range [][]string{{"-place", "Atlantis"}, {"-lat", "95"}, {"-lon", "400"}, {"-tz", "20"},
		{"-date", "2027-13-01"}} {
		if err := run(bad, io.Discard); err == nil {
			t.Errorf("%v: no error", bad)
		}
	}
}
