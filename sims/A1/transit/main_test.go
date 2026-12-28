package main

import (
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

const data = "../../../data/A1/tess-hot-jupiter/extract/hd209458-s56.csv"

// The command writes the five files with the numbers of the lab: eight transits, a period within 10 seconds of the
// 3.524746 days of Torres, Winn and Holman (2008), k within 2 percent of their 0.12086, a/R* within 2 percent of
// their 8.76, a chi^2 near the degrees of freedom, a uniform disk far worse, and a radius of 1.37 Jupiters.
func TestOutput(t *testing.T) {
	if testing.Short() {
		t.Skip("the fit takes a minute")
	}
	dir := t.TempDir()
	var b strings.Builder
	if err := run([]string{"-data", data, "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"fold.csv", "times.csv", "profile.csv", "curves.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, f)); err != nil {
			t.Error(err)
		}
	}
	raw, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(raw, &s); err != nil {
		t.Fatal(err)
	}
	if s.Rows != 18792 || s.Good != 18791 || s.Transits != 8 || s.Bins != 203 {
		t.Errorf("rows %d, good %d, transits %d, bins %d", s.Rows, s.Good, s.Transits, s.Bins)
	}
	if math.Abs(s.P-3.524746)*86400 > 10 || s.SigP > 3e-5 || s.MaxResMin > 0.5 {
		t.Errorf("period %.6f +- %.6f, largest residual %.2f min", s.P, s.SigP, s.MaxResMin)
	}
	p := s.Fit
	if math.Abs(p.K/0.12086-1) > 0.02 || math.Abs(p.AR/8.76-1) > 0.02 || math.Abs(p.B-0.507) > 0.06 || p.U < 0.3 || p.U > 0.55 {
		t.Errorf("fit %+v", p)
	}
	if r := s.Chi2 / float64(s.Dof); r < 0.7 || r > 1.4 || s.Chi2Uniform < 5*s.Chi2 {
		t.Errorf("chi2 %.1f for %d dof, uniform %.1f", s.Chi2, s.Dof, s.Chi2Uniform)
	}
	if !(s.SigK > 0 && s.SigK < 0.001) || math.Abs(s.RpJ-1.37) > 0.02 || math.Abs(s.RhoStar-1024) > 60 {
		t.Errorf("sigma k %g, Rp %.3f RJ, rho* %.0f", s.SigK, s.RpJ, s.RhoStar)
	}
	// the depth at the middle is deeper than k^2: the square root of the depth overestimates k
	if !(s.KDepth > p.K*1.02) || math.Abs(s.DepthModel-s.DepthData) > 2e-4 {
		t.Errorf("k from the depth %.4f, depth of the data %.5f and of the model %.5f", s.KDepth, s.DepthData, s.DepthModel)
	}
	// the profile has its least chi^2 at the fit
	for _, q := range s.Profile {
		if q.Chi2 < s.Chi2-0.05 {
			t.Errorf("profile at k %.4f: chi2 %.3f below the fit %.3f", q.K, q.Chi2, s.Chi2)
		}
	}
	// with b and aR of Torres et al. the linear law gives their k but fits far worse; the quadratic law, with one
	// more coefficient, fits at least as well as the linear law with a smaller k, and holds their b and aR at a
	// small cost
	tl, tq, q := s.TorresLinear, s.TorresQuad, s.Quad
	if math.Abs(tl.K-TorresK) > 0.0005 || tl.B != TorresB || tl.AR != TorresAR || s.Chi2TorresLinear < s.Chi2+50 {
		t.Errorf("Torres geometry, linear law: %+v, chi2 %.1f", tl, s.Chi2TorresLinear)
	}
	if s.Chi2Quad > s.Chi2+0.01 || !(q.K < p.K) || q.U1+q.U2 > 1 {
		t.Errorf("quadratic law: %+v, chi2 %.1f", q, s.Chi2Quad)
	}
	if tq.B != TorresB || tq.AR != TorresAR || s.Chi2TorresQuad > s.Chi2Quad+20 || math.Abs(tq.K-TorresK) > 0.001 {
		t.Errorf("Torres geometry, quadratic law: %+v, chi2 %.1f", tq, s.Chi2TorresQuad)
	}
	fold, _ := os.ReadFile(filepath.Join(dir, "fold.csv"))
	lines := strings.Split(strings.TrimSpace(string(fold)), "\n")
	if len(lines) != 203+2 || !strings.HasPrefix(lines[0], "# go run ./A1/transit") {
		t.Errorf("fold.csv has %d lines, first %q", len(lines), lines[0])
	}
}

// It refuses a bin of 0.5 or 60 minutes, a period of 20 days and a missing file.
func TestRefuse(t *testing.T) {
	var b strings.Builder
	for _, args := range [][]string{{"-bin", "0.5"}, {"-bin", "60"}, {"-p", "20"}, {"-data", "no-such-file.csv"}} {
		if err := run(append([]string{"-data", data}, args...), &b); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
