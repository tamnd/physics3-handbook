package model

import (
	"math"
	"strings"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

// The Hubble time: 1/H for 70 km/s per Mpc is 13.97 billion years, for Hubble's 500 it is 1.96, less than half
// the age of the Earth (4.54 billion years).
func TestHubbleTime(t *testing.T) {
	if got := HubbleTime(70); !near(got, 13.968, 0.001) {
		t.Errorf("1/H at 70: %g Gyr", got)
	}
	if got := HubbleTime(500); !near(got, 1.9556, 0.0001) || got > 4.54/2 {
		t.Errorf("1/H at 500: %g Gyr", got)
	}
	// 1 Mpc / (1 km/s) is 977.79 Gyr
	if got := HubbleTime(1); !near(got, 977.79, 0.01) {
		t.Errorf("1/H at 1: %g Gyr", got)
	}
}

// The plain fit of two points by hand: (1, 2) and (2, 3) give H = (2 + 6)/(1 + 4) = 1.6, the residuals 0.4 and
// -0.2, the scatter s = sqrt(0.2), and the error s/sqrt(5) = 0.2. Points on a line give it back with no error.
func TestPlain(t *testing.T) {
	f, err := Plain([]Point{{D: 1, V: 2}, {D: 2, V: 3}})
	if err != nil {
		t.Fatal(err)
	}
	if !near(f.H, 1.6, 1e-12) || !near(f.SigH, 0.2, 1e-12) || f.DOF != 1 {
		t.Errorf("fit %+v", f)
	}
	var pts []Point
	for d := 10.0; d <= 100; d += 10 {
		pts = append(pts, Point{D: d, V: 70 * d})
	}
	f, err = Plain(pts)
	if err != nil {
		t.Fatal(err)
	}
	if !near(f.H, 70, 1e-12) || f.SigH > 1e-9 || f.RMS > 1e-9 {
		t.Errorf("line: %+v", f)
	}
}

// With equal errors of the velocity and none of the distance, the weighted fit is the plain fit, and its error is
// sigma_v/sqrt(sum d^2). With only relative errors of the distance, the weights are 1/(H rel d)^2, and H is the
// mean of v/d.
func TestWeighted(t *testing.T) {
	pts := []Point{{D: 10, V: 650, SigV: 50}, {D: 20, V: 1500, SigV: 50}, {D: 40, V: 2700, SigV: 50},
		{D: 80, V: 5800, SigV: 50}}
	w, err := Weighted(pts, 0)
	if err != nil {
		t.Fatal(err)
	}
	p, _ := Plain(pts)
	if !near(w.H, p.H, 1e-9) || !near(w.SigH, 50/math.Sqrt(100+400+1600+6400), 1e-9) || w.Iterations > 3 {
		t.Errorf("weighted %+v, plain %+v", w, p)
	}
	var mean float64
	for i := range pts {
		pts[i].SigV, pts[i].SigD = 0, 0.07*pts[i].D
		mean += pts[i].V / pts[i].D / float64(len(pts))
	}
	w, err = Weighted(pts, 0)
	if err != nil {
		t.Fatal(err)
	}
	if !near(w.H, mean, 1e-9) {
		t.Errorf("relative errors: H %g, mean of v/d %g", w.H, mean)
	}
	// the effective variance at the slope of the fit
	if s := Sigma(Point{SigV: 30, SigD: 2}, 70, 300); !near(s, math.Sqrt(900+90000+19600), 1e-9) {
		t.Errorf("sigma %g", s)
	}
}

// A synthetic set gives back its slope: 1000 galaxies from 20 to 400 Mpc on v = 70 d, with distances good to
// 5 percent and a peculiar spread of 300 km/s. Over 300 such sets the slope lands within its error about as often
// as it should: the mean of (H - 70)/sigma_H is near 0 and its spread near 1.
func TestSynthetic(t *testing.T) {
	f, err := Weighted(Synthetic(1000, 70, 300, 0.05, 20, 400, 1), 300)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(f.H-70) > 3*f.SigH || f.SigH > 0.5 {
		t.Errorf("synthetic: %+v", f)
	}
	var m, m2 float64
	const sets = 300
	for k := 0; k < sets; k++ {
		f, err := Weighted(Synthetic(200, 70, 300, 0.05, 20, 400, int64(k+10)), 300)
		if err != nil {
			t.Fatal(err)
		}
		z := (f.H - 70) / f.SigH
		m += z / sets
		m2 += z * z / sets
	}
	sd := math.Sqrt(m2 - m*m)
	if math.Abs(m) > 0.25 || sd < 0.85 || sd > 1.15 {
		t.Errorf("pulls of %d sets: mean %.3f, spread %.3f", sets, m, sd)
	}
	// with no errors at all the plain fit of a synthetic set gives the slope to 1e-9
	pts := Synthetic(50, 500, 0, 0, 0.1, 2, 2)
	p, _ := Plain(pts)
	if !near(p.H, 500, 1e-9) {
		t.Errorf("exact synthetic: %g", p.H)
	}
}

// The residuals add up to v, and the pulls of the weighted fit are r/sigma.
func TestResiduals(t *testing.T) {
	pts := []Point{{Name: "a", D: 10, V: 800, SigV: 100}, {Name: "b", D: 20, V: 1300, SigV: 100}}
	f, _ := Weighted(pts, 0)
	for _, r := range Residuals(pts, f) {
		if !near(r.VFit+r.R, r.V, 1e-9) || !near(r.Pull, r.R/100, 1e-12) {
			t.Errorf("residual %+v", r)
		}
	}
}

// The correction to the velocity: at z = 0.1 and q0 = -0.55 it is 7.75 percent, at z = 0 nothing.
func TestCorrect(t *testing.T) {
	c := Correct([]Point{{D: 400, V: 0.1 * C, SigV: 100}, {D: 1, V: 0}}, -0.55)
	if !near(c[0].V/(0.1*C), 1.0775, 1e-12) || !near(c[0].SigV, 107.75, 1e-9) || c[1].V != 0 {
		t.Errorf("corrected %+v", c)
	}
	if n := len(MaxD([]Point{{D: 100}, {D: 200}, {D: 201}}, 200)); n != 2 {
		t.Errorf("MaxD kept %d", n)
	}
}

// The fits refuse one point, a distance of 0, a negative pec and points with no error when pec is 0.
func TestRefuse(t *testing.T) {
	if _, err := Plain([]Point{{D: 1, V: 1}}); err == nil {
		t.Error("one point")
	}
	if _, err := Plain([]Point{{D: 0, V: 1}, {D: 1, V: 1}}); err == nil {
		t.Error("d = 0")
	}
	two := []Point{{D: 1, V: 1}, {D: 2, V: 2}}
	if _, err := Weighted(two, -1); err == nil {
		t.Error("negative pec")
	}
	if _, err := Weighted(two, 0); err == nil {
		t.Error("no errors and pec 0")
	}
}

// A table with a comment, an empty field and a column of redshifts.
func TestTable(t *testing.T) {
	src := "# a comment\nname,d,z,ez\nA,10,0.0023349,0.00001\nB,,0.01,0.00001\nC,20,0.0046698,\n"
	tb, err := ReadTable(strings.NewReader(src))
	if err != nil {
		t.Fatal(err)
	}
	pts, err := tb.Points(Columns{Name: "name", D: "d", V: "z", SigV: "ez", VScale: C})
	if err != nil {
		t.Fatal(err)
	}
	if len(pts) != 2 || pts[0].Name != "A" || !near(pts[0].V, 700.0, 0.02) || !near(pts[0].SigV, 2.998, 0.001) ||
		pts[1].SigV != 0 {
		t.Errorf("points %+v", pts)
	}
	if _, err := tb.Points(Columns{Name: "name", D: "nope", V: "z"}); err == nil {
		t.Error("a missing column")
	}
}

// The fit with the solar motion gives back K, X, Y and Z of a synthetic set with no noise, and refuses four points.
func TestSolarFit(t *testing.T) {
	var pts []Sky
	for i := 0; i < 24; i++ {
		ra, dec := float64(i)*15+7, -60+float64(i*37%120)
		d := 0.1 + 0.08*float64(i)
		r, de := ra*math.Pi/180, dec*math.Pi/180
		v := 465*d - 65*math.Cos(r)*math.Cos(de) + 226*math.Sin(r)*math.Cos(de) - 195*math.Sin(de)
		pts = append(pts, Sky{Point: Point{D: d, V: v}, RA: ra, Dec: dec})
	}
	f, err := SolarFit(pts)
	if err != nil {
		t.Fatal(err)
	}
	if !near(f.K, 465, 1e-8) || !near(f.X, -65, 1e-8) || !near(f.Y, 226, 1e-8) || !near(f.Z, -195, 1e-8) ||
		f.RMS > 1e-8 || !near(f.Speed, math.Sqrt(65*65+226*226+195*195), 1e-8) {
		t.Errorf("solar fit %+v", f)
	}
	if _, err := SolarFit(pts[:4]); err == nil {
		t.Error("four points")
	}
}
