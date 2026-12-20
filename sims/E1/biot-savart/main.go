// Command biot-savart computes the magnetic field of a circular loop, of a finite solenoid and of a Helmholtz pair
// by the law of Biot and Savart, as a sum over short pieces of the wire, and writes the data for E1, Chapter 8 (the
// sources of the magnetic field):
//
//	go run ./E1/biot-savart -out E1/biot-savart/out
//
// The loop has R = 10 cm and I = 1 A. The solenoid is a helix of 200 turns on R = 2 cm and L = 20 cm (1000 turns per
// metre). The Helmholtz pair is two loops of R = 10 cm at the spacing R. The files are loop-axis.csv, loop-map.csv,
// solenoid-axis.csv, solenoid-map.csv, helmholtz-axis.csv, helmholtz-map.csv, spacing.csv, convergence.csv and
// summary.json. The field on the axis is checked against the axis formulas, the field off the axis of the loop
// against the complete elliptic integrals, and the field off the axis of the solenoid against a stack of 200
// loops from the elliptic integrals.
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

// Region is the uniform region of a Helmholtz pair for one tolerance.
type Region struct {
	Tol     float64 `json:"tol"`
	Axis    float64 `json:"axis_half_length"`        // the half-length on the axis in which |B/B0 - 1| < tol, m
	AxisF   float64 `json:"axis_half_length_series"` // R (tol 125/144)^(1/4), from B/B0 = 1 - (144/125)(z/R)^4
	Plane   float64 `json:"midplane_radius"`         // the radius in the midplane in which |B|/B0 - 1 stays within tol, m
	PlaneF  float64 `json:"midplane_radius_series"`  // R (tol 1000/432)^(1/4), from 1 - 0.432 (r/R)^4
	MapArea float64 `json:"map_fraction"`            // the part of the map points (r, z up to R/2) within tol
}

// Spacing is one spacing of the two loops in spacing.csv.
type Spacing struct {
	D      float64 `json:"d_over_r"`
	B0     float64 `json:"b0"`        // the field at the centre, T
	Curv   float64 `json:"curvature"` // R^2 (d^2 B/dz^2)/B0 at the centre
	Axis1  float64 `json:"axis_half_length_1pc"`
	Axis01 float64 `json:"axis_half_length_0p1pc"`
}

// Summary is the content of summary.json.
type Summary struct {
	I           float64   `json:"i"`
	R           float64   `json:"loop_r"`
	N           int       `json:"pieces_per_turn"`
	LoopCentre  float64   `json:"loop_centre"`       // mu0 I/(2R), T
	LoopAxisErr float64   `json:"loop_axis_error"`   // the largest relative error on the axis
	LoopMapErr  float64   `json:"loop_map_error"`    // the largest error off the axis over the centre field
	SolR        float64   `json:"solenoid_r"`        // m
	SolL        float64   `json:"solenoid_l"`        // m
	SolTurns    int       `json:"solenoid_turns"`    //
	SolCentre   float64   `json:"solenoid_centre"`   // B_z at the centre, T
	SolSheet    float64   `json:"solenoid_sheet"`    // mu0 n I L/(2 sqrt(R^2 + L^2/4)), T
	SolLong     float64   `json:"solenoid_infinite"` // mu0 n I, T
	SolEnd      float64   `json:"solenoid_end"`      // B_z at the end, z = L/2, T
	SolAxisErr  float64   `json:"solenoid_axis_error"`
	SolMapErr   float64   `json:"solenoid_map_error"` // against the stack of loops, over mu0 n I, for r up to R/2
	SolUniform  float64   `json:"solenoid_uniform_half_length"`
	HCentre     float64   `json:"helmholtz_centre"`         // B at the centre, T
	HCentreF    float64   `json:"helmholtz_centre_formula"` // (4/5)^(3/2) mu0 I/R
	HCurv       float64   `json:"helmholtz_curvature"`
	HFourth     float64   `json:"helmholtz_fourth"` // -(R^4/B0) d^4B/dz^4/24, the series gives 144/125 = 1.152
	Regions     []Region  `json:"helmholtz_regions"`
	HAxisErr    float64   `json:"helmholtz_axis_error"`
	Spacings    []Spacing `json:"spacing"`
	Best        []Best    `json:"best_spacing"`
}

// Best is the spacing wider than R with the longest part of the axis within tol of the centre field: there the
// field on the axis rises to B0 (1 + tol) between the centre and the loops.
type Best struct {
	Tol  float64 `json:"tol"`
	D    float64 `json:"d_over_r"`
	Axis float64 `json:"axis_half_length"` // m
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "biot-savart:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, computes the fields, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("biot-savart", flag.ContinueOnError)
	cur := fs.Float64("i", 1, "the current, A")
	R := fs.Float64("r", 0.1, "the radius of the loop and of the Helmholtz pair, m")
	n := fs.Int("n", 720, "the pieces in each turn of a loop")
	sr := fs.Float64("sr", 0.02, "the radius of the solenoid, m")
	sl := fs.Float64("sl", 0.2, "the length of the solenoid, m")
	st := fs.Int("st", 200, "the turns of the solenoid")
	sn := fs.Int("sn", 90, "the pieces in each turn of the solenoid")
	grid := fs.Int("grid", 20, "the map points in each loop radius")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *cur <= 0 || *R <= 0 || *sr <= 0 || *sl <= 0 || *n < 8 || *st < 1 || *sn < 8 || *grid < 2 {
		return fmt.Errorf("need positive i, r, sr and sl, n >= 8, st >= 1, sn >= 8 and grid >= 2")
	}
	I, r0 := *cur, *R
	head := fmt.Sprintf("# biot-savart -i %g -r %g -n %d -sr %g -sl %g -st %d -sn %d -grid %d\n", I, r0, *n, *sr, *sl,
		*st, *sn, *grid)
	sum := Summary{I: I, R: r0, N: *n, LoopCentre: Mu0 * I / (2 * r0), SolR: *sr, SolL: *sl, SolTurns: *st}
	g := float64(*grid)

	// The loop: on the axis and in the plane y = 0 (x is the distance from the axis).
	loop := Loop(I, r0, 0, *n)
	var b strings.Builder
	b.WriteString(head + "z,bz,bz_exact\n")
	for k := -4 * *grid; k <= 4**grid; k++ {
		z := float64(k) / g * r0
		bz := loop.B(Vec{Z: z}).Z
		ex := LoopAxis(I, r0, z)
		sum.LoopAxisErr = math.Max(sum.LoopAxisErr, math.Abs(bz/ex-1))
		fmt.Fprintf(&b, "%.6g,%.9e,%.9e\n", z, bz, ex)
	}
	if err := write(*out, "loop-axis.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "r,z,br,bz,br_exact,bz_exact\n")
	for i := 0; i <= 2**grid; i++ {
		for k := -2 * *grid; k <= 2**grid; k++ {
			rho, z := float64(i)/g*r0, float64(k)/g*r0
			if math.Hypot(rho-r0, z) < 0.5*r0/g {
				continue // the wire
			}
			f := loop.B(Vec{X: rho, Z: z})
			br, bz := LoopExact(I, r0, rho, z)
			sum.LoopMapErr = math.Max(sum.LoopMapErr, math.Hypot(f.X-br, f.Z-bz)/sum.LoopCentre)
			fmt.Fprintf(&b, "%.6g,%.6g,%.9e,%.9e,%.9e,%.9e\n", rho, z, f.X, f.Z, br, bz)
		}
	}
	if err := write(*out, "loop-map.csv", b.String()); err != nil {
		return err
	}

	// The solenoid as a helix, against the current sheet on the axis and a stack of loops off the axis.
	nn := float64(*st) / *sl
	hel := Helix(I, *sr, *sl, *st, *sn)
	sum.SolLong = Mu0 * nn * I
	sum.SolSheet = SheetAxis(I, nn, *sr, *sl, 0)
	sum.SolCentre = hel.B(Vec{}).Z
	sum.SolEnd = hel.B(Vec{Z: *sl / 2}).Z
	stack := func(rho, z float64) (float64, float64) {
		var br, bz float64
		p := *sl / float64(*st)
		for t := range *st {
			a, c := LoopExact(I, *sr, rho, z-(-*sl/2+(float64(t)+0.5)*p))
			br, bz = br+a, bz+c
		}
		return br, bz
	}
	b.Reset()
	b.WriteString(head + "z,bz,bx,by,bz_sheet\n")
	for k := -3 * *grid; k <= 3**grid; k++ {
		z := float64(k) / (2 * g) * *sl
		f := hel.B(Vec{Z: z})
		ex := SheetAxis(I, nn, *sr, *sl, z)
		sum.SolAxisErr = math.Max(sum.SolAxisErr, math.Abs(f.Z-ex)/sum.SolLong)
		fmt.Fprintf(&b, "%.6g,%.9e,%.3e,%.3e,%.9e\n", z, f.Z, f.X, f.Y, ex)
	}
	if err := write(*out, "solenoid-axis.csv", b.String()); err != nil {
		return err
	}
	sum.SolUniform = Reach(func(z float64) float64 { return SheetAxis(I, nn, *sr, *sl, z) / sum.SolSheet }, 0.01,
		*sl/1000, *sl)
	b.Reset()
	b.WriteString(head + "r,z,br,bz,br_loops,bz_loops\n")
	for i := 0; i <= 8; i++ {
		for k := -3 * *grid / 2; k <= 3**grid/2; k++ {
			rho, z := float64(i)/10**sr, float64(k)/g**sl
			f := hel.B(Vec{X: rho, Z: z})
			br, bz := stack(rho, z)
			if i <= 5 {
				sum.SolMapErr = math.Max(sum.SolMapErr, math.Hypot(f.X-br, f.Z-bz)/sum.SolLong)
			}
			fmt.Fprintf(&b, "%.6g,%.6g,%.9e,%.9e,%.9e,%.9e\n", rho, z, f.X, f.Z, br, bz)
		}
	}
	if err := write(*out, "solenoid-map.csv", b.String()); err != nil {
		return err
	}

	// The Helmholtz pair.
	hh := Helmholtz(I, r0, r0, *n)
	sum.HCentre = hh.B(Vec{}).Z
	sum.HCentreF = HelmholtzCentre(I, r0)
	axis := func(w Wire) func(z float64) float64 {
		c := w.B(Vec{}).Z
		return func(z float64) float64 { return w.B(Vec{Z: z}).Z / c }
	}
	ha := axis(hh)
	sum.HCurv = Curvature(ha, r0)
	d4 := r0 / 100
	sum.HFourth = -(ha(2*d4) - 4*ha(d4) + 6 - 4*ha(-d4) + ha(-2*d4)) / math.Pow(d4, 4) * math.Pow(r0, 4) / 24
	b.Reset()
	b.WriteString(head + "z,bz,bz_exact,dev\n")
	for k := -2 * *grid; k <= 2**grid; k++ {
		z := float64(k) / g * r0
		bz := hh.B(Vec{Z: z}).Z
		ex := LoopAxis(I, r0, z-r0/2) + LoopAxis(I, r0, z+r0/2)
		sum.HAxisErr = math.Max(sum.HAxisErr, math.Abs(bz/ex-1))
		fmt.Fprintf(&b, "%.6g,%.9e,%.9e,%.6e\n", z, bz, ex, bz/sum.HCentre-1)
	}
	if err := write(*out, "helmholtz-axis.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "r,z,br,bz,dev\n")
	var devs []float64
	for i := 0; i <= *grid; i++ {
		for k := -*grid; k <= *grid; k++ {
			rho, z := float64(i)/g*r0*0.8, float64(k)/g*r0*0.8
			f := hh.B(Vec{X: rho, Z: z})
			dev := f.Norm()/sum.HCentre - 1
			if rho <= 0.5001*r0 && math.Abs(z) <= 0.5001*r0 {
				devs = append(devs, dev)
			}
			fmt.Fprintf(&b, "%.6g,%.6g,%.9e,%.9e,%.6e\n", rho, z, f.X, f.Z, dev)
		}
	}
	if err := write(*out, "helmholtz-map.csv", b.String()); err != nil {
		return err
	}
	for _, tol := range []float64{0.01, 0.001} {
		rg := Region{Tol: tol, AxisF: r0 * math.Pow(tol*125/144, 0.25), PlaneF: r0 * math.Pow(tol/0.432, 0.25)}
		rg.Axis = Reach(ha, tol, r0/1000, r0)
		rg.Plane = Reach(func(x float64) float64 { return hh.B(Vec{X: x}).Norm() / sum.HCentre }, tol, r0/1000,
			0.9*r0)
		in := 0
		for _, d := range devs {
			if math.Abs(d) < tol {
				in++
			}
		}
		rg.MapArea = float64(in) / float64(len(devs))
		sum.Regions = append(sum.Regions, rg)
	}

	// The spacing of the two loops.
	b.Reset()
	b.WriteString(head + "d_over_r,b0,curvature,axis_half_length_1pc,axis_half_length_0p1pc\n")
	for k := 0; k <= 32; k++ {
		d := 0.6 + 0.025*float64(k)
		w := Helmholtz(I, r0, d*r0, 64)
		f := axis(w)
		sp := Spacing{D: d, B0: w.B(Vec{}).Z, Curv: Curvature(f, r0),
			Axis1: Reach(f, 0.01, r0/1000, r0), Axis01: Reach(f, 0.001, r0/1000, r0)}
		sum.Spacings = append(sum.Spacings, sp)
		fmt.Fprintf(&b, "%.4g,%.9e,%.6f,%.6g,%.6g\n", d, sp.B0, sp.Curv, sp.Axis1, sp.Axis01)
	}
	for _, tol := range []float64{0.01, 0.001} {
		d := BestSpacing(I, r0, tol, 64)
		f := axis(Helmholtz(I, r0, d*r0, 64))
		sum.Best = append(sum.Best, Best{Tol: tol, D: d, Axis: Reach(f, tol, r0/1000, r0)})
	}
	if err := write(*out, "spacing.csv", b.String()); err != nil {
		return err
	}

	// The error of the sum against the pieces in each turn: the loop off the axis at (R/2, 3R/10) and near the wire
	// at (0.9 R, 0), and the centre of the solenoid.
	b.Reset()
	b.WriteString(head + "pieces_per_turn,loop_error,loop_near_wire_error,solenoid_centre_error\n")
	for _, m := range []int{4, 8, 16, 32, 64, 128, 256, 512} {
		e := func(rho, z float64) float64 {
			f := Loop(I, r0, 0, m).B(Vec{X: rho, Z: z})
			br, bz := LoopExact(I, r0, rho, z)
			return math.Hypot(f.X-br, f.Z-bz) / math.Hypot(br, bz)
		}
		sc := Helix(I, *sr, *sl, *st, m).B(Vec{}).Z
		fmt.Fprintf(&b, "%d,%.3e,%.3e,%.3e\n", m, e(r0/2, 0.3*r0), e(0.9*r0, 0), math.Abs(sc/sum.SolSheet-1))
	}
	if err := write(*out, "convergence.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "loop: centre %.9g T (mu0 I/2R %.9g); axis error %.1e, map error %.1e\n", loop.B(Vec{}).Z,
		sum.LoopCentre, sum.LoopAxisErr, sum.LoopMapErr)
	fmt.Fprintf(w, "solenoid: centre %.9g T (sheet %.9g, infinite %.9g), end %.9g T (%.4f of the centre); "+
		"axis error %.1e, map error %.1e; within 1%% for |z| < %.4g m\n", sum.SolCentre, sum.SolSheet, sum.SolLong,
		sum.SolEnd, sum.SolEnd/sum.SolCentre, sum.SolAxisErr, sum.SolMapErr, sum.SolUniform)
	fmt.Fprintf(w, "helmholtz: centre %.9g T (formula %.9g), curvature %.2e, fourth %.4f (144/125 = 1.152), "+
		"axis error %.1e\n", sum.HCentre, sum.HCentreF, sum.HCurv, sum.HFourth, sum.HAxisErr)
	for _, rg := range sum.Regions {
		fmt.Fprintf(w, "  within %g: |z| < %.4f R (series %.4f R), r < %.4f R in the midplane (series %.4f R), "+
			"%.3f of the map\n", rg.Tol, rg.Axis/r0, rg.AxisF/r0, rg.Plane/r0, rg.PlaneF/r0, rg.MapArea)
	}
	for _, bs := range sum.Best {
		fmt.Fprintf(w, "  best spacing for %g: d = %.4f R, |z| < %.4f R on the axis\n", bs.Tol, bs.D, bs.Axis/r0)
	}
	for _, sp := range sum.Spacings {
		fmt.Fprintf(w, "  d = %.3f R: B0 %.6g T, curvature %+.4f, 1%% to %.4f R, 0.1%% to %.4f R\n", sp.D, sp.B0,
			sp.Curv, sp.Axis1/r0, sp.Axis01/r0)
	}
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
