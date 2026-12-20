package main

import (
	"bytes"
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"testing"
)

// near tells whether x rounds to the printed value want with the step of the last printed digit.
func near(x, want, step float64) bool { return math.Abs(x-want) <= step/2+1e-12 }

// TestLine checks the counted crests against eq:wsp-doppler on a line: the time between two crests at the observer
// is T (v - vsrc)/(v + vobs) for each crest, so the shift does not depend on the distance.
func TestLine(t *testing.T) {
	for _, c := range [][2]float64{{0, 0}, {0, 0.5}, {0.5, 0}, {0.3, -0.4}, {-0.6, 0.2}, {-0.9, 0.9}, {0.9, -0.9}} {
		vobs, vsrc := c[0], c[1]
		for _, dist := range []float64{3, 40} {
			src := Straight(Vec{}, Vec{vsrc, 0})
			obs := Straight(Vec{dist, 0}, Vec{-vobs, 0})
			_, _, fr := Heard(src, obs, 1, 1, 0, 6)
			want := Doppler(1, 1, vobs, vsrc)
			for n, f := range fr {
				if math.Abs(f/want-1) > 1e-12 {
					t.Errorf("vobs %g, vsrc %g, D %g, crest %d: %.15g against %.15g", vobs, vsrc, dist, n, f, want)
				}
			}
		}
	}
	// At half the speed of sound a source doubles the frequency and an observer raises it by half.
	if s, o := onLine(1, 1, 0, 0.5, 3), onLine(1, 1, 0.5, 0, 3); math.Abs(s-2) > 1e-12 || math.Abs(o-1.5) > 1e-12 {
		t.Errorf("half the speed of sound: source %g, observer %g", s, o)
	}
}

// TestCarHorn checks ex:wsp-car-horn and question 1 of chk:wsp-doppler by counting crests.
func TestCarHorn(t *testing.T) {
	a, r, d := onLine(400, 343, 0, 30, 3), onLine(400, 343, 0, -30, 3), onLine(400, 343, 30, 0, 3)
	if !near(a, 438.3, 0.1) || !near(r, 367.8, 0.1) || !near(a-r, 70.5, 0.1) || !near(a/r, 1.192, 0.001) ||
		!near(d, 435.0, 0.1) {
		t.Errorf("car: %g and %g Hz, drop %g, ratio %g; driver %g Hz", a, r, a-r, a/r, d)
	}
	if s, o := onLine(500, 340, 0, 34, 3), onLine(500, 340, 34, 0, 3); !near(s, 555.6, 0.1) || !near(o, 550, 0.1) {
		t.Errorf("chk:wsp-doppler 1: %g and %g Hz", s, o)
	}
}

// TestWind checks that a wind gives no shift when the source and the observer stand still on the ground.
func TestWind(t *testing.T) {
	for _, w := range []float64{5, 15, 100} {
		src := Straight(Vec{}, Vec{-w, 0})
		obs := Straight(Vec{100, 0}, Vec{-w, 0})
		_, _, fr := Heard(src, obs, 343, 400, 0, 4)
		for _, f := range fr {
			if math.Abs(f-400) > 1e-8 {
				t.Errorf("wind %g m/s: %g Hz", w, f)
			}
		}
	}
}

// TestPass checks a car that passes at a distance: the counted crests agree with eq:wsp-doppler-angle at the time
// when the sound leaves the car, the pitch stays near the values on a line far from the pass, and the fall from 45 to
// 135 degrees takes about 2d/u.
func TestPass(t *testing.T) {
	for _, d := range []float64{3, 30} {
		src := Straight(Vec{}, Vec{30, 0})
		obs := Straight(Vec{0, d}, Vec{})
		_, mid, fr := Heard(src, obs, 343, 400, -4, 3200)
		for n := range fr {
			fa := CarAngle(400, 343, 30, d, -4+(float64(n)+0.5)/400)
			if math.Abs(fr[n]/fa-1) > 1e-5 {
				t.Fatalf("d %g, crest %d: %g against %g", d, n, fr[n], fa)
			}
		}
		if d == 3 && (!near(fr[0], 438.3, 0.1) || !near(fr[len(fr)-1], 367.8, 0.1)) {
			t.Errorf("d 3: %g Hz at the start and %g Hz at the end", fr[0], fr[len(fr)-1])
		}
		c := math.Sqrt(0.5)
		w := cross(mid, fr, 400*343/(343+30*c)) - cross(mid, fr, 400*343/(343-30*c))
		if math.Abs(w/(2*d/30)-1) > 1e-3 {
			t.Errorf("d %g: the fall takes %g s, against 2d/u = %g s", d, w, 2*d/30)
		}
	}
}

// TestMach checks the half angle of the Mach cone, found from the region that the crests have reached, against
// eq:wsp-mach-angle: 30.0 degrees at Mach 2 (ex:wsp-mach-two) and 56.4 degrees at Mach 1.2 (chk:wsp-doppler).
func TestMach(t *testing.T) {
	for _, m := range []float64{1.2, 2, 5} {
		got := MachAngle(343, m*343, 100, 10)
		if math.Abs(got-math.Asin(1/m)) > 1e-6 {
			t.Errorf("Mach %g: %g against %g rad", m, got, math.Asin(1/m))
		}
	}
	if a := MachAngle(343, 686, 100, 10) * 180 / math.Pi; !near(a, 30.0, 0.1) {
		t.Errorf("Mach 2: %g degrees", a)
	}
	if a := MachAngle(343, 1.2*343, 100, 10) * 180 / math.Pi; !near(a, 56.4, 0.1) {
		t.Errorf("Mach 1.2: %g degrees", a)
	}
}

// TestLab checks the analysis of the simulated readings of lab:wsp-doppler-swing against the table of the chapter.
func TestLab(t *testing.T) {
	want := [][9]float64{
		// T, droop, r, u_circ, its uncertainty, f_max, f_min, f, u_D
		{1.78, 31.7, 1.28, 4.51, 0.23, 4053.0, 3949.0, 4000.3, 4.42},
		{1.46, 20.7, 1.40, 6.04, 0.25, 4074.8, 3929.4, 4000.8, 6.18},
		{1.19, 13.6, 1.46, 7.70, 0.31, 4093.0, 3911.8, 4000.3, 7.70},
	}
	unc := [][3]float64{{0.7, 0.8, 0.05}, {0.8, 0.4, 0.04}, {0.3, 0.7, 0.04}}
	diff := []float64{-0.09, 0.14, 0.00}
	ratio := 0.0
	for i, r := range labRuns {
		g := analyse(r)
		w := want[i]
		got := [9]float64{g.T, g.Droop, g.R, g.UCirc, g.DUCirc, g.FMax, g.FMin, g.F, g.UD}
		steps := [9]float64{0.01, 0.1, 0.01, 0.01, 0.01, 0.1, 0.1, 0.1, 0.01}
		for k := range got {
			if !near(got[k], w[k], steps[k]) {
				t.Errorf("run %d, column %d: %g against %g", i+1, k, got[k], w[k])
			}
		}
		if !near(g.SMax, unc[i][0], 0.1) || !near(g.SMin, unc[i][1], 0.1) || !near(g.DUD, unc[i][2], 0.01) {
			t.Errorf("run %d: uncertainties %g, %g and %g", i+1, g.SMax, g.SMin, g.DUD)
		}
		if !near(g.UD-g.UCirc, diff[i], 0.01) || math.Abs(g.UD-g.UCirc) > g.DUCirc {
			t.Errorf("run %d: u_D - u_circ = %g", i+1, g.UD-g.UCirc)
		}
		if math.Abs(g.F-labF) > 0.3 {
			t.Errorf("run %d: f = %g Hz", i+1, g.F)
		}
		ratio += g.UD / g.UCirc / 3
	}
	if !near(ratio, 1.00, 0.01) {
		t.Errorf("the mean of u_D/u_circ is %g", ratio)
	}
	// eq:wsp-lab-speed gives back the speed and the tone from the exact largest and smallest frequencies.
	u, f := LabSpeed(340, 4000*340/(340-6.0), 4000*340/(340+6.0))
	if math.Abs(u-6) > 1e-12 || math.Abs(f-4000) > 1e-9 {
		t.Errorf("LabSpeed: %g m/s, %g Hz", u, f)
	}
}

// TestRun runs the command. The trace of run 2 has the largest and the smallest frequency f v/(v -+ u), a fall of
// 0.56 s and a rise of 0.89 s; with one phone the shift gives the speed and the mean of the two frequencies the tone.
func TestRun(t *testing.T) {
	dir := t.TempDir()
	var w bytes.Buffer
	if err := run([]string{"-out", dir}, &w); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"ratio.csv", "car.csv", "crests.csv", "lab.csv", "trace.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	if s.LineErr > 1e-12 || math.Abs(s.Wind-400) > 1e-8 || s.AngleErr > 1e-5 || math.Abs(s.FrontSpacing-0.5) > 1e-12 ||
		math.Abs(s.BackSpacing-1.5) > 1e-12 || !near(s.FallWidth[0], 0.2, 0.01) || !near(s.FallWidth[2], 2.0, 0.1) {
		t.Errorf("summary %+v", s)
	}
	if math.Abs(s.TraceMax-s.TraceMaxExact) > 1e-3 || math.Abs(s.TraceMin-s.TraceMinExact) > 1e-3 ||
		!near(s.Fall, 0.56, 0.01) || !near(s.Rise, 0.89, 0.01) || math.Abs(s.Fall+s.Rise-labT2) > 1e-3 {
		t.Errorf("trace: %g and %g Hz (exact %g and %g), fall %g s, rise %g s", s.TraceMax, s.TraceMin,
			s.TraceMaxExact, s.TraceMinExact, s.Fall, s.Rise)
	}
	if math.Abs(s.OnePhoneU-s.TraceU) > 1e-5 || math.Abs(s.OnePhoneMean-labF) > 1e-4 {
		t.Errorf("one phone: u_D %g against %g, mean %g", s.OnePhoneU, s.TraceU, s.OnePhoneMean)
	}
	for _, bad := range [][]string{{"-v", "0"}, {"-car", "400"}, {"-horn", "-1"}, {"-wind", "343"}} {
		if err := run(append(bad, "-out", dir), &w); err == nil {
			t.Errorf("%v is accepted", bad)
		}
	}
}
