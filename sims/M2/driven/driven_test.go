package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

var w0 = 2 * math.Pi

func TestFormulas(t *testing.T) {
	for _, q := range []float64{1, 2, 5, 30} {
		o := Osc{W0: w0, Gamma: w0 / q}
		// the largest amplitude by a fine scan
		best, bw := 0.0, 0.0
		for k := 1; k <= 200000; k++ {
			w := 2 * w0 * float64(k) / 200000
			if a := o.Amp(w0*w0, w); a > best {
				best, bw = a, w
			}
		}
		pw, pa := o.Peak()
		if math.Abs(bw-pw) > 2e-5*w0 || math.Abs(best/pa-1) > 1e-7 {
			t.Errorf("Q = %g: peak %g, %g against %g, %g", q, bw, best, pw, pa)
		}
		// the mean power gamma w^2 A^2/2 is largest at w0 and half of it at the two points, where the lag is 45 and 135 degrees
		pow := func(w float64) float64 { a := o.Amp(w0*w0, w); return o.Gamma * w * w * a * a / 2 }
		w1, w2 := o.HalfPower()
		for _, w := range []float64{w1, w2} {
			if math.Abs(pow(w)/pow(w0)-0.5) > 1e-12 {
				t.Errorf("Q = %g: power at %g is %g of the peak", q, w, pow(w)/pow(w0))
			}
		}
		if math.Abs(w2-w1-w0/q) > 1e-12 || math.Abs(o.Lag(w1)-math.Pi/4) > 1e-12 || math.Abs(o.Lag(w2)-3*math.Pi/4) > 1e-12 ||
			math.Abs(o.Lag(w0)-math.Pi/2) > 1e-15 || math.Abs(o.Amp(w0*w0, w0)-q) > 1e-12 {
			t.Errorf("Q = %g: width %g, lags %g, %g, %g, amplitude at w0 %g", q, w2-w1, o.Lag(w1), o.Lag(w2), o.Lag(w0),
				o.Amp(w0*w0, w0))
		}
	}
}

func TestExact(t *testing.T) {
	o := Osc{W0: w0, Gamma: w0 / 7}
	d := Drive{Fc: 3, Fs: -1.5, W: 0.8 * w0}
	x0, v0 := 0.4, -2.0
	if x, v := o.Exact(d, x0, v0, 0); math.Abs(x-x0) > 1e-14 || math.Abs(v-v0) > 1e-13 {
		t.Errorf("start %g, %g", x, v)
	}
	h := 1e-4
	for _, tt := range []float64{0.3, 1.7, 4.2} {
		xm, _ := o.Exact(d, x0, v0, tt-h)
		x, v := o.Exact(d, x0, v0, tt)
		xp, _ := o.Exact(d, x0, v0, tt+h)
		vd := (xp - xm) / (2 * h)
		acc := (xp - 2*x + xm) / (h * h)
		if res := acc + o.Gamma*v + w0*w0*x - d.at(tt); math.Abs(res) > 1e-4 || math.Abs(vd-v) > 1e-5 {
			t.Errorf("t = %g: residual %g, v %g against %g", tt, res, v, vd)
		}
	}
}

func TestRK4(t *testing.T) {
	for _, c := range []struct{ q, w float64 }{{10, 1}, {30, 0.9}, {2, 2.5}} {
		o := Osc{W0: w0, Gamma: w0 / c.q}
		d := Drive{Fc: w0 * w0, W: c.w * w0}
		h := 1.0 / 200
		st := o.Run(d, State{}, h, 4000)
		worst := 0.0
		for k, s := range st {
			x, _ := o.Exact(d, 0, 0, float64(k)*h)
			worst = math.Max(worst, math.Abs(s.X-x))
		}
		if worst > 1e-6*c.q {
			t.Errorf("Q = %g at %g w0: error %g", c.q, c.w, worst)
		}
	}
}

func TestSteady(t *testing.T) {
	for _, q := range []float64{2, 10, 30} {
		o := Osc{W0: w0, Gamma: w0 / q}
		for _, x := range []float64{0.2, 0.7, 0.98, 1, 1.03, 1.5, 3} {
			w := x * w0
			a, lag, p := o.Steady(Drive{Fc: w0 * w0, W: w}, 200)
			ae := o.Amp(w0*w0, w)
			if math.Abs(a/ae-1) > 1e-6 || math.Abs(lag-o.Lag(w)) > 1e-6 || math.Abs(p/(o.Gamma*w*w*ae*ae/2)-1) > 1e-6 {
				t.Errorf("Q = %g at %g w0: amplitude %g (%g), lag %g (%g), power %g", q, x, a, ae, lag, o.Lag(w), p)
			}
		}
	}
}

func TestWidth(t *testing.T) {
	for _, q := range []float64{2, 10, 30} {
		o := Osc{W0: w0, Gamma: w0 / q}
		_, _, pmax := o.Steady(Drive{Fc: w0 * w0, W: w0}, 200)
		half := func(w float64) float64 { _, _, p := o.Steady(Drive{Fc: w0 * w0, W: w}, 200); return p - pmax/2 }
		w1 := Bisect(half, w0*(1-1/q), w0)
		w2 := Bisect(half, w0, w0*(1+1/q))
		if width := (w2 - w1) / w0; math.Abs(width*q-1) > 1e-5 {
			t.Errorf("Q = %g: width %g w0, Q from the width %g", q, width, 1/width)
		}
		peak := Golden(func(w float64) float64 { a, _, _ := o.Steady(Drive{Fc: w0 * w0, W: w}, 200); return a },
			w0*math.Max(0.3, 1-1/q), w0, 50)
		if pw, _ := o.Peak(); math.Abs(peak-pw) > 1e-3*w0 {
			t.Errorf("Q = %g: peak at %g, exact %g", q, peak, pw)
		}
	}
}

func TestTransmission(t *testing.T) {
	for _, q := range []float64{1, 5} {
		o := Osc{W0: w0, Gamma: w0 / q}
		w := math.Sqrt2 * w0
		a, _, _ := o.Steady(Drive{Fc: w0 * w0, Fs: -o.Gamma * w, W: w}, 200)
		if math.Abs(a-1) > 1e-6 {
			t.Errorf("Q = %g: ratio %g at sqrt(2) w0", q, a)
		}
	}
}

func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var b strings.Builder
	if err := run([]string{"-q", "2,10", "-points", "15", "-tq", "1", "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"response.csv", "regions.csv", "buildup.csv", "beats.csv", "transmission.csv", "summary.json"} {
		data, err := os.ReadFile(filepath.Join(dir, f))
		if err != nil {
			t.Fatal(err)
		}
		if f != "summary.json" && !strings.HasPrefix(string(data), "# driven ") {
			t.Errorf("%s has no command line", f)
		}
	}
	for _, args := range [][]string{{"-q", "0.5"}, {"-steps", "5"}, {"-tq", "x"}} {
		if err := run(append(args, "-out", dir), &b); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
