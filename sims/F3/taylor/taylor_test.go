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

// The command writes the four files: CSV with a comment line and a header, and JSON with the limits of the text.
func TestCommandWritesOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, want := range map[string]struct {
		head string
		rows int
	}{
		"sums.csv":   {"function,p,x,order,sum,exact,error,bound", 4 + 6 + 13 + 17 + 23 + 21 + 8 + 8 + 7},
		"period.csv": {"deg,exact,midpoint,rk4,kappa3,series0,series1,series2,series3", 35},
		"swing.csv":  {"t,theta10,theta90", 501},
	} {
		text, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		lines := strings.Split(strings.TrimSpace(string(text)), "\n")
		if lines[0] != "# taylor -points 8 -h 0.001" || lines[1] != want.head || len(lines) != want.rows+2 {
			t.Errorf("%s: first lines %q, %q and %d lines, want the comment, %q and %d rows", name, lines[0], lines[1],
				len(lines), want.head, want.rows)
		}
	}
	var sum Summary
	text, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(text, &sum); err != nil {
		t.Fatal(err)
	}
	// The limits of sec:ser-pendulum: 7.2 and 22.8 degrees, 42 and 74, 73 and 106.
	for i, w := range [][2]float64{{7.2, 22.8}, {42, 74}, {73, 106}} {
		l := sum.Limits[i]
		tol := 0.5
		if i == 0 {
			tol = 0.05
		}
		if math.Abs(l.Tenth-w[0]) > tol || math.Abs(l.Percent-w[1]) > tol {
			t.Errorf("the limits of the order %d are %.2f and %.2f degrees, want %g and %g", i, l.Tenth, l.Percent, w[0], w[1])
		}
	}
	if sum.MaxMidpoint > 1e-9 || sum.MaxRK4 > 1e-9 || sum.AGMSteps170 > 5 || len(sum.AGM90) != 5 {
		t.Errorf("midpoint error %.2g, RK4 error %.2g, %d AGM steps at 170 degrees and %d at 90", sum.MaxMidpoint,
			sum.MaxRK4, sum.AGMSteps170, len(sum.AGM90)-1)
	}
}

// The command refuses a bad number of points and a bad step.
func TestCommandRefusesBadFlags(t *testing.T) {
	for _, args := range [][]string{{"-points", "0"}, {"-h", "0.5"}, {"-h", "0"}} {
		if err := run(append(args, "-out", t.TempDir()), io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
