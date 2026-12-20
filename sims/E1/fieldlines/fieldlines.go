package main

import (
	"math"
	"sort"
)

// Charge is a point charge in the plane z = 0. The units are those of the drawings of E1, Chapter 2: the charge in
// units of q, the distance in units of d, and k = 1, so the field of a charge Q at the distance r is Q/r^2 and the
// flux of the field out of a closed surface is 4 pi times the charge inside.
type Charge struct {
	Q, X, Y float64
}

// Field is the Coulomb field at (x, y, z) of the charges, with k = 1.
func Field(cs []Charge, x, y, z float64) (ex, ey, ez float64) {
	for _, c := range cs {
		dx, dy := x-c.X, y-c.Y
		d2 := dx*dx + dy*dy + z*z
		f := c.Q / (d2 * math.Sqrt(d2))
		ex += f * dx
		ey += f * dy
		ez += f * z
	}
	return
}

// Potential is the potential at (x, y, z) of the charges, with k = 1 and V = 0 far away.
func Potential(cs []Charge, x, y, z float64) float64 {
	v := 0.0
	for _, c := range cs {
		dx, dy := x-c.X, y-c.Y
		v += c.Q / math.Sqrt(dx*dx+dy*dy+z*z)
	}
	return v
}

// Stream is sum Q_i (x - x_i)/r_i, which is constant along each field line in the plane when all the charges lie
// on the x axis: the flux of E through the circle of the point turned round the axis is 2 pi (Q - Stream) up to a
// constant. It is a check of the traced lines that does not use the tracer.
func Stream(cs []Charge, x, y float64) float64 {
	s := 0.0
	for _, c := range cs {
		dx, dy := x-c.X, y-c.Y
		s += c.Q * dx / math.Hypot(dx, dy)
	}
	return s
}

// Box is the region where the lines are followed: x from X0 to X1 and y from Y0 to Y1.
type Box struct{ X0, X1, Y0, Y1 float64 }

func (b Box) in(x, y float64) bool { return x >= b.X0 && x <= b.X1 && y >= b.Y0 && y <= b.Y1 }

// dir is the unit vector of sign*E in the plane, or ok = false where E = 0.
func dir(cs []Charge, x, y, sign float64) (ux, uy float64, ok bool) {
	ex, ey, _ := Field(cs, x, y, 0)
	n := math.Hypot(ex, ey)
	if n == 0 || math.IsNaN(n) {
		return 0, 0, false
	}
	return sign * ex / n, sign * ey / n, true
}

// Point is a point of a line in the plane.
type Point struct{ X, Y float64 }

// Trace follows a field line from (x, y) along E (sign = 1) or against it (sign = -1) by RK4 steps of
// dr/ds = E/|E| (eq:efl-line-ode). The step is h times the distance to the nearest charge, but not less than h, so
// it is fine near the charges and coarse far away where the lines are straight. The line stops within stop of a
// charge other than the one it started from (end is the index of that charge), outside the box (end = -1), at a
// point where E = 0 (end = -2), or after nmax steps (end = -3).
func Trace(cs []Charge, x, y, sign float64, box Box, h, stop float64, nmax int) (pts []Point, end int) {
	pts = []Point{{x, y}}
	for n := 0; n < nmax; n++ {
		dmin := math.Inf(1)
		for _, c := range cs {
			dmin = math.Min(dmin, math.Hypot(x-c.X, y-c.Y))
		}
		hh := h * math.Max(1, dmin)
		k1x, k1y, ok1 := dir(cs, x, y, sign)
		k2x, k2y, ok2 := dir(cs, x+hh/2*k1x, y+hh/2*k1y, sign)
		k3x, k3y, ok3 := dir(cs, x+hh/2*k2x, y+hh/2*k2y, sign)
		k4x, k4y, ok4 := dir(cs, x+hh*k3x, y+hh*k3y, sign)
		if !(ok1 && ok2 && ok3 && ok4) {
			return pts, -2
		}
		x += hh * (k1x + 2*k2x + 2*k3x + k4x) / 6
		y += hh * (k1y + 2*k2y + 2*k3y + k4y) / 6
		pts = append(pts, Point{x, y})
		if n > 2 {
			for i, c := range cs {
				if math.Hypot(x-c.X, y-c.Y) < stop {
					return pts, i
				}
			}
		}
		if !box.in(x, y) {
			return pts, -1
		}
	}
	return pts, -3
}

// Line is a traced field line, oriented along E. From is the charge where it starts and To the charge where it
// ends; -1 means far away (outside the box), -2 a line that stopped short (at E = 0 or after nmax steps), and -4 a
// line traced back from a negative charge that reached a positive charge.
type Line struct {
	From, To int
	Pts      []Point
}

// Lines traces the lines of a map as the figures of the chapter do: perUnit lines for each unit of |Q| start on a
// circle of radius r0 round each positive charge, evenly in angle at (j + 1/2 + offset) 2 pi/n, and follow E. When
// the net charge is negative, the negative charges also send lines back against E, in the directions that no line
// from a positive charge reached, so that each charge has lines in proportion to its size.
func Lines(cs []Charge, perUnit float64, box Box, r0, h, offset float64, nmax int) []Line {
	var out []Line
	qpos, qneg := 0.0, 0.0
	for _, c := range cs {
		if c.Q > 0 {
			qpos += c.Q
		} else {
			qneg -= c.Q
		}
	}
	arrived := make(map[int][]float64)
	for i, c := range cs {
		if c.Q <= 0 {
			continue
		}
		n := int(math.Round(perUnit * c.Q))
		for j := 0; j < n; j++ {
			a := 2 * math.Pi * (float64(j) + 0.5 + offset) / float64(n)
			pts, end := Trace(cs, c.X+r0*math.Cos(a), c.Y+r0*math.Sin(a), 1, box, h, r0, nmax)
			if end < 0 {
				end = -1
			} else {
				p := pts[len(pts)-1]
				arrived[end] = append(arrived[end], math.Atan2(p.Y-cs[end].Y, p.X-cs[end].X))
			}
			out = append(out, Line{From: i, To: end, Pts: pts})
		}
	}
	if qneg > qpos+1e-9 || qpos == 0 {
		for i, c := range cs {
			if c.Q >= 0 {
				continue
			}
			// the charge needs n lines and has len(arrived[i]); the rest start in the free directions, the slots
			// farthest from the lines that arrived
			n := int(math.Round(perUnit * -c.Q))
			type slot struct{ a, gap float64 }
			var slots []slot
			for j := 0; j < n; j++ {
				a := 2 * math.Pi * (float64(j) + 0.5 + offset) / float64(n)
				gap := math.Pi
				for _, g := range arrived[i] {
					gap = math.Min(gap, math.Abs(math.Remainder(a-g, 2*math.Pi)))
				}
				slots = append(slots, slot{a, gap})
			}
			sort.SliceStable(slots, func(a, b int) bool { return slots[a].gap > slots[b].gap })
			for _, sl := range slots[:max(0, n-len(arrived[i]))] {
				pts, end := Trace(cs, c.X+r0*math.Cos(sl.a), c.Y+r0*math.Sin(sl.a), -1, box, h, r0, nmax)
				for l, r := 0, len(pts)-1; l < r; l, r = l+1, r-1 {
					pts[l], pts[r] = pts[r], pts[l]
				}
				if end < -1 {
					end = -2
				} else if end >= 0 {
					end = -4 // a backward line that reached a positive charge; it should not happen
				}
				out = append(out, Line{From: end, To: i, Pts: pts})
			}
		}
	}
	return out
}

// Equipotential follows the curve V = const through (x, y) by RK4 steps along E turned by 90 degrees, until it
// comes back to the start after at least one half turn of the angle about its centre, or leaves the box, or after
// nmax steps. It returns the points, whether the curve closed, and the largest |V - V(start)| on it.
func Equipotential(cs []Charge, x, y float64, box Box, h float64, nmax int) (pts []Point, closed bool, dv float64) {
	v0 := Potential(cs, x, y, 0)
	pts = []Point{{x, y}}
	x0, y0 := x, y
	perp := func(x, y float64) (float64, float64, bool) {
		ux, uy, ok := dir(cs, x, y, 1)
		return -uy, ux, ok
	}
	length := 0.0
	for n := 0; n < nmax; n++ {
		k1x, k1y, ok1 := perp(x, y)
		k2x, k2y, ok2 := perp(x+h/2*k1x, y+h/2*k1y)
		k3x, k3y, ok3 := perp(x+h/2*k2x, y+h/2*k2y)
		k4x, k4y, ok4 := perp(x+h*k3x, y+h*k3y)
		if !(ok1 && ok2 && ok3 && ok4) {
			return pts, false, dv
		}
		x += h * (k1x + 2*k2x + 2*k3x + k4x) / 6
		y += h * (k1y + 2*k2y + 2*k3y + k4y) / 6
		length += h
		pts = append(pts, Point{x, y})
		dv = math.Max(dv, math.Abs(Potential(cs, x, y, 0)-v0))
		if length > 4*h && math.Hypot(x-x0, y-y0) < h {
			return pts, true, dv
		}
		if !box.in(x, y) {
			return pts, false, dv
		}
	}
	return pts, false, dv
}

// GaussLegendre returns the n nodes and weights of Gauss-Legendre quadrature on [-1, 1], by Newton's method on the
// Legendre polynomial P_n.
func GaussLegendre(n int) (x, w []float64) {
	x = make([]float64, n)
	w = make([]float64, n)
	for i := 0; i < (n+1)/2; i++ {
		z := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
		var dp float64
		for it := 0; it < 100; it++ {
			p0, p1 := 1.0, z
			for k := 2; k <= n; k++ {
				p0, p1 = p1, ((2*float64(k)-1)*z*p1-(float64(k)-1)*p0)/float64(k)
			}
			if n == 1 {
				p0, p1 = 1, z
			}
			dp = float64(n) * (z*p1 - p0) / (z*z - 1)
			dz := p1 / dp
			z -= dz
			if math.Abs(dz) < 1e-16 {
				break
			}
		}
		x[i], x[n-1-i] = -z, z
		w[i] = 2 / ((1 - z*z) * dp * dp)
		w[n-1-i] = w[i]
	}
	return x, w
}

// SphereFlux is the flux of E out of the sphere of radius r about (cx, cy, cz), by Gauss-Legendre quadrature with n
// points in cos(theta) and the trapezoid rule with 2n points in phi.
func SphereFlux(cs []Charge, cx, cy, cz, r float64, n int) float64 {
	u, wu := GaussLegendre(n)
	m := 2 * n
	sum := 0.0
	for i, ct := range u {
		st := math.Sqrt(1 - ct*ct)
		for j := 0; j < m; j++ {
			ph := 2 * math.Pi * (float64(j) + 0.5) / float64(m)
			nx, ny, nz := st*math.Cos(ph), st*math.Sin(ph), ct
			ex, ey, ez := Field(cs, cx+r*nx, cy+r*ny, cz+r*nz)
			sum += wu[i] * (ex*nx + ey*ny + ez*nz)
		}
	}
	return sum * r * r * 2 * math.Pi / float64(m)
}

// CubeFlux is the flux of E out of each face of the cube [x0, x0+a] x [y0, y0+a] x [z0, z0+a], in the order -x, +x,
// -y, +y, -z, +z, by Gauss-Legendre quadrature with n by n points on each face.
func CubeFlux(cs []Charge, x0, y0, z0, a float64, n int) [6]float64 {
	u, wu := GaussLegendre(n)
	var f [6]float64
	for face := 0; face < 6; face++ {
		axis, side := face/2, face%2
		sign := float64(2*side - 1)
		s := 0.0
		for i := range u {
			for j := range u {
				p := [3]float64{x0, y0, z0}
				q := [2]float64{(u[i] + 1) / 2 * a, (u[j] + 1) / 2 * a}
				k := 0
				for d := 0; d < 3; d++ {
					if d == axis {
						p[d] += float64(side) * a
					} else {
						p[d] += q[k]
						k++
					}
				}
				e := [3]float64{}
				e[0], e[1], e[2] = Field(cs, p[0], p[1], p[2])
				s += wu[i] * wu[j] * sign * e[axis]
			}
		}
		f[face] = s * a * a / 4
	}
	return f
}

// Curve is a closed curve in the plane as a polygon.
type Curve []Point

// Inside tells whether (x, y) is inside the polygon, by the even-odd rule.
func (c Curve) Inside(x, y float64) bool {
	in := false
	for i, j := 0, len(c)-1; i < len(c); j, i = i, i+1 {
		a, b := c[i], c[j]
		if (a.Y > y) != (b.Y > y) && x < (b.X-a.X)*(y-a.Y)/(b.Y-a.Y)+a.X {
			in = !in
		}
	}
	return in
}

// Blob is the closed curve r(t) = r0 (1 + sum A cos(k t + p)) about (cx, cy), with n points; bumps are (A, k, p).
func Blob(cx, cy, r0 float64, bumps [][3]float64, n int) Curve {
	c := make(Curve, n)
	for i := range c {
		t := 2 * math.Pi * float64(i) / float64(n)
		r := 1.0
		for _, b := range bumps {
			r += b[0] * math.Cos(b[1]*t+b[2])
		}
		c[i] = Point{cx + r0*r*math.Cos(t), cy + r0*r*math.Sin(t)}
	}
	return c
}

// Crossings counts the crossings of the lines through the closed curve: out from inside to outside, in from
// outside to inside, along each line in the direction of E.
func Crossings(lines []Line, c Curve) (out, in int) {
	for _, l := range lines {
		was := c.Inside(l.Pts[0].X, l.Pts[0].Y)
		for _, p := range l.Pts[1:] {
			now := c.Inside(p.X, p.Y)
			if was && !now {
				out++
			} else if !was && now {
				in++
			}
			was = now
		}
	}
	return
}

// Enclosed is the charge inside the closed curve.
func Enclosed(cs []Charge, c Curve) float64 {
	q := 0.0
	for _, ch := range cs {
		if c.Inside(ch.X, ch.Y) {
			q += ch.Q
		}
	}
	return q
}

// Bisect finds a root of f between a and b, where f(a) and f(b) differ in sign.
func Bisect(f func(float64) float64, a, b float64) float64 {
	fa := f(a)
	for i := 0; i < 200; i++ {
		m := (a + b) / 2
		fm := f(m)
		if fm == 0 || b-a < 1e-15*math.Max(1, math.Abs(m)) {
			return m
		}
		if (fm > 0) == (fa > 0) {
			a, fa = m, fm
		} else {
			b = m
		}
	}
	return (a + b) / 2
}
