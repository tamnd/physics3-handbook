package main

import (
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g within %g", name, got, want, tol)
	}
}

// TestVacuum checks that with no drag the points lie on the parabola and the landing is at v0^2 sin 2 theta/g. The
// landing comes from a straight line between two points of the parabola, so it has an error of order g dt^2.
func TestVacuum(t *testing.T) {
	for _, th := range []float64{20, 45, 70} {
		f := Air{Vacuum, 0, 9.81}.Fly(20, th, 0, 1e-3, 1)
		r := th * math.Pi / 180
		for _, s := range f.Path[:len(f.Path)-1] {
			near(t, "y", s.Y, 20*math.Sin(r)*s.T-9.81*s.T*s.T/2, 1e-9)
			near(t, "x", s.X, 20*math.Cos(r)*s.T, 1e-9)
		}
		near(t, "range", f.Range(), 400*math.Sin(2*r)/9.81, 1e-5)
		near(t, "top", f.Top.T, 20*math.Sin(r)/9.81, 1e-12)
	}
}

// TestLinear checks RK4 against the exact path under linear drag, and the ranges of the text: 34.2 m (33.1 m to
// first order) for vt = 100 m/s, and 27.2, 20.0 and 12.7 m for 40, 20 and 10 m/s.
func TestLinear(t *testing.T) {
	r := math.Pi / 4
	for _, c := range []struct{ vt, rng float64 }{{100, 34.2}, {40, 27.2}, {20, 20.0}, {10, 12.7}} {
		f := Air{Linear, c.vt, 9.81}.Fly(20, 45, 0, 1e-3, 1)
		for _, s := range f.Path[:len(f.Path)-1] {
			x, y := LinearExact(20*math.Cos(r), 20*math.Sin(r), c.vt, 9.81, s.T)
			near(t, "x", s.X, x, 1e-10)
			near(t, "y", s.Y, y, 1e-10)
		}
		exact := LinearRange(20, 45, c.vt, 9.81)
		near(t, "RK4 range", f.Range(), exact, 1e-6)
		near(t, "range", exact, c.rng, 0.05)
	}
	near(t, "first order", LinearRangeApprox(20, 45, 100, 9.81), 33.1, 0.05)
}

// TestBalls checks the numbers of the example ex:table-tennis-golf and of the figures of Section 2.4.
func TestBalls(t *testing.T) {
	vtt := TerminalSpeed(0.0027, 0.040, 0.5, 1.2, 9.81)
	vg := TerminalSpeed(0.04593, 0.04267, 0.5, 1.2, 9.81)
	near(t, "vt table tennis", vtt, 8.38, 0.005)
	near(t, "vt golf", vg, 32.4, 0.05)
	tt := Air{Quadratic, vtt, 9.81}.Fly(20, 45, 0, 1e-3, 0)
	gf := Air{Quadratic, vg, 9.81}.Fly(20, 45, 0, 1e-3, 0)
	near(t, "range table tennis", tt.Range(), 9.59, 0.005)
	near(t, "time table tennis", tt.Land.T, 1.75, 0.005)
	near(t, "range golf", gf.Range(), 31.8, 0.05)
	near(t, "time golf", gf.Land.T, 2.69, 0.005)
	near(t, "rise", tt.Top.T, 0.75, 0.005)
	near(t, "fall", tt.Land.T-tt.Top.T, 1.00, 0.005)
	near(t, "top x", tt.Top.X, 5.9, 0.05)
	near(t, "top fraction table tennis", tt.Top.X/tt.Range(), 0.617, 0.005)
	near(t, "top fraction golf", gf.Top.X/gf.Range(), 0.527, 0.005)
	mid := Air{Quadratic, 16, 9.81}.Fly(20, 45, 0, 1e-3, 0)
	near(t, "top fraction middle", mid.Top.X/mid.Range(), 0.566, 0.005)
	near(t, "landing angle", tt.LandAngle(), 71, 0.5)
	near(t, "landing speed", tt.LandSpeed(), 7.0, 0.05)
	half := Air{Quadratic, vtt, 9.81}.Fly(20, 45, 0, 5e-4, 0)
	if d := math.Abs(half.Range() - tt.Range()); d > 1e-6 {
		t.Errorf("half the step changes the range by %g m", d)
	}
	near(t, "best golf", Air{Quadratic, vg, 9.81}.BestAngle(20, 1e-3, 10, 46, 1e-3), 43.1, 0.05)
	near(t, "best table tennis", Air{Quadratic, vtt, 9.81}.BestAngle(20, 1e-3, 10, 46, 1e-3), 34.8, 0.05)
	// For weak linear drag the best angle is 45 - 13.5 v0/vt degrees to first order.
	near(t, "best linear", Air{Linear, 100, 9.81}.BestAngle(1, 1e-3, 30, 46, 1e-4), 45-13.5*0.01, 0.01)
}

// TestFall checks the drop of coffee filters against v = vt tanh(g t/vt) and the numbers of M1, Chapter 4 (air of
// 1.204 kg/m^3): the terminal speeds 1.10, 1.55 and 2.20 m/s of 1, 2 and 4 filters, and the falls of 1.898 s and
// 1.065 s from 2 m.
func TestFall(t *testing.T) {
	for _, c := range []struct{ n, vt, time float64 }{{1, 1.10, 1.898}, {2, 1.55, 0}, {4, 2.20, 1.065}} {
		vt := math.Sqrt(2 * c.n * 0.001 * 9.81 / (1.204 * 0.0135))
		near(t, "vt", vt, c.vt, 0.005)
		f := Air{Quadratic, vt, 9.81}.Fly(0, 45, 2, 1e-3, 1)
		for _, s := range f.Path[:len(f.Path)-1] {
			near(t, "v", -s.Vy, vt*math.Tanh(9.81*s.T/vt), 1e-9)
			near(t, "y", 2-s.Y, vt*vt/9.81*math.Log(math.Cosh(9.81*s.T/vt)), 1e-9)
		}
		near(t, "time", f.Land.T, FallTime(2, vt, 9.81), 1e-6)
		if c.time > 0 {
			near(t, "time", f.Land.T, c.time, 0.001)
		}
	}
	vt5 := math.Sqrt(2 * 0.005 * 9.81 / (1.204 * 0.0135))
	near(t, "speed after 1 m of 5 filters", FallSpeed(1, vt5, 9.81)/vt5, 0.98, 0.005)
}

// TestRunWritesOut runs the command and checks the files, and refuses bad flags.
func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"paths.csv", "linear.csv", "best.csv", "fall.csv", "fall_speed.csv", "summary.json"} {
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
	near(t, "vacuum range", s.VacRange, 40.8, 0.05)
	near(t, "vacuum time", s.VacTime, 2.88, 0.005)
	near(t, "loss table tennis", s.Balls[1].Loss, 0.76, 0.005)
	near(t, "loss golf", s.Balls[0].Loss, 0.22, 0.005)
	if s.VacPathErr > 1e-9 || s.VacRangeErr > 1e-6 || s.HalfStep > 1e-6 || s.LinErr > 1e-9 || s.FallErr > 1e-9 {
		t.Errorf("errors: %+v", s)
	}
	for _, bad := range [][]string{{"-angle", "90"}, {"-v0", "0"}, {"-dt", "1"}, {"-cd", "-1"}} {
		if err := run(append(bad, "-out", dir), io.Discard); err == nil {
			t.Errorf("%v is accepted", bad)
		}
	}
}
