package main

import (
	"encoding/json"
	"io"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The command writes the three files, and the same seed gives the same counts.
func TestFiles(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, header := range map[string]string{
		"ratio.csv": "h_m,with_dilation,without_dilation,no_loss,stops",
		"runs.csv":  "run,place,counts",
	} {
		b, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		l := strings.Split(string(b), "\n")
		if !strings.HasPrefix(l[0], "# muons ") || l[1] != header {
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
	if math.Abs(s.Column-12) > 1e-9 || s.RoofCounts < 2500 || s.FootCounts < 2500 {
		t.Errorf("the summary is %+v", s)
	}
	// the simulated runs follow the prediction with dilation, within three of their errors
	if math.Abs(s.SigmaDilate) > 3 || s.SigmaNewton < 3 {
		t.Errorf("the simulated ratio is %.1f sigma from the dilation and %.1f from none", s.SigmaDilate, s.SigmaNewton)
	}
	again := t.TempDir()
	if err := run([]string{"-out", again}, io.Discard); err != nil {
		t.Fatal(err)
	}
	a, _ := os.ReadFile(filepath.Join(dir, "runs.csv"))
	b, _ := os.ReadFile(filepath.Join(again, "runs.csv"))
	if string(a) != string(b) {
		t.Error("the same seed gave other counts")
	}
}

// The counts of many runs have the mean and the spread sqrt(N) of the Poisson law.
func TestCount(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 1))
	var sum, sq float64
	n := 400
	for i := 0; i < n; i++ {
		c := float64(count(r, 0.5, 1000))
		sum, sq = sum+c, sq+c*c
	}
	mean := sum / float64(n)
	sd := math.Sqrt(sq/float64(n) - mean*mean)
	if math.Abs(mean-500) > 3*math.Sqrt(500.0/float64(n)) || math.Abs(sd/math.Sqrt(500)-1) > 0.15 {
		t.Errorf("the counts have the mean %.1f and the spread %.1f, want 500 and %.1f", mean, sd, math.Sqrt(500))
	}
}

func TestRefuses(t *testing.T) {
	for _, args := range [][]string{{"-height", "-1"}, {"-rho", "3"}, {"-threshold", "0"}, {"-runs", "0"}, {"-above", "-5"}, {"-rate", "0"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v gave no error", args)
		}
	}
}
