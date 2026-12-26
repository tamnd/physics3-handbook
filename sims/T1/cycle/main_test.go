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

func TestCommand(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, header := range map[string]string{
		"corners.csv":    "cycle,step,kind,p_Pa,V_m3,T_K,W_J,Q_J",
		"paths.csv":      "cycle,p_Pa,V_m3,T_K,S_J_K",
		"efficiency.csv": "r,otto,diesel",
		"carnot.csv":     "Tc_K,Th_K,efficiency,fridge,heat_pump",
	} {
		b, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		l := strings.Split(string(b), "\n")
		if !strings.HasPrefix(l[0], "# cycle ") || l[1] != header {
			t.Errorf("%s starts with %q and %q", name, l[0], l[1])
		}
	}
	js, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var sum []Account
	if err := json.Unmarshal(js, &sum); err != nil {
		t.Fatal(err)
	}
	want := map[string]float64{"otto": 0.602, "diesel": 0.632, "stirling": 0.146, "stirling-no-regenerator": 0.0093, "carnot": 0.4}
	if len(sum) != len(want) {
		t.Fatalf("%d cycles, want %d", len(sum), len(want))
	}
	for _, a := range sum {
		if w, ok := want[a.Name]; !ok || math.Abs(a.Efficiency-w) > 5e-4 {
			t.Errorf("%s has the efficiency %.4f, want %.4f", a.Name, a.Efficiency, w)
		}
		if a.Efficiency > a.Carnot+1e-12 {
			t.Errorf("%s beats the Carnot limit: %g > %g", a.Name, a.Efficiency, a.Carnot)
		}
	}
}

func TestRefuses(t *testing.T) {
	for _, args := range [][]string{{"-gamma", "1"}, {"-r", "0.5"}, {"-t3", "400"}, {"-rho", "20"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v gave no error", args)
		}
	}
}
