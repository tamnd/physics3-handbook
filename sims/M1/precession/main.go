// Command precession integrates an orbit under the force -k/r^2 - c/r^3 and writes the data for the figure
// m1-12-precession of M1, Chapter 12:
//
//	go run ./M1/precession -out M1/precession/out
//
// It writes path.csv (the path of the body), perihelia.csv (the angle of each perihelion, from the integration and
// from the exact orbit) and summary.json (the parameters, the advance in each orbit and the largest errors).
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
)

// Summary is the content of summary.json.
type Summary struct {
	E          float64 `json:"e"`
	C          float64 `json:"c"`
	Gamma      float64 `json:"gamma"`
	Orbits     int     `json:"orbits"`
	Steps      int     `json:"steps"`       // steps for each radial period
	Period     float64 `json:"period"`      // the radial period
	Advance    float64 `json:"advance_deg"` // 360 (1/gamma - 1), the turn of the perihelion in each orbit
	MaxEnergy  float64 `json:"max_energy"`  // the largest relative error of the energy
	MaxAngular float64 `json:"max_angular"` // the largest relative error of the angular momentum
	MaxOrbit   float64 `json:"max_orbit"`   // the largest relative difference of r from the exact orbit
	MaxPeri    float64 `json:"max_peri"`    // the largest difference of a perihelion angle from the exact one, degrees
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "precession:", err)
		os.Exit(1)
	}
}

const deg = 180 / math.Pi

// run parses the flags in args, integrates, writes the files and prints one line of result to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("precession", flag.ContinueOnError)
	e := fs.Float64("e", 0.5, "the eccentricity")
	c := fs.Float64("c", 0.05, "the strength of the 1/r^3 term, in units of L^2/m")
	orbits := fs.Int("orbits", 12, "the number of radial periods")
	steps := fs.Int("steps", 40000, "the steps for each radial period")
	every := fs.Int("every", 80, "keep one point of the path in this many steps")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *e < 0 || *e >= 1 || *c < 0 || *c >= 1 || *orbits < 1 || *steps < 200 || *every < 1 {
		return fmt.Errorf("need 0 <= e < 1, 0 <= c < 1, orbits >= 1, steps >= 200 and every >= 1")
	}
	o := NewOrbit(*e, *c)
	res := o.Run(*orbits, *steps, *every)

	sum := Summary{E: *e, C: *c, Gamma: o.Gamma, Orbits: *orbits, Steps: *steps, Period: o.Period(),
		Advance: o.Advance() * deg, MaxEnergy: res.MaxEnergy, MaxAngular: res.MaxL, MaxOrbit: res.MaxOrbit}
	head := fmt.Sprintf("# precession -e %g -c %g -orbits %d -steps %d -every %d (k = 1, L = 1, gamma %.12g)\n",
		*e, *c, *orbits, *steps, *every, o.Gamma)

	var b strings.Builder
	b.WriteString(head + "n,t,theta_deg,exact_deg,advance_deg\n")
	for i, th := range res.Peri {
		n := float64(i + 1)
		exact := 2 * math.Pi * n / o.Gamma
		sum.MaxPeri = math.Max(sum.MaxPeri, math.Abs(th-exact)*deg)
		fmt.Fprintf(&b, "%d,%.9f,%.9f,%.9f,%.9f\n", i+1, res.PeriT[i], th*deg, exact*deg, th*deg-360*n)
	}
	if err := write(*out, "perihelia.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "t,theta_deg,x,y\n")
	for _, p := range res.Path {
		fmt.Fprintf(&b, "%.6f,%.6f,%.9f,%.9f\n", p.T, p.Theta*deg, p.R.X, p.R.Y)
	}
	if err := write(*out, "path.csv", b.String()); err != nil {
		return err
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	_, err = fmt.Fprintf(w, "%d orbits, e %g, c %g: the perihelion turns %.6f degrees in each orbit "+
		"(perihelia to %.2e degrees, orbit to %.2e, energy to %.2e)\n",
		*orbits, *e, *c, sum.Advance, sum.MaxPeri, sum.MaxOrbit, sum.MaxEnergy)
	return err
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
