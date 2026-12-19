// Command hohmann flies a Hohmann transfer from a low orbit to the geostationary orbit and writes the data for the
// figure m1-12-hohmann-geo of M1, Chapter 12 (the example ex:hohmann-geo):
//
//	go run ./M1/hohmann -out M1/hohmann/out
//
// It writes path.csv (the path of the satellite in km) and summary.json (the plan by the vis-viva equation, the same
// numbers from the integration, and the errors).
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"strings"
)

// Summary is the content of summary.json. The lengths are in metres, the speeds in m/s and the times in seconds.
type Summary struct {
	GM     float64 `json:"gm"`
	R1     float64 `json:"r1"`
	R2     float64 `json:"r2"`
	V1     float64 `json:"v1"`
	V2     float64 `json:"v2"`
	A      float64 `json:"a"`
	VP     float64 `json:"vp"`
	VA     float64 `json:"va"`
	DV1    float64 `json:"dv1"`
	DV2    float64 `json:"dv2"`
	T      float64 `json:"t"`
	Steps  int     `json:"steps"`      // steps for each part of the flight
	SimT   float64 `json:"sim_t"`      // the time of the transfer from the integration
	SimRA  float64 `json:"sim_ra"`     // the radius at the apogee from the integration
	SimVA  float64 `json:"sim_va"`     // the speed at the apogee from the integration
	SimDV2 float64 `json:"sim_dv2"`    // the second burn from the integration
	Energy float64 `json:"max_energy"` // the largest relative error of the energy on the transfer
	Round  float64 `json:"max_round"`  // (rmax - rmin) / r on the last orbit
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "hohmann:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, flies the transfer, writes the files and prints one line of result to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("hohmann", flag.ContinueOnError)
	gm := fs.Float64("gm", 3.986e14, "GM of the Earth, m^3/s^2")
	r1 := fs.Float64("r1", 6678e3, "the radius of the first circular orbit, m (300 km up)")
	r2 := fs.Float64("r2", 42164e3, "the radius of the last circular orbit, m (geostationary)")
	steps := fs.Int("steps", 100000, "the steps for each part of the flight")
	every := fs.Int("every", 250, "keep one point of the path in this many steps")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *gm <= 0 || *r1 <= 0 || *r2 <= *r1 || *steps < 1000 || *every < 1 {
		return fmt.Errorf("need gm > 0, 0 < r1 < r2, steps >= 1000 and every >= 1")
	}
	p := NewPlan(*gm, *r1, *r2)
	f := p.Fly(*steps, *every)
	sum := Summary{GM: p.GM, R1: p.R1, R2: p.R2, V1: p.V1, V2: p.V2, A: p.A, VP: p.VP, VA: p.VA, DV1: p.DV1,
		DV2: p.DV2, T: p.T, Steps: *steps, SimT: f.TA, SimRA: f.RA, SimVA: f.VA, SimDV2: f.DV2, Energy: f.MaxEnergy,
		Round: (f.RMax - f.RMin) / f.RA}

	var b strings.Builder
	fmt.Fprintf(&b, "# hohmann -gm %g -r1 %g -r2 %g -steps %d -every %d (phase 1 the first orbit, 2 the transfer, "+
		"3 the last orbit; t in s from the start of the phase, x and y in km)\n", *gm, *r1, *r2, *steps, *every)
	b.WriteString("phase,t,x,y\n")
	for _, q := range f.Path {
		fmt.Fprintf(&b, "%d,%.3f,%.4f,%.4f\n", q.Phase, q.T, q.R.X/1e3, q.R.Y/1e3)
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
	_, err = fmt.Fprintf(w, "dv1 %.4f km/s, dv2 %.4f km/s (integration %.4f), transfer %.1f s (integration %.1f), "+
		"apogee %.4f km (want %.4f), energy to %.2e\n", p.DV1/1e3, p.DV2/1e3, f.DV2/1e3, p.T, f.TA, f.RA/1e3,
		p.R2/1e3, f.MaxEnergy)
	return err
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
