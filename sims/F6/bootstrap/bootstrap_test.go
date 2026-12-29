package main

import (
	"encoding/json"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"testing"
)

// The command writes every file, and its numbers are those of examples/F6/mcerr.
func TestRun(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir, "-steps", "200000", "-boot", "2000"}, os.Stderr); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"ar1-acf.csv", "ar1-window.csv", "ar1-traces.csv", "opening.csv", "running.csv",
		"poisson-acf.csv", "blocks.csv", "boot-median.csv", "boot-hist.csv", "resample.csv", "jack-values.csv",
		"uniform.csv", "boot-max.csv", "block-boot.csv", "coverage.csv", "thin.csv", "lab-trace.csv",
		"lab-periods.csv", "lab-blocks.csv"} {
		if _, err := os.Stat(filepath.Join(dir, name)); err != nil {
			t.Error(err)
		}
	}
	var s Summary
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	if s.AR1["tau"] != 9.278 || s.AR1["window"] != 47 || s.AR1["error"] != 0.0042 {
		t.Errorf("AR(1): %v", s.AR1)
	}
	if s.Bootstrap["median"] != 2.03 || s.Bootstrap["ratio"] != 2.0308 || s.Bootstrap["ratio_prop"] != 0.0253 {
		t.Errorf("bootstrap: %v", s.Bootstrap)
	}
	if s.Jackknife["ratio_error"] != 0.02531 || s.Lab["mean"] != 1.795879 || s.Lab["ends"] != 0.0000168 ||
		s.Lab["g"] != 9.8102 {
		t.Errorf("jackknife %v, lab %v", s.Jackknife, s.Lab)
	}
	if err := run([]string{"-out", dir, "-steps", "100"}, os.Stderr); err == nil {
		t.Error("100 steps accepted")
	}
}

// The integrated time of AR(1) chains agrees with (1 + phi)/(2 (1 - phi)) within the error of Madras and Sokal,
// tau sqrt(2 (2W + 1)/n), and the error from blocks with the exact error, for three values of phi.
func TestAR1(t *testing.T) {
	for k, phi := range []float64{0.5, 0.9, 0.98} {
		x := AR1(1<<19, phi, rand.New(rand.NewPCG(7, uint64(k))))
		n := float64(len(x))
		tau, w := TauInt(x, 6)
		e := tau * math.Sqrt(2*float64(2*w+1)/n)
		if math.Abs(tau-TauAR1(phi)) > 4*e {
			t.Errorf("phi %g: tau %.3f +- %.3f, want %.3f", phi, tau, e, TauAR1(phi))
		}
		bl, ex := Blocks(x, 4096), math.Sqrt(BlockAR1(phi, 4096)/n)
		if math.Abs(bl-ex) > 4*ex/math.Sqrt(2*n/4096) {
			t.Errorf("phi %g: blocks %.5f, exact %.5f", phi, bl, ex)
		}
	}
}

// For the mean of normal samples the bootstrap error agrees with sigma/sqrt(N), and for the ratio of two means
// with the propagated error, on average over many samples.
func TestBootstrap(t *testing.T) {
	rng := rand.New(rand.NewPCG(8, 1))
	const toys, n = 1000, 25
	var vm, vr, pm, pr float64
	for range toys {
		x, y := make([]float64, n), make([]float64, n)
		for i := range x {
			x[i] = 2 + 0.05*rng.NormFloat64()
			y[i] = 1 + 0.04*rng.NormFloat64()
		}
		em := SD(Bootstrap(x, Mean, 400, rng))
		er := SD(BootPairs(x, y, Ratio, 400, rng))
		vm += em * em / toys
		vr += er * er / toys
		pm += SD(x) * SD(x) / n / toys
		pr += PropRatio(x, y) * PropRatio(x, y) / toys
	}
	// the bootstrap has (n - 1)/n of the variance; the toys and the 400 samples leave errors of a few percent
	if math.Abs(vm/pm-float64(n-1)/n) > 0.05 {
		t.Errorf("mean: bootstrap variance over sigma^2/N = %.4f", vm/pm)
	}
	if math.Abs(vr/pr-float64(n-1)/n) > 0.05 {
		t.Errorf("ratio: bootstrap variance over the propagated variance = %.4f", vr/pr)
	}
}
