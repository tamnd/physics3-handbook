package main

import (
	"encoding/json"
	"os"
	"path/filepath"
	"testing"
)

// The command writes every file, and its numbers are those of examples/F6/hyptest.
func TestRun(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir, "-data", "../../../data/F6/cms-higgs4l/extract/events.csv"}, os.Stderr); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"scan.csv", "toys.csv", "p-cdf.csv", "power.csv"} {
		if _, err := os.Stat(filepath.Join(dir, name)); err != nil {
			t.Error(err)
		}
	}
	var s Summary
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	if s.Window["events"] != 12 || s.Window["sidebands"] != 14 || s.Window["p"] != 0.0013739 || s.Window["z"] != 2.9946 {
		t.Errorf("window: %v", s.Window)
	}
	if s.Scan["m"] != 123 || s.Scan["p"] != 0.0002156 || s.Scan["z"] != 3.52 {
		t.Errorf("scan: %v", s.Scan)
	}
	if s.Toys["hits"] != 1341 || s.Toys["p"] != 0.001341 {
		t.Errorf("toys: %v", s.Toys)
	}
	if s.Critical["c_0.05"] != 9 || s.Critical["c_3sigma"] != 13 || s.Critical["c_5sigma"] != 19 ||
		s.Critical["power_0.05"] != 0.8576 || s.Critical["power_3sigma"] != 0.4469 || s.Critical["power_5sigma"] != 0.0428 {
		t.Errorf("critical: %v", s.Critical)
	}
	if err := run([]string{"-out", dir, "-toys", "100"}, os.Stderr); err == nil {
		t.Error("100 toys accepted")
	}
}
