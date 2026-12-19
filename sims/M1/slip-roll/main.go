// Command slip-roll moves a solid sphere down a slope, first slipping and then rolling, and writes the data for the
// figure m1-08-slip-then-roll of M1, Chapter 8:
//
//	go run ./M1/slip-roll -out M1/slip-roll/out
//
// It writes motion.csv (the speed, the spin, the distances and the energies against the time) and summary.json (the
// parameters, the end of the slip from the run and from the formulas, and the energy lost).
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

// Summary is the content of summary.json. SI units.
type Summary struct {
	M      float64 `json:"m"`
	R      float64 `json:"r"`
	Theta  float64 `json:"theta_deg"`
	Mu     float64 `json:"mu_k"`
	G      float64 `json:"g"`
	V0     float64 `json:"v0"`
	TStar  float64 `json:"t_star"`      // the end of the slip, from the run
	VStar  float64 `json:"v_star"`      // the speed there
	XStar  float64 `json:"x_star"`      // the distance of the centre down the slope there
	Slide  float64 `json:"slide"`       // the distance that the contact point slid
	Loss   float64 `json:"loss"`        // the energy lost to friction, mu_k m g cos(theta) times the slide
	ETStar float64 `json:"exact_t"`     // t* = v0 / (g (3.5 mu_k cos(theta) - sin(theta)))
	EVStar float64 `json:"exact_v"`     // v* = v0 + g (sin(theta) - mu_k cos(theta)) t*
	EXStar float64 `json:"exact_x"`     // x* = v0 t* + g (sin(theta) - mu_k cos(theta)) t*^2 / 2
	ESlide float64 `json:"exact_slide"` // v0 t* / 2
	MuRoll float64 `json:"mu_roll"`     // (2/7) tan(theta): the least mu_s for rolling
	ARoll  float64 `json:"a_roll"`      // (5/7) g sin(theta)
	MaxGap float64 `json:"max_energy"`  // the largest |E(t) - E(0) + loss(t)|, J
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "slip-roll:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, moves the ball, writes the files and prints one line of result to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("slip-roll", flag.ContinueOnError)
	m := fs.Float64("m", 7, "the mass, kg")
	r := fs.Float64("r", 0.11, "the radius, m")
	theta := fs.Float64("theta", 10, "the angle of the slope, degrees")
	mu := fs.Float64("mu", 0.10, "the coefficient of kinetic friction")
	g := fs.Float64("g", 9.81, "the acceleration of free fall, m/s^2")
	v0 := fs.Float64("v0", 3, "the speed at the start, down the slope, m/s")
	tend := fs.Float64("tend", 3, "the end of the run, s")
	h := fs.Float64("h", 0.001, "the step, s")
	every := fs.Int("every", 10, "keep one row in this many steps")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	th := *theta * math.Pi / 180
	if *m <= 0 || *r <= 0 || *theta < 0 || *theta >= 90 || *g <= 0 || *v0 <= 0 || *h <= 0 || *tend <= *h || *every < 1 {
		return fmt.Errorf("need m, r, g, v0, h > 0, 0 <= theta < 90, tend > h and every >= 1")
	}
	if *mu <= 2.0/7*math.Tan(th) {
		return fmt.Errorf("mu_k = %g is not more than (2/7) tan(theta) = %.4f: the ball slips for ever", *mu,
			2.0/7*math.Tan(th))
	}
	b := Ball{M: *m, R: *r, Theta: th, Mu: *mu, G: *g}
	sum := Summary{M: *m, R: *r, Theta: *theta, Mu: *mu, G: *g, V0: *v0, MuRoll: 2.0 / 7 * math.Tan(th),
		ARoll: 5.0 / 7 * *g * math.Sin(th)}
	sum.ETStar, sum.EVStar, sum.EXStar, sum.ESlide = b.Exact(*v0)

	var out1 strings.Builder
	fmt.Fprintf(&out1, "# slip-roll -m %g -r %g -theta %g -mu %g -g %g -v0 %g -tend %g -h %g -every %d (SI units; "+
		"wr is omega R; energies in J, u from the start)\n", *m, *r, *theta, *mu, *g, *v0, *tend, *h, *every)
	out1.WriteString("t,x,v,wr,slide,kt,kr,u,loss\n")
	s := State{V: *v0}
	e0 := 0.5 * *m * *v0 * *v0
	row := func(s State) {
		kt, kr, u := b.Energy(s)
		loss := b.Loss(s)
		sum.MaxGap = math.Max(sum.MaxGap, math.Abs(kt+kr+u-e0+loss))
		fmt.Fprintf(&out1, "%.4f,%.6f,%.6f,%.6f,%.6f,%.5f,%.5f,%.5f,%.5f\n", s.T, s.X, s.V, s.W**r, s.Slide, kt, kr,
			u, loss)
	}
	row(s)
	n := int(math.Round(*tend / *h))
	for i := 1; i <= n; i++ {
		if at, stop := b.Step(&s, *h); stop {
			sum.TStar, sum.VStar, sum.XStar, sum.Slide, sum.Loss = at.T, at.V, at.X, at.Slide, b.Loss(at)
		}
		if i%*every == 0 {
			row(s)
		}
	}
	if sum.TStar == 0 {
		return fmt.Errorf("the slip did not stop before tend = %g s", *tend)
	}
	if err := write(*out, "motion.csv", out1.String()); err != nil {
		return err
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	_, err = fmt.Fprintf(w, "the slip stops at t* = %.4f s (formula %.4f) with v* = %.4f m/s, after %.4f m; "+
		"the contact point slid %.4f m and friction took %.3f J\n", sum.TStar, sum.ETStar, sum.VStar, sum.XStar,
		sum.Slide, sum.Loss)
	return err
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
