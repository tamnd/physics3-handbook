// Command gasbox lets hard discs fly about in a box, measures the pressure on the walls and the speeds, and writes the
// data for T1, Chapters 2 and 14:
//
//	go run ./T1/gasbox -out T1/gasbox/out
//
// It writes pressure.csv (the pressure against the part of the area that the discs cover), speeds.csv (the histogram of
// the speeds with the law), spread.csv (how fast the speeds come to the law), box.csv (one picture of the box) and
// summary.json.
package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/T1/gasbox/model"
)

// Point is the pressure of one box in summary.json.
type Point struct {
	Phi       float64 `json:"phi"` // the part of the area that the discs cover
	Z         float64 `json:"z"`   // p A/(N k T)
	U         float64 `json:"u"`   // the standard uncertainty, from the spread of ten parts of the run
	Henderson float64 `json:"henderson"`
	Hits      int     `json:"wall_hits"`
	Pairs     int     `json:"pair_hits"`
}

// Summary is the content of summary.json.
type Summary struct {
	N        int     `json:"n"`
	Time     float64 `json:"time"`
	Seed     uint64  `json:"seed"`
	Pressure []Point `json:"pressure"`
	Speeds   int     `json:"speeds"`
	Chi2     float64 `json:"chi2"` // of the speeds in 20 bins, 19 degrees of freedom
	Spread   float64 `json:"spread"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "gasbox:", err)
		os.Exit(1)
	}
}

// settle is the time that a gas gets to forget its lattice.
const settle = 2

// press measures the pressure of one box in ten parts of the time.
func press(n int, phi, time float64, seed uint64) (Point, error) {
	b, err := model.New(n, phi, seed)
	if err != nil {
		return Point{}, err
	}
	if err := b.Run(settle, 1<<40); err != nil {
		return Point{}, err
	}
	const parts = 10
	var a, q float64
	pt := Point{Phi: b.Fraction()}
	for range parts {
		from := b.Reset()
		if err := b.Run(time/parts, 1<<40); err != nil {
			return Point{}, err
		}
		z := b.Z(from)
		a, q = a+z, q+z*z
		pt.Hits, pt.Pairs = pt.Hits+b.Hits, pt.Pairs+b.Pairs
	}
	pt.Z = a / parts
	pt.U = math.Sqrt(math.Max(q/parts-pt.Z*pt.Z, 0) / (parts - 1))
	pt.Henderson = model.Henderson(pt.Phi)
	return pt, nil
}

// run parses the flags in args, runs the boxes, prints the results to w and writes the files.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("gasbox", flag.ContinueOnError)
	n := fs.Int("n", 400, "the number of discs")
	time := fs.Float64("time", 60, "the time of each run; a disc with the root mean square speed takes 0.7 for the side of the box")
	seed := fs.Uint64("seed", 7, "the seed of the directions at the start")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints the results")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *n < 10 || *n > 5000 || !(*time >= 1 && *time <= 1e4) {
		return errors.New("need 10 to 5000 discs and a time from 1 to 10000")
	}
	head := fmt.Sprintf("# gasbox -n %d -time %g -seed %d\n", *n, *time, *seed)
	sum := Summary{N: *n, Time: *time, Seed: *seed}
	var pr strings.Builder
	pr.WriteString(head + "phi,z,u,henderson\n")
	for _, phi := range []float64{0.0025, 0.01, 0.02, 0.05, 0.1, 0.15, 0.2} {
		p, err := press(*n, phi, *time, *seed)
		if err != nil {
			return err
		}
		sum.Pressure = append(sum.Pressure, p)
		fmt.Fprintf(w, "covered %.4f of the area: pA/(NkT) = %.4f +- %.4f, Henderson %.4f\n", p.Phi, p.Z, p.U, p.Henderson)
		fmt.Fprintf(&pr, "%.6f,%.5f,%.5f,%.5f\n", p.Phi, p.Z, p.U, p.Henderson)
	}

	// the speeds: all equal at the start, then the spread <v^4>/<v^2>^2 goes from 1 to 2
	b, err := model.New(*n, 0.02, *seed)
	if err != nil {
		return err
	}
	var sp strings.Builder
	sp.WriteString(head + "t,spread,pair_hits_per_disc\n")
	for i := 0; i <= 40; i++ {
		if i > 0 {
			if err := b.Run(0.05, 1<<40); err != nil {
				return err
			}
		}
		fmt.Fprintf(&sp, "%.2f,%.4f,%.3f\n", b.Time, model.Spread(b.Speeds()), 2*float64(b.Pairs)/float64(*n))
	}
	var box strings.Builder
	box.WriteString(head + "x,y,vx,vy,rad\n")
	for i := range b.X {
		fmt.Fprintf(&box, "%.5f,%.5f,%.5f,%.5f,%.5f\n", b.X[i], b.Y[i], b.VX[i], b.VY[i], b.Rad)
	}
	var all []float64
	for range 50 {
		if err := b.Run(0.5, 1<<40); err != nil {
			return err
		}
		all = append(all, b.Speeds()...)
	}
	sum.Speeds, sum.Chi2, sum.Spread = len(all), model.ChiSquare(all, b.Energy(), 20), model.Spread(all)
	fmt.Fprintf(w, "%d speeds: chi^2 = %.1f for 19 degrees of freedom, <v^4>/<v^2>^2 = %.3f\n", sum.Speeds, sum.Chi2, sum.Spread)
	if *out == "" {
		return nil
	}

	const width, bins = 0.2, 25
	var count [bins]int
	for _, v := range all {
		if k := int(v / width); k < bins {
			count[k]++
		}
	}
	var hs strings.Builder
	hs.WriteString(head + "v,count,density,law\n")
	for k, c := range count {
		v := (float64(k) + 0.5) * width
		fmt.Fprintf(&hs, "%.1f,%d,%.5f,%.5f\n", v, c, float64(c)/(width*float64(len(all))), model.Density(v, b.Energy()))
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	for _, f := range [][2]string{{"pressure.csv", pr.String()}, {"speeds.csv", hs.String()}, {"spread.csv", sp.String()},
		{"box.csv", box.String()}, {"summary.json", string(js) + "\n"}} {
		if err := write(*out, f[0], f[1]); err != nil {
			return err
		}
	}
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
