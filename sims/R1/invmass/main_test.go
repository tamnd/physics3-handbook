package main

import (
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

var paths = []string{
	"-events", "../../../data/R1/cms-dimuons/extract/events.csv",
	"-masses", "../../../data/R1/cms-dimuons/extract/masses.csv",
	"-pdg", "../../../data/R1/pdg-masses/extract/masses.csv",
}

func find(t *testing.T, s Summary, file, peak string) Result {
	t.Helper()
	for _, r := range s.Fits {
		if r.File == file && r.Peak == peak {
			return r
		}
	}
	t.Fatalf("no fit of %s in %s", peak, file)
	return Result{}
}

// The command writes its files. The masses from the four-vectors agree with the column M, and the muons have
// their mass. In the 4000 events the fitted centres of the J/psi and the Z agree with the Review within twice their
// errors. In the 100 000 masses the errors are 30 times smaller, and both centres lie well below the Review.
func TestFiles(t *testing.T) {
	dir := t.TempDir()
	if err := run(append(paths, "-out", dir), io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, header := range map[string]string{
		"spectrum.csv": "lo_GeV,hi_GeV,events_csv,masses_csv",
		"fits.csv":     "file,peak,lo_GeV,hi_GeV,bin_GeV,events,centre_GeV,centre_error_GeV,sigma_GeV,sigma_error_GeV,deviance,ndf,pdg_GeV,errors_from_pdg",
	} {
		b, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		l := strings.Split(string(b), "\n")
		if !strings.HasPrefix(l[0], "# invmass ") || l[1] != header {
			t.Errorf("%s starts with %q and %q", name, l[0], l[1])
		}
	}
	js, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(js, &s); err != nil {
		t.Fatal(err)
	}
	if s.Events != 4000 || s.Masses != 100000 {
		t.Errorf("%d events and %d masses", s.Events, s.Masses)
	}
	if s.MaxDiff > 0.02 || math.Abs(s.MuonMass-0.10566) > 0.001 {
		t.Errorf("the largest difference is %g GeV and the muon mass %g GeV", s.MaxDiff, s.MuonMass)
	}
	for _, p := range []string{"J/psi", "Z"} {
		e := find(t, s, "events.csv", p)
		if math.Abs(e.Pull) > 2 || e.Deviance > 2*float64(e.Ndf) {
			t.Errorf("%s in events.csv: centre %g +- %g, %.1f errors from %g, deviance %.1f for %d",
				p, e.Mu, e.ErrMu, e.Pull, e.PDG, e.Deviance, e.Ndf)
		}
		a := find(t, s, "masses.csv", p)
		if a.Pull > -5 || a.ErrMu > e.ErrMu/3 {
			t.Errorf("%s in masses.csv: centre %g +- %g, %.1f errors from %g", p, a.Mu, a.ErrMu, a.Pull, a.PDG)
		}
		if math.Abs(a.Mu-a.PDG)/a.PDG > 0.005 {
			t.Errorf("%s in masses.csv lies %.2g of its mass from the Review", p, math.Abs(a.Mu-a.PDG)/a.PDG)
		}
	}
	j := find(t, s, "masses.csv", "J/psi")
	if j.Sigma < 0.02 || j.Sigma > 0.04 || j.MeanCount != 7279 {
		t.Errorf("the J/psi has the width %g GeV and %d events from 3.0 to 3.2 GeV", j.Sigma, j.MeanCount)
	}
}

// A window of the reader's own, with finer bins, finds the J/psi too.
func TestOwn(t *testing.T) {
	var b strings.Builder
	if err := run(append(paths, "-lo", "2.9", "-hi", "3.3", "-width", "0.01"), &b); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(b.String(), "masses.csv  own    2.9 to 3.3 GeV in bins of 0.01") {
		t.Errorf("the output is\n%s", b.String())
	}
}

func TestRefuses(t *testing.T) {
	for _, args := range [][]string{{"-lo", "3", "-hi", "2", "-width", "0.01"}, {"-lo", "0.1", "-hi", "2", "-width", "0.01"},
		{"-lo", "2", "-hi", "3", "-width", "0"}, {"-lo", "2", "-hi", "3", "-width", "0.5"}, {"-events", "nothing.csv"}} {
		if err := run(append(append([]string{}, paths...), args...), io.Discard); err == nil {
			t.Errorf("%v gave no error", args)
		}
	}
}
