package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

const extract = "../../../data/F6/nist-strd-nonlinear/extract"

// LM reaches the certified values of the three NIST problems from both
// starts: at least 7 digits of every parameter, 10 of the residual sum of
// squares, and the scaled standard deviations to 1e-6 (6 digits). The
// steps, taken and refused, are those of examples/F6/nlfit.
func TestNISTLM(t *testing.T) {
	want := map[string][4]int{"Misra1a": {37, 32, 5, 0}, "Thurber": {40, 42, 30, 31}, "MGH09": {192, 193, 33, 35}}
	for name, w := range want {
		pr, err := ReadProblem(extract, name)
		if err != nil {
			t.Fatal(err)
		}
		for _, r := range FitProblem(pr) {
			if r.Method != "LM" {
				continue
			}
			k := 2 * (r.Start - 1)
			if !r.Converged || r.Digits < 7 || r.RSSDigits < 10 || r.SdDigits < 6 {
				t.Errorf("%s start %d: %+v", name, r.Start, r)
			}
			if r.Steps != w[k] || r.Refused != w[k+1] {
				t.Errorf("%s start %d: %d steps, %d refused", name, r.Start, r.Steps, r.Refused)
			}
		}
	}
}

// Gauss-Newton reaches Misra1a from both starts and Thurber from the
// second, fails from the first start of Thurber and of MGH09, and from the
// second start of MGH09 converges to a false minimum.
func TestNISTGaussNewton(t *testing.T) {
	type end struct {
		conv bool
		ok   bool
	}
	want := map[string][2]end{
		"Misra1a": {{true, true}, {true, true}},
		"Thurber": {{false, false}, {true, true}},
		"MGH09":   {{false, false}, {true, false}},
	}
	for name, w := range want {
		pr, err := ReadProblem(extract, name)
		if err != nil {
			t.Fatal(err)
		}
		for _, r := range FitProblem(pr) {
			if r.Method != "GN" {
				continue
			}
			e := w[r.Start-1]
			if r.Converged != e.conv || (r.Digits >= 8) != e.ok {
				t.Errorf("%s start %d: %+v", name, r.Start, r)
			}
		}
	}
}

func TestDigits(t *testing.T) {
	if Digits(1, 1) != 11 || Digits(2, 1) != 0 {
		t.Error("the ends")
	}
	if d := Digits(1.0001, 1); math.Abs(d-4) > 1e-9 {
		t.Errorf("Digits(1.0001, 1) = %g", d)
	}
}

// Newton's method on -ln L of a Cauchy density: events placed evenly
// about 5 give the centre 5, and the uncertainty is 1/sqrt of the second
// derivative of -ln L, checked by differences.
func TestNewtonPeak(t *testing.T) {
	x := []float64{2.5, 4, 4.6, 5, 5.4, 6, 7.5}
	m, u, steps := NewtonPeak(x, 1, 4.8)
	if math.Abs(m-5) > 1e-10 || steps > 10 {
		t.Errorf("m = %.12g after %d steps", m, steps)
	}
	nll := func(c float64) float64 {
		s := 0.0
		for _, v := range x {
			s += math.Log(1 + (v-c)*(v-c))
		}
		return s
	}
	h := 1e-4
	d2 := (nll(5+h) - 2*nll(5) + nll(5-h)) / (h * h)
	if math.Abs(u-1/math.Sqrt(d2)) > 1e-6 {
		t.Errorf("u = %g, by differences %g", u, 1/math.Sqrt(d2))
	}
	if median(x) != 5 || median([]float64{4, 1, 3, 2}) != 2.5 {
		t.Error("median")
	}
}

// The pulls of the fitted peak position over 10 000 toys of each kind
// have mean 0 and width 1: the likelihood fit of 100 Cauchy events and the
// least-squares fit of the resonance.
func TestPulls(t *testing.T) {
	ml, lm := Pulls(10000, 100, rand.New(rand.NewPCG(2026, 3)))
	for _, p := range [][]float64{ml, lm} {
		m, s := MeanSd(p)
		if math.Abs(m) > 0.04 || math.Abs(s-1) > 0.03 {
			t.Errorf("pull mean %.4f, width %.4f", m, s)
		}
	}
}

// The command writes its three files, and refuses too few toys.
func TestRun(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir, "-data", extract, "-toys", "20"}, os.Stderr); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"nist.csv", "pulls.csv", "summary.json"} {
		b, err := os.ReadFile(filepath.Join(dir, f))
		if err != nil || len(b) == 0 {
			t.Errorf("%s: %v", f, err)
		}
	}
	b, _ := os.ReadFile(filepath.Join(dir, "nist.csv"))
	if n := strings.Count(string(b), "\n"); n != 14 {
		t.Errorf("nist.csv has %d lines", n)
	}
	var sink strings.Builder
	if run([]string{"-out", dir, "-data", extract, "-toys", "1"}, &sink) == nil {
		t.Error("one toy was accepted")
	}
}
