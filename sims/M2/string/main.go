// Command string solves the wave equation on a uniform string by the leapfrog finite-difference scheme, with fixed
// and free ends, and writes the data for M2, Chapters 6 and 8:
//
//	go run ./M2/string -out M2/string/out
//
// The string has the length L = 1 and the wave speed c = 1 (tension T = 1, mass per length mu = 1), on a grid of
// 200 cells. The program checks d'Alembert's solution, the energy of the scheme, the blow-up when the Courant number
// r = c k/h is larger than 1, the reflections at a fixed and at a free end, and the motion of a plucked string
// against its Fourier series. It writes pulse.csv, converge.csv, courant.csv, ends.csv, pluck.csv,
// pluck_modes.csv, modes.csv and summary.json.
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
	N           int       `json:"cells"`
	Width       float64   `json:"pulse_width"`
	PulseR      []float64 `json:"pulse_courant"`
	PulseErr    []float64 `json:"pulse_max_error"` // at t = 0.3 against d'Alembert, for each r of PulseR
	ConvN       []int     `json:"converge_cells"`
	ConvErr     []float64 `json:"converge_error"` // r = 0.5
	ConvOrder   float64   `json:"converge_order"`
	CourantR    []float64 `json:"courant"`
	EnergyDrift []float64 `json:"energy_drift"`  // the largest relative change of the energy in 400 steps
	MaxY        []float64 `json:"max_abs_y_end"` // after 400 steps
	GrowthMeas  float64   `json:"growth_measured"`
	GrowthExact float64   `json:"growth_exact"` // of the highest mode, at the largest r
	EndsErr     float64   `json:"ends_max_error"`
	FreeEndPeak float64   `json:"free_end_peak"` // the largest y at the free end
	FixedReturn float64   `json:"return_height"` // y at the start point after 2L/c
	KinOverPot  float64   `json:"kin_over_pot"`  // for the travelling pulse before it reaches an end
	EndsEnergy  float64   `json:"ends_energy_drift"`
	PluckAt     float64   `json:"pluck_at"`
	PluckErr    float64   `json:"pluck_max_error"`        // against d'Alembert, in units of the height
	SeriesErr   float64   `json:"pluck_series_max_error"` // against the series with Terms terms
	Terms       int       `json:"series_terms"`
	ModeP       []float64 `json:"mode_pluck_points"`
	Fund        []float64 `json:"fundamental_fraction"` // the energy fraction of mode 1 for each pluck point
	FundExact   []float64 `json:"fundamental_fraction_exact"`
	ModeErr     float64   `json:"mode_fraction_max_error"`
	DispN       int       `json:"dispersion_cells"`
	DispHalf    []float64 `json:"dispersion_half"` // period of mode N/2 over 2L/(n c), for r = 1, 0.9, 0.5
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "string:", err)
		os.Exit(1)
	}
}

func parseList(s string) ([]float64, error) {
	var out []float64
	for _, f := range strings.Split(s, ",") {
		v, err := strconv.ParseFloat(strings.TrimSpace(f), 64)
		if err != nil || v <= 0 {
			return nil, fmt.Errorf("bad value %q", f)
		}
		out = append(out, v)
	}
	return out, nil
}

// steps returns the whole number of steps of k that make the time t, or an error.
func steps(t, k float64) (int, error) {
	n := math.Round(t / k)
	if math.Abs(n*k-t) > 1e-9*t {
		return 0, fmt.Errorf("the time %g is not a whole number of steps of %g", t, k)
	}
	return int(n), nil
}

// run parses the flags in args, computes, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("string", flag.ContinueOnError)
	n := fs.Int("n", 200, "the cells of the string")
	width := fs.Float64("width", 0.04, "the width of the Gaussian pulse, in units of L")
	rs := fs.String("r", "1,0.8,0.5", "the Courant numbers of the pulse")
	cr := fs.String("courant", "0.5,1,1.02", "the Courant numbers of the energy run")
	pluck := fs.Float64("pluck", 0.2, "the pluck point, in units of L")
	points := fs.String("points", "0.5,0.25,0.2", "the pluck points of the mode energies, in units of L")
	terms := fs.Int("terms", 200, "the terms of the Fourier series of the pluck")
	dn := fs.Int("disp-n", 20, "the cells of the string for the periods of the modes")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	pr, err := parseList(*rs)
	if err != nil {
		return err
	}
	crs, err := parseList(*cr)
	if err != nil {
		return err
	}
	pts, err := parseList(*points)
	if err != nil {
		return err
	}
	if *n < 40 || *n%20 != 0 || *width <= 0 || *width > 0.1 || *pluck <= 0 || *pluck >= 1 || *terms < 1 || *dn < 4 {
		return fmt.Errorf("need cells >= 40 and a multiple of 20, 0 < width <= 0.1, 0 < pluck < 1, terms >= 1 and " +
			"disp-n >= 4")
	}
	for _, p := range append([]float64{*pluck}, pts...) {
		if p >= 1 || math.Abs(p*float64(*n)-math.Round(p*float64(*n))) > 1e-9 {
			return fmt.Errorf("the pluck point %g is not a node of the grid", p)
		}
	}
	const L, c = 1.0, 1.0
	sum := Summary{N: *n, Width: *width, PulseR: pr, CourantR: crs, PluckAt: *pluck, Terms: *terms, ModeP: pts,
		DispN: *dn}
	head := fmt.Sprintf("# string -n %d -width %g -r %s -courant %s -pluck %g -points %s -terms %d -disp-n %d\n",
		*n, *width, *rs, *cr, *pluck, *points, *terms, *dn)
	pulse := Gauss(0.5, *width)

	// d'Alembert: the pulse at rest at the middle splits into two halves; compare at t = 0.3.
	ys := make([][]float64, len(pr))
	var ex []float64
	for i, r := range pr {
		s := String{N: *n, L: L, C: c, R: r}
		m, err := steps(0.3, s.K())
		if err != nil {
			return err
		}
		y, e := dalembert(s, pulse, m)
		g := Extend(pulse, L, Fixed, Fixed)
		ys[i], ex = y, s.Sample(func(x float64) float64 { return (g(x-0.3) + g(x+0.3)) / 2 })
		sum.PulseErr = append(sum.PulseErr, e)
	}
	var b strings.Builder
	b.WriteString(head + "x,exact")
	for _, r := range pr {
		fmt.Fprintf(&b, ",y_r%g", r)
	}
	b.WriteString("\n")
	for j := 0; j <= *n; j++ {
		fmt.Fprintf(&b, "%g,%.9g", float64(j)/float64(*n), ex[j])
		for i := range pr {
			fmt.Fprintf(&b, ",%.9g", ys[i][j])
		}
		b.WriteString("\n")
	}
	if err := write(*out, "pulse.csv", b.String()); err != nil {
		return err
	}

	// The error at r = 0.5 against the cells.
	b.Reset()
	b.WriteString(head + "cells,h,max_error\n")
	for _, nc := range []int{50, 100, 200, 400, 800} {
		s := String{N: nc, L: L, C: c, R: 0.5}
		_, e := dalembert(s, pulse, int(math.Round(0.3/s.K())))
		sum.ConvN, sum.ConvErr = append(sum.ConvN, nc), append(sum.ConvErr, e)
		fmt.Fprintf(&b, "%d,%g,%.6e\n", nc, s.H(), e)
	}
	k := len(sum.ConvErr)
	sum.ConvOrder = math.Log2(sum.ConvErr[k-2] / sum.ConvErr[k-1])
	if err := write(*out, "converge.csv", b.String()); err != nil {
		return err
	}

	// The energy and the largest |y| for 400 steps at each Courant number.
	b.Reset()
	b.WriteString(head + "courant,step,t,max_abs_y,energy\n")
	for _, r := range crs {
		s := String{N: *n, L: L, C: c, R: r}
		y0 := s.Sample(pulse)
		y1 := s.Start(y0, make([]float64, len(y0)))
		k0, p0 := s.Energy(y0, y1)
		e0 := k0 + p0
		drift := 0.0
		var amps []float64
		prev, cur := y0, y1
		for st := 1; st <= 400; st++ {
			kk, pp := s.Energy(prev, cur)
			drift = math.Max(drift, math.Abs((kk+pp)/e0-1))
			amps = append(amps, maxAbs(cur))
			if st%2 == 0 {
				fmt.Fprintf(&b, "%g,%d,%.6g,%.6e,%.9e\n", r, st, float64(st)*s.K(), maxAbs(cur), kk+pp)
			}
			prev, cur = cur, s.Step(prev, cur)
		}
		sum.EnergyDrift, sum.MaxY = append(sum.EnergyDrift, drift), append(sum.MaxY, amps[len(amps)-1])
		if r > 1 {
			// the growth per step over the last 20 steps (two steps at a time, as the highest mode turns sign)
			a := len(amps)
			sum.GrowthMeas = math.Pow(amps[a-1]/amps[a-21], 1.0/20)
			sum.GrowthExact = s.Growth(*n - 1)
		}
	}
	if err := write(*out, "courant.csv", b.String()); err != nil {
		return err
	}

	// A pulse that moves to the right from x = 0.3, with the left end fixed and the right end free, at r = 1.
	s := String{N: *n, L: L, C: c, R: 1, Left: Fixed, Right: Free}
	exact := Travel(Gauss(0.3, *width), L, c, Fixed, Free)
	times := []float64{0, 0.3, 0.6, 0.7, 0.8, 1.2, 1.7, 2.0}
	prev := s.Sample(func(x float64) float64 { return exact(x, 0) })
	cur := s.Sample(func(x float64) float64 { return exact(x, s.K()) })
	snaps := map[int][]float64{0: prev}
	last, err := steps(times[len(times)-1], s.K())
	if err != nil {
		return err
	}
	k0, p0 := s.Energy(prev, cur)
	sum.KinOverPot = k0 / p0
	for st := 1; st <= last; st++ {
		snaps[st] = cur
		kk, pp := s.Energy(prev, cur)
		sum.EndsEnergy = math.Max(sum.EndsEnergy, math.Abs((kk+pp)/(k0+p0)-1))
		sum.FreeEndPeak = math.Max(sum.FreeEndPeak, cur[*n])
		for j := 0; j <= *n; j++ {
			sum.EndsErr = math.Max(sum.EndsErr, math.Abs(cur[j]-exact(s.X(j), float64(st)*s.K())))
		}
		prev, cur = cur, s.Step(prev, cur)
	}
	sum.FixedReturn = snaps[last][int(math.Round(0.3*float64(*n)))]
	b.Reset()
	b.WriteString(head + "x")
	for _, t := range times {
		fmt.Fprintf(&b, ",y_t%g,exact_t%g", t, t)
	}
	b.WriteString("\n")
	for j := 0; j <= *n; j++ {
		fmt.Fprintf(&b, "%g", s.X(j))
		for _, t := range times {
			st := int(math.Round(t / s.K()))
			fmt.Fprintf(&b, ",%.9g,%.9g", snaps[st][j], exact(s.X(j), t))
		}
		b.WriteString("\n")
	}
	if err := write(*out, "ends.csv", b.String()); err != nil {
		return err
	}

	// The plucked string at r = 1 over one period 2L/c, against d'Alembert and the Fourier series.
	s = String{N: *n, L: L, C: c, R: 1}
	const a = 1.0
	f := Pluck(a, *pluck, L)
	pext := Extend(f, L, Fixed, Fixed)
	series := func(x, t float64) float64 {
		v := 0.0
		for m := 1; m <= *terms; m++ {
			km := float64(m) * math.Pi / L
			v += PluckCoef(m, a, *pluck, L) * math.Sin(km*x) * math.Cos(km*c*t)
		}
		return v
	}
	y0 := s.Sample(f)
	y1 := s.Start(y0, make([]float64, len(y0)))
	period, _ := steps(2*L/c, s.K())
	b.Reset()
	b.WriteString(head + "t,x,y,exact,series\n")
	prev, cur = y0, y1
	for st := 0; st <= period; st++ {
		y := prev
		t := float64(st) * s.K()
		for j := 0; j <= *n; j++ {
			ex := (pext(s.X(j)-c*t) + pext(s.X(j)+c*t)) / 2
			sum.PluckErr = math.Max(sum.PluckErr, math.Abs(y[j]-ex))
		}
		if st%(period/8) == 0 {
			for j := 0; j <= *n; j++ {
				x := s.X(j)
				ex := (pext(x-c*t) + pext(x+c*t)) / 2
				sr := series(x, t)
				sum.SeriesErr = math.Max(sum.SeriesErr, math.Abs(sr-ex))
				fmt.Fprintf(&b, "%.6g,%g,%.9g,%.9g,%.9g\n", t, x, y[j], ex, sr)
			}
		}
		prev, cur = cur, s.Step(prev, cur)
	}
	if err := write(*out, "pluck.csv", b.String()); err != nil {
		return err
	}

	// The energy in each mode for the pluck points.
	b.Reset()
	b.WriteString(head + "pluck_at,mode,fraction,fraction_exact\n")
	for _, p := range pts {
		y0 := s.Sample(Pluck(a, p, L))
		e0 := s.StaticEnergy(y0)
		for m := 1; m <= 12; m++ {
			fr := s.ModeEnergy(y0, m) / e0
			sn := math.Sin(float64(m) * math.Pi * p)
			fe := 2 * sn * sn / (math.Pi * math.Pi * float64(m*m) * p * (1 - p))
			sum.ModeErr = math.Max(sum.ModeErr, math.Abs(fr-fe))
			if m == 1 {
				sum.Fund, sum.FundExact = append(sum.Fund, fr), append(sum.FundExact, fe)
			}
			fmt.Fprintf(&b, "%g,%d,%.9f,%.9f\n", p, m, fr, fe)
		}
	}
	if err := write(*out, "pluck_modes.csv", b.String()); err != nil {
		return err
	}

	// The periods of the modes of the scheme with dn cells.
	b.Reset()
	b.WriteString(head + "mode,period_exact,period_r1,period_r0.9,period_r0.5\n")
	for m := 1; m < *dn; m++ {
		pe := 2 * L / (float64(m) * c)
		fmt.Fprintf(&b, "%d,%.9g", m, pe)
		for _, r := range []float64{1, 0.9, 0.5} {
			sd := String{N: *dn, L: L, C: c, R: r}
			p := 2 * math.Pi / sd.ModeOmega(m)
			fmt.Fprintf(&b, ",%.9g", p)
			if m == *dn/2 {
				sum.DispHalf = append(sum.DispHalf, p/pe)
			}
		}
		b.WriteString("\n")
	}
	if err := write(*out, "modes.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	for i, r := range pr {
		fmt.Fprintf(w, "pulse r = %g: error %.3e at t = 0.3\n", r, sum.PulseErr[i])
	}
	fmt.Fprintf(w, "converge r = 0.5: %v, order %.3f\n", sum.ConvErr, sum.ConvOrder)
	for i, r := range crs {
		fmt.Fprintf(w, "courant %g: energy drift %.3e, max |y| after 400 steps %.4g\n", r, sum.EnergyDrift[i],
			sum.MaxY[i])
	}
	fmt.Fprintf(w, "growth per step %.6f, highest mode %.6f\n", sum.GrowthMeas, sum.GrowthExact)
	fmt.Fprintf(w, "ends: error %.3e, free end peak %.6f, return height %.6f, kin/pot %.6f, energy drift %.3e\n",
		sum.EndsErr, sum.FreeEndPeak, sum.FixedReturn, sum.KinOverPot, sum.EndsEnergy)
	fmt.Fprintf(w, "pluck at %g: error %.3e, series of %d terms %.3e\n", sum.PluckAt, sum.PluckErr, sum.Terms,
		sum.SeriesErr)
	for i, p := range pts {
		fmt.Fprintf(w, "pluck at %g: fundamental %.6f (exact %.6f)\n", p, sum.Fund[i], sum.FundExact[i])
	}
	fmt.Fprintf(w, "mode fractions error %.3e; period of mode %d over 2L/(n c): %v\n", sum.ModeErr, *dn/2,
		sum.DispHalf)
	return nil
}

// dalembert runs the pulse f at rest for m steps and returns the last level and its largest difference from
// (F(x - c t) + F(x + c t))/2, with F the shape f continued past the ends.
func dalembert(s String, f func(float64) float64, m int) ([]float64, float64) {
	y0 := s.Sample(f)
	prev, cur := y0, s.Start(y0, make([]float64, len(y0)))
	if m == 0 {
		cur = prev
	}
	for st := 1; st < m; st++ {
		prev, cur = cur, s.Step(prev, cur)
	}
	t := float64(m) * s.K()
	g := Extend(f, s.L, s.Left, s.Right)
	e := 0.0
	for j := range cur {
		x := s.X(j)
		e = math.Max(e, math.Abs(cur[j]-(g(x-s.C*t)+g(x+s.C*t))/2))
	}
	return cur, e
}

func maxAbs(y []float64) float64 {
	m := 0.0
	for _, v := range y {
		m = math.Max(m, math.Abs(v))
	}
	return m
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
