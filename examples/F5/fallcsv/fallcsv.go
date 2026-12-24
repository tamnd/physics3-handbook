// Command fallcsv writes the Euler path of a dropped ball as CSV, for F5 Chapter 1, section 3.
//
//	go run ./F5/fallcsv -h 20 -dt 0.1 > fall.csv
package main

import (
	"flag"
	"fmt"
	"io"
	"log"
	"os"

	"github.com/tamnd/physics3-handbook/examples/F5/fall"
)

// region write
func write(w io.Writer, h, g, dt float64) error {
	path, err := fall.Path(h, g, dt)
	if err != nil {
		return err
	}
	fmt.Fprintln(w, "t_s,y_m,v_m_per_s")
	for _, s := range path {
		fmt.Fprintf(w, "%.4f,%.6f,%.6f\n", s.T, s.Y, s.V)
	}
	return nil
}

// endregion

// region main
func main() {
	h := flag.Float64("h", 20, "the height of the drop in m")
	dt := flag.Float64("dt", 0.1, "the time step in s")
	g := flag.Float64("g", 9.80665, "the acceleration of free fall in m/s²")
	flag.Parse()
	if err := write(os.Stdout, *h, *g, *dt); err != nil {
		log.Fatal(err)
	}
}

// endregion
