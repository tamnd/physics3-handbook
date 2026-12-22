// Package heatcurve heats a kilogram of ice from -20 °C to steam with a heater of fixed power, an example of
// T1 Chapter 4 (the problem exr:cal-heating-program).
package heatcurve

// The ice of the problem and the data of water.
const (
	M    = 1.0    // kg
	CIce = 2100.0 // J/(kg K)
	CW   = 4186.0 // J/(kg K)
	LF   = 334e3  // J/kg
	LV   = 2256e3 // J/kg
	T0   = -20.0  // °C
)

// region curve
// State turns the energy e that has gone in into the stage (0 to 4),
// the temperature and the fraction melted or boiled.
func State(e float64) (stage int, t, frac float64) {
	e1 := M * CIce * (0 - T0)
	e2 := e1 + M*LF
	e3 := e2 + M*CW*100
	e4 := e3 + M*LV
	switch {
	case e < e1:
		return 0, T0 + e/(M*CIce), 0
	case e < e2:
		return 1, 0, (e - e1) / (M * LF)
	case e < e3:
		return 2, (e - e2) / (M * CW), 1
	case e < e4:
		return 3, 100, (e - e3) / (M * LV)
	}
	return 4, 100, 1
}

// Ends steps the time by 1 s with a heater of power p in watts, and
// returns the first whole second after the end of each stage.
func Ends(p float64) [4]int {
	var ends [4]int
	e, last := 0.0, 0
	for s := 1; last < 4; s++ {
		e += p * 1.0
		st, _, _ := State(e)
		for ; last < st; last++ {
			ends[last] = s
		}
	}
	return ends
}

// endregion
