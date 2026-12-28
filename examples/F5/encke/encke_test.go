// The test of the command of F5 Chapter 6: the model from the flags, and the
// last line of the report for the Sun by itself.
package main

import (
	"strings"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F5/rk4"
)

func TestModel(t *testing.T) {
	m, err := model("all", true, false)
	if err != nil || len(m.Bodies) != 9 || !m.Jets || m.Relativity {
		t.Errorf("model(all) = %v, %v", m, err)
	}
	if _, err := model("pluto", false, false); err == nil {
		t.Error("an unknown planet gave no error")
	}
}

func TestReport(t *testing.T) {
	data, err := rk4.ReadVectors("../../../data/F5/horizons-encke/extract/vectors.csv")
	if err != nil {
		t.Fatal(err)
	}
	var b strings.Builder
	report(&b, data, rk4.Model{Bodies: []string{"sun"}}, 0, 1e-12)
	lines := strings.Split(strings.TrimSpace(b.String()), "\n")
	if len(lines) != 13 {
		t.Fatalf("the report has %d lines, want 13", len(lines))
	}
	if want := "2121 steps"; !strings.HasPrefix(lines[12], want) {
		t.Errorf("the last line is %q, want it to start %q", lines[12], want)
	}
}
