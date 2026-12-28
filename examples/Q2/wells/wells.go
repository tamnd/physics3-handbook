// Package wells finds the energy levels of a particle in any potential in
// one dimension, an example of Q2 Chapter 2 (sec:sst-matrix). The potential
// stands on a grid of points between two hard walls, as in eq:sst-grid.
// Below counts the levels under an energy, and Level finds one level by
// halving an interval.
package wells

import "math"

// Unit is hbar^2/(2 m_e) in eV nm^2, for energies in eV and lengths in nm.
const Unit = 0.0380998212

// region level

// Below counts the levels below the energy e. The list u holds the potential
// at the inner points of the grid, and eps is hbar^2/(2 m h^2).
func Below(e float64, u []float64, eps float64) int {
	n, last, psi := 0, 0.0, 1.0
	for _, uj := range u {
		next := (2+(uj-e)/eps)*psi - last // one step of the recurrence
		if (next < 0) != (psi < 0) {
			n++ // a node between two points
		}
		last, psi = psi, next
	}
	return n
}

// Level finds the level number n between the energies lo and hi.
func Level(n int, u []float64, eps, lo, hi float64) float64 {
	for i := 0; i < 60; i++ {
		mid := (lo + hi) / 2
		if Below(mid, u, eps) >= n {
			hi = mid
		} else {
			lo = mid
		}
	}
	return lo
}

// endregion

// Grid returns the potential at the inner points of a grid of the step h
// between hard walls at -w and w.
func Grid(w, h float64, potential func(x float64) float64) []float64 {
	u := make([]float64, int(math.Round(2*w/h))-1)
	for j := range u {
		u[j] = potential(-w + float64(j+1)*h)
	}
	return u
}

// Square is a well of the width a and the depth u0 around x = 0. A point on
// the edge gets the value edge.
func Square(a, u0, edge float64) func(x float64) float64 {
	return func(x float64) float64 {
		d := math.Abs(x) - a/2
		switch {
		case math.Abs(d) < 1e-9:
			return edge
		case d < 0:
			return 0
		}
		return u0
	}
}
