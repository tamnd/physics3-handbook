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

const table = "../../../data/T1/nist-webbook-real-gases/extract/constants.csv"

func TestCommand(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-data", table, "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, header := range map[string]string{
		"isotherms.csv":   "t_C,v_cm3_mol,p_MPa,p_level_MPa",
		"coexistence.csv": "Tr,pr,vr_liquid,vr_gas",
	} {
		b, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		l := strings.Split(string(b), "\n")
		if !strings.HasPrefix(l[0], "# vdw ") || l[1] != header {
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
	near := func(what string, got, want, tol float64) {
		t.Helper()
		if math.Abs(got-want) > tol {
			t.Errorf("%s is %.6g, want %.6g", what, got, want)
		}
	}
	// the critical point of the table comes back; the volume of the van der Waals gas is 3/8 R Tc/pc
	near("Tc", s.Tc, 304.1282, 1e-6)
	near("pc", s.Pc, 7.3773, 1e-8)
	near("Vc", s.Vc, 0.375*8.314462618*304.1282/7.3773, 1e-6)
	near("the measured Vc", s.VcReal, 94.12, 0.01)
	near("a", s.A, 0.3656, 1e-4)
	near("b", s.B, 42.85e-6, 1e-8)
	// two of the isotherms of Andrews lie below the critical temperature, 30.98 C
	if len(s.Levels) != 2 || s.Levels[0].T != 13.1 || s.Levels[1].T != 21.5 {
		t.Fatalf("the level lines are %+v", s.Levels)
	}
	if a := s.Levels; !(a[0].P < a[1].P && a[1].P < s.Pc && a[0].VL < a[1].VL && a[0].VG > a[1].VG) {
		t.Errorf("the level lines are in the wrong order: %+v", a)
	}
}

func TestRefuses(t *testing.T) {
	for _, args := range [][]string{
		{"-data", table, "-gas", "Fe"}, {"-data", "none.csv"}, {"-data", table, "-t", "x"},
		{"-data", table, "-t", "-300"}, {"-data", table, "-t", "-250"},
	} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v gave no error", args)
		}
	}
}
