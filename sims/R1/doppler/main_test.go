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

// The command writes the three files, and the summary at 0.6c and 90 degrees has the numbers of Section 10.2.
func TestFiles(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, c := range map[string]struct {
		header string
		rows   int
	}{
		"angles.csv": {"theta_deg,theta_source_deg,factor,factor_series2,apparent_speed", 181},
		"speeds.csv": {"beta,gamma,forward,backward,transverse,no_shift_deg,headlight_deg,largest_apparent_speed", 100},
	} {
		b, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		l := strings.Split(strings.TrimSpace(string(b)), "\n")
		if !strings.HasPrefix(l[0], "# doppler ") || l[1] != c.header || len(l) != c.rows+2 {
			t.Errorf("%s starts with %q and %q and has %d lines", name, l[0], l[1], len(l))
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
	for _, c := range []struct {
		what      string
		got, want float64
	}{
		{"gamma", s.Gamma, 1.25}, {"the factor at 90 degrees", s.Factor, 0.8}, {"forward", s.Forward, 2},
		{"backward", s.Backward, 0.5}, {"at 90 degrees in S'", s.TransSource, 1.25}, {"the Ives mean", s.IvesMean, 1.25},
		{"the angle in S'", s.Source, 126.8699}, {"no shift", s.NoShift, 70.5288}, {"the headlight", s.Headlight, 53.1301},
	} {
		if math.Abs(c.got-c.want) > 1e-4 {
			t.Errorf("%s is %.6f, want %.6f", c.what, c.got, c.want)
		}
	}
}

// An angle given in the frame of the source is turned into the frame of the receiver: 90 degrees there is
// acos(beta) here, with the factor gamma.
func TestSourceFrame(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-beta", "0.8", "-frame", "source", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	js, _ := os.ReadFile(filepath.Join(dir, "summary.json"))
	var s Summary
	if err := json.Unmarshal(js, &s); err != nil {
		t.Fatal(err)
	}
	if math.Abs(s.Receiver-36.8699) > 1e-4 || math.Abs(s.Factor-5.0/3) > 1e-9 || math.Abs(s.Source-90) > 1e-9 {
		t.Errorf("the summary is %+v", s)
	}
}

func TestRefuses(t *testing.T) {
	for _, args := range [][]string{{"-beta", "1"}, {"-beta", "-0.1"}, {"-theta", "181"}, {"-theta", "-1"}, {"-frame", "lab"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v gave no error", args)
		}
	}
}
