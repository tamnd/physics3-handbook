package main

import (
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/physics3-handbook/sims/T1/cooling/model"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s is %.6g, want %.6g within %g", what, got, want, tol)
	}
}

// The log of lab:htr-cup-cooling. It was made with hA = 0.28 W/K for both mugs and 5 W/(m^2 K) x 45.4 cm^2 / 66 Pa/K
// = 3.437e-4 W/Pa for the open one, with noise of 0.04 K and the step of the probe, 0.0625 K.
func TestLab(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-log", "lab.csv", "-out", dir}, io.Discard); err != nil {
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
	if len(s.Fits) != 2 || s.Fits[0].Name != "lid_C" || s.Fits[1].Name != "open_C" {
		t.Fatalf("the fits are %+v", s.Fits)
	}
	lid, open := s.Fits[0], s.Fits[1]
	near(t, "tau of the mug with the lid", lid.Tau, 75.7, 0.1)
	near(t, "hA of the mug with the lid", lid.HA, 0.280, 0.001)
	near(t, "its evaporation over the uncertainty", lid.OpenEv/lid.OpenEvU, 0, 3)
	near(t, "the scatter of its readings", lid.S, math.Hypot(0.04, 0.0625/math.Sqrt(12)), 0.01)
	near(t, "hA of the open mug", open.OpenHA, 0.28, 3*open.OpenHAU)
	near(t, "the evaporation of the open mug", open.OpenEv, 3.437e-4, 3*open.OpenEvU)
	if open.S < 5*open.OpenS {
		t.Errorf("Newton's law fits the open mug with s = %g K, the law with evaporation with %g K", open.S, open.OpenS)
	}
	near(t, "the coverage", s.Coverage, 0.951, 0.02)
	// the shares that the chapter reads from slopes: 41 percent at 67.5 C, 32 at 52 C and 28 at 35 C
	cup := model.Cup{C: s.C, HA: open.OpenHA, Ta: s.Ta, Ev: open.OpenEv, RH: s.RH}
	for _, c := range [][2]float64{{67.5, 0.41}, {52, 0.32}, {35.5, 0.28}} {
		a, _, e := cup.Loss(c[0])
		near(t, "the share of evaporation", e/(a+e), c[1], 0.05)
	}
	for name, header := range map[string]string{
		"curves.csv": "t_min,lid_C,lid_C_newton,lid_C_evap,open_C,open_C_newton,open_C_evap",
		"loss.csv":   "T_C,air_W,evap_W,evap_share",
	} {
		b, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		l := strings.Split(string(b), "\n")
		if !strings.HasPrefix(l[0], "# cooling ") || l[1] != header {
			t.Errorf("%s starts with %q and %q", name, l[0], l[1])
		}
	}
}

func TestRefuses(t *testing.T) {
	dir := t.TempDir()
	bad := func(name, text string) string {
		p := filepath.Join(dir, name)
		if err := os.WriteFile(p, []byte(text), 0o644); err != nil {
			t.Fatal(err)
		}
		return p
	}
	for _, args := range [][]string{
		{"-log", filepath.Join(dir, "none.csv")},
		{"-log", bad("a.csv", "time,T\n0,50\n")},
		{"-log", bad("b.csv", "t_min,T\n0,50\n1,x\n")},
		{"-log", bad("c.csv", "t_min,T\n0,50\n1,49\n3,47\n4,46\n5,45\n")},
		{"-log", "lab.csv", "-c", "0"},
		{"-log", "lab.csv", "-rh", "2"},
	} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v gave no error", args)
		}
	}
}
