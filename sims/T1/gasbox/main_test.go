package main

import (
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/physics3-handbook/sims/T1/gasbox/model"
)

// The stated uncertainty covers the gap to the formula of Henderson for a thin gas.
func TestPress(t *testing.T) {
	p, err := press(100, 0.02, 60, 3)
	if err != nil {
		t.Fatal(err)
	}
	if !(p.U > 0 && p.U < 0.02) || math.Abs(p.Z-model.Henderson(p.Phi)) > 4*p.U+0.002 {
		t.Errorf("Z = %.4f +- %.4f, want %.4f", p.Z, p.U, p.Henderson)
	}
}

func TestCommand(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-n", "60", "-time", "3", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, c := range map[string]struct {
		header string
		rows   int
	}{
		"pressure.csv": {"phi,z,u,henderson", 7},
		"speeds.csv":   {"v,count,density,law", 25},
		"spread.csv":   {"t,spread,pair_hits_per_disc", 41},
		"box.csv":      {"x,y,vx,vy,rad", 60},
	} {
		b, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		l := strings.Split(strings.TrimSpace(string(b)), "\n")
		if !strings.HasPrefix(l[0], "# gasbox ") || l[1] != c.header || len(l) != c.rows+2 {
			t.Errorf("%s has %d lines and starts with %q and %q", name, len(l), l[0], l[1])
		}
	}
	if _, err := os.Stat(filepath.Join(dir, "summary.json")); err != nil {
		t.Error(err)
	}
}

func TestRefuses(t *testing.T) {
	for _, args := range [][]string{{"-n", "3"}, {"-time", "0"}, {"-seed", "x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v gave no error", args)
		}
	}
}
