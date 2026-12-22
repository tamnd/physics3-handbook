// Package cubeflux checks the divergence theorem on the cube
// -1 <= x, y, z <= 1, an example of F3 Chapter 8 (the problem
// exr:ith-go-cube). It adds the flux out of the six faces by the midpoint
// rule, it adds the fluxes out of the n^3 small cubes of a grid, and it adds
// the divergence over the same small cubes. The first two sums agree for
// every n, because the flux through each inner face cancels between the two
// small cubes that share it.
package cubeflux

import "math"

// Field is a vector field in space. It returns the three components of the
// field at the point (x, y, z).
type Field func(x, y, z float64) (fx, fy, fz float64)

// Faces returns the flux of f out of the cube, from an n by n grid of
// squares on each face, each square taken at its centre.
func Faces(f Field, n int) float64 {
	h := 2 / float64(n)
	var sum float64
	for i := 0; i < n; i++ {
		u := -1 + (float64(i)+0.5)*h
		for j := 0; j < n; j++ {
			v := -1 + (float64(j)+0.5)*h
			xp, _, _ := f(1, u, v)
			xm, _, _ := f(-1, u, v)
			_, yp, _ := f(u, 1, v)
			_, ym, _ := f(u, -1, v)
			_, _, zp := f(u, v, 1)
			_, _, zm := f(u, v, -1)
			sum += (xp - xm + yp - ym + zp - zm) * h * h
		}
	}
	return sum
}

// CellFlux returns the flux of f out of the small cube of side h centred at
// (x, y, z), with each of its six faces taken at its centre.
func CellFlux(f Field, x, y, z, h float64) float64 {
	d := h / 2
	xp, _, _ := f(x+d, y, z)
	xm, _, _ := f(x-d, y, z)
	_, yp, _ := f(x, y+d, z)
	_, ym, _ := f(x, y-d, z)
	_, _, zp := f(x, y, z+d)
	_, _, zm := f(x, y, z-d)
	return (xp - xm + yp - ym + zp - zm) * h * h
}

// Cells returns the sum of the fluxes out of the n^3 small cubes of side
// 2/n that fill the cube, each found by CellFlux.
func Cells(f Field, n int) float64 {
	// region cells
	h := 2 / float64(n)
	var sum float64
	for i := 0; i < n; i++ {
		x := -1 + (float64(i)+0.5)*h
		for j := 0; j < n; j++ {
			y := -1 + (float64(j)+0.5)*h
			for k := 0; k < n; k++ {
				z := -1 + (float64(k)+0.5)*h
				sum += CellFlux(f, x, y, z, h)
			}
		}
	}
	return sum
	// endregion
}

// Volume returns the midpoint sum of the divergence div over the n^3 small
// cubes, each with the volume (2/n)^3.
func Volume(div func(x, y, z float64) float64, n int) float64 {
	h := 2 / float64(n)
	var sum float64
	for i := 0; i < n; i++ {
		x := -1 + (float64(i)+0.5)*h
		for j := 0; j < n; j++ {
			y := -1 + (float64(j)+0.5)*h
			for k := 0; k < n; k++ {
				z := -1 + (float64(k)+0.5)*h
				sum += div(x, y, z)
			}
		}
	}
	return sum * h * h * h
}

// Cubic is the field (x^3, y^3, z^3). Its flux out of the cube is 24.
func Cubic(x, y, z float64) (fx, fy, fz float64) {
	return x * x * x, y * y * y, z * z * z
}

// CubicDiv is the divergence of Cubic, 3(x^2 + y^2 + z^2).
func CubicDiv(x, y, z float64) float64 {
	return 3 * (x*x + y*y + z*z)
}

// Charge returns the field (r - p)/|r - p|^3 of a point charge at
// p = (px, py, pz), in units with q/(4 pi epsilon_0) = 1. Its flux out of a
// closed surface is 4 pi when p is inside and 0 when p is outside. Its
// divergence is 0 at every other point.
func Charge(px, py, pz float64) Field {
	return func(x, y, z float64) (fx, fy, fz float64) {
		dx, dy, dz := x-px, y-py, z-pz
		r := math.Sqrt(dx*dx + dy*dy + dz*dz)
		r3 := r * r * r
		return dx / r3, dy / r3, dz / r3
	}
}
