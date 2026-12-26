package main

import (
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/physics3-handbook/sims/T1/clapeyron/model"
)

const table = "../../../data/T1/nist-webbook-fluids/extract/water-saturation.csv"

// The errors against the tables of NIST, as Chapter 12 gives them.
func TestAgainstNIST(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-data", table, "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	js, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s Summary
	if err := json.Unmarshal(js, &s); err != nil {
		t.Fatal(err)
	}
	if s.Linear > 0.02 {
		t.Errorf("the curve with the falling latent heat is off by %.2f percent, want at most 2", 100*s.Linear)
	}
	// the rows have five digits, so the sum of the slopes is off by about 1 Pa; that is 0.2 percent of 657 Pa at 1 C
	if s.Table > 0.003 {
		t.Errorf("the curve with the measured heats and volumes is off by %.3f percent, want at most 0.3", 100*s.Table)
	}
	if math.Abs(s.Fixed20-0.214) > 0.001 || math.Abs(s.Linear20-0.013) > 0.001 {
		t.Errorf("at 20 C the curves are %.4f and %.4f too high, want 0.214 and 0.013", s.Fixed20, s.Linear20)
	}
	for name, header := range map[string]string{
		"curve.csv":   "T_K,p_Pa,p_fixed_Pa,p_linear_Pa,p_table_Pa",
		"boiling.csv": "p_kPa,t_C",
	} {
		b, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		l := strings.Split(string(b), "\n")
		if !strings.HasPrefix(l[0], "# clapeyron ") || l[1] != header {
			t.Errorf("%s starts with %q and %q", name, l[0], l[1])
		}
	}
}

// The equation with the measured heats and volumes gives the slope between neighbouring rows of the measured pressures.
func TestSlopes(t *testing.T) {
	k, p, tab, err := read(table)
	if err != nil {
		t.Fatal(err)
	}
	for i := 1; i < len(k)-1 && k[i] < 473; i++ {
		got := tab.Rate(k[i], p[i])
		want := p[i] * math.Log(p[i+1]/p[i-1]) / (k[i+1] - k[i-1])
		if math.Abs(got/want-1) > 0.004 {
			t.Errorf("at %g K the slope is %.5g Pa/K, and between the rows %.5g", k[i], got, want)
		}
	}
	if d := model.Water(0).Heat(300) - 2256.4e3; d != 0 {
		t.Errorf("a fixed latent heat changes by %g", d)
	}
}

func TestRefuses(t *testing.T) {
	bad := filepath.Join(t.TempDir(), "bad.csv")
	if err := os.WriteFile(bad, []byte("T,p\n1,2\n3,4\n"), 0o644); err != nil {
		t.Fatal(err)
	}
	for _, args := range [][]string{{"-data", "none.csv"}, {"-data", bad}, {"-data", table, "-slope", "1e9"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v gave no error", args)
		}
	}
}
