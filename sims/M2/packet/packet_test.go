package main

import (
	"math"
	"math/cmplx"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestFFT(t *testing.T) {
	n := 16
	x := make([]complex128, n)
	for i := range x {
		x[i] = complex(math.Sin(float64(i*i)), math.Cos(float64(3*i)))
	}
	y := append([]complex128(nil), x...)
	FFT(y, false)
	for j := range n {
		var s complex128
		for i := range n {
			s += x[i] * cmplx.Exp(complex(0, -2*math.Pi*float64(i*j)/float64(n)))
		}
		if cmplx.Abs(s-y[j]) > 1e-12 {
			t.Errorf("component %d: %v against %v", j, y[j], s)
		}
	}
	FFT(y, true)
	for i := range n {
		if cmplx.Abs(y[i]-x[i]) > 1e-13 {
			t.Errorf("inverse %d: %v against %v", i, y[i], x[i])
		}
	}
}

func TestMedia(t *testing.T) {
	h := 1e-5
	for _, md := range Media() {
		if math.Abs(md.Omega(1)-1) > 1e-15 {
			t.Errorf("%s: omega(1) = %g", md.Name, md.Omega(1))
		}
		for _, k := range []float64{0.5, 1, 1.5} {
			g := (md.Omega(k+h) - md.Omega(k-h)) / (2 * h)
			c := (md.Group(k+h) - md.Group(k-h)) / (2 * h)
			if math.Abs(g-md.Group(k)) > 1e-8 || math.Abs(c-md.Curve(k)) > 1e-8 {
				t.Errorf("%s at k = %g: v_g %g against %g, curvature %g against %g", md.Name, k, md.Group(k), g,
					md.Curve(k), c)
			}
		}
	}
}

var grid = Grid{X0: -256, DX: 0.25, N: 4096}

func TestLine(t *testing.T) {
	// without dispersion the packet moves by t with its shape kept
	p := NewPacket(grid, 0, 10, 1)
	line := Media()[0]
	u0, u := p.At(line, 0), p.At(line, 64)
	shift := int(64 / grid.DX)
	for i := 0; i+shift < grid.N; i++ {
		if d := cmplx.Abs(u[i+shift] - u0[i]); d > 1e-10 {
			t.Fatalf("x = %g: difference %g", grid.X(i+shift), d)
		}
	}
}

func TestMoments(t *testing.T) {
	p := NewPacket(grid, 0, 10, 1)
	for _, md := range Media() {
		m0, w0 := Moments(grid, p.At(md, 0))
		if math.Abs(m0) > 1e-12 || math.Abs(w0-10/math.Sqrt2) > 1e-10 {
			t.Errorf("%s: start %g, %g", md.Name, m0, w0)
		}
		for _, tt := range []float64{50, 200} {
			m, w := Moments(grid, p.At(md, tt))
			me, we := p.Predict(md, m0, w0, tt)
			if math.Abs(m-me) > 1e-8 || math.Abs(w-we) > 1e-8 {
				t.Errorf("%s at t = %g: centre %g against %g, width %g against %g", md.Name, tt, m, me, w, we)
			}
		}
	}
}

func TestQuadratic(t *testing.T) {
	// omega = 1 + 0.7 (k - 1) + 0.6 (k - 1)^2: the Gaussian formula holds exactly
	md := Medium{"quadratic",
		func(k float64) float64 { return 1 + 0.7*(k-1) + 0.6*(k-1)*(k-1) },
		func(k float64) float64 { return 0.7 + 1.2*(k-1) },
		func(float64) float64 { return 1.2 }}
	p := NewPacket(grid, 0, 8, 1)
	for _, tt := range []float64{30, 120} {
		m, w := Moments(grid, p.At(md, tt))
		if math.Abs(m-0.7*tt) > 1e-8 || math.Abs(w-Gaussian(8, 1.2, tt)) > 1e-8 {
			t.Errorf("t = %g: centre %g (%g), width %g (%g)", tt, m, 0.7*tt, w, Gaussian(8, 1.2, tt))
		}
	}
}

func TestSpeeds(t *testing.T) {
	// the peak moves at the group velocity and a crest at the phase velocity, to the spread of the spectrum
	p := NewPacket(grid, 0, 20, 1)
	for _, md := range Media() {
		u0, u := p.At(md, 0), p.At(md, 100)
		if v := (Peak(grid, u) - Peak(grid, u0)) / 100; math.Abs(v-md.Group(1)) > 0.01 {
			t.Errorf("%s: peak speed %g, v_g %g", md.Name, v, md.Group(1))
		}
		xc := Crest(grid, u0, 0, 1)
		if v := (Crest(grid, p.At(md, 0.25), xc+0.25, 1) - xc) / 0.25; math.Abs(v-1) > 0.01 {
			t.Errorf("%s: crest speed %g, v_p 1", md.Name, v)
		}
	}
}

func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var b strings.Builder
	if err := run([]string{"-sigma", "6", "-t", "40", "-n", "1024", "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"dispersion.csv", "snapshots.csv", "track.csv", "summary.json"} {
		data, err := os.ReadFile(filepath.Join(dir, f))
		if err != nil {
			t.Fatal(err)
		}
		if f != "summary.json" && !strings.HasPrefix(string(data), "# packet ") {
			t.Errorf("%s has no command line", f)
		}
	}
	for _, args := range [][]string{{"-n", "1000"}, {"-sigma", "0"}, {"-t", "2000"}, {"-t", "4", "-frames", "4"}} {
		if err := run(append(args, "-out", dir), &b); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
