// Command join sends waves along strings made of pieces with different masses per length, and writes the data for
// M2, Chapter 7:
//
//	go run ./M2/join -out M2/join/out
//
// A pulse meets the join of two strings, a fixed end, a free end and an end with a dashpot, and a long tone meets a
// layer between two strings. The program measures the reflected and the transmitted pulses, the energy of each, and
// the reflection from the layer, and compares them with the formulas of the impedances. It writes join.csv,
// ratios.csv, dashpot.csv, layer.csv and summary.json.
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
	Tension    float64 `json:"tension_N"`
	Mu1        float64 `json:"mu1_kg_per_m"`
	Mu2        float64 `json:"mu2_kg_per_m"`
	Z1         float64 `json:"z1_kg_per_s"`
	Z2         float64 `json:"z2_kg_per_s"`
	Step       float64 `json:"time_step_s"`
	R          float64 `json:"reflected"`
	T          float64 `json:"transmitted"`
	RExact     float64 `json:"reflected_exact"`
	TExact     float64 `json:"transmitted_exact"`
	ER         float64 `json:"energy_reflected"` // fractions of the energy of the pulse
	ET         float64 `json:"energy_transmitted"`
	ERExact    float64 `json:"energy_reflected_exact"`
	ETExact    float64 `json:"energy_transmitted_exact"`
	JoinErr    float64 `json:"join_max_error"` // against the exact motion, in units of the height
	RatioErr   float64 `json:"ratios_max_error"`
	FreeHeight float64 `json:"free_end_height"`
	DashErr    float64 `json:"dashpot_max_error"`
	Matched    float64 `json:"matched_reflection"` // the reflection from a dashpot with b = Z
	EnergyErr  float64 `json:"energy_max_error"`   // the largest relative change of the energy plus the dashpot losses
	Mu3        float64 `json:"mu3_kg_per_m"`
	MuLayer    float64 `json:"mu_layer_kg_per_m"`
	Period     float64 `json:"period_s"`
	Lambda2    float64 `json:"layer_wavelength_m"`
	Quarter    float64 `json:"quarter_wave_m"`
	NoLayer    float64 `json:"reflection_no_layer"`
	AtQuarter  float64 `json:"reflection_quarter_wave"`
	LayerErr   float64 `json:"layer_max_error"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "join:", err)
		os.Exit(1)
	}
}

func parseList(s string) ([]float64, error) {
	var out []float64
	for _, f := range strings.Split(s, ",") {
		v, err := strconv.ParseFloat(strings.TrimSpace(f), 64)
		if err != nil || v < 0 {
			return nil, fmt.Errorf("bad value %q", f)
		}
		out = append(out, v)
	}
	return out, nil
}

// pulseOut is the result of pulseRun.
type pulseOut struct {
	line    Line
	snaps   map[int][]float64
	a, b    []float64
	e0      float64
	lost    float64
	drift   float64
	maxEndY float64 // the largest y at node n
}

// pulseRun sends the pulse f from the middle of a piece of n cells (mass per length mu1) to its right end for n
// steps. The right end is a join to a second piece of n cells (mu2 > 0), or a free end (mu2 = 0) or a fixed end
// (mu2 < 0), and has the dashpot b. It returns the levels at the steps in snaps, the levels at the steps n + 1
// and n + 2, the energy at the start, the energy taken by the dashpots, and the largest relative change of the energy.
func pulseRun(T, k, mu1, mu2, b float64, n int, f func(float64) float64, snaps []int) pulseOut {
	pieces := []Piece{{mu1, n}}
	if mu2 > 0 {
		pieces = append(pieces, Piece{mu2, n})
	}
	l := NewLine(T, k, pieces)
	last := len(l.X) - 1
	l.Fixed[0] = true
	if mu2 < 0 {
		l.Fixed[n] = true
	}
	if mu2 > 0 {
		l.B[last] = l.Z[last-1] // nothing comes back from the far end
	}
	l.B[n] += b
	o := pulseOut{line: l, snaps: map[int][]float64{}}
	prev, cur := Start(len(l.X), f)
	for j, fx := range l.Fixed {
		if fx {
			prev[j], cur[j] = 0, 0
		}
	}
	kk, pp := l.Energy(prev, cur, 0, last)
	o.e0 = kk + pp
	want := map[int]bool{}
	for _, s := range snaps {
		want[s] = true
	}
	for st := 0; st <= n; st++ {
		if want[st] {
			o.snaps[st] = prev
		}
		o.maxEndY = math.Max(o.maxEndY, prev[n])
		next, lost := l.Step(prev, cur)
		o.lost += lost
		prev, cur = cur, next
		kk, pp := l.Energy(prev, cur, 0, last)
		o.drift = math.Max(o.drift, math.Abs((kk+pp+o.lost)/o.e0-1))
	}
	o.a, o.b = prev, cur // the levels n + 1 and n + 2; the pulses are far from the join and the ends
	return o
}

// run parses the flags in args, computes, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("join", flag.ContinueOnError)
	tension := fs.Float64("tension", 10, "the tension, N")
	mu1 := fs.Float64("mu1", 0.001, "the mass per length of the first string, kg/m")
	mu2 := fs.Float64("mu2", 0.004, "the mass per length of the second string, kg/m")
	length := fs.Float64("length", 2, "the length of the first string, m")
	n := fs.Int("n", 400, "the cells of each string")
	width := fs.Float64("width", 0.05, "the width of the Gaussian pulse, m")
	rs := fs.String("ratios", "0.1,0.2,0.5,1,2,5,10", "the values of Z2/Z1")
	bs := fs.String("b", "0,0.25,0.5,1,2,4,10", "the dashpots at the end, in units of Z1")
	mu3 := fs.Float64("mu3", 0.081, "the mass per length of the string behind the layer, kg/m")
	period := fs.Int("period", 40, "the period of the tone, in time steps (a multiple of 4)")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	ratios, err := parseList(*rs)
	if err != nil {
		return err
	}
	dash, err := parseList(*bs)
	if err != nil {
		return err
	}
	if *tension <= 0 || *mu1 <= 0 || *mu2 <= 0 || *mu3 <= 0 || *length <= 0 || *n < 40 || *n%4 != 0 ||
		*period < 8 || *period%4 != 0 {
		return fmt.Errorf("need a positive tension, masses and length, cells >= 40 and a multiple of 4, and a " +
			"period >= 8 and a multiple of 4")
	}
	h1 := *length / float64(*n)
	wc := *width / h1
	if wc < 2 || wc > float64(*n)/20 {
		return fmt.Errorf("the width %g m is %g cells; need 2 to n/20 cells", *width, wc)
	}
	for _, q := range ratios {
		if q == 0 {
			return fmt.Errorf("Z2/Z1 must be positive")
		}
	}
	T := *tension
	c1 := math.Sqrt(T / *mu1)
	k := h1 / c1
	z1, z2 := math.Sqrt(T**mu1), math.Sqrt(T**mu2)
	N := *n
	f := Gauss(float64(N/2), wc)
	sum := Summary{Tension: T, Mu1: *mu1, Mu2: *mu2, Z1: z1, Z2: z2, Step: k, RExact: Reflect(z1, z2),
		TExact: Transmit(z1, z2), Mu3: *mu3}
	sum.ERExact, sum.ETExact = sum.RExact*sum.RExact, z2/z1*sum.TExact*sum.TExact
	head := fmt.Sprintf("# join -tension %g -mu1 %g -mu2 %g -length %g -n %d -width %g -ratios %s -b %s -mu3 %g "+
		"-period %d\n", T, *mu1, *mu2, *length, N, *width, *rs, *bs, *mu3, *period)
	energy := func(o pulseOut) (er, et float64) {
		last := len(o.line.X) - 1
		k1, p1 := o.line.Energy(o.a, o.b, 0, N)
		er = (k1 + p1) / o.e0
		if last > N {
			k2, p2 := o.line.Energy(o.a, o.b, N, last)
			et = (k2 + p2) / o.e0
		}
		return er, et
	}

	// The join of the two strings, with snapshots.
	times := []int{0, N / 4, N / 2, 3 * N / 4, N}
	o := pulseRun(T, k, *mu1, *mu2, 0, N, f, times)
	exact := func(r, t float64, j, st int) float64 {
		x, s := float64(j), float64(st)
		if j <= N {
			return f(x-s) + r*f(float64(2*N)-x-s)
		}
		return t * f(x-s)
	}
	b := strings.Builder{}
	b.WriteString(head + "x_m")
	for _, st := range times {
		ms := float64(st) * k * 1000
		fmt.Fprintf(&b, ",y_t%gms,exact_t%gms", ms, ms)
	}
	b.WriteString("\n")
	for j := range o.line.X {
		fmt.Fprintf(&b, "%.6g", o.line.X[j]-o.line.X[N])
		for _, st := range times {
			y, e := o.snaps[st][j], exact(sum.RExact, sum.TExact, j, st)
			sum.JoinErr = math.Max(sum.JoinErr, math.Abs(y-e))
			fmt.Fprintf(&b, ",%.9g,%.9g", y, e)
		}
		b.WriteString("\n")
	}
	if err := write(*out, "join.csv", b.String()); err != nil {
		return err
	}
	last := o.snaps[N]
	sum.R, sum.T = last[N/2], last[N+N/2]
	sum.ER, sum.ET = energy(o)
	sum.EnergyErr = o.drift

	// R and T against Z2/Z1, with the free end (Z2 = 0) and the fixed end (Z2 infinite).
	b.Reset()
	b.WriteString(head + "z2_over_z1,reflected,reflected_exact,transmitted,transmitted_exact,energy_reflected," +
		"energy_transmitted,energy_sum\n")
	row := func(label string, o pulseOut, re, te float64) {
		last := o.snaps[N]
		r, t := last[N/2], 0.0
		if len(last) > N+1 {
			t = last[N+N/2]
		} else {
			t = o.maxEndY // the height at the end
		}
		er, et := energy(o)
		sum.RatioErr = math.Max(sum.RatioErr, math.Max(math.Abs(r-re), math.Abs(t-te)))
		sum.EnergyErr = math.Max(sum.EnergyErr, o.drift)
		fmt.Fprintf(&b, "%s,%.9f,%.9f,%.9f,%.9f,%.9f,%.9f,%.12f\n", label, r, re, t, te, er, et, er+et)
	}
	fr := pulseRun(T, k, *mu1, 0, 0, N, f, []int{N})
	row("0", fr, 1, 2)
	sum.FreeHeight = fr.maxEndY
	for _, q := range ratios {
		o := pulseRun(T, k, *mu1, *mu1*q*q, 0, N, f, []int{N})
		row(strconv.FormatFloat(q, 'g', -1, 64), o, Reflect(1, q), Transmit(1, q))
	}
	row("inf", pulseRun(T, k, *mu1, -1, 0, N, f, []int{N}), -1, 0)
	if err := write(*out, "ratios.csv", b.String()); err != nil {
		return err
	}

	// An end with a dashpot.
	b.Reset()
	b.WriteString(head + "b_over_z1,reflected,reflected_exact,energy_absorbed,energy_absorbed_exact\n")
	for _, d := range dash {
		o := pulseRun(T, k, *mu1, 0, d*z1, N, f, []int{N})
		r, re := o.snaps[N][N/2], Reflect(1, d)
		ab, abe := o.lost/o.e0, 1-re*re
		sum.DashErr = math.Max(sum.DashErr, math.Max(math.Abs(r-re), math.Abs(ab-abe)))
		sum.EnergyErr = math.Max(sum.EnergyErr, o.drift)
		if d == 1 {
			sum.Matched = r
		}
		fmt.Fprintf(&b, "%g,%.9f,%.9f,%.9f,%.9f\n", d, r, re, ab, abe)
	}
	if err := write(*out, "dashpot.csv", b.String()); err != nil {
		return err
	}

	// A tone meets a layer of impedance sqrt(Z1 Z3) between the first string and a string of mu3.
	P := *period
	z3 := math.Sqrt(T * *mu3)
	muL := math.Sqrt(*mu1 * *mu3)
	sum.MuLayer, sum.Period = muL, float64(P)*k
	sum.Lambda2 = math.Sqrt(T/muL) * sum.Period
	sum.Quarter = sum.Lambda2 / 4
	b.Reset()
	b.WriteString(head + "layer_cells,thickness_m,thickness_over_lambda,reflection,reflection_exact\n")
	for m := 0; m <= P/2; m++ {
		r, drift := layerRun(T, k, *mu1, muL, *mu3, P, m)
		re := Layer(z1, math.Sqrt(T*muL), z3, 2*math.Pi*float64(m)/float64(P))
		sum.LayerErr = math.Max(sum.LayerErr, math.Abs(r-re))
		sum.EnergyErr = math.Max(sum.EnergyErr, drift)
		if m == 0 {
			sum.NoLayer = r
		}
		if m == P/4 {
			sum.AtQuarter = r
		}
		d := float64(m) * math.Sqrt(T/muL) * k
		fmt.Fprintf(&b, "%d,%.6g,%.6g,%.9f,%.9f\n", m, d, d/sum.Lambda2, r, re)
	}
	if err := write(*out, "layer.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "Z1 %.4g, Z2 %.4g kg/s, step %.4g s\n", z1, z2, k)
	fmt.Fprintf(w, "join: R %.9f (exact %.9f), T %.9f (exact %.9f), error %.3e\n", sum.R, sum.RExact, sum.T,
		sum.TExact, sum.JoinErr)
	fmt.Fprintf(w, "energy: reflected %.9f (exact %.9f), transmitted %.9f (exact %.9f)\n", sum.ER, sum.ERExact,
		sum.ET, sum.ETExact)
	fmt.Fprintf(w, "ratios: error %.3e, free end height %.9f\n", sum.RatioErr, sum.FreeHeight)
	fmt.Fprintf(w, "dashpot: error %.3e, reflection at b = Z %.3e\n", sum.DashErr, sum.Matched)
	fmt.Fprintf(w, "layer: lambda2 %.4g m, quarter %.4g m, reflection %.6f without the layer, %.3e at a quarter, "+
		"error %.3e\n", sum.Lambda2, sum.Quarter, sum.NoLayer, sum.AtQuarter, sum.LayerErr)
	fmt.Fprintf(w, "energy drift %.3e\n", sum.EnergyErr)
	return nil
}

// layerRun sends a tone of the period P steps (rise 4 periods, flat 24 periods) along the first string to a layer
// of m cells and a third string, with matched ends, and returns the size of the reflected tone and the largest
// relative change of the energy plus the losses.
func layerRun(T, k, mu1, muL, mu3 float64, P, m int) (float64, float64) {
	n1 := 37 * P
	pieces := []Piece{{mu1, n1}}
	if m > 0 {
		pieces = append(pieces, Piece{muL, m})
	}
	pieces = append(pieces, Piece{mu3, P})
	l := NewLine(T, k, pieces)
	last := len(l.X) - 1
	l.B[0], l.B[last] = l.Z[0], l.Z[last-1]
	p := float64(P)
	prev, cur := Start(len(l.X), Burst(4*p, p, 4*p, 24*p))
	kk, pp := l.Energy(prev, cur, 0, last)
	e0, lost, drift := kk+pp, 0.0, 0.0
	for st := 0; st < 36*P; st++ {
		next, ls := l.Step(prev, cur)
		lost += ls
		prev, cur = cur, next
		kk, pp := l.Energy(prev, cur, 0, last)
		drift = math.Max(drift, math.Abs((kk+pp+lost)/e0-1))
	}
	return Amplitude(prev, 14*P, P, 8), drift
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
