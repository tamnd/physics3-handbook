// The test of the command of F5 Chapter 1, section 3: its first and last lines.
package main

import (
	"strings"
	"testing"
)

func TestWrite(t *testing.T) {
	var b strings.Builder
	if err := write(&b, 20, 9.80665, 0.1); err != nil {
		t.Fatal(err)
	}
	lines := strings.Split(strings.TrimSpace(b.String()), "\n")
	if lines[0] != "t_s,y_m,v_m_per_s" || lines[1] != "0.0000,20.000000,0.000000" {
		t.Errorf("the file starts %q, %q", lines[0], lines[1])
	}
	if n := len(lines) - 1; n != 22 {
		t.Errorf("the file has %d states, want 22", n)
	}
	if err := write(&b, 20, 9.80665, -1); err == nil {
		t.Error("a negative step gave no error")
	}
}
