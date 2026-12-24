package main

import (
	"encoding/json"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

const (
	h29   = "../../../data/A1/hubble1929/extract/hubble1929.csv"
	h29cf = "../../../data/A1/cf4-hubble/extract/hubble1929-cf4.csv"
	cf4   = "../../../data/A1/cf4-hubble/extract/cf4-snia.csv"
	lab   = "../../../data/A1/sdss-galaxies/extract/galaxies.csv"
)

var paths = []string{"-hubble1929", h29, "-hubblecf4", h29cf, "-cf4", cf4, "-lab", lab}

func fit(t *testing.T, s Summary, set, method string, corrected bool) (h, sig float64) {
	t.Helper()
	for _, x := range s.Sets {
		if x.Name != set {
			continue
		}
		for _, f := range x.Fits {
			if f.Method == method && f.Corrected == corrected {
				return f.H, f.SigH
			}
		}
	}
	t.Fatalf("no fit %s %s", set, method)
	return 0, 0
}

// The command writes its files. Hubble's own data give a slope of several hundred km/s per Mpc, near his 500;
// with his fit of the solar motion, his K = 465 +- 50 comes back. The galaxies of Cosmicflows-4 and of the lab
// give a slope near 70.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	var b strings.Builder
	if err := run(append(paths, "-out", dir), &b); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"fits.csv", "summary.json", "residuals-hubble1929.csv", "residuals-hubble1929-cf4.csv",
		"residuals-cf4-snia.csv", "residuals-lab.csv"} {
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
	if h, _ := fit(t, s, "hubble1929", "plain", false); h < 400 || h > 550 {
		t.Errorf("Hubble 1929: %g", h)
	}
	if s.SolarHubble != nil {
		if k := s.SolarHubble.K; k < 465-50 || k > 465+50 || s.SolarHubble.N != 24 {
			t.Errorf("Hubble 1929 with the solar motion: %+v", s.SolarHubble)
		}
	}
	if h, _ := fit(t, s, "hubble1929-cf4", "plain", false); h < 40 || h > 80 {
		t.Errorf("Hubble's velocities, CF4 distances: %g", h)
	}
	if h, sig := fit(t, s, "cf4-snia", "weighted", false); h < 65 || h > 80 || sig > 1 {
		t.Errorf("CF4 SN Ia: %g +- %g", h, sig)
	}
	if h, _ := fit(t, s, "cf4-snia", "weighted", true); h < 65 || h > 80 {
		t.Errorf("CF4 SN Ia corrected: %g", h)
	}
	if h, sig := fit(t, s, "lab", "weighted", false); h < 60 || h > 80 || sig > 5 {
		t.Errorf("lab: %g +- %g", h, sig)
	}
	res, err := os.ReadFile(filepath.Join(dir, "residuals-hubble1929.csv"))
	if err != nil {
		t.Fatal(err)
	}
	lines := strings.Split(strings.TrimSpace(string(res)), "\n")
	if len(lines) != 24+2 || !strings.HasPrefix(lines[0], "# go run ./A1/hubblefit") {
		t.Errorf("residuals-hubble1929.csv has %d lines, first %q", len(lines), lines[0])
	}
	lab, err := os.ReadFile(filepath.Join(dir, "residuals-lab.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(string(lab), "\nNGC4332,44.9,") || !strings.Contains(string(lab), "\nPGC4401478,225.2,") {
		t.Errorf("residuals-lab.csv names:\n%s", lab)
	}
}

// With -in the command fits the reader's own table and prints it; it refuses a negative pec and a missing file.
func TestInAndRefuse(t *testing.T) {
	f := filepath.Join(t.TempDir(), "mine.csv")
	src := "name,d_mpc,e_d_mpc,v_kms\nA,50,3,3600\nB,100,6,6900\nC,150,9,10600\n"
	if err := os.WriteFile(f, []byte(src), 0o644); err != nil {
		t.Fatal(err)
	}
	var b strings.Builder
	if err := run([]string{"-in", f}, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(b.String(), "plain, 3 galaxies: H = 70.3") {
		t.Errorf("printed %q", b.String())
	}
	for _, args := range [][]string{{"-pec", "-1"}, {"-lab", "no-such-file.csv"}, {"-in", "no-such-file.csv"}} {
		if err := run(append(append([]string{}, paths...), args...), &b); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
