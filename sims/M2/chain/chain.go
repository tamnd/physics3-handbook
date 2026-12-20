package main

import (
	"math"
	"sort"
)

// Chain is a line of beads joined by springs. Mass[j] is the mass of bead j, and Spring[j] is the spring constant
// of the spring on the left of bead j. In a chain with fixed ends there are len(Mass) + 1 springs, the last on the
// right of the last bead, and both ends are held at rest. In a ring (Ring true) there are len(Mass) springs, and
// Spring[0] joins the last bead to the first.
type Chain struct {
	Mass   []float64
	Spring []float64
	Ring   bool
}

// Uniform gives a chain of n equal beads of mass m and equal springs k with fixed ends.
func Uniform(n int, m, k float64) Chain {
	c := Chain{Mass: make([]float64, n), Spring: make([]float64, n+1)}
	for j := range c.Mass {
		c.Mass[j] = m
	}
	for j := range c.Spring {
		c.Spring[j] = k
	}
	return c
}

// Diatomic gives a ring of n cells, each a bead of mass m1 and a bead of mass m2, with equal springs k.
func Diatomic(n int, m1, m2, k float64) Chain {
	c := Chain{Mass: make([]float64, 2*n), Spring: make([]float64, 2*n), Ring: true}
	for j := range c.Mass {
		c.Mass[j] = m1
		if j%2 == 1 {
			c.Mass[j] = m2
		}
		c.Spring[j] = k
	}
	return c
}

// right is the spring on the right of bead j.
func (c Chain) right(j int) float64 {
	if c.Ring {
		return c.Spring[(j+1)%len(c.Mass)]
	}
	return c.Spring[j+1]
}

// Force gives the spring forces on the beads for the displacements x.
func (c Chain) Force(x []float64) []float64 {
	n := len(x)
	f := make([]float64, n)
	for j := range n {
		var l, r float64 // the neighbours, 0 at a fixed end
		if j > 0 {
			l = x[j-1]
		} else if c.Ring {
			l = x[n-1]
		}
		if j < n-1 {
			r = x[j+1]
		} else if c.Ring {
			r = x[0]
		}
		f[j] = c.Spring[j]*(l-x[j]) + c.right(j)*(r-x[j])
	}
	return f
}

// Dynamical gives the symmetric matrix D = M^{-1/2} K M^{-1/2}, whose eigenvalues are the squares of the normal-mode
// angular frequencies. K is the stiffness matrix: the force on the beads is -K x.
func (c Chain) Dynamical() [][]float64 {
	n := len(c.Mass)
	d := make([][]float64, n)
	for i := range d {
		d[i] = make([]float64, n)
	}
	for j := range n {
		d[j][j] += (c.Spring[j] + c.right(j)) / c.Mass[j]
		if j+1 < n || c.Ring && n > 2 {
			i := (j + 1) % n
			v := -c.right(j) / math.Sqrt(c.Mass[j]*c.Mass[i])
			d[j][i] += v
			d[i][j] += v
		} else if c.Ring && n == 2 && j == 1 {
			// two beads in a ring are joined by both springs
			v := -(c.Spring[0] + c.Spring[1]) / math.Sqrt(c.Mass[0]*c.Mass[1])
			d[0][1], d[1][0] = v, v
		}
	}
	return d
}

// Jacobi finds the eigenvalues and the eigenvectors of the symmetric matrix a by cyclic Jacobi rotations. It gives
// the eigenvalues in increasing order and the eigenvectors as the columns of v (v[i][k] is component i of vector k).
func Jacobi(a [][]float64) (vals []float64, v [][]float64) {
	n := len(a)
	b := make([][]float64, n)
	v = make([][]float64, n)
	for i := range n {
		b[i] = append([]float64(nil), a[i]...)
		v[i] = make([]float64, n)
		v[i][i] = 1
	}
	for sweep := 0; sweep < 100; sweep++ {
		off, scale := 0.0, 0.0
		for i := range n {
			for j := range n {
				if i != j {
					off += b[i][j] * b[i][j]
				}
				scale += b[i][j] * b[i][j]
			}
		}
		if off <= 1e-30*scale {
			break
		}
		for p := 0; p < n-1; p++ {
			for q := p + 1; q < n; q++ {
				if b[p][q] == 0 {
					continue
				}
				theta := (b[q][q] - b[p][p]) / (2 * b[p][q])
				t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				cs := 1 / math.Sqrt(t*t+1)
				sn := t * cs
				for k := range n {
					bkp, bkq := b[k][p], b[k][q]
					b[k][p], b[k][q] = cs*bkp-sn*bkq, sn*bkp+cs*bkq
				}
				for k := range n {
					bpk, bqk := b[p][k], b[q][k]
					b[p][k], b[q][k] = cs*bpk-sn*bqk, sn*bpk+cs*bqk
				}
				for k := range n {
					vkp, vkq := v[k][p], v[k][q]
					v[k][p], v[k][q] = cs*vkp-sn*vkq, sn*vkp+cs*vkq
				}
			}
		}
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(x, y int) bool { return b[idx[x]][idx[x]] < b[idx[y]][idx[y]] })
	vals = make([]float64, n)
	sv := make([][]float64, n)
	for i := range n {
		sv[i] = make([]float64, n)
	}
	for k, i := range idx {
		vals[k] = b[i][i]
		for r := range n {
			sv[r][k] = v[r][i]
		}
	}
	return vals, sv
}

// Modes gives the normal-mode angular frequencies of the chain in increasing order and the mode shapes: shape[k][j]
// is the displacement of bead j in mode k, scaled so that sum_j m_j shape[k][j]^2 = 1.
func (c Chain) Modes() (omega []float64, shape [][]float64) {
	vals, v := Jacobi(c.Dynamical())
	n := len(vals)
	omega = make([]float64, n)
	shape = make([][]float64, n)
	for k := range n {
		omega[k] = math.Sqrt(math.Max(vals[k], 0))
		shape[k] = make([]float64, n)
		for j := range n {
			shape[k][j] = v[j][k] / math.Sqrt(c.Mass[j])
		}
	}
	return omega, shape
}

// UniformOmega is the exact angular frequency of mode n (from 1) of a uniform chain of N beads with fixed ends,
// 2 sqrt(k/m) sin(n pi/(2(N+1))).
func UniformOmega(n, N int, m, k float64) float64 {
	return 2 * math.Sqrt(k/m) * math.Sin(float64(n)*math.Pi/float64(2*(N+1)))
}

// Lattice is the dispersion relation of the infinite uniform chain with spacing a, 2 sqrt(k/m) |sin(q a/2)|.
func Lattice(q, a, m, k float64) float64 { return 2 * math.Sqrt(k/m) * math.Abs(math.Sin(q*a/2)) }

// GroupVelocity is d omega/d q of the uniform chain, a sqrt(k/m) cos(q a/2), for 0 <= q a <= pi.
func GroupVelocity(q, a, m, k float64) float64 { return a * math.Sqrt(k/m) * math.Cos(q*a/2) }

// DiatomicOmega gives the two branches of the diatomic chain with cell length a at the wave number q:
// omega^2 = k (1/m1 + 1/m2) -+ k sqrt((1/m1 + 1/m2)^2 - 4 sin^2(q a/2)/(m1 m2)).
func DiatomicOmega(q, a, m1, m2, k float64) (acoustic, optical float64) {
	s := 1/m1 + 1/m2
	r := math.Sqrt(math.Max(s*s-4*math.Pow(math.Sin(q*a/2), 2)/(m1*m2), 0))
	return math.Sqrt(math.Max(k*(s-r), 0)), math.Sqrt(k * (s + r))
}

// Decay gives the decay per bead mu of the motion x_j ~ (-1)^j e^{-mu j} of a uniform chain driven above the
// cut-off 2 sqrt(k/m): cosh(mu) = m omega^2/(2 k) - 1. It is 0 below the cut-off.
func Decay(omega, m, k float64) float64 {
	c := m*omega*omega/(2*k) - 1
	if c <= 1 {
		return 0
	}
	return math.Acosh(c)
}

// State is the displacements and the velocities of the beads.
type State struct{ X, V []float64 }

// Step moves the chain one step h by velocity Verlet, with the left end of a fixed chain moved as drive(t) (nil for
// a fixed end). Verlet keeps the energy to order h^2 with no drift.
func (c Chain) Step(s State, t, h float64, drive func(float64) float64) State {
	n := len(s.X)
	acc := func(x []float64, t float64) []float64 {
		f := c.Force(x)
		if drive != nil {
			f[0] += c.Spring[0] * drive(t)
		}
		for j := range f {
			f[j] /= c.Mass[j]
		}
		return f
	}
	a0 := acc(s.X, t)
	v := make([]float64, n)
	x := make([]float64, n)
	for j := range n {
		v[j] = s.V[j] + h/2*a0[j]
		x[j] = s.X[j] + h*v[j]
	}
	a1 := acc(x, t+h)
	for j := range n {
		v[j] += h / 2 * a1[j]
	}
	return State{x, v}
}

// Energy is the kinetic and the spring energy of a chain with fixed ends at rest.
func (c Chain) Energy(s State) float64 {
	n := len(s.X)
	e := 0.0
	for j := range n {
		e += c.Mass[j] * s.V[j] * s.V[j] / 2
	}
	for j := 0; j <= n; j++ {
		if c.Ring && j == n {
			break
		}
		var l, r float64
		if j > 0 {
			l = s.X[j-1]
		} else if c.Ring {
			l = s.X[n-1]
		}
		if j < n {
			r = s.X[j]
		}
		e += c.Spring[j] * (r - l) * (r - l) / 2
	}
	return e
}

// ModalMotion gives the exact motion of a chain from the start s0 as a sum of its normal modes, at the time t.
// It also gives the energy of each mode.
func ModalMotion(c Chain, omega []float64, shape [][]float64, s0 State, t float64) (State, []float64) {
	n := len(omega)
	x := make([]float64, n)
	v := make([]float64, n)
	en := make([]float64, n)
	for k := range n {
		var q0, p0 float64 // the mode coordinates: q = sum_j m_j shape_kj x_j
		for j := range n {
			q0 += c.Mass[j] * shape[k][j] * s0.X[j]
			p0 += c.Mass[j] * shape[k][j] * s0.V[j]
		}
		w := omega[k]
		en[k] = (p0*p0 + w*w*q0*q0) / 2
		var q, p float64
		if w > 0 {
			sn, cs := math.Sincos(w * t)
			q, p = q0*cs+p0/w*sn, -q0*w*sn+p0*cs
		} else {
			q, p = q0+p0*t, p0
		}
		for j := range n {
			x[j] += q * shape[k][j]
			v[j] += p * shape[k][j]
		}
	}
	return State{x, v}, en
}
