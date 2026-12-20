package main

import "math"

// Mu0 is the magnetic constant of CODATA 2018, in T m/A.
const Mu0 = 1.25663706212e-6

// Vec is a vector in space.
type Vec struct{ X, Y, Z float64 }

func (a Vec) Add(b Vec) Vec       { return Vec{a.X + b.X, a.Y + b.Y, a.Z + b.Z} }
func (a Vec) Sub(b Vec) Vec       { return Vec{a.X - b.X, a.Y - b.Y, a.Z - b.Z} }
func (a Vec) Scale(k float64) Vec { return Vec{k * a.X, k * a.Y, k * a.Z} }
func (a Vec) Dot(b Vec) float64   { return a.X*b.X + a.Y*b.Y + a.Z*b.Z }
func (a Vec) Cross(b Vec) Vec     { return Vec{a.Y*b.Z - a.Z*b.Y, a.Z*b.X - a.X*b.Z, a.X*b.Y - a.Y*b.X} }
func (a Vec) Norm() float64       { return math.Sqrt(a.Dot(a)) }

// Wire is a current I along a path, cut into short pieces: the piece k has the midpoint P[k] and the vector length
// DL[k] along the current.
type Wire struct {
	I     float64
	P, DL []Vec
}

// Add appends the pieces of w to the wire (with the same current).
func (w *Wire) Add(o Wire) {
	w.P = append(w.P, o.P...)
	w.DL = append(w.DL, o.DL...)
}

// B is the field at r by the law of Biot and Savart, the sum of mu0 I/(4 pi) dl x (r - p)/|r - p|^3 over the
// pieces (the midpoint rule).
func (w Wire) B(r Vec) Vec {
	var b Vec
	for k, p := range w.P {
		d := r.Sub(p)
		n := d.Norm()
		b = b.Add(w.DL[k].Cross(d).Scale(1 / (n * n * n)))
	}
	return b.Scale(Mu0 * w.I / (4 * math.Pi))
}

// Loop is a circle of the radius R about the z axis in the plane z = z0, cut into n pieces, with the current I
// counterclockwise seen from +z.
func Loop(I, R, z0 float64, n int) Wire {
	w := Wire{I: I, P: make([]Vec, n), DL: make([]Vec, n)}
	dp := 2 * math.Pi / float64(n)
	for k := range n {
		p := (float64(k) + 0.5) * dp
		s, c := math.Sincos(p)
		w.P[k] = Vec{R * c, R * s, z0}
		w.DL[k] = Vec{-R * s * dp, R * c * dp, 0}
	}
	return w
}

// Helix is a winding of the given turns on a cylinder of the radius R about the z axis, from z = -L/2 to L/2, cut
// into perTurn pieces in each turn.
func Helix(I, R, L float64, turns, perTurn int) Wire {
	n := turns * perTurn
	w := Wire{I: I, P: make([]Vec, n), DL: make([]Vec, n)}
	dp := 2 * math.Pi / float64(perTurn)
	rise := L / (2 * math.Pi * float64(turns)) // dz/dphi
	for k := range n {
		p := (float64(k) + 0.5) * dp
		s, c := math.Sincos(p)
		w.P[k] = Vec{R * c, R * s, -L/2 + rise*p}
		w.DL[k] = Vec{-R * s * dp, R * c * dp, rise * dp}
	}
	return w
}

// LoopAxis is the field of a loop on its axis at the distance z from its plane, mu0 I R^2/(2 (R^2 + z^2)^(3/2)).
func LoopAxis(I, R, z float64) float64 {
	return Mu0 * I * R * R / (2 * math.Pow(R*R+z*z, 1.5))
}

// SheetAxis is the field on the axis of a solenoid of n turns per metre, the radius R and the length L, centred at
// z = 0, as a current sheet: (mu0 n I/2)(cos a1 + cos a2).
func SheetAxis(I, n, R, L, z float64) float64 {
	a, b := z+L/2, z-L/2
	return Mu0 * n * I / 2 * (a/math.Hypot(R, a) - b/math.Hypot(R, b))
}

// Elliptic gives the complete elliptic integrals K(k) and E(k) of the modulus k by the arithmetic-geometric mean.
func Elliptic(k float64) (K, E float64) {
	a, b, c := 1.0, math.Sqrt(1-k*k), k
	sum, pow := c*c/2, 0.5
	for range 60 {
		if math.Abs(c) < 1e-17 {
			break
		}
		a, b, c = (a+b)/2, math.Sqrt(a*b), (a-b)/2
		pow *= 2
		sum += pow * c * c
	}
	K = math.Pi / (2 * a)
	return K, K * (1 - sum)
}

// LoopExact is the field of a loop of the radius R in the plane z = 0 at the distance rho from the axis and the
// height z, from the complete elliptic integrals: it gives B_rho and B_z.
func LoopExact(I, R, rho, z float64) (br, bz float64) {
	if rho == 0 {
		return 0, LoopAxis(I, R, z)
	}
	q := (R+rho)*(R+rho) + z*z
	m := (R-rho)*(R-rho) + z*z
	K, E := Elliptic(math.Sqrt(4 * R * rho / q))
	f := Mu0 * I / (2 * math.Pi * math.Sqrt(q))
	bz = f * (K + (R*R-rho*rho-z*z)/m*E)
	br = f * z / rho * (-K + (R*R+rho*rho+z*z)/m*E)
	return br, bz
}

// Helmholtz is two loops of the radius R at z = -d/2 and z = d/2 with the same current.
func Helmholtz(I, R, d float64, n int) Wire {
	w := Loop(I, R, -d/2, n)
	w.Add(Loop(I, R, d/2, n))
	return w
}

// HelmholtzCentre is the field at the centre of a Helmholtz pair (d = R), (4/5)^(3/2) mu0 I/R.
func HelmholtzCentre(I, R float64) float64 { return math.Pow(0.8, 1.5) * Mu0 * I / R }

// Reach gives the first distance s from 0 along a line at which |f(s) - 1| reaches tol: it steps by ds up to max and
// then bisects. It gives max if f stays within tol.
func Reach(f func(s float64) float64, tol, ds, max float64) float64 {
	for s := ds; s <= max; s += ds {
		if math.Abs(f(s)-1) >= tol {
			lo, hi := s-ds, s
			for range 60 {
				m := (lo + hi) / 2
				if math.Abs(f(m)-1) >= tol {
					hi = m
				} else {
					lo = m
				}
			}
			return (lo + hi) / 2
		}
	}
	return max
}

// Curvature is R^2 times the second derivative of f at 0, over f(0), by central differences at the steps R/100 and
// R/50, with Richardson's rule to remove the part of order h^2.
func Curvature(f func(float64) float64, R float64) float64 {
	f0 := f(0)
	d2 := func(h float64) float64 { return (f(h) + f(-h) - 2*f0) / (h * h) }
	h := R / 100
	return (4*d2(h) - d2(2*h)) / 3 * R * R / f0
}

// Peak is the largest B(z)/B(0) - 1 on the axis of two loops of the radius R at the spacing d, for 0 < z < d/2.
func Peak(I, R, d float64, n int) float64 {
	w := Helmholtz(I, R, d, n)
	b0 := w.B(Vec{}).Z
	p := 0.0
	for z := R / 2000; z < d/2; z += R / 2000 {
		p = math.Max(p, w.B(Vec{Z: z}).Z/b0-1)
	}
	return p
}

// BestSpacing is the spacing d/R, wider than R, at which the field on the axis rises above B(0) by tol times
// (1 - 1e-6) and no more: the spacing with the longest part of the axis within tol of B(0).
func BestSpacing(I, R, tol float64, n int) float64 {
	lo, hi := 1.0, 1.5
	for range 50 {
		m := (lo + hi) / 2
		if Peak(I, R, m*R, n) < tol*(1-1e-6) {
			lo = m
		} else {
			hi = m
		}
	}
	return lo
}
