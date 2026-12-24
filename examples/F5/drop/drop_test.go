// The first program of F5 Chapter 1, section 1: the line that it prints.
package main

import (
	"io"
	"os"
	"testing"
)

func TestOutput(t *testing.T) {
	r, w, err := os.Pipe()
	if err != nil {
		t.Fatal(err)
	}
	stdout := os.Stdout
	os.Stdout = w
	main()
	os.Stdout = stdout
	w.Close()
	out, err := io.ReadAll(r)
	if err != nil {
		t.Fatal(err)
	}
	if want := "time 2.020 s, speed 19.81 m/s\n"; string(out) != want {
		t.Errorf("main printed %q, want %q", out, want)
	}
}
