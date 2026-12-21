// Package discbeta computes the moment of inertia factor of a uniform disc,
// I/(M R^2) = 1/2, in three ways, an example of F3 Chapter 4 (the problem
// exr:mul-go-disc). It counts the squares of a grid whose centres lie in the
// disc, it throws random points into the square round the disc, and it adds
// thin rings. The disc has the radius 1, so the factor is the mean of r^2
// over the disc.
package discbeta

import "math/rand/v2"

// Grid returns the factor from a grid of n by n squares over the square
// -1 <= x, y <= 1. It averages r^2 over the centres of the squares that lie
// in the disc, and it also returns their number.
func Grid(n int) (beta float64, count int) {
	// region grid
	h := 2 / float64(n)
	var sum float64
	for i := 0; i < n; i++ {
		x := -1 + (float64(i)+0.5)*h
		for j := 0; j < n; j++ {
			y := -1 + (float64(j)+0.5)*h
			if r2 := x*x + y*y; r2 < 1 {
				sum += r2
				count++
			}
		}
	}
	return sum / float64(count), count
	// endregion
}

// MonteCarlo returns the factor from n random points in the square
// -1 <= x, y <= 1, with a generator started from seed. It averages r^2 over
// the points that fall in the disc, and it also returns their number.
func MonteCarlo(n int, seed uint64) (beta float64, count int) {
	rng := rand.New(rand.NewPCG(seed, seed))
	var sum float64
	for k := 0; k < n; k++ {
		x := 2*rng.Float64() - 1
		y := 2*rng.Float64() - 1
		if r2 := x*x + y*y; r2 < 1 {
			sum += r2
			count++
		}
	}
	return sum / float64(count), count
}

// Rings returns the factor from n rings of equal width, each taken at its
// middle radius r with the area 2 pi r dr. The result is 1/2 - 1/(4 n^2).
func Rings(n int) float64 {
	dr := 1 / float64(n)
	var mass, inertia float64
	for i := 0; i < n; i++ {
		r := (float64(i) + 0.5) * dr
		mass += r * dr
		inertia += r * r * r * dr
	}
	return inertia / mass
}
