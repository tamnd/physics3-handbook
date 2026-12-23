package main

import (
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

const sample = "../../../data/A1/gaia-dr3-100pc/extract/sample-100pc.csv"
const hyades = "../../../data/A1/gaia-dr3-hyades/extract/hyades.csv"

// The command writes the four files, with the numbers of the lab: 7765 stars at the cut of 10 percent, the largest
// error of M_G 0.217 mag, the Sun inside the band of the main sequence, and the 510 Hyades.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	var b strings.Builder
	if err := run([]string{"-sample", sample, "-hyades", hyades, "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"points.csv", "hyades.csv", "cuts.csv", "summary.json"} {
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
	if s.Sources != 12665 || s.Kept != 7765 || s.Kept != s.MainSeq+s.WD+s.Giants || s.Hyades != 510 {
		t.Errorf("summary %+v", s)
	}
	if s.MaxSig > 0.2172 || s.MaxSig < 0.21 || s.MedianSig > 0.01 {
		t.Errorf("errors of M_G: median %.4f, largest %.4f", s.MedianSig, s.MaxSig)
	}
	if !(s.SunBand.Lo < s.SunMG && s.SunMG < s.SunBand.Hi) {
		t.Errorf("the Sun %.3f outside %+v", s.SunMG, s.SunBand)
	}
	pts, err := os.ReadFile(filepath.Join(dir, "points.csv"))
	if err != nil {
		t.Fatal(err)
	}
	lines := strings.Split(strings.TrimSpace(string(pts)), "\n")
	if len(lines) != 7765+2 || !strings.HasPrefix(lines[0], "# go run ./A1/hrdiagram") {
		t.Errorf("points.csv has %d lines, first %q", len(lines), lines[0])
	}
	// the cut of 10 percent, and no cut at all: the 11 011 sources with a colour, which all have a G
	if len(s.Cuts) != len(Limits) || s.Cuts[4].N != 7765 || s.Cuts[len(Limits)-1].N != 11011 {
		t.Errorf("cuts %+v", s.Cuts)
	}
	if math.Abs(s.SunMG-4.635) > 1e-12 {
		t.Errorf("the Sun %g", s.SunMG)
	}
}

// With no -out the command prints the summary; it refuses a cut of 0, of 2 and a missing file.
func TestPrintAndRefuse(t *testing.T) {
	var b strings.Builder
	if err := run([]string{"-sample", sample, "-hyades", hyades, "-cut", "0.05"}, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(b.String(), "cut 0.05: 6515 stars") {
		t.Errorf("printed %q", b.String())
	}
	for _, args := range [][]string{{"-cut", "0"}, {"-cut", "2"}, {"-sample", "no-such-file.csv"}} {
		if err := run(append([]string{"-hyades", hyades, "-sample", sample}, args...), &b); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
