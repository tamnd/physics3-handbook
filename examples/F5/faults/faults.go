// Package faults holds three faulty versions of Land of package fall, for the tests of F5 Chapter 1. Each one
// compiles, runs and prints a plausible landing time; only the tests tell them apart from the correct code.
package faults

// LandA returns the time of the first Euler state at or below the ground, with no interpolation inside the
// last step (version A).
func LandA(h, g, dt float64) float64 {
	t, y, v := 0.0, h, 0.0
	for y > 0 {
		t, y, v = t+dt, y+v*dt, v-g*dt
	}
	return t
}

// LandB is the correct loop with the field typed as 9.81 m/s² inside it (version B).
func LandB(h, _, dt float64) float64 {
	t, y, v := 0.0, h, 0.0
	for {
		next := y + v*dt
		if next <= 0 {
			return t - y/v
		}
		t, y, v = t+dt, next, v-9.81*dt
	}
}

// LandC updates the velocity before the height (version C).
func LandC(h, g, dt float64) float64 {
	// region swapped
	t, y, v := 0.0, h, 0.0
	for {
		v -= g * dt // the new velocity moves the ball
		next := y + v*dt
		if next <= 0 {
			return t - y/v
		}
		t, y = t+dt, next
	}
	// endregion
}
