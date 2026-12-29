package main

import (
	"encoding/json"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"testing"
)

const extract = "../../../data/F6/des-sn5yr/extract/hd.csv"
const extractDir = "../../../data/F6/des-sn5yr/extract/"

// On a normal target with the correlation 0.9, the Metropolis algorithm and the ensemble agree with the
// means 0, the variances 1 and the covariance 0.9 within four Monte Carlo errors, by batch means.
func TestGauss(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir, "-data", extract, "-nodes", extractDir + "nodes.csv",
		"-nodescov", extractDir + "nodes-cov.csv", "-steps", "20000"}, os.Stderr); err != nil {
		t.Fatal(err)
	}
	var s Summary
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	want := map[string]float64{"x": 0, "y": 0, "xx": 1, "yy": 1, "xy": 0.9}
	for _, k := range []string{"metropolis_", "ensemble_"} {
		for name, w := range want {
			got, e := s.Gauss[k+name], s.Gauss[k+name+"_err"]
			if e <= 0 || math.Abs(got-w) > 4*e+1e-4 {
				t.Errorf("%s%s = %g +- %g, want %g", k, name, got, e, w)
			}
		}
	}
	for _, name := range []string{"poisson.csv", "poisson-trace.csv", "traces.csv", "sn-points.csv", "burnin.csv",
		"accept.csv", "dims.csv", "bins.csv", "jerk-points.csv", "jerk-mh.csv", "jerk-path.csv",
		"hmc-eps.csv", "hmc-path.csv", "ring-profile.csv", "ring-traces.csv", "lab-points.csv"} {
		if _, err := os.Stat(filepath.Join(dir, name)); err != nil {
			t.Error(err)
		}
	}
	if s.Supernovae != 955 {
		t.Errorf("%d supernovae, want 955", s.Supernovae)
	}
	// HMC, the damped sine and the lab give the numbers of examples/F6/mcmc, from the same seeds
	for name, c := range map[string][3]float64{"hmc rate": {s.HMC["rate_0.3"], 0.9649, 1e-4}, "lab om": {s.Lab["om"], 0.3529, 1e-4},
		"lab H0": {s.Lab["H0"], 71.633, 1e-3}, "lab rhat om": {s.Lab["rhat_om"], 1, 0.01}, "diag om": {s.Lab["diag_om"], 0.3635, 1e-4},
		"ring f from 3.5": {s.Ring["start_3.5_f"], 3.4713, 1e-4}, "ring rhat f": {s.Ring["rhat_f"], 33.05, 0.01}} {
		if math.Abs(c[0]-c[1]) > c[2] {
			t.Errorf("%s = %g, want %g", name, c[0], c[1])
		}
	}
}

// The samplers are those of examples/F6/mcmc: the same seed gives the same chain on the supernovae.
func TestSN(t *testing.T) {
	sn, err := ReadSN(extract, 0.5)
	if err != nil {
		t.Fatal(err)
	}
	st := []float64{0.0082 * 2.38 / math.Sqrt2, 0.027 * 2.38 / math.Sqrt2}
	c, a := Metropolis(SNPost(sn), Origin, st, 100000, rand.New(rand.NewPCG(2026, 4)))
	m := Mean(c)
	if math.Abs(m[0]-0.03174) > 5e-6 || math.Abs(m[1]+0.4488) > 5e-5 || a != 21358 {
		t.Errorf("mean %v, %d accepted", m, a)
	}
}

// The kernel keeps its target, and the acceptance rate on a normal target follows (2/pi) arctan(2/s).
func TestKernelAccept(t *testing.T) {
	pi := []float64{0.5, 0.3, 0.2}
	p := Kernel(pi, [][]float64{{0, 0.5, 0.5}, {0.5, 0, 0.5}, {0.5, 0.5, 0}})
	for i, v := range Step(pi, p) {
		if math.Abs(v-pi[i]) > 1e-15 {
			t.Errorf("state %d: %g", i, v)
		}
	}
	if math.Abs(Accept(2)-0.5) > 1e-15 {
		t.Errorf("Accept(2) = %g", Accept(2))
	}
	_, a := Metropolis(Gauss(0), []float64{0, 0}, []float64{1, 0}, 100000, rand.New(rand.NewPCG(1, 1)))
	if math.Abs(float64(a)/1e5-Accept(1)) > 0.005 {
		t.Errorf("rate %g, want %g", float64(a)/1e5, Accept(1))
	}
}

// The batch error of independent normal draws is near 1/sqrt(n); the command refuses short chains.
func TestBatchRun(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 3))
	v := make([]float64, 100000)
	for i := range v {
		v[i] = r.NormFloat64()
	}
	if e := BatchErr(v, 50); math.Abs(e*math.Sqrt(1e5)-1) > 0.25 {
		t.Errorf("batch error %g", e)
	}
	if run([]string{"-out", t.TempDir(), "-steps", "100"}, os.Stderr) == nil {
		t.Error("100 steps accepted")
	}
}
