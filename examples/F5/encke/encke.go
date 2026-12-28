// Command encke follows comet 2P/Encke for ten years and compares it with the
// positions of JPL Horizons, for the data lab of F5 Chapter 6.
//
//	go run ./F5/encke -planets jupiter,saturn
//	go run ./F5/encke -planets all -jets -gr -tol 1e-13
//	go run ./F5/encke -planets all -jets -gr -h 0.5
package main

import (
	"flag"
	"fmt"
	"io"
	"log"
	"math"
	"os"
	"strings"

	"github.com/tamnd/physics3-handbook/examples/F5/rk4"
)

var planets = []string{"mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"}

// region model
// model builds the model from the flags: the Sun, the planets named in the
// comma list (or all eight), and the two small forces.
func model(list string, jets, gr bool) (rk4.Model, error) {
	m := rk4.Model{Bodies: []string{"sun"}, Jets: jets, Relativity: gr}
	if list == "all" {
		m.Bodies = append(m.Bodies, planets...)
		return m, nil
	}
	for _, p := range strings.Split(list, ",") {
		if p == "" {
			continue
		}
		if _, ok := rk4.GM[p]; !ok || p == "sun" {
			return m, fmt.Errorf("unknown planet %q", p)
		}
		m.Bodies = append(m.Bodies, p)
	}
	return m, nil
}

// endregion

// region report
// report prints the distance from the Sun and the error of the position at
// the start of each year, then the work done.
func report(w io.Writer, data map[string][]rk4.Vector, m rk4.Model, h, tol float64) {
	tr := rk4.Run(data, m, h, tol)
	fmt.Fprintln(w, "year  r (au)  error (km)")
	for i := 0; i <= 10; i++ {
		k := min(int(math.Round(float64(i)*365.25/10)), len(tr.JD)-1)
		fmt.Fprintf(w, "%4.1f  %6.3f  %10.0f\n", (tr.JD[k]-tr.JD[0])/365.25, tr.R[k], tr.Err[k])
	}
	fmt.Fprintf(w, "%d steps, %d lost, error after ten years %.0f km\n", tr.Steps, tr.Lost, tr.Err[len(tr.Err)-1])
}

// endregion

// region main
func main() {
	list := flag.String("planets", "", "the planets to include, as a comma list, or all")
	jets := flag.Bool("jets", false, "include the push of the gas jets")
	gr := flag.Bool("gr", false, "include the relativistic term of the Sun")
	tol := flag.Float64("tol", 1e-12, "the tolerance of each adaptive step")
	h := flag.Float64("h", 0, "a fixed step in days, in place of the adaptive step")
	path := flag.String("data", "../data/F5/horizons-encke/extract/vectors.csv", "the file of Horizons vectors")
	flag.Parse()
	m, err := model(*list, *jets, *gr)
	if err != nil {
		log.Fatal(err)
	}
	data, err := rk4.ReadVectors(*path)
	if err != nil {
		log.Fatal(err)
	}
	report(os.Stdout, data, m, *h, *tol)
}

// endregion
