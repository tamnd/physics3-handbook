package cycle

import "math"

// The cup of ex:sdl-max-work in T1 Chapter 7, an example of the problem
// exr:sdl-chain-program.
const (
	CupMass = 0.25   // kg of water
	CupC    = 4186.0 // J/(kg K), the specific heat of water
	CupT    = 363.15 // K, the water at the start
	RoomT   = 293.15 // K, the room
)

// region maxwork
// Chain cools the cup to the room through n reversible engines. Each takes
// the heat of one equal step of temperature, at the bottom of its step, since
// heat flows into it only from warmer water. Each gives the rest to the room.
// It returns the total work, in J.
func Chain(n int) float64 {
	h := (CupT - RoomT) / float64(n)
	w := 0.0
	for i := 0; i < n; i++ {
		t := RoomT + float64(i)*h
		q := CupMass * CupC * h
		w += q * (1 - RoomT/t)
	}
	return w
}

// MaxWork is the integral of eq:sdl-max-work, the limit of Chain for large n.
func MaxWork() float64 {
	return CupMass * CupC * ((CupT - RoomT) - RoomT*math.Log(CupT/RoomT))
}

// endregion
