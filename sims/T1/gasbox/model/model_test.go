package model

import (
	"math"
	"testing"
)

func box(t *testing.T, n int, phi float64, seed uint64) *Box {
	t.Helper()
	b, err := New(n, phi, seed)
	if err != nil {
		t.Fatal(err)
	}
	return b
}

func run(t *testing.T, b *Box, dt float64) {
	t.Helper()
	if err := b.Run(dt, 5_000_000); err != nil {
		t.Fatal(err)
	}
}

// One disc that runs along a line pushes the walls by hand: a disc with vx alone hits a wall each s/vx.
func TestOneDisc(t *testing.T) {
	b := box(t, 1, 0.01, 1)
	b.VX[0], b.VY[0] = 2, 0
	b.plan()
	s := 1 - 2*b.Rad
	run(t, b, 10*s/2) // from the middle: hits after half a crossing, then one each crossing
	if b.Hits != 10 || math.Abs(b.Push-10*2*2) > 1e-12 {
		t.Errorf("%d hits and the push %g, want 10 and 40", b.Hits, b.Push)
	}
	if math.Abs(b.X[0]-0.5) > 1e-12 || b.Y[0] != 0.5 {
		t.Errorf("the disc is at %g, %g, want the middle", b.X[0], b.Y[0])
	}
}

// A hit keeps the energy and the momentum, and two discs head on trade their velocities.
func TestKick(t *testing.T) {
	b := box(t, 2, 0.02, 1)
	b.X[0], b.Y[0], b.X[1], b.Y[1] = 0.3, 0.5, 0.7, 0.5
	b.VX[0], b.VY[0], b.VX[1], b.VY[1] = 1, 0, -0.5, 0
	b.plan()
	run(t, b, 0.4)
	if b.Pairs != 1 || math.Abs(b.VX[0]+0.5) > 1e-12 || math.Abs(b.VX[1]-1) > 1e-12 {
		t.Errorf("after %d hits: %g and %g, want -0.5 and 1", b.Pairs, b.VX[0], b.VX[1])
	}
}

// The energy stays the same, no disc leaves the box and no two overlap.
func TestKeeps(t *testing.T) {
	b := box(t, 200, 0.2, 3)
	for range 20 {
		run(t, b, 0.1)
		if e := b.Energy(); math.Abs(e-1) > 1e-11 {
			t.Fatalf("the energy is %.15g", e)
		}
		for i := range b.X {
			for _, x := range []float64{b.X[i], b.Y[i]} {
				if x < b.Rad-1e-12 || x > 1-b.Rad+1e-12 {
					t.Fatalf("disc %d is at %g", i, x)
				}
			}
			for j := range i {
				if d := math.Hypot(b.X[i]-b.X[j], b.Y[i]-b.Y[j]); d < 2*b.Rad-1e-11 {
					t.Fatalf("the discs %d and %d overlap: %g < %g", i, j, d, 2*b.Rad)
				}
			}
		}
	}
	if b.Pairs < 2000 {
		t.Errorf("only %d hits", b.Pairs)
	}
}

// With all velocities turned round, the gas goes back to its start.
func TestReverse(t *testing.T) {
	a, b := box(t, 100, 0.02, 5), box(t, 100, 0.02, 5)
	run(t, b, 0.3)
	if b.Pairs < 50 {
		t.Fatalf("only %d hits", b.Pairs)
	}
	b.Reverse()
	run(t, b, 0.3)
	for i := range a.X {
		if d := math.Hypot(a.X[i]-b.X[i], a.Y[i]-b.Y[i]); d > 1e-6 {
			t.Fatalf("disc %d comes back %g from its start", i, d)
		}
	}
}

// The pressure: at 0.25 percent of the area the ideal-gas law within 2 percent, and from 1 to 10 percent the
// formula of Henderson. At 1 percent the formula is 2.0 percent above the ideal gas.
func TestPressure(t *testing.T) {
	for _, c := range []struct{ phi, time, tol float64 }{{0.0025, 50, 0.01}, {0.01, 50, 0.01}, {0.05, 20, 0.015}, {0.1, 15, 0.02}} {
		b := box(t, 400, c.phi, 7)
		run(t, b, 2)
		from := b.Reset()
		run(t, b, c.time)
		z, want := b.Z(from), Henderson(b.Fraction())
		t.Logf("phi %.4f: Z = %.4f, Henderson %.4f, %d hits on the walls, %d of pairs", c.phi, z, want, b.Hits, b.Pairs)
		if math.Abs(z/want-1) > c.tol {
			t.Errorf("phi %g: Z = %.4f, want %.4f", c.phi, z, want)
		}
		if c.phi <= 0.0025 && math.Abs(z-1) > 0.02 {
			t.Errorf("phi %g: Z = %.4f, want 1 within 2 percent", c.phi, z)
		}
	}
}

// Discs gather at a hard wall, so the middle of a small box is thinner than the mean, and the pressure is below that of
// a wide gas. The gap grows with the length of the walls for the area, so it is twice as large for a quarter of the
// discs.
func TestWalls(t *testing.T) {
	var gap [2]float64
	for i, n := range []int{50, 200} {
		b := box(t, n, 0.2, 7)
		run(t, b, 2)
		from := b.Reset()
		run(t, b, 100/float64(1+3*i))
		gap[i] = 1 - b.Z(from)/Henderson(b.Fraction())
	}
	t.Logf("50 discs: %.4f below Henderson, 200 discs: %.4f", gap[0], gap[1])
	if q := gap[0] / gap[1]; q < 1.5 || q > 2.7 {
		t.Errorf("the ratio of the gaps is %.2f, want about 2", q)
	}
}

// The speeds pass the chi-square test of the law of the plane at the 1 percent level, 36.19 for 19 degrees of
// freedom. At the start they fail it, and speeds from the law of space fail it too.
func TestSpeeds(t *testing.T) {
	b := box(t, 400, 0.02, 11)
	if s := Spread(b.Speeds()); math.Abs(s-1) > 1e-12 {
		t.Errorf("the spread at the start is %g, want 1", s)
	}
	if c := ChiSquare(b.Speeds(), b.Energy(), 20); c < 1000 {
		t.Errorf("chi^2 at the start is %g, want far more", c)
	}
	run(t, b, 2)
	var all []float64
	for range 50 {
		run(t, b, 0.5)
		all = append(all, b.Speeds()...)
	}
	c, s := ChiSquare(all, b.Energy(), 20), Spread(all)
	t.Logf("%d speeds: chi^2 = %.1f for 19, spread %.3f", len(all), c, s)
	if c > 36.19 {
		t.Errorf("chi^2 = %.1f, want at most 36.19", c)
	}
	if math.Abs(s-2) > 0.05 {
		t.Errorf("the spread is %.3f, want 2", s)
	}
	// a third part of the velocity makes the law of space; the test must see it
	for i := range all {
		all[i] = math.Hypot(all[i], all[(i+7)%len(all)]/math.Sqrt2) * math.Sqrt(2.0/3)
	}
	if c := ChiSquare(all, 1, 20); c < 100 {
		t.Errorf("chi^2 of the law of space is %.1f, want more than 100", c)
	}
}

// The density is the slope of the law, and its area is 1.
func TestLaw(t *testing.T) {
	const h = 1e-5
	for _, v := range []float64{0.3, 1, 2.5} {
		if d := (Law(v+h, 1.3) - Law(v-h, 1.3)) / (2 * h); math.Abs(d-Density(v, 1.3)) > 1e-9 {
			t.Errorf("v = %g: %g and %g", v, d, Density(v, 1.3))
		}
	}
	if Law(0, 1) != 0 || math.Abs(Law(50, 1)-1) > 1e-15 {
		t.Error("the law must run from 0 to 1")
	}
}

func TestRefuses(t *testing.T) {
	for _, c := range []struct {
		n   int
		phi float64
	}{{0, 0.1}, {10, 0}, {10, -1}, {10, math.NaN()}, {100, 0.8}} {
		if _, err := New(c.n, c.phi, 1); err == nil {
			t.Errorf("New(%d, %g) gave no error", c.n, c.phi)
		}
	}
	if err := box(t, 50, 0.1, 1).Run(10, 5); err != ErrWork {
		t.Errorf("a run of 5 hits gave %v", err)
	}
}
