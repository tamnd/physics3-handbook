// Command orbit integrates two bodies under gravity and writes the data for the figures of M1, Chapter 12:
//
//	go run ./M1/orbit -out M1/orbit/out
//
// It writes drift.csv (the relative errors of the energy and of the angular momentum in each orbit), track.csv (one
// orbit of the two bodies) and summary.json (the parameters and the largest errors).
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/M1/orbit/model"
)

// Summary is the content of summary.json.
type Summary struct {
	M1         float64 `json:"m1"`
	M2         float64 `json:"m2"`
	A          float64 `json:"a"`
	E          float64 `json:"e"`
	Method     string  `json:"method"`
	Orbits     int     `json:"orbits"`
	Steps      int     `json:"steps"`       // steps for each orbit
	Period     float64 `json:"period"`      // by Kepler's third law
	MaxEnergy  float64 `json:"max_energy"`  // the largest relative error of the energy
	MaxAngular float64 `json:"max_angular"` // the largest relative error of the angular momentum
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "orbit:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, integrates, writes the files and prints one line of result to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("orbit", flag.ContinueOnError)
	m1 := fs.Float64("m1", 1, "the mass of the first body")
	m2 := fs.Float64("m2", 0.1, "the mass of the second body")
	a := fs.Float64("a", 1, "the semi-major axis of the relative orbit")
	e := fs.Float64("e", 0.2, "the eccentricity")
	orbits := fs.Int("orbits", 1000, "the number of orbits")
	steps := fs.Int("steps", 40000, "the steps for each orbit")
	method := fs.String("method", "verlet", "verlet or euler")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	step, ok := map[string]model.Step{"verlet": model.Verlet, "euler": model.Euler}[*method]
	if !ok {
		return fmt.Errorf("unknown method %q: use verlet or euler", *method)
	}
	if *e < 0 || *e >= 1 || *a <= 0 || *m1 <= 0 || *m2 <= 0 || *orbits < 1 || *steps < 200 {
		return fmt.Errorf("need 0 <= e < 1, a > 0, m1 > 0, m2 > 0, orbits >= 1 and steps >= 200")
	}
	T := model.Period(*m1, *m2, *a)
	s := model.Kepler(*m1, *m2, *a, *e)
	track := model.Track(s, step, T, *steps-*steps%200, 200)
	drift := model.Run(&s, step, T, *orbits, *steps)

	sum := Summary{M1: *m1, M2: *m2, A: *a, E: *e, Method: *method, Orbits: *orbits, Steps: *steps, Period: T}
	for _, d := range drift {
		sum.MaxEnergy = math.Max(sum.MaxEnergy, math.Max(math.Abs(d.EMin), math.Abs(d.EMax)))
		sum.MaxAngular = math.Max(sum.MaxAngular, d.LMax)
	}
	head := fmt.Sprintf("# orbit -m1 %g -m2 %g -a %g -e %g -method %s -orbits %d -steps %d (G = 1, period %.12g)\n",
		*m1, *m2, *a, *e, *method, *orbits, *steps, T)

	var b strings.Builder
	b.WriteString(head + "orbit,de_min,de_max,dl_max\n")
	for _, d := range drift {
		fmt.Fprintf(&b, "%d,%.6e,%.6e,%.6e\n", d.Orbit, d.EMin, d.EMax, d.LMax)
	}
	if err := write(*out, "drift.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "t,x1,y1,x2,y2\n")
	for i, p := range track {
		fmt.Fprintf(&b, "%.6f,%.9f,%.9f,%.9f,%.9f\n", float64(i)/float64(len(track)-1), p[0].X, p[0].Y, p[1].X, p[1].Y)
	}
	if err := write(*out, "track.csv", b.String()); err != nil {
		return err
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	_, err = fmt.Fprintf(w, "%d orbits by %s, %d steps each: energy to %.2e, angular momentum to %.2e\n",
		*orbits, *method, *steps, sum.MaxEnergy, sum.MaxAngular)
	return err
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
