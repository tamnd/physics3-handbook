package main

import "math"

// The tolerance and the most sweeps of SOR for all the problems (the potentials are of order 1).
const (
	tol   = 1e-11
	sweep = 400000
)

// Coax is the test against an exact case: the coaxial cylinders r = a at the potential 1 and r = b at 0, where
// phi = ln(b/r)/ln(b/a) and C/eps0 = 2 pi/ln(b/a) for each unit of length. The grid is the box [-1, 1]^2 with n
// cells on a side. With exact true, the nodes with r <= a or r >= b are fixed at the exact phi (continued past the
// conductors), so only the five-point formula makes the error, of order h^2. With exact false, the nodes are fixed
// at 1 and at 0 (staircase conductors), and the shape of the staircase adds an error of order h. It gives the largest
// error of phi on the free nodes, C over the exact C (from the charge on the inner conductor, staircase only) and
// the sweeps.
func Coax(n int, a, b float64, exact bool) (maxErr, cRatio float64, sweeps int) {
	h := 2 / float64(n)
	g := NewGrid(-1, 1, -1, 1, h, false)
	phi := func(r float64) float64 { return math.Log(b/r) / math.Log(b/a) }
	for j := range g.Ny {
		for i := range g.Nx {
			r := math.Hypot(g.X(i), g.Y(j))
			switch {
			case r <= a && exact:
				g.Set(i, j, phi(math.Max(r, a/2)))
			case r <= a:
				g.Set(i, j, 1)
			case r >= b && exact:
				g.Set(i, j, phi(r))
			case r >= b:
				g.Set(i, j, 0)
			}
		}
	}
	sweeps, _ = g.Solve(tol, sweep)
	for j := range g.Ny {
		for i := range g.Nx {
			if !g.Fixed[g.K(i, j)] {
				maxErr = math.Max(maxErr, math.Abs(g.At(i, j)-phi(math.Hypot(g.X(i), g.Y(j)))))
			}
		}
	}
	if !exact {
		cRatio = g.Charge(1) / (2 * math.Pi / math.Log(b/a))
	}
	return maxErr, cRatio, sweeps
}

// PlateRatio is C d/(eps0 w) of two thin plates of width w at y = +-1/2 (d = 1) at the potentials +-1/2, in a
// grounded square box |x|, |y| <= l, with the grid step h. By the symmetry it solves the quarter x >= 0, y >= 0 only:
// phi = 0 on y = 0, and no field across x = 0.
func PlateRatio(w, l, h float64) (float64, int) {
	g := NewGrid(0, l, 0, l, h, true)
	g.Strip(0, w/2, 0.5, 0.5)
	n, _ := g.Solve(tol, sweep)
	return g.Charge(0.5) / w, n
}

// Free is the free-space ratio C d/(eps0 w) from the grid: PlateRatio for three steps h (in the box l1 = w + 2) and
// for three boxes l1, 2 l1, 4 l1 (with the largest step), each set of three taken to its limit by Richardson's
// rule with the order that the three values show.
type Free struct {
	W      float64    `json:"w_over_d"`
	Steps  [3]float64 `json:"steps"`
	ByStep [3]float64 `json:"by_step"`
	OrderH float64    `json:"order_h"`
	Boxes  [3]float64 `json:"boxes"`
	ByBox  [3]float64 `json:"by_box"`
	OrderL float64    `json:"order_l"`
	Ratio  float64    `json:"ratio"`
}

// limit takes three values at the steps s, s/2, s/4 (of a quantity with the error c s^p) to s = 0, with the p
// that they show.
func limit(v [3]float64) (lim, p float64) {
	p = math.Log2((v[0] - v[1]) / (v[1] - v[2]))
	return v[2] + (v[2]-v[1])/(math.Pow(2, p)-1), p
}

// FreeRatio runs the grid study of Free for the width w (in units of d).
func FreeRatio(w float64, steps [3]float64) Free {
	f := Free{W: w, Steps: steps}
	l1 := w + 2
	f.Boxes = [3]float64{l1, 2 * l1, 4 * l1}
	for i := range 3 {
		f.ByStep[i], _ = PlateRatio(w, l1, steps[i])
		f.ByBox[i], _ = PlateRatio(w, f.Boxes[i], steps[0])
	}
	var lh, ll float64
	lh, f.OrderH = limit(f.ByStep)
	ll, f.OrderL = limit([3]float64{f.ByBox[2], f.ByBox[1], f.ByBox[0]}) // the error falls as the box grows
	f.OrderL = -f.OrderL
	f.Ratio = lh + ll - f.ByBox[0]
	return f
}

// Strips is C d/(eps0 w) of two thin strips of width w at y = +-1/2 (d = 1) in free space by the method of moments.
// The upper strip has the charge density sigma_k on each of its n panels (the panel ends at x = -(w/2) cos(pi k/n),
// closer at the edges where sigma grows), the lower strip has -sigma at the mirror places, and the potential
// -(1/(2 pi eps0)) times the sum of sigma ln r is set to 1/2 at the middle of each panel of the upper strip.
func Strips(w float64, n int) float64 {
	xs := make([]float64, n+1)
	for k := range n + 1 {
		xs[k] = -w / 2 * math.Cos(math.Pi*float64(k)/float64(n))
	}
	// F is the integral of ln sqrt(u^2 + y^2) du.
	F := func(u, y float64) float64 {
		if y == 0 {
			if u == 0 {
				return 0
			}
			return u*math.Log(math.Abs(u)) - u
		}
		return u*math.Log(math.Hypot(u, y)) - u + y*math.Atan(u/y)
	}
	a := make([][]float64, n)
	rhs := make([]float64, n)
	for i := range n {
		xi := (xs[i] + xs[i+1]) / 2
		a[i] = make([]float64, n)
		for k := range n {
			u0, u1 := xs[k]-xi, xs[k+1]-xi
			a[i][k] = ((F(u1, 1) - F(u0, 1)) - (F(u1, 0) - F(u0, 0))) / (2 * math.Pi)
		}
		rhs[i] = 0.5
	}
	sigma := gauss(a, rhs)
	q := 0.0
	for k := range n {
		q += sigma[k] * (xs[k+1] - xs[k])
	}
	return q / w
}

// gauss solves a x = b by Gaussian elimination with partial pivoting (a and b are overwritten).
func gauss(a [][]float64, b []float64) []float64 {
	n := len(b)
	for c := range n {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(a[r][c]) > math.Abs(a[p][c]) {
				p = r
			}
		}
		a[c], a[p] = a[p], a[c]
		b[c], b[p] = b[p], b[c]
		for r := c + 1; r < n; r++ {
			m := a[r][c] / a[c][c]
			for k := c; k < n; k++ {
				a[r][k] -= m * a[c][k]
			}
			b[r] -= m * b[c]
		}
	}
	x := make([]float64, n)
	for r := n - 1; r >= 0; r-- {
		s := b[r]
		for k := r + 1; k < n; k++ {
			s -= a[r][k] * x[k]
		}
		x[r] = s / a[r][r]
	}
	return x
}

// Palmer is the large w/d form of the ratio, 1 + (d/(pi w)) (1 + ln(2 pi w/d)).
func Palmer(w float64) float64 { return 1 + (1+math.Log(2*math.Pi*w))/(math.Pi*w) }

// Capacitor is the full grid of two plates of width W at y = +-D/2 at +-1/2 (so V = 1) in the grounded box
// |x|, |y| <= L, for the figure.
type Capacitor struct {
	W, D, L float64
	G       *Grid
	Sweeps  int
}

// NewCapacitor sets up and solves the capacitor.
func NewCapacitor(w, d, l, h float64) *Capacitor {
	g := NewGrid(-l, l, -l, l, h, false)
	g.Strip(-w/2, w/2, d/2, 0.5)
	g.Strip(-w/2, w/2, -d/2, -0.5)
	n, _ := g.Solve(tol, sweep)
	return &Capacitor{W: w, D: d, L: l, G: g, Sweeps: n}
}

// Ratio is C d/(eps0 w) in the box.
func (c *Capacitor) Ratio() float64 { return c.G.Charge(0.5) * c.D / c.W }

// Faces gives, at the nodes of the positive plate, the charge density on its inner face (towards the other plate)
// and on its outer face, in units of eps0 V/d: sigma = eps0 E at each face, from the step of phi to the next node.
func (c *Capacitor) Faces() (xs, in, out []float64) {
	g := c.G
	j := g.J(c.D / 2)
	for i := g.I(-c.W / 2); i <= g.I(c.W/2); i++ {
		xs = append(xs, g.X(i))
		in = append(in, (0.5-g.At(i, j-1))/g.H*c.D)
		out = append(out, (0.5-g.At(i, j+1))/g.H*c.D)
	}
	return xs, in, out
}

// Lines gives n field lines from the positive plate to the negative plate (or to the edge of the view b), with
// their starts on the two faces of the positive plate at equal steps of the flux: each face gets its share of the
// n lines.
func (c *Capacitor) Lines(n int, b Box) [][]Pt {
	xs, in, out := c.Faces()
	g, yp, a := c.G, c.D/2, c.W/2
	tot := 0.0
	for k := 1; k < len(xs); k++ {
		tot += (in[k] + in[k-1] + out[k] + out[k-1]) / 2 * g.H
	}
	hit := func(p, q Pt) (Pt, bool) { // the step crosses the negative plate
		if (p.Y+yp)*(q.Y+yp) > 0 {
			return Pt{}, false
		}
		t := (-yp - p.Y) / (q.Y - p.Y)
		x := p.X + t*(q.X-p.X)
		return Pt{x, -yp}, math.Abs(x) <= a+1e-9
	}
	var lines [][]Pt
	for _, face := range []struct {
		dens []float64
		dy   float64
	}{{in, -1e-9}, {out, 1e-9}} {
		line := make([]Pt, len(xs))
		for k, x := range xs {
			line[k] = Pt{x, yp + face.dy}
		}
		sum := 0.0
		for k := 1; k < len(xs); k++ {
			sum += (face.dens[k] + face.dens[k-1]) / 2 * g.H
		}
		m := int(math.Round(sum / tot * float64(n)))
		seeds, _ := Seeds(line, face.dens, m)
		for _, s := range seeds {
			lines = append(lines, g.Trace(s, 1, g.H/2, 40000, b, hit))
		}
	}
	return lines
}

// Drop is a conductor with a sharp point: the convex hull of the circle of radius R about C and the point Tip on
// the x axis, the circle with two straight flanks that meet at the tip.
type Drop struct {
	C      Pt
	R      float64
	Tip    Pt
	T1, T2 Pt // the points where the flanks touch the circle
}

// NewDrop makes the drop.
func NewDrop(c Pt, r float64, tip Pt) Drop {
	d := math.Hypot(tip.X-c.X, tip.Y-c.Y)
	al := math.Acos(r / d)
	return Drop{C: c, R: r, Tip: tip, T1: Pt{c.X + r*math.Cos(al), c.Y + r*math.Sin(al)},
		T2: Pt{c.X + r*math.Cos(al), c.Y - r*math.Sin(al)}}
}

// HalfAngle is half the angle of the tip, asin(R/|Tip - C|).
func (d Drop) HalfAngle() float64 { return math.Asin(d.R / math.Hypot(d.Tip.X-d.C.X, d.Tip.Y-d.C.Y)) }

// Inside says if p is in the drop: in the circle or in the triangle Tip, T1, T2.
func (d Drop) Inside(p Pt) bool {
	if math.Hypot(p.X-d.C.X, p.Y-d.C.Y) <= d.R {
		return true
	}
	cross := func(a, b Pt) float64 { return (b.X-a.X)*(p.Y-a.Y) - (b.Y-a.Y)*(p.X-a.X) }
	s1, s2, s3 := cross(d.Tip, d.T1), cross(d.T1, d.T2), cross(d.T2, d.Tip)
	return (s1 >= 0 && s2 >= 0 && s3 >= 0) || (s1 <= 0 && s2 <= 0 && s3 <= 0)
}

// Sharp is the full grid of the drop at the potential 1 in the grounded box |x|, |y| <= L.
type Sharp struct {
	D      Drop
	L      float64
	G      *Grid
	Sweeps int
}

// NewSharp sets up and solves the drop in its box.
func NewSharp(d Drop, l, h float64) *Sharp {
	g := NewGrid(-l, l, -l, l, h, false)
	g.Paint(d.Inside, 1)
	n, _ := g.Solve(tol, sweep)
	return &Sharp{D: d, L: l, G: g, Sweeps: n}
}

// Ring gives the closed equipotential phi = v round the drop, from the point where it crosses the x axis beyond
// the tip, in the direction of the positive y first (counterclockwise).
func (s *Sharp) Ring(v float64) []Pt {
	var ring []Pt
	for _, l := range s.G.Contour(v, Box{-s.L, s.L, -s.L, s.L}) {
		if len(l) > len(ring) && l[0] == l[len(l)-1] {
			ring = l
		}
	}
	ring = ring[:len(ring)-1]
	n := len(ring)
	area := 0.0
	for i := range n {
		a, b := ring[i], ring[(i+1)%n]
		area += a.X*b.Y - b.X*a.Y
	}
	if area < 0 {
		for i, j := 0, n-1; i < j; i, j = i+1, j-1 {
			ring[i], ring[j] = ring[j], ring[i]
		}
	}
	for i := range n {
		a, b := ring[i], ring[(i+1)%n]
		if a.X > s.D.C.X && a.Y < 0 && b.Y >= 0 {
			t := -a.Y / (b.Y - a.Y)
			start := Pt{a.X + t*(b.X-a.X), 0}
			out := []Pt{start}
			for k := 1; k <= n; k++ {
				p := ring[(i+k)%n]
				if p != start {
					out = append(out, p)
				}
			}
			return append(out, start)
		}
	}
	return nil
}

// Surface is the size of E (Field) at the points of a line.
func (s *Sharp) Surface(line []Pt) []float64 {
	out := make([]float64, len(line))
	for k, p := range line {
		e, _ := s.G.Field(p)
		out[k] = math.Hypot(e.X, e.Y)
	}
	return out
}

// Lines gives n field lines from the drop to the edge of the view b, with their starts at equal steps of the flux
// on the equipotential phi = v close to the drop: each line is traced back to the surface and out to the view.
func (s *Sharp) Lines(n int, v float64, b Box) [][]Pt {
	g := s.G
	ring := s.Ring(v)
	seeds, _ := Seeds(ring, s.Surface(ring), n)
	hit := func(p, q Pt) (Pt, bool) {
		if !s.D.Inside(q) {
			return Pt{}, false
		}
		for range 40 {
			m := Pt{(p.X + q.X) / 2, (p.Y + q.Y) / 2}
			if s.D.Inside(m) {
				q = m
			} else {
				p = m
			}
		}
		return p, true
	}
	none := func(p, q Pt) (Pt, bool) { return Pt{}, false }
	var lines [][]Pt
	for _, sd := range seeds {
		back := g.Trace(sd, -1, g.H/2, 4000, b, hit)
		fwd := g.Trace(sd, 1, g.H/2, 40000, b, none)
		line := make([]Pt, 0, len(back)+len(fwd))
		for k := len(back) - 1; k > 0; k-- {
			line = append(line, back[k])
		}
		lines = append(lines, append(line, fwd...))
	}
	return lines
}
