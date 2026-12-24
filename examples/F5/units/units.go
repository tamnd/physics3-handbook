// Package units gives impulse two types, for F5 Chapter 1, so that the compiler refuses to add newton seconds
// to pound-force seconds. The factor is exact: one pound-force is 0.45359237 kg times 9.80665 m/s².
package units

// region types
// NewtonSecond is an impulse in N s.
type NewtonSecond float64

// PoundForceSecond is an impulse in lbf s.
type PoundForceSecond float64

// NewtonsPerPoundForce is exact: 0.45359237 × 9.80665.
const NewtonsPerPoundForce = 4.4482216152605

// NewtonSeconds converts an impulse in lbf s to N s.
func (p PoundForceSecond) NewtonSeconds() NewtonSecond {
	return NewtonSecond(float64(p) * NewtonsPerPoundForce)
}

// endregion

// Total adds impulses in N s.
func Total(js ...NewtonSecond) NewtonSecond {
	var sum NewtonSecond
	for _, j := range js {
		sum += j
	}
	return sum
}
