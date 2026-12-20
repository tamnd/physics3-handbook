// Command series computes the partial sums of the Fourier sine series of a square wave, a plucked string and a
// struck string, and writes the data for M2, Chapter 8:
//
//	go run ./M2/series -out M2/series/out
//
// The string has the length 1 and fixed ends. The program shows the Gibbs overshoot of the square wave, which tends
// to 0.0895 of the jump and does not shrink with more terms, the convergence of the series, Parseval's identity,
// and the harmonics of a pluck and a strike. It writes square.csv, gibbs.csv, converge.csv, pluck.csv, spectrum.csv
// and summary.json.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

// Summary is the content of summary.json.
type Summary struct {
	GibbsLimit   float64   `json:"gibbs_limit"` // (2 Si(pi)/pi - 1)/2
	GibbsN       []int     `json:"gibbs_harmonics"`
	GibbsX       []float64 `json:"gibbs_peak_x"`
	Overshoot    []float64 `json:"gibbs_overshoot"` // as a fraction of the jump 2
	SquareRMS    []float64 `json:"square_rms_error"`
	ConvN        []int     `json:"converge_harmonics"`
	SquareMax    []float64 `json:"square_max_error_away"` // for 0.1 <= x <= 0.9
	PluckMax     []float64 `json:"pluck_max_error"`
	SquareOrder  float64   `json:"square_rms_order"`
	AwayOrder    float64   `json:"square_away_order"`
	PluckOrder   float64   `json:"pluck_max_order"`
	ParsevalN    int       `json:"parseval_harmonics"`
	ParsevalSq   float64   `json:"parseval_square"` // sum of b_n^2, against 2
	ParsevalPl   float64   `json:"parseval_pluck"`  // against 2/3
	PluckAt      float64   `json:"pluck_at"`
	StrikeWidth  float64   `json:"strike_width"`
	PluckFund    float64   `json:"pluck_energy_mode1"`
	StrikeFund   float64   `json:"strike_energy_mode1"`
	PluckTop     float64   `json:"pluck_energy_above_mode10"`
	StrikeTop    float64   `json:"strike_energy_above_mode10"`
	MissingPluck []int     `json:"missing_harmonics_pluck"` // up to the harmonic 20
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "series:", err)
		os.Exit(1)
	}
}

func parseInts(s string) ([]int, error) {
	var out []int
	for _, f := range strings.Split(s, ",") {
		v, err := strconv.Atoi(strings.TrimSpace(f))
		if err != nil || v < 1 {
			return nil, fmt.Errorf("bad value %q", f)
		}
		out = append(out, v)
	}
	return out, nil
}

// run parses the flags in args, computes, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("series", flag.ContinueOnError)
	sq := fs.String("square", "1,3,9,49", "the highest harmonics of the partial sums of the square wave (odd)")
	pk := fs.String("pluck-terms", "1,2,3,5,10,50", "the highest harmonics of the partial sums of the pluck")
	p := fs.Float64("p", 0.2, "the pluck and strike point")
	hw := fs.Float64("hammer", 0.02, "the width of the hammer")
	points := fs.Int("points", 2000, "the intervals of the grid on 0 <= x <= 1")
	pn := fs.Int("parseval", 1000000, "the harmonics in the sums of Parseval's identity")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	sqN, err := parseInts(*sq)
	if err != nil {
		return err
	}
	pkN, err := parseInts(*pk)
	if err != nil {
		return err
	}
	for _, n := range sqN {
		if n%2 == 0 {
			return fmt.Errorf("the square wave has only odd harmonics; %d is even", n)
		}
	}
	if *p <= 0 || *p >= 1 || *hw <= 0 || *hw/2 >= math.Min(*p, 1-*p) || *points < 100 || *pn < 1000 {
		return fmt.Errorf("need 0 < p < 1, a hammer inside the string, points >= 100 and parseval >= 1000")
	}
	if math.Abs((*p)*float64(*points)-math.Round((*p)*float64(*points))) > 1e-9 {
		return fmt.Errorf("the point %g is not on the grid", *p)
	}
	head := fmt.Sprintf("# series -square %s -pluck-terms %s -p %g -hammer %g -points %d -parseval %d\n", *sq, *pk,
		*p, *hw, *points, *pn)
	M := *points
	xs := make([]float64, M+1)
	for i := range xs {
		xs[i] = float64(i) / float64(M)
	}
	sum := Summary{GibbsLimit: GibbsLimit(), PluckAt: *p, StrikeWidth: *hw, ParsevalN: *pn}

	// The partial sums of the square wave.
	var b strings.Builder
	b.WriteString(head + "x,square")
	for _, n := range sqN {
		fmt.Fprintf(&b, ",sum_to_%d", n)
	}
	b.WriteString("\n")
	for _, x := range xs {
		fmt.Fprintf(&b, "%g,%g", x, Square(x))
		for _, n := range sqN {
			fmt.Fprintf(&b, ",%.9g", Partial(SquareCoef, n, x))
		}
		b.WriteString("\n")
	}
	if err := write(*out, "square.csv", b.String()); err != nil {
		return err
	}

	// The first peak against the number of terms, and the rms error from Parseval's identity: the mean of
	// (f - S_n)^2 is half the sum of b_m^2 for m > n.
	b.Reset()
	b.WriteString(head + "harmonic,terms,peak_x,peak,overshoot_of_jump,rms_error\n")
	for _, n := range []int{1, 3, 5, 9, 19, 49, 99, 199, 499, 999} {
		x, y := GibbsPeak(n)
		ov := (y - 1) / 2
		rms := math.Sqrt((2 - SumSquares(SquareCoef, n)) / 2)
		sum.GibbsN, sum.GibbsX = append(sum.GibbsN, n), append(sum.GibbsX, x)
		sum.Overshoot, sum.SquareRMS = append(sum.Overshoot, ov), append(sum.SquareRMS, rms)
		fmt.Fprintf(&b, "%d,%d,%.9g,%.9f,%.9f,%.6e\n", n, (n+1)/2, x, y, ov, rms)
	}
	if err := write(*out, "gibbs.csv", b.String()); err != nil {
		return err
	}

	// The convergence: the square wave away from the jumps and the pluck everywhere.
	pc := PluckCoef(*p)
	pf := Pluck(*p)
	b.Reset()
	b.WriteString(head + "harmonic,square_max_error_away,pluck_max_error\n")
	for _, n := range []int{10, 20, 50, 100, 200, 500, 1000} {
		ea, ep := 0.0, 0.0
		for _, x := range xs {
			if x >= 0.1 && x <= 0.9 {
				ea = math.Max(ea, math.Abs(Partial(SquareCoef, n, x)-1))
			}
			ep = math.Max(ep, math.Abs(Partial(pc, n, x)-pf(x)))
		}
		sum.ConvN = append(sum.ConvN, n)
		sum.SquareMax, sum.PluckMax = append(sum.SquareMax, ea), append(sum.PluckMax, ep)
		fmt.Fprintf(&b, "%d,%.6e,%.6e\n", n, ea, ep)
	}
	k := len(sum.ConvN)
	r := math.Log(float64(sum.ConvN[k-1]) / float64(sum.ConvN[k-2]))
	sum.AwayOrder = math.Log(sum.SquareMax[k-2]/sum.SquareMax[k-1]) / r
	sum.PluckOrder = math.Log(sum.PluckMax[k-2]/sum.PluckMax[k-1]) / r
	g := len(sum.GibbsN)
	sum.SquareOrder = math.Log(sum.SquareRMS[g-2]/sum.SquareRMS[g-1]) /
		math.Log(float64(sum.GibbsN[g-1]+1)/float64(sum.GibbsN[g-2]+1))
	if err := write(*out, "converge.csv", b.String()); err != nil {
		return err
	}
	sum.ParsevalSq = SumSquares(SquareCoef, *pn)
	sum.ParsevalPl = SumSquares(pc, *pn)

	// The partial sums of the pluck.
	b.Reset()
	b.WriteString(head + "x,pluck")
	for _, n := range pkN {
		fmt.Fprintf(&b, ",sum_to_%d", n)
	}
	b.WriteString("\n")
	for _, x := range xs {
		fmt.Fprintf(&b, "%g,%.9g", x, pf(x))
		for _, n := range pkN {
			fmt.Fprintf(&b, ",%.9g", Partial(pc, n, x))
		}
		b.WriteString("\n")
	}
	if err := write(*out, "pluck.csv", b.String()); err != nil {
		return err
	}

	// The energy in each mode of a pluck and of a strike at p, with T = mu = 1. Mode n of the pluck has the energy
	// (n pi)^2 b_n^2/4 of the total 1/(2 p (1 - p)); mode n of the strike has c_n^2/4 of the total w/2.
	sc := StrikeCoef(*p, *hw)
	ep, es := 1/(2**p*(1-*p)), *hw/2
	b.Reset()
	b.WriteString(head + "mode,pluck_coef,pluck_energy,strike_coef,strike_energy\n")
	for n := 1; n <= 40; n++ {
		kn := float64(n) * math.Pi
		fp := kn * kn * pc(n) * pc(n) / 4 / ep
		fst := sc(n) * sc(n) / 4 / es
		if n == 1 {
			sum.PluckFund, sum.StrikeFund = fp, fst
		}
		if n <= 20 && math.Abs(pc(n)) < 1e-12 {
			sum.MissingPluck = append(sum.MissingPluck, n)
		}
		fmt.Fprintf(&b, "%d,%.9g,%.9f,%.9g,%.9f\n", n, pc(n), fp, sc(n), fst)
	}
	sum.PluckTop, sum.StrikeTop = 1, 1
	for n := 1; n <= 10; n++ {
		kn := float64(n) * math.Pi
		sum.PluckTop -= kn * kn * pc(n) * pc(n) / 4 / ep
		sum.StrikeTop -= sc(n) * sc(n) / 4 / es
	}
	if err := write(*out, "spectrum.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "gibbs limit %.7f\n", sum.GibbsLimit)
	for i, n := range sum.GibbsN {
		fmt.Fprintf(w, "harmonic %d: peak at x = %.6f, overshoot %.7f of the jump, rms error %.4e\n", n,
			sum.GibbsX[i], sum.Overshoot[i], sum.SquareRMS[i])
	}
	fmt.Fprintf(w, "converge: square away %v (order %.3f), pluck %v (order %.3f), square rms order %.3f\n",
		sum.SquareMax, sum.AwayOrder, sum.PluckMax, sum.PluckOrder, sum.SquareOrder)
	fmt.Fprintf(w, "parseval with %d harmonics: square %.9f (2), pluck %.12f (2/3)\n", *pn, sum.ParsevalSq,
		sum.ParsevalPl)
	fmt.Fprintf(w, "energy in mode 1: pluck %.6f, strike %.6f; above mode 10: pluck %.6f, strike %.6f; "+
		"missing harmonics of the pluck %v\n", sum.PluckFund, sum.StrikeFund, sum.PluckTop, sum.StrikeTop,
		sum.MissingPluck)
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
