// Command fieldlines traces the field lines and the equipotentials of point charges in a plane, and computes the
// flux of their field through closed surfaces. It writes the data for E1, Chapter 2 (the electric field) and
// Chapter 3 (Gauss's law):
//
//	go run ./E1/fieldlines -out E1/fieldlines/out
//
// The units are those of the drawings of the chapters: charges in units of q, distances in units of d and k = 1.
// A line starts on a small circle round a positive charge and follows dr/ds = E/|E| by RK4 (eq:efl-line-ode) until
// it reaches another charge or leaves the box. The number of lines on each charge is in proportion to the charge.
// The program traces the maps of Chapter 2 (one charge, +q and -q, two equal charges, +2q and -q, four charges on a
// square) and counts where the lines end; it counts the lines that cross four closed curves round +2q and -q, as in
// fig:gau-lines-count; it follows equipotentials; it gives the exact field of a dipole against the far field; and it
// computes the flux through spheres and cubes by quadrature, which is 4 pi times the charge inside (q/epsilon_0 in
// SI units). The map of the flag -charges goes to lines.csv and equipotentials.csv.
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

// MapResult is one map of field lines in summary.json.
type MapResult struct {
	Name      string   `json:"name"`
	Charges   string   `json:"charges"`
	PerUnit   float64  `json:"lines_per_unit"`
	Lines     int      `json:"lines"`
	Leave     []int    `json:"lines_from_each_charge"`
	Arrive    []int    `json:"lines_to_each_charge"`
	Far       int      `json:"lines_far_away"`
	Lost      int      `json:"lines_stopped_short"`    // at E = 0 or after the last step; 0 in a good map
	Crossings int      `json:"crossings"`              // pairs of lines that cross; 0
	Stream    *float64 `json:"stream_drift,omitempty"` // the largest change of Stream along a line, for charges on the x axis
}

// CurveResult is one closed curve of fig:gau-lines-count.
type CurveResult struct {
	Name     string  `json:"name"`
	Out      int     `json:"out"`
	In       int     `json:"in"`
	Net      int     `json:"net"`
	Enclosed float64 `json:"enclosed_charge"`
	Expected float64 `json:"lines_per_unit_times_enclosed"`
}

// FluxResult is one closed surface.
type FluxResult struct {
	Name     string  `json:"name"`
	Enclosed float64 `json:"enclosed_charge"`
	Flux     float64 `json:"flux_over_4pi"` // the flux divided by 4 pi, in units of q
	Expected float64 `json:"expected"`      // the flux over 4 pi that Gauss's law gives: the charge inside, or a part of it
	Error    float64 `json:"error"`
}

// Summary is the content of summary.json.
type Summary struct {
	Charges        string        `json:"charges"`
	PerUnit        float64       `json:"lines_per_unit"`
	Step           float64       `json:"step"`
	R0             float64       `json:"start_radius"`
	Quad           int           `json:"quadrature_points"`
	Maps           []MapResult   `json:"maps"`
	Curves         []CurveResult `json:"curves"`
	Flux           []FluxResult  `json:"flux"`
	FluxError      float64       `json:"largest_flux_error"`
	ZeroX          float64       `json:"opening_zero_x"`       // E = 0 on the axis for +2q at -1 and -q at +1
	ZeroExact      float64       `json:"opening_zero_x_exact"` // 3 + 2 sqrt 2
	LikeMidField   float64       `json:"like_midpoint_field"`
	CircleCentre   float64       `json:"v0_circle_centre"` // the V = 0 curve of +2q and -q: a circle about (5/3, 0)
	CircleRadius   float64       `json:"v0_circle_radius"` // 4/3
	CircleError    float64       `json:"v0_circle_error"`  // the largest |distance - 4/3| on the traced curve
	EquipotentialV float64       `json:"largest_equipotential_dv"`
	AxisRatio5     float64       `json:"dipole_axis_ratio_5d"`     // exact over far field at z = 5d, 1.020
	BisectRatio5   float64       `json:"dipole_bisector_ratio_5d"` // 0.985
	Slope100       float64       `json:"dipole_slope_100d"`        // d ln E/d ln r at 100 d, -3
	SlopeNear      float64       `json:"charge_slope_near"`        // near one charge of the dipole, -2
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "fieldlines:", err)
		os.Exit(1)
	}
}

// parseCharges reads "Q@x,y Q@x,y ...".
func parseCharges(s string) ([]Charge, error) {
	var cs []Charge
	for _, f := range strings.Fields(s) {
		qa, xy, ok := strings.Cut(f, "@")
		xs, ys, ok2 := strings.Cut(xy, ",")
		if !ok || !ok2 {
			return nil, fmt.Errorf("bad charge %q: write Q@x,y", f)
		}
		q, e1 := strconv.ParseFloat(qa, 64)
		x, e2 := strconv.ParseFloat(xs, 64)
		y, e3 := strconv.ParseFloat(ys, 64)
		if e1 != nil || e2 != nil || e3 != nil || q == 0 {
			return nil, fmt.Errorf("bad charge %q", f)
		}
		cs = append(cs, Charge{q, x, y})
	}
	if len(cs) == 0 {
		return nil, fmt.Errorf("no charges")
	}
	for i := range cs {
		for j := i + 1; j < len(cs); j++ {
			if math.Hypot(cs[i].X-cs[j].X, cs[i].Y-cs[j].Y) < 1e-6 {
				return nil, fmt.Errorf("two charges at the same point")
			}
		}
	}
	return cs, nil
}

func chargesString(cs []Charge) string {
	var p []string
	for _, c := range cs {
		p = append(p, fmt.Sprintf("%g@%g,%g", c.Q, c.X, c.Y))
	}
	return strings.Join(p, " ")
}

// segCross tells whether the segments ab and cd cross at a point inside both.
func segCross(a, b, c, d Point) bool {
	o := func(p, q, r Point) float64 { return (q.X-p.X)*(r.Y-p.Y) - (q.Y-p.Y)*(r.X-p.X) }
	d1, d2, d3, d4 := o(a, b, c), o(a, b, d), o(c, d, a), o(c, d, b)
	return d1*d2 < 0 && d3*d4 < 0
}

// countCrossings counts the pairs of lines that cross inside the view, away from the charges (more than 2 r0 from
// each) and from the points where E = 0 (|E| below 0.05). Near such a point the lines meet in a corner and a step
// can cut across it. The segments go into the cells of a grid, and only segments in the same cell are compared.
func countCrossings(cs []Charge, lines []Line, r0 float64, view Box) int {
	type seg struct {
		line int
		a, b Point
	}
	near := func(p Point) bool {
		if !view.in(p.X, p.Y) {
			return true
		}
		if ex, ey, _ := Field(cs, p.X, p.Y, 0); math.Hypot(ex, ey) < 0.05 {
			return true
		}
		for _, c := range cs {
			if math.Hypot(p.X-c.X, p.Y-c.Y) < 2*r0 {
				return true
			}
		}
		return false
	}
	const cell = 0.1
	grid := make(map[[2]int][]seg)
	for i, l := range lines {
		for k := 1; k < len(l.Pts); k++ {
			a, b := l.Pts[k-1], l.Pts[k]
			if near(a) || near(b) {
				continue
			}
			x0, x1 := int(math.Floor(math.Min(a.X, b.X)/cell)), int(math.Floor(math.Max(a.X, b.X)/cell))
			y0, y1 := int(math.Floor(math.Min(a.Y, b.Y)/cell)), int(math.Floor(math.Max(a.Y, b.Y)/cell))
			for gx := x0; gx <= x1; gx++ {
				for gy := y0; gy <= y1; gy++ {
					grid[[2]int{gx, gy}] = append(grid[[2]int{gx, gy}], seg{i, a, b})
				}
			}
		}
	}
	pairs := make(map[[2]int]bool)
	for _, ss := range grid {
		for i := range ss {
			for j := i + 1; j < len(ss); j++ {
				s, u := ss[i], ss[j]
				if s.line == u.line || pairs[[2]int{min(s.line, u.line), max(s.line, u.line)}] {
					continue
				}
				if segCross(s.a, s.b, u.a, u.b) {
					pairs[[2]int{min(s.line, u.line), max(s.line, u.line)}] = true
				}
			}
		}
	}
	return len(pairs)
}

// traceMap traces a map and counts where its lines go.
func traceMap(name string, cs []Charge, perUnit float64, box Box, r0, h, offset float64, nmax int) (MapResult, []Line) {
	lines := Lines(cs, perUnit, box, r0, h, offset, nmax)
	m := MapResult{Name: name, Charges: chargesString(cs), PerUnit: perUnit, Lines: len(lines),
		Leave: make([]int, len(cs)), Arrive: make([]int, len(cs))}
	onAxis := true
	for _, c := range cs {
		onAxis = onAxis && c.Y == 0
	}
	drift := 0.0
	for _, l := range lines {
		switch {
		case l.From >= 0:
			m.Leave[l.From]++
		case l.From == -2 || l.From == -4:
			m.Lost++
		}
		switch {
		case l.To >= 0:
			m.Arrive[l.To]++
		case l.To == -1:
			m.Far++
		default:
			m.Lost++
		}
		if l.From == -1 {
			m.Far++
		}
		if onAxis {
			// the last point is within r0 of a charge, where Stream is still smooth
			s0 := Stream(cs, l.Pts[0].X, l.Pts[0].Y)
			for _, p := range l.Pts {
				drift = math.Max(drift, math.Abs(Stream(cs, p.X, p.Y)-s0))
			}
		}
	}
	if onAxis {
		m.Stream = &drift
	}
	view := Box{-4, 4, -4, 4}
	m.Crossings = countCrossings(cs, lines, r0, view)
	return m, lines
}

// thin keeps the points of a line at least step apart and inside the view.
func thin(pts []Point, step float64, view Box) []Point {
	var out []Point
	for i, p := range pts {
		if !view.in(p.X, p.Y) {
			continue
		}
		if len(out) > 0 && i < len(pts)-1 && math.Hypot(p.X-out[len(out)-1].X, p.Y-out[len(out)-1].Y) < step {
			continue
		}
		out = append(out, p)
	}
	return out
}

// run parses the flags in args, computes, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("fieldlines", flag.ContinueOnError)
	chs := fs.String("charges", "2@-1,0 -1@1,0", "the charges of lines.csv, as Q@x,y separated by spaces")
	per := fs.Float64("per-unit", 12, "the lines for each unit of charge")
	step := fs.Float64("step", 0.015, "the RK4 step near the charges, in units of d")
	r0 := fs.Float64("r0", 0.13, "the radius of the circle where the lines start")
	size := fs.Float64("box", 12, "the half width of the box where the lines are followed")
	quad := fs.Int("quad", 64, "the Gauss-Legendre points for the flux integrals")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	cs, err := parseCharges(*chs)
	if err != nil {
		return err
	}
	if *per < 1 || *step <= 0 || *step > 0.2 || *r0 <= 0 || *r0 > 0.5 || *size < 2 || *quad < 8 || *quad > 400 {
		return fmt.Errorf("need per-unit >= 1, 0 < step <= 0.2, 0 < r0 <= 0.5, box >= 2 and 8 <= quad <= 400")
	}
	for _, c := range cs {
		if n := math.Abs(c.Q) * *per; math.Abs(n-math.Round(n)) > 1e-9 {
			return fmt.Errorf("per-unit times each charge must be a whole number")
		}
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	head := fmt.Sprintf("# fieldlines -charges %q -per-unit %g -step %g -r0 %g -box %g -quad %d\n", *chs, *per, *step,
		*r0, *size, *quad)
	sum := Summary{Charges: chargesString(cs), PerUnit: *per, Step: *step, R0: *r0, Quad: *quad}
	big := Box{-*size, *size, -*size, *size}

	// the maps of Chapter 2 and the map of the flags
	type spec struct {
		name   string
		cs     []Charge
		per    float64
		box    Box
		r0, h  float64
		offset float64
		nmax   int
	}
	specs := []spec{
		{"one", []Charge{{1, 0, 0}}, 12, Box{-3, 3, -3, 3}, 0.2, 0.05, 0, 4000},
		{"dipole", []Charge{{1, -1, 0}, {-1, 1, 0}}, 16, Box{-300, 300, -300, 300}, 0.13, 0.02, 0, 20000},
		{"like", []Charge{{1, -1, 0}, {1, 1, 0}}, 16, Box{-6, 6, -6, 6}, 0.13, 0.02, 0, 4000},
		{"opening", []Charge{{2, -1, 0}, {-1, 1, 0}}, 12, Box{-12, 14, -12, 12}, 0.13, 0.015, 0, 8000},
		{"count", []Charge{{2, -1, 0}, {-1, 1, 0}}, 8, Box{-12, 12, -12, 12}, 0.13, 0.02, 0, 8000},
		{"square-same", []Charge{{1, -1, -1}, {1, 1, -1}, {1, 1, 1}, {1, -1, 1}}, 12, Box{-8, 8, -8, 8}, 0.12, 0.015,
			0.25, 8000},
		{"square-alt", []Charge{{1, -1, -1}, {-1, 1, -1}, {1, 1, 1}, {-1, -1, 1}}, 12, Box{-60, 60, -60, 60}, 0.12,
			0.015, 0.25, 20000},
		{"flags", cs, *per, big, *r0, *step, 0, 20000},
	}
	var mapLines, countLines []Line
	var mb strings.Builder
	mb.WriteString(head + "map,charges,lines_per_unit,lines,from_each,to_each,far,stopped_short,crossings,stream_drift\n")
	for _, s := range specs {
		m, lines := traceMap(s.name, s.cs, s.per, s.box, s.r0, s.h, s.offset, s.nmax)
		sum.Maps = append(sum.Maps, m)
		join := func(v []int) string {
			p := make([]string, len(v))
			for i, x := range v {
				p[i] = strconv.Itoa(x)
			}
			return strings.Join(p, " ")
		}
		drift := ""
		if m.Stream != nil {
			drift = fmt.Sprintf("%.3e", *m.Stream)
		}
		fmt.Fprintf(&mb, "%s,%q,%g,%d,%s,%s,%d,%d,%d,%s\n", s.name, m.Charges, s.per, m.Lines, join(m.Leave),
			join(m.Arrive), m.Far, m.Lost, m.Crossings, drift)
		switch s.name {
		case "flags":
			mapLines = lines
		case "count":
			countLines = lines
		}
	}

	// lines.csv: the map of the flags, thinned
	var lb strings.Builder
	lb.WriteString(head + "line,from,to,x,y\n")
	view := Box{-*size, *size, -*size, *size}
	for i, l := range mapLines {
		for _, p := range thin(l.Pts, 0.04, view) {
			fmt.Fprintf(&lb, "%d,%d,%d,%.5f,%.5f\n", i, l.From, l.To, p.X, p.Y)
		}
	}

	// the closed curves of fig:gau-lines-count
	ccs := []Charge{{2, -1, 0}, {-1, 1, 0}}
	curves := []struct {
		name  string
		curve Curve
	}{
		{"S1", Blob(-1, 0, 0.5, nil, 720)},
		{"S2", Blob(1, 0, 0.42, nil, 720)},
		{"S3", Blob(0, 0, 2.25, [][3]float64{{0.12, 2, 0}, {0.06, 3, 1}}, 1440)},
		{"S4", Blob(-3.65, 0, 0.62, [][3]float64{{0.2, 2, 0.8}}, 720)},
	}
	var cb strings.Builder
	cb.WriteString(head + "curve,out,in,net,enclosed_charge,lines_per_unit_times_enclosed\n")
	for _, c := range curves {
		o, in := Crossings(countLines, c.curve)
		q := Enclosed(ccs, c.curve)
		r := CurveResult{c.name, o, in, o - in, q, 8 * q}
		sum.Curves = append(sum.Curves, r)
		fmt.Fprintf(&cb, "%s,%d,%d,%d,%g,%g\n", r.Name, r.Out, r.In, r.Net, r.Enclosed, r.Expected)
	}

	// zeros of the field
	sum.ZeroX = Bisect(func(x float64) float64 { ex, _, _ := Field(ccs, x, 0, 0); return ex }, 2, 50)
	sum.ZeroExact = 3 + 2*math.Sqrt2
	ex, ey, _ := Field([]Charge{{1, -1, 0}, {1, 1, 0}}, 0, 0, 0)
	sum.LikeMidField = math.Hypot(ex, ey)

	// equipotentials of the map of the flags, and the V = 0 circle of +2q and -q
	var eb strings.Builder
	eb.WriteString(head + "curve,v,closed,largest_dv,x,y\n")
	starts := equipotentialStarts(cs)
	for i, st := range starts {
		pts, closed, dv := Equipotential(cs, st.X, st.Y, big, *step*2, 40000)
		if closed {
			sum.EquipotentialV = math.Max(sum.EquipotentialV, dv/math.Abs(Potential(cs, st.X, st.Y, 0)))
		}
		v := Potential(cs, st.X, st.Y, 0)
		for _, p := range thin(pts, 0.04, view) {
			fmt.Fprintf(&eb, "%d,%.6g,%t,%.2e,%.5f,%.5f\n", i, v, closed, dv, p.X, p.Y)
		}
	}
	pts, _, _ := Equipotential(ccs, 3, 0, big, 0.01, 40000)
	sum.CircleCentre, sum.CircleRadius = 5.0/3, 4.0/3
	for _, p := range pts {
		sum.CircleError = math.Max(sum.CircleError, math.Abs(math.Hypot(p.X-5.0/3, p.Y)-4.0/3))
	}

	// the dipole: exact field against the far field, d = 1, p = 1
	dip := []Charge{{1, 0.5, 0}, {-1, -0.5, 0}}
	axis := func(z float64) float64 { e, _, _ := Field(dip, z, 0, 0); return e }
	bis := func(y float64) float64 { ex, _, _ := Field(dip, 0, y, 0); return -ex }
	slope := func(f func(float64) float64, r float64) float64 {
		h := 1e-4
		return (math.Log(math.Abs(f(r*(1+h)))) - math.Log(math.Abs(f(r*(1-h))))) / (math.Log(1+h) - math.Log(1-h))
	}
	var db strings.Builder
	db.WriteString(head + "r_over_d,axis_exact,axis_far,axis_ratio,bisector_exact,bisector_far,bisector_ratio,axis_slope\n")
	for i := 0; i <= 60; i++ {
		r := math.Pow(10, float64(i)/30) // 1 to 100
		if r < 0.6 {
			continue
		}
		a, b := axis(r), bis(r)
		fmt.Fprintf(&db, "%.6g,%.8g,%.8g,%.6f,%.8g,%.8g,%.6f,%.5f\n", r, a, 2/(r*r*r), a*r*r*r/2, b, 1/(r*r*r),
			b*r*r*r, slope(axis, r))
	}
	sum.AxisRatio5 = axis(5) * 125 / 2
	sum.BisectRatio5 = bis(5) * 125
	sum.Slope100 = slope(axis, 100)
	sum.SlopeNear = slope(func(z float64) float64 { return axis(0.5 + z) }, 0.01)

	// the flux through spheres and cubes, divided by 4 pi
	type fspec struct {
		name               string
		cs                 []Charge
		enclosed, expected float64
		f                  func([]Charge) float64
	}
	sphere := func(cx, cy, r float64) func([]Charge) float64 {
		return func(c []Charge) float64 { return SphereFlux(c, cx, cy, 0, r, *quad) / (4 * math.Pi) }
	}
	faces := func(x0, y0, z0, a float64, ks ...int) func([]Charge) float64 {
		return func(c []Charge) float64 {
			f, s := CubeFlux(c, x0, y0, z0, a, *quad), 0.0
			for _, k := range ks {
				s += f[k]
			}
			return s / (4 * math.Pi)
		}
	}
	dipole := []Charge{{1, -1, 0}, {-1, 1, 0}}
	fspecs := []fspec{
		{"sphere R=1, +1 off centre at (0.3, 0.2)", []Charge{{1, 0.3, 0.2}}, 1, 1, sphere(0, 0, 1)},
		{"sphere R=1, +1 outside at (1.5, 0)", []Charge{{1, 1.5, 0}}, 0, 0, sphere(0, 0, 1)},
		{"sphere R=3 round +2q and -q", ccs, 1, 1, sphere(0, 0, 3)},
		{"sphere R=1.5 round +2q only", ccs, 2, 2, sphere(-1, 0, 1.5)},
		{"sphere R=3 round the dipole", dipole, 0, 0, sphere(0, 0, 3)},
		{"cube, +1 at the centre, one face", []Charge{{1, 0, 0}}, 1, 1.0 / 6, faces(-1, -1, -1, 2, 1)},
		{"cube, +1 at the centre, all faces", []Charge{{1, 0, 0}}, 1, 1, faces(-1, -1, -1, 2, 0, 1, 2, 3, 4, 5)},
		{"cube, +1 at a corner, a far face", []Charge{{1, 0, 0}}, 1, 1.0 / 24, faces(0, 0, 0, 1, 1)},
		{"cube, +1 at a corner, a near face", []Charge{{1, 0, 0}}, 1, 0, faces(0, 0, 0, 1, 0)},
		{"cube, +1 outside, all faces", []Charge{{1, 2.5, 0.3}}, 0, 0, faces(-1, -1, -1, 2, 0, 1, 2, 3, 4, 5)},
	}
	// the map of the flags, in a sphere of radius 2 about the origin, when no charge is near the sphere
	if minDistToSphere(cs, 2) > 0.2 {
		q := 0.0
		for _, c := range cs {
			if math.Hypot(c.X, c.Y) < 2 {
				q += c.Q
			}
		}
		fspecs = append(fspecs, fspec{"sphere R=2, the map of the flags", cs, q, q, sphere(0, 0, 2)})
	}
	var fb strings.Builder
	fb.WriteString(head + "surface,enclosed_charge,flux_over_4pi,expected,error\n")
	for _, s := range fspecs {
		f := s.f(s.cs)
		r := FluxResult{s.name, s.enclosed, f, s.expected, f - s.expected}
		sum.Flux = append(sum.Flux, r)
		sum.FluxError = math.Max(sum.FluxError, math.Abs(r.Error))
		fmt.Fprintf(&fb, "%q,%g,%.12f,%.12f,%.2e\n", r.Name, r.Enclosed, r.Flux, r.Expected, r.Error)
	}

	files := map[string]string{"maps.csv": mb.String(), "lines.csv": lb.String(), "curves.csv": cb.String(),
		"equipotentials.csv": eb.String(), "dipole.csv": db.String(), "flux.csv": fb.String()}
	for name, text := range files {
		if err := write(*out, name, text); err != nil {
			return err
		}
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}

	for _, m := range sum.Maps {
		drift := "-"
		if m.Stream != nil {
			drift = fmt.Sprintf("%.1e", *m.Stream)
		}
		fmt.Fprintf(w, "%-12s %3d lines, from %v, to %v, far %d, short %d, crossings %d, stream drift %s\n", m.Name,
			m.Lines, m.Leave, m.Arrive, m.Far, m.Lost, m.Crossings, drift)
	}
	for _, c := range sum.Curves {
		fmt.Fprintf(w, "%s: out %d, in %d, net %d, 8 q_in = %g\n", c.Name, c.Out, c.In, c.Net, c.Expected)
	}
	fmt.Fprintf(w, "E = 0 at x = %.10f (3 + 2 sqrt 2 = %.10f); like charges, |E| at the midpoint %.1e\n", sum.ZeroX,
		sum.ZeroExact, sum.LikeMidField)
	fmt.Fprintf(w, "V = 0 curve of +2q, -q: circle about (5/3, 0) of radius 4/3 to %.1e; equipotentials dV/V %.1e\n",
		sum.CircleError, sum.EquipotentialV)
	fmt.Fprintf(w, "dipole at 5d: axis ratio %.4f, bisector ratio %.4f; slope %.4f at 100 d, %.4f near a charge\n",
		sum.AxisRatio5, sum.BisectRatio5, sum.Slope100, sum.SlopeNear)
	for _, f := range sum.Flux {
		fmt.Fprintf(w, "flux/4pi %-40s %.10f (expected %.6f, error %.1e)\n", f.Name, f.Flux, f.Expected, f.Error)
	}
	return nil
}

// minDistToSphere is the smallest distance of a charge from the sphere of radius r about the origin.
func minDistToSphere(cs []Charge, r float64) float64 {
	d := math.Inf(1)
	for _, c := range cs {
		d = math.Min(d, math.Abs(math.Hypot(c.X, c.Y)-r))
	}
	return d
}

// equipotentialStarts gives the starting points of the equipotentials of a map: points at 0.3, 0.6 and 1.0 times
// the distance to the nearest other charge, on the far side of each charge, or at 0.5, 1 and 2 for one charge.
func equipotentialStarts(cs []Charge) []Point {
	var out []Point
	for i, c := range cs {
		dmin, dx, dy := math.Inf(1), 1.0, 0.0
		for j, o := range cs {
			if j == i {
				continue
			}
			if d := math.Hypot(o.X-c.X, o.Y-c.Y); d < dmin {
				dmin, dx, dy = d, (c.X-o.X)/d, (c.Y-o.Y)/d
			}
		}
		if math.IsInf(dmin, 1) {
			dmin = 2
		}
		for _, f := range []float64{0.15, 0.3, 0.45} {
			out = append(out, Point{c.X + f*dmin*dx, c.Y + f*dmin*dy})
		}
	}
	return out
}

// write writes text to the file name in the folder dir.
func write(dir, name, text string) error {
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
