package main

import (
	"encoding/json"
	"io"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The command writes the three files that a figure program reads: CSV with a comment line and a header, and JSON.
func TestCommandWritesOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-orbits", "3", "-steps", "2000", "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for name, want := range map[string]struct {
		head string
		rows int
	}{"drift.csv": {"orbit,de_min,de_max,dl_max", 3}, "track.csv": {"t,x1,y1,x2,y2", 201}} {
		text, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		lines := strings.Split(strings.TrimSpace(string(text)), "\n")
		if !strings.HasPrefix(lines[0], "# orbit -m1 1 ") || lines[1] != want.head || len(lines) != want.rows+2 {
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
	if sum.Orbits != 3 || sum.Method != "verlet" || !(sum.MaxEnergy > 0 && sum.MaxEnergy < 1e-5) {
		t.Errorf("summary %+v", sum)
	}
	if err := run([]string{"-method", "leapfrog", "-out", dir}, io.Discard); err == nil {
		t.Error("an unknown method gives no error")
	}
}
