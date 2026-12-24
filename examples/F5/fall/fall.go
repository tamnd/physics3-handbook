// Package fall models a ball dropped from rest with no air, for F5 Chapter 1. Heights are in metres above the
// ground, times in seconds and velocities in metres per second, positive upward.
package fall

import (
	"errors"
	"math"
)

// region falltime
// FallTime returns the time of a drop from rest through the height h
// in the field g, with no air.
func FallTime(h, g float64) float64 {
	return math.Sqrt(2 * h / g)
}

// endregion

// ImpactSpeed returns the speed at the ground after a drop from rest through h.
func ImpactSpeed(h, g float64) float64 {
	return math.Sqrt(2 * g * h)
}

// Land steps the fall by Euler's method with the step dt and returns the time at which the path of the steps
// meets the ground. Within a step the ball moves at the velocity of the start of the step, so the path is a
// broken line, and the landing is where its last piece crosses y = 0.
func Land(h, g, dt float64) float64 {
	if h <= 0 {
		return 0
	}
	// region euler
	t, y, v := 0.0, h, 0.0
	for {
		next := y + v*dt // the old velocity moves the ball
		if next <= 0 {
			return t - y/v // the ground is reached inside this step
		}
		t, y, v = t+dt, next, v-g*dt
	}
	// endregion
}

// State is the ball at one time: T in s, Y in m, V in m/s.
type State struct {
	T, Y, V float64
}

// region errors
// The errors of Path.
var (
	ErrStep   = errors.New("fall: the time step must be positive")
	ErrHeight = errors.New("fall: the height must not be negative")
)

// endregion

// region path
// Path returns the Euler states from the drop to the first state
// at or below the ground.
func Path(h, g, dt float64) ([]State, error) {
	if dt <= 0 {
		return nil, ErrStep
	}
	if h < 0 {
		return nil, ErrHeight
	}
	s := []State{{0, h, 0}}
	for s[len(s)-1].Y > 0 {
		p := s[len(s)-1]
		s = append(s, State{p.T + dt, p.Y + p.V*dt, p.V - g*dt})
	}
	return s, nil
}

// endregion
