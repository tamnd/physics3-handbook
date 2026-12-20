package main

import "math"

// The constants of CODATA 2018, the values that E1 uses.
const (
	Eps0 = 8.8541878128e-12 // F/m
	Mu0  = 1.25663706212e-6 // N/A^2
)

// C0 is the speed 1/sqrt(eps0 mu0), in m/s.
func C0() float64 { return 1 / math.Sqrt(Eps0*Mu0) }

// Grid holds Ex and By on a line of N cells by the method of Yee. Ex is at the nodes z = i dz (i = 0 to N) and at the
// times n dt; By is at the middles of the cells, z = (j + 1/2) dz (j = 0 to N - 1), and at the times (n + 1/2) dt.
// Bold keeps By at (n - 1/2) dt, for the energy. The material has the relative permittivity EpsR at each node and the
// relative permeability MuR at each middle. The ends are perfect conductors (Ex = 0), or with Open, the first-order
// absorbing condition of Mur.
type Grid struct {
	N      int
	Dz, Dt float64
	EpsR   []float64
	MuR    []float64
	E      []float64 // V/m
	B      []float64 // T
	Bold   []float64 // T
	Open   bool
	Steps  int
}

// NewGrid makes a grid of n cells of length dz with the time step courant dz/c0. epsR and muR give the relative
// permittivity and permeability at the position z (in m); nil means 1.
func NewGrid(n int, dz, courant float64, epsR, muR func(z float64) float64) *Grid {
	g := &Grid{N: n, Dz: dz, Dt: courant * dz / C0(), EpsR: make([]float64, n+1), MuR: make([]float64, n),
		E: make([]float64, n+1), B: make([]float64, n), Bold: make([]float64, n)}
	for i := range g.EpsR {
		g.EpsR[i] = 1
		if epsR != nil {
			g.EpsR[i] = epsR(float64(i) * dz)
		}
	}
	for j := range g.MuR {
		g.MuR[j] = 1
		if muR != nil {
			g.MuR[j] = muR((float64(j) + 0.5) * dz)
		}
	}
	return g
}

// Courant is c0 dt/dz.
func (g *Grid) Courant() float64 { return C0() * g.Dt / g.Dz }

// speedB is the speed of light at the middle j, from MuR there and the mean of EpsR at the two nodes beside it.
func (g *Grid) speedB(j int) float64 {
	return C0() / math.Sqrt(g.MuR[j]*(g.EpsR[j]+g.EpsR[j+1])/2)
}

// SetPulse puts a pulse that moves along +z: Ex = f(z - z0) at t = 0, and By = Ex/v at the time +dt/2, where v is
// the local speed. A pulse with f = 0 at the ends of the grid and in a uniform material then moves
// without a second pulse going the other way.
func (g *Grid) SetPulse(f func(s float64) float64, z0 float64) {
	for i := range g.E {
		g.E[i] = f(float64(i)*g.Dz - z0)
	}
	g.E[0], g.E[g.N] = 0, 0
	for j := range g.B {
		z, v := (float64(j)+0.5)*g.Dz, g.speedB(j)
		g.B[j] = f(z-z0-v*g.Dt/2) / v
		// By at -dt/2 from the step of the method itself, so that the invariant holds from the start
		g.Bold[j] = g.B[j] + g.Dt/g.Dz*(g.E[j+1]-g.E[j])
	}
	g.Steps = 0
}

// Advance makes one step: Ex from n dt to (n + 1) dt from the change of By across each node, then By from
// (n + 1/2) dt to (n + 3/2) dt from the change of Ex across each cell.
func (g *Grid) Advance() {
	e1, eN := g.E[1], g.E[g.N-1]
	for i := 1; i < g.N; i++ {
		h1 := g.B[i] / (Mu0 * g.MuR[i])
		h0 := g.B[i-1] / (Mu0 * g.MuR[i-1])
		g.E[i] -= g.Dt / (Eps0 * g.EpsR[i] * g.Dz) * (h1 - h0)
	}
	if g.Open {
		// Mur: the wave at the end moves out at the local speed v, so E0 at n+1 is E1 at n, to first order
		k0 := (g.speedB(0)*g.Dt - g.Dz) / (g.speedB(0)*g.Dt + g.Dz)
		kN := (g.speedB(g.N-1)*g.Dt - g.Dz) / (g.speedB(g.N-1)*g.Dt + g.Dz)
		g.E[0] = e1 + k0*(g.E[1]-g.E[0])
		g.E[g.N] = eN + kN*(g.E[g.N-1]-g.E[g.N])
	}
	copy(g.Bold, g.B)
	for j := 0; j < g.N; j++ {
		g.B[j] -= g.Dt / g.Dz * (g.E[j+1] - g.E[j])
	}
	g.Steps++
}

// Time is the time of Ex, n dt, in s.
func (g *Grid) Time() float64 { return float64(g.Steps) * g.Dt }

// eDensity is the electric energy of node i, eps E^2/2 times its share of the length (half a cell at the ends).
func (g *Grid) eDensity(i int) float64 {
	w := g.Dz
	if i == 0 || i == g.N {
		w /= 2
	}
	return Eps0 * g.EpsR[i] * g.E[i] * g.E[i] / 2 * w
}

// Energy is the energy for each unit of area, in J/m^2, between the nodes i0 and i1 (i1 included). The magnetic part
// takes B at the time n dt as the mean of the two half steps.
func (g *Grid) Energy(i0, i1 int) float64 {
	s := 0.0
	for i := max(i0, 0); i <= min(i1, g.N); i++ {
		s += g.eDensity(i)
	}
	for j := max(i0, 0); j < min(i1, g.N); j++ {
		b := (g.B[j] + g.Bold[j]) / 2
		s += b * b / (2 * Mu0 * g.MuR[j]) * g.Dz
	}
	return s
}

// Invariant is the energy of the method of Yee, with B^{n+1/2} B^{n-1/2} in place of B^2. With conducting ends it does
// not change from step to step (to round-off) when courant <= 1.
func (g *Grid) Invariant() float64 {
	s := 0.0
	for i := range g.E {
		s += g.eDensity(i)
	}
	for j := range g.B {
		s += g.B[j] * g.Bold[j] / (2 * Mu0 * g.MuR[j]) * g.Dz
	}
	return s
}

// Centroid is the mean position of the electric energy between the nodes i0 and i1, in m.
func (g *Grid) Centroid(i0, i1 int) float64 {
	s, sz := 0.0, 0.0
	for i := max(i0, 0); i <= min(i1, g.N); i++ {
		u := g.eDensity(i)
		s += u
		sz += u * float64(i) * g.Dz
	}
	return sz / s
}

// Peak is the value of Ex with the largest size between the nodes i0 and i1, with its sign, and its node.
func (g *Grid) Peak(i0, i1 int) (float64, int) {
	best, at := 0.0, i0
	for i := max(i0, 0); i <= min(i1, g.N); i++ {
		if math.Abs(g.E[i]) > math.Abs(best) {
			best, at = g.E[i], i
		}
	}
	return best, at
}

// Width is the full width at half height of |Ex| about the peak between the nodes i0 and i1, in m, with linear
// interpolation between the nodes.
func (g *Grid) Width(i0, i1 int) float64 {
	p, at := g.Peak(i0, i1)
	h := math.Abs(p) / 2
	a := func(i int) float64 { return math.Abs(g.E[i]) }
	l := at
	for l > max(i0, 0) && a(l-1) >= h {
		l--
	}
	r := at
	for r < min(i1, g.N) && a(r+1) >= h {
		r++
	}
	zl, zr := float64(l), float64(r)
	if l > max(i0, 0) {
		zl -= (a(l) - h) / (a(l) - a(l-1))
	}
	if r < min(i1, g.N) {
		zr += (a(r) - h) / (a(r) - a(r+1))
	}
	return (zr - zl) * g.Dz
}

// PhaseSpeed is the speed of a sine wave with cells cells to the wavelength on the grid, divided by the speed v of the
// material: sin(omega dt/2) = s sin(k dz/2) with s = v dt/dz. It is 1 for s = 1, and less than 1 for s < 1. For s > 1
// and the shortest waves there is no real omega: the wave grows.
func PhaseSpeed(cells, s float64) float64 {
	kdz := 2 * math.Pi / cells
	wdt := 2 * math.Asin(s*math.Sin(kdz/2))
	return wdt / (s * kdz)
}

// Growth is the factor by which the shortest standing wave of a box of n cells grows in each step for s > 1: with
// s' = s cos(pi/(2n)), the factor is (s' + sqrt(s'^2 - 1))^2. It is 1 when s' <= 1.
func Growth(s float64, n int) float64 {
	se := s * math.Cos(math.Pi/(2*float64(n)))
	if se <= 1 {
		return 1
	}
	r := se + math.Sqrt(se*se-1)
	return r * r
}

// Reflection gives the factors r and t of Ex for a wave that goes from the material (eps1, mu1) into (eps2, mu2), with
// the impedance Z proportional to sqrt(mu/eps): r = (Z2 - Z1)/(Z2 + Z1) and t = 2 Z2/(Z2 + Z1).
func Reflection(eps1, mu1, eps2, mu2 float64) (r, t float64) {
	z1, z2 := math.Sqrt(mu1/eps1), math.Sqrt(mu2/eps2)
	return (z2 - z1) / (z2 + z1), 2 * z2 / (z2 + z1)
}
