package main

import (
	"math"
	"sort"
)

// Pt is a point of the plane.
type Pt struct {
	X float64 `json:"x"`
	Y float64 `json:"y"`
}

// Grid holds the potential on the nodes (X0 + i H, Y0 + j H), i = 0..Nx-1, j = 0..Ny-1. The nodes on the edge of the
// box and the nodes marked Fixed (the electrodes) keep their values, and SOR relaxes the others. With MirrorX the
// edge i = 0 is a plane of symmetry with no field across it: its nodes are relaxed too, with the node i = -1 taken
// equal to the node i = 1.
type Grid struct {
	Nx, Ny  int
	X0, Y0  float64
	H       float64
	Phi     []float64
	Fixed   []bool
	MirrorX bool
}

// NewGrid makes a grid on the box [x0, x1] x [y0, y1] with the step h, with the potential 0 everywhere and the edge
// of the box fixed at 0 (except the edge x = x0 when mirror is true).
func NewGrid(x0, x1, y0, y1, h float64, mirror bool) *Grid {
	nx := int(math.Round((x1-x0)/h)) + 1
	ny := int(math.Round((y1-y0)/h)) + 1
	g := &Grid{Nx: nx, Ny: ny, X0: x0, Y0: y0, H: h, Phi: make([]float64, nx*ny), Fixed: make([]bool, nx*ny), MirrorX: mirror}
	for i := range nx {
		g.Fixed[g.K(i, 0)] = true
		g.Fixed[g.K(i, ny-1)] = true
	}
	for j := range ny {
		g.Fixed[g.K(nx-1, j)] = true
		if !mirror {
			g.Fixed[g.K(0, j)] = true
		}
	}
	return g
}

// K is the index of the node (i, j).
func (g *Grid) K(i, j int) int { return j*g.Nx + i }

// X and Y are the coordinates of the column i and the row j; I and J are the nearest column and row to x and y.
func (g *Grid) X(i int) float64     { return g.X0 + float64(i)*g.H }
func (g *Grid) Y(j int) float64     { return g.Y0 + float64(j)*g.H }
func (g *Grid) I(x float64) int     { return int(math.Round((x - g.X0) / g.H)) }
func (g *Grid) J(y float64) int     { return int(math.Round((y - g.Y0) / g.H)) }
func (g *Grid) At(i, j int) float64 { return g.Phi[g.K(i, j)] }

// Set fixes the node (i, j) at the potential v.
func (g *Grid) Set(i, j int, v float64) {
	k := g.K(i, j)
	g.Phi[k] = v
	g.Fixed[k] = true
}

// Strip fixes the nodes of the row nearest to y from x0 to x1 at v: a thin plate seen edge on.
func (g *Grid) Strip(x0, x1, y, v float64) {
	j := g.J(y)
	for i := max(g.I(x0), 0); i <= min(g.I(x1), g.Nx-1); i++ {
		g.Set(i, j, v)
	}
}

// Paint fixes at v the nodes inside a conductor.
func (g *Grid) Paint(inside func(Pt) bool, v float64) {
	for j := range g.Ny {
		for i := range g.Nx {
			if inside(Pt{g.X(i), g.Y(j)}) {
				g.Set(i, j, v)
			}
		}
	}
}

// Omega is the best SOR factor 2/(1 + sqrt(1 - rho^2)) for the Jacobi rate rho of the empty box.
func (g *Grid) Omega() float64 {
	mx, my := float64(g.Nx-1), float64(g.Ny-1)
	if g.MirrorX {
		mx *= 2
	}
	rho := (math.Cos(math.Pi/mx) + math.Cos(math.Pi/my)) / 2
	return 2 / (1 + math.Sqrt(1-rho*rho))
}

// Solve relaxes the free nodes by red-black SOR until the largest change in a sweep is less than tol, or for at most
// max sweeps. It gives the number of sweeps and the last largest change.
func (g *Grid) Solve(tol float64, max int) (int, float64) {
	w := g.Omega()
	nx, p := g.Nx, g.Phi
	big := 0.0
	for it := 1; it <= max; it++ {
		big = 0
		for c := range 2 {
			for j := 1; j < g.Ny-1; j++ {
				i := 1
				if g.MirrorX {
					i = 0
				}
				if (i+j)%2 != c {
					i++
				}
				for ; i < nx-1; i += 2 {
					k := j*nx + i
					if g.Fixed[k] {
						continue
					}
					l := k - 1
					if i == 0 {
						l = k + 1
					}
					d := (p[l]+p[k+1]+p[k-nx]+p[k+nx])/4 - p[k]
					p[k] += w * d
					if d < 0 {
						d = -d
					}
					if d > big {
						big = d
					}
				}
			}
		}
		if big < tol {
			return it, big
		}
	}
	return max, big
}

// res is 4 phi - (the four neighbours) at the node (i, j): the discrete flux of E out of its cell, that is the charge
// of the node over eps0 (for each unit of length along the third axis).
func (g *Grid) res(i, j int) float64 {
	k, nx := g.K(i, j), g.Nx
	l := k - 1
	if i == 0 {
		l = k + 1
	}
	return 4*g.Phi[k] - g.Phi[l] - g.Phi[k+1] - g.Phi[k-nx] - g.Phi[k+nx]
}

// Charge is Q/eps0 for each unit of length on the fixed nodes inside the box at the potential v. With MirrorX it is
// the charge of the whole conductor, the mirror half included. By Gauss's law on the grid it is the flux of E out of
// the conductor, so C = Q/V needs no other step.
func (g *Grid) Charge(v float64) float64 {
	q := 0.0
	for j := 1; j < g.Ny-1; j++ {
		for i := 0; i < g.Nx-1; i++ {
			k := g.K(i, j)
			if !g.Fixed[k] || g.Phi[k] != v || (i == 0 && !g.MirrorX) {
				continue
			}
			r := g.res(i, j)
			if g.MirrorX && i > 0 {
				r *= 2
			}
			q += r
		}
	}
	return q
}

// cell gives the index of the lower left node of the cell that holds p and the place of p in it.
func (g *Grid) cell(p Pt) (k int, tx, ty float64, ok bool) {
	fx, fy := (p.X-g.X0)/g.H, (p.Y-g.Y0)/g.H
	i, j := int(math.Floor(fx)), int(math.Floor(fy))
	if i < 0 || j < 0 || i >= g.Nx-1 || j >= g.Ny-1 {
		return 0, 0, 0, false
	}
	return g.K(i, j), fx - float64(i), fy - float64(j), true
}

// Pot is the potential at p, bilinear in the cell that holds p.
func (g *Grid) Pot(p Pt) float64 {
	k, tx, ty, ok := g.cell(p)
	if !ok {
		return math.NaN()
	}
	nx := g.Nx
	return g.Phi[k]*(1-tx)*(1-ty) + g.Phi[k+1]*tx*(1-ty) + g.Phi[k+nx]*(1-tx)*ty + g.Phi[k+nx+1]*tx*ty
}

// CellField is E = -grad phi of the bilinear potential in the cell that holds p. It uses only the four corners of
// the cell, so a field line next to a thin plate sees only the side of the plate that it is on.
func (g *Grid) CellField(p Pt) (Pt, bool) {
	k, tx, ty, ok := g.cell(p)
	if !ok {
		return Pt{}, false
	}
	nx := g.Nx
	p00, p10, p01, p11 := g.Phi[k], g.Phi[k+1], g.Phi[k+nx], g.Phi[k+nx+1]
	return Pt{-((p10-p00)*(1-ty) + (p11-p01)*ty) / g.H, -((p01-p00)*(1-tx) + (p11-p10)*tx) / g.H}, true
}

// nodeField is E at the node (i, j) from central differences (one-sided on the edge of the box).
func (g *Grid) nodeField(i, j int) Pt {
	il, ir, jd, ju := max(i-1, 0), min(i+1, g.Nx-1), max(j-1, 0), min(j+1, g.Ny-1)
	return Pt{-(g.At(ir, j) - g.At(il, j)) / (float64(ir-il) * g.H), -(g.At(i, ju) - g.At(i, jd)) / (float64(ju-jd) * g.H)}
}

// Field is E at p from the central differences at the four corners of its cell, interpolated bilinearly. It is
// smoother than CellField and is used for the size of the field away from thin plates.
func (g *Grid) Field(p Pt) (Pt, bool) {
	k, tx, ty, ok := g.cell(p)
	if !ok {
		return Pt{}, false
	}
	i, j := k%g.Nx, k/g.Nx
	e00, e10, e01, e11 := g.nodeField(i, j), g.nodeField(i+1, j), g.nodeField(i, j+1), g.nodeField(i+1, j+1)
	a, b, c, d := (1-tx)*(1-ty), tx*(1-ty), (1-tx)*ty, tx*ty
	return Pt{a*e00.X + b*e10.X + c*e01.X + d*e11.X, a*e00.Y + b*e10.Y + c*e01.Y + d*e11.Y}, true
}

// Box is a rectangle x0, x1, y0, y1.
type Box [4]float64

func (b Box) in(p Pt) bool { return p.X >= b[0] && p.X <= b[1] && p.Y >= b[2] && p.Y <= b[3] }

// exit is the point where the step from p (inside b) to q (outside) crosses the edge of b.
func (b Box) exit(p, q Pt) Pt {
	t := 1.0
	dx, dy := q.X-p.X, q.Y-p.Y
	if dx < 0 {
		t = math.Min(t, (b[0]-p.X)/dx)
	}
	if dx > 0 {
		t = math.Min(t, (b[1]-p.X)/dx)
	}
	if dy < 0 {
		t = math.Min(t, (b[2]-p.Y)/dy)
	}
	if dy > 0 {
		t = math.Min(t, (b[3]-p.Y)/dy)
	}
	return Pt{p.X + t*dx, p.Y + t*dy}
}

// Contour gives the lines phi = v in the box b by marching squares. Each cell with corners on both sides of v holds
// one piece of line (two in a saddle cell, joined as the mean of the corners says), with its ends on the cell edges
// at the linear zero; the pieces are then joined into polylines. A closed line ends with its first point.
func (g *Grid) Contour(v float64, b Box) [][]Pt {
	i0, i1 := max(0, int(math.Ceil((b[0]-g.X0)/g.H-1e-9))), min(g.Nx-1, int(math.Floor((b[1]-g.X0)/g.H+1e-9)))
	j0, j1 := max(0, int(math.Ceil((b[2]-g.Y0)/g.H-1e-9))), min(g.Ny-1, int(math.Floor((b[3]-g.Y0)/g.H+1e-9)))
	nx := g.Nx
	up := func(k int) bool { return g.Phi[k] >= v }
	// The edge from the node k to k+1 is 2k, the edge from k to k+nx is 2k+1.
	point := func(e int) Pt {
		k := e / 2
		k2 := k + 1
		if e%2 == 1 {
			k2 = k + nx
		}
		t := (v - g.Phi[k]) / (g.Phi[k2] - g.Phi[k])
		x, y := g.X(k%nx), g.Y(k/nx)
		if e%2 == 0 {
			return Pt{x + t*g.H, y}
		}
		return Pt{x, y + t*g.H}
	}
	nb := map[int][]int{}
	var order []int
	link := func(a, c int) {
		for _, e := range []int{a, c} {
			if _, ok := nb[e]; !ok {
				order = append(order, e)
			}
		}
		nb[a] = append(nb[a], c)
		nb[c] = append(nb[c], a)
	}
	for j := j0; j < j1; j++ {
		for i := i0; i < i1; i++ {
			k := g.K(i, j)
			c00, c10, c01, c11 := up(k), up(k+1), up(k+nx), up(k+nx+1)
			var es []int // bottom, right, top, left
			if c00 != c10 {
				es = append(es, 2*k)
			}
			if c10 != c11 {
				es = append(es, 2*(k+1)+1)
			}
			if c01 != c11 {
				es = append(es, 2*(k+nx))
			}
			if c00 != c01 {
				es = append(es, 2*k+1)
			}
			switch len(es) {
			case 2:
				link(es[0], es[1])
			case 4:
				mid := (g.Phi[k]+g.Phi[k+1]+g.Phi[k+nx]+g.Phi[k+nx+1])/4 >= v
				if mid == c00 {
					link(es[0], es[1])
					link(es[2], es[3])
				} else {
					link(es[0], es[3])
					link(es[1], es[2])
				}
			}
		}
	}
	sort.Ints(order)
	seen := map[int]bool{}
	var out [][]Pt
	walk := func(s int) {
		line := []Pt{point(s)}
		seen[s] = true
		cur := s
		for {
			next := -1
			for _, e := range nb[cur] {
				if !seen[e] {
					next = e
					break
				}
			}
			if next < 0 {
				break
			}
			line = append(line, point(next))
			seen[next] = true
			cur = next
		}
		if len(line) > 2 {
			for _, e := range nb[cur] {
				if e == s {
					line = append(line, line[0])
					break
				}
			}
		}
		out = append(out, line)
	}
	for _, e := range order { // the open lines first, from an end
		if !seen[e] && len(nb[e]) == 1 {
			walk(e)
		}
	}
	for _, e := range order { // then the closed lines
		if !seen[e] {
			walk(e)
		}
	}
	return out
}

// Trace follows a field line from p along E (dir = 1) or against E (dir = -1), with RK4 steps of the length ds on
// the unit vector of CellField. It stops where hit says that a step enters a conductor (at the point that hit gives),
// where the line leaves the box b (at the edge), where the field is zero, or after n steps.
func (g *Grid) Trace(p Pt, dir, ds float64, n int, b Box, hit func(p, q Pt) (Pt, bool)) []Pt {
	f := func(q Pt) (Pt, bool) {
		e, ok := g.CellField(q)
		m := math.Hypot(e.X, e.Y)
		if !ok || m < 1e-12 {
			return Pt{}, false
		}
		return Pt{dir * e.X / m, dir * e.Y / m}, true
	}
	step := func(p, k Pt, s float64) Pt { return Pt{p.X + s*k.X, p.Y + s*k.Y} }
	line := []Pt{p}
	for range n {
		k1, ok1 := f(p)
		if !ok1 {
			break
		}
		k2, ok2 := f(step(p, k1, ds/2))
		if !ok2 {
			break
		}
		k3, ok3 := f(step(p, k2, ds/2))
		if !ok3 {
			break
		}
		k4, ok4 := f(step(p, k3, ds))
		if !ok4 {
			break
		}
		q := Pt{p.X + ds/6*(k1.X+2*k2.X+2*k3.X+k4.X), p.Y + ds/6*(k1.Y+2*k2.Y+2*k3.Y+k4.Y)}
		if h, ok := hit(p, q); ok {
			return append(line, h)
		}
		if !b.in(q) {
			return append(line, b.exit(p, q))
		}
		line = append(line, q)
		p = q
	}
	return line
}

// Thin keeps the first and the last point of a line and the points at least d from the last point kept.
func Thin(line []Pt, d float64) []Pt {
	if len(line) < 3 {
		return line
	}
	out := []Pt{line[0]}
	for _, p := range line[1 : len(line)-1] {
		q := out[len(out)-1]
		if math.Hypot(p.X-q.X, p.Y-q.Y) >= d {
			out = append(out, p)
		}
	}
	return append(out, line[len(line)-1])
}

// Seeds gives n points on the polyline at equal steps of the flux: the flux density at the point k of the line is
// dens[k], and the points are at the fractions (k + 1/2)/n of the total, with the total.
func Seeds(line []Pt, dens []float64, n int) ([]Pt, float64) {
	cum := make([]float64, len(line))
	for i := 1; i < len(line); i++ {
		a, b := line[i-1], line[i]
		cum[i] = cum[i-1] + (dens[i-1]+dens[i])/2*math.Hypot(b.X-a.X, b.Y-a.Y)
	}
	total := cum[len(cum)-1]
	var out []Pt
	i := 1
	for k := range n {
		f := (float64(k) + 0.5) / float64(n) * total
		for i < len(cum)-1 && cum[i] < f {
			i++
		}
		t := 0.0
		if cum[i] > cum[i-1] {
			t = (f - cum[i-1]) / (cum[i] - cum[i-1])
		}
		a, b := line[i-1], line[i]
		out = append(out, Pt{a.X + t*(b.X-a.X), a.Y + t*(b.Y-a.Y)})
	}
	return out, total
}
