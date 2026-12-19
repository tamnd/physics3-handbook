// Command laplace solves Laplace's equation for the potential on a 2D grid with fixed electrodes, by SOR, and writes
// the data for the figures e1-04-sharp-point (E1, Chapter 4) and e1-05-capacitor-fringe (E1, Chapter 5):
//
//	go run ./E1/laplace -out E1/laplace/out
//
// It writes coax.csv (the errors against the exact coaxial cylinders), strips.csv, free.csv and compare.csv (the
// capacitance of two thin strips in free space, by the method of moments and by the grid), cap-equi.csv,
// cap-lines.csv and cap-faces.csv (the equipotentials, the field lines and the face charge of a capacitor with
// plates of width 3 d), sharp-equi.csv, sharp-lines.csv and sharp-surface.csv (the same for a conductor with a sharp
// point, and the field along its surface), and summary.json.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"slices"
	"strconv"
	"strings"
)

// CoaxRow is one grid of the coaxial test.
type CoaxRow struct {
	N        int     `json:"n"`
	H        float64 `json:"h"`
	ErrExact float64 `json:"err_exact"` // the largest error of phi with the exact values on the fixed nodes
	ErrStair float64 `json:"err_stair"` // the same with staircase conductors at 1 and 0
	CStair   float64 `json:"c_stair"`   // C over the exact 2 pi eps0/ln(b/a), staircase conductors
}

// StripRow is the free-space ratio C d/(eps0 w) for one w/d.
type StripRow struct {
	W       float64 `json:"w_over_d"`
	Moments float64 `json:"moments"`      // the method of moments with the panels of -panels
	Half    float64 `json:"moments_half"` // the same with half the panels
	Palmer  float64 `json:"palmer"`       // 1 + (d/(pi w)) (1 + ln(2 pi w/d))
}

// Given is a value of C d/(eps0 w) from another solve, for the comparison.
type Given struct {
	W       float64 `json:"w_over_d"`
	Given   float64 `json:"given"`
	Moments float64 `json:"moments"`
	Grid    float64 `json:"grid,omitempty"`
	Diff    float64 `json:"diff_percent"` // 100 (given/moments - 1)
}

// Summary is the content of summary.json.
type Summary struct {
	Coax struct {
		A        float64   `json:"a"`
		B        float64   `json:"b"`
		Rows     []CoaxRow `json:"rows"`
		OrderExa float64   `json:"order_exact"` // from the two finest grids
		OrderStr float64   `json:"order_stair"`
	} `json:"coax"`
	Strips  []StripRow `json:"strips"`
	Panels  int        `json:"panels"`
	Free    []Free     `json:"free"`
	Compare []Given    `json:"compare"`
	Cap     struct {
		W            float64 `json:"w"`
		D            float64 `json:"d"`
		L            float64 `json:"box"`
		H            float64 `json:"h"`
		Sweeps       int     `json:"sweeps"`
		RatioBox     float64 `json:"ratio_box"`     // C d/(eps0 w) in the box of the figure
		RatioGrid    float64 `json:"ratio_grid"`    // in free space, from the grid study (Free)
		RatioMoments float64 `json:"ratio_moments"` // in free space, by the method of moments
		InnerMid     float64 `json:"inner_mid"`     // the charge density of the inner face at x = 0, in eps0 V/d
		OuterMid     float64 `json:"outer_mid"`     // of the outer face at x = 0
		InnerEdge    float64 `json:"inner_edge"`    // of the inner face at the edge node
		OuterEdge    float64 `json:"outer_edge"`
		OuterShare   float64 `json:"outer_share"` // the part of the charge of the plate on its outer face
		Lines        int     `json:"lines"`
		LinesOuter   int     `json:"lines_outer"` // the lines that start on the outer face
	} `json:"capacitor"`
	Sharp struct {
		C          Pt      `json:"centre"`
		Tip        Pt      `json:"tip"`
		R          float64 `json:"r"`
		L          float64 `json:"box"`
		H          float64 `json:"h"`
		HalfAngle  float64 `json:"half_angle_deg"`
		Sweeps     int     `json:"sweeps"`
		Level      float64 `json:"level"`     // the equipotential where the field is measured, close to the surface
		Charge     float64 `json:"charge"`    // Q/eps0 from the grid (Gauss's law at the nodes)
		RingFlux   float64 `json:"ring_flux"` // the flux of E through the equipotential
		Perimeter  float64 `json:"perimeter"` // the length of the equipotential
		ETip       float64 `json:"e_tip"`     // the field at the tip, in V/R
		EBack      float64 `json:"e_back"`    // at the round back
		EMean      float64 `json:"e_mean"`    // the flux over the perimeter
		Lines      int     `json:"lines"`
		LinesFront int     `json:"lines_front"` // the lines that start on the flanks and the tip (x > the x of T1)
	} `json:"sharp"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "laplace:", err)
		os.Exit(1)
	}
}

// The views of the two figures and the levels of their equipotentials.
var (
	capView   = Box{-2.6, 2.6, -1.7, 1.7}
	capLevels = []float64{-0.375, -0.25, -0.125, 0.125, 0.25, 0.375}
	sharpView = Box{-2.0, 3.8, -2.0, 2.0}
	sharpLev  = []float64{0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9}
	givens    = []Given{{W: 1, Given: 2.12}, {W: 10, Given: 1.17}, {W: 100, Given: 1.02}}
)

// run parses the flags in args, solves the problems, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("laplace", flag.ContinueOnError)
	h := fs.Float64("h", 0.025, "the grid step of the two figures, in units of d (the capacitor) and R (the sharp point)")
	free := fs.String("free", "1,2,3,5,10", "the widths w/d for the grid study of the free-space capacitance")
	panels := fs.Int("panels", 800, "the panels on each strip for the method of moments")
	coax := fs.Int("coax", 320, "the finest grid of the coaxial test (cells on a side; the test halves it down to 20)")
	nlines := fs.Int("lines", 26, "the field lines of each figure")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if r := 0.5 / *h; *h <= 0 || *h > 0.1 || math.Abs(r-math.Round(r)) > 1e-9 {
		return fmt.Errorf("need h <= 0.1 with 0.5/h a whole number, so that the plates lie on the grid")
	}
	if *panels < 20 || *coax < 40 || *coax%20 != 0 || *nlines < 4 {
		return fmt.Errorf("need panels >= 20, coax >= 40 and a multiple of 20, lines >= 4")
	}
	var widths []float64
	for f := range strings.SplitSeq(*free, ",") {
		v, err := strconv.ParseFloat(strings.TrimSpace(f), 64)
		if err != nil || v <= 0 || math.Abs(v*10-math.Round(v*10)) > 1e-9 {
			return fmt.Errorf("-free needs widths that are whole multiples of 0.1: %q", f)
		}
		widths = append(widths, v)
	}
	head := fmt.Sprintf("# laplace -h %g -free %s -panels %d -coax %d -lines %d\n", *h, *free, *panels, *coax, *nlines)
	var sum Summary
	var b strings.Builder

	// The exact case: the coaxial cylinders.
	sum.Coax.A, sum.Coax.B = 0.25, 0.9
	b.WriteString(head + "n,h,err_exact,err_stair,c_stair\n")
	for n := 20; n <= *coax; n *= 2 {
		ee, _, _ := Coax(n, sum.Coax.A, sum.Coax.B, true)
		es, cs, _ := Coax(n, sum.Coax.A, sum.Coax.B, false)
		sum.Coax.Rows = append(sum.Coax.Rows, CoaxRow{N: n, H: 2 / float64(n), ErrExact: ee, ErrStair: es, CStair: cs})
		fmt.Fprintf(&b, "%d,%.6f,%.6e,%.6e,%.6f\n", n, 2/float64(n), ee, es, cs)
	}
	rows := sum.Coax.Rows
	if len(rows) >= 2 {
		p, q := rows[len(rows)-2], rows[len(rows)-1]
		sum.Coax.OrderExa = math.Log2(p.ErrExact / q.ErrExact)
		sum.Coax.OrderStr = math.Log2(p.ErrStair / q.ErrStair)
	}
	if err := write(*out, "coax.csv", b.String()); err != nil {
		return err
	}

	// Two thin strips in free space: the method of moments for many widths, the grid for a few.
	sum.Panels = *panels
	allW := []float64{1, 2, 3, 5, 10, 20, 50, 100}
	for _, v := range widths {
		if !slices.Contains(allW, v) {
			allW = append(allW, v)
		}
	}
	slices.Sort(allW)
	mom := map[float64]float64{}
	b.Reset()
	b.WriteString(head + "w_over_d,moments,moments_half,palmer\n")
	for _, v := range allW {
		r := StripRow{W: v, Moments: Strips(v, *panels), Half: Strips(v, *panels/2), Palmer: Palmer(v)}
		mom[v] = r.Moments
		sum.Strips = append(sum.Strips, r)
		fmt.Fprintf(&b, "%g,%.6f,%.6f,%.6f\n", v, r.Moments, r.Half, r.Palmer)
	}
	if err := write(*out, "strips.csv", b.String()); err != nil {
		return err
	}
	grid := map[float64]float64{}
	b.Reset()
	b.WriteString(head + "w_over_d,r_h1,r_h2,r_h3,order_h,r_l1,r_l2,r_l4,order_l,grid,moments\n")
	for _, v := range widths {
		f := FreeRatio(v, [3]float64{0.1, 0.05, 0.025})
		grid[v] = f.Ratio
		sum.Free = append(sum.Free, f)
		fmt.Fprintf(&b, "%g,%.6f,%.6f,%.6f,%.3f,%.6f,%.6f,%.6f,%.3f,%.6f,%.6f\n", v, f.ByStep[0], f.ByStep[1],
			f.ByStep[2], f.OrderH, f.ByBox[0], f.ByBox[1], f.ByBox[2], f.OrderL, f.Ratio, mom[v])
	}
	if err := write(*out, "free.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "w_over_d,given,moments,diff_percent\n")
	for _, g := range givens {
		g.Moments = mom[g.W]
		g.Grid = grid[g.W]
		g.Diff = 100 * (g.Given/g.Moments - 1)
		sum.Compare = append(sum.Compare, g)
		fmt.Fprintf(&b, "%g,%g,%.6f,%.3f\n", g.W, g.Given, g.Moments, g.Diff)
	}
	if err := write(*out, "compare.csv", b.String()); err != nil {
		return err
	}

	// The capacitor of the figure: w = 3 d in the box |x|, |y| <= 6 d.
	c := NewCapacitor(3, 1, 6, *h)
	sc := &sum.Cap
	sc.W, sc.D, sc.L, sc.H, sc.Sweeps = c.W, c.D, c.L, *h, c.Sweeps
	sc.RatioBox, sc.RatioGrid, sc.RatioMoments = c.Ratio(), grid[3], mom[3]
	xs, in, ou := c.Faces()
	mid, last := len(xs)/2, len(xs)-1
	sc.InnerMid, sc.OuterMid, sc.InnerEdge, sc.OuterEdge = in[mid], ou[mid], in[last], ou[last]
	var qi, qo float64
	b.Reset()
	b.WriteString(head + "x,inner,outer\n")
	for k, x := range xs {
		fmt.Fprintf(&b, "%.4f,%.6f,%.6f\n", x, in[k], ou[k])
		qi += in[k]
		qo += ou[k]
	}
	sc.OuterShare = qo / (qi + qo)
	if err := write(*out, "cap-faces.csv", b.String()); err != nil {
		return err
	}
	if err := writeLevels(*out, "cap-equi.csv", head, c.G, capLevels, capView); err != nil {
		return err
	}
	lines := c.Lines(*nlines, capView)
	sc.Lines = len(lines)
	for _, l := range lines {
		if l[0].Y > c.D/2 {
			sc.LinesOuter++
		}
	}
	if err := writeLines(*out, "cap-lines.csv", head, lines); err != nil {
		return err
	}

	// The conductor with a sharp point: R = 1, the tip at x = 2.6, at V = 1 in the box |x|, |y| <= 6.
	s := NewSharp(NewDrop(Pt{0, 0}, 1, Pt{2.6, 0}), 6, *h)
	ss := &sum.Sharp
	ss.C, ss.Tip, ss.R, ss.L, ss.H, ss.Sweeps = s.D.C, s.D.Tip, s.D.R, s.L, *h, s.Sweeps
	ss.HalfAngle = s.D.HalfAngle() * 180 / math.Pi
	ss.Level = 0.95
	ss.Charge = s.G.Charge(1)
	ring := s.Ring(ss.Level)
	e := s.Surface(ring)
	b.Reset()
	b.WriteString(head + "s,x,y,e\n")
	arc := 0.0
	for k, p := range ring {
		if k > 0 {
			arc += math.Hypot(p.X-ring[k-1].X, p.Y-ring[k-1].Y)
			ss.RingFlux += (e[k] + e[k-1]) / 2 * math.Hypot(p.X-ring[k-1].X, p.Y-ring[k-1].Y)
		}
	}
	ss.Perimeter = arc
	arc = 0
	ss.EBack = math.Inf(1)
	minX := math.Inf(1)
	for k, p := range ring {
		if k > 0 {
			arc += math.Hypot(p.X-ring[k-1].X, p.Y-ring[k-1].Y)
		}
		sa := arc
		if sa > ss.Perimeter/2 {
			sa -= ss.Perimeter
		}
		if k == len(ring)-1 {
			sa = 0 // the last point is the first one, the tip
		}
		fmt.Fprintf(&b, "%.5f,%.5f,%.5f,%.6f\n", sa, p.X, p.Y, e[k])
		ss.ETip = math.Max(ss.ETip, e[k])
		if p.X < minX {
			minX, ss.EBack = p.X, e[k]
		}
	}
	ss.EMean = ss.RingFlux / ss.Perimeter
	if err := write(*out, "sharp-surface.csv", b.String()); err != nil {
		return err
	}
	if err := writeLevels(*out, "sharp-equi.csv", head, s.G, sharpLev, sharpView); err != nil {
		return err
	}
	lines = s.Lines(*nlines, ss.Level, sharpView)
	ss.Lines = len(lines)
	for _, l := range lines {
		if l[0].X > s.D.T1.X {
			ss.LinesFront++
		}
	}
	if err := writeLines(*out, "sharp-lines.csv", head, lines); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	last2 := rows[len(rows)-1]
	_, err = fmt.Fprintf(w, "coax: error %.2e (exact nodes, order %.2f), %.2e (staircase), C %.4f of exact at n %d\n"+
		"free strips, C d/(eps0 w): %s\n"+
		"capacitor w = 3d: %.4f in the box, %.4f free (grid), %.4f free (moments); outer face %.1f%%\n"+
		"sharp point: E %.3f at the tip, %.3f at the back (V/R), ratio %.2f; flux %.4f, charge %.4f\n",
		last2.ErrExact, sum.Coax.OrderExa, last2.ErrStair, last2.CStair, last2.N, compareText(sum.Compare),
		sc.RatioBox, sc.RatioGrid, sc.RatioMoments, 100*sc.OuterShare,
		ss.ETip, ss.EBack, ss.ETip/ss.EBack, ss.RingFlux, ss.Charge)
	return err
}

func compareText(gs []Given) string {
	var parts []string
	for _, g := range gs {
		parts = append(parts, fmt.Sprintf("w/d %g: %.4f (moments) against %g given", g.W, g.Moments, g.Given))
	}
	return strings.Join(parts, "; ")
}

// writeLevels writes the equipotentials of g at the levels in the view b, as rows level,line,x,y.
func writeLevels(dir, name, head string, g *Grid, levels []float64, b Box) error {
	var sb strings.Builder
	sb.WriteString(head + "level,line,x,y\n")
	n := 0
	for _, v := range levels {
		for _, l := range g.Contour(v, b) {
			for _, p := range Thin(l, 0.02) {
				fmt.Fprintf(&sb, "%g,%d,%.4f,%.4f\n", v, n, p.X, p.Y)
			}
			n++
		}
	}
	return write(dir, name, sb.String())
}

// writeLines writes field lines as rows line,x,y.
func writeLines(dir, name, head string, lines [][]Pt) error {
	var sb strings.Builder
	sb.WriteString(head + "line,x,y\n")
	for n, l := range lines {
		for _, p := range Thin(l, 0.02) {
			fmt.Fprintf(&sb, "%d,%.4f,%.4f\n", n, p.X, p.Y)
		}
	}
	return write(dir, name, sb.String())
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
