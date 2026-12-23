// Package cycle takes the air of the Otto cycle of T1 Chapter 6 round its cycle in small steps of
// volume, an example of the problem exr:eng-cycle-program.
package cycle

import "math"

// The gas and the cycle of fig:eng-otto-pv.
const (
	R     = 8.314   // J/(mol K)
	Gamma = 1.40    // the ratio of the heat capacities of air
	V1    = 0.50e-3 // m^3, the largest volume
	P1    = 100e3   // Pa, the pressure at state 1
	T1    = 300.0   // K, the temperature at state 1
	Ratio = 10.0    // the compression ratio
	T3    = 2500.0  // K, the temperature after the heat in
)

// region otto
// Adiabat returns the work that the gas does as it goes from va to vb
// on the adiabat through (v0, p0), by the trapezoid rule with k steps.
func Adiabat(p0, v0, va, vb float64, k int) float64 {
	p := func(v float64) float64 { return p0 * math.Pow(v0/v, Gamma) }
	h := (vb - va) / float64(k)
	w := 0.5 * (p(va) + p(vb))
	for i := 1; i < k; i++ {
		w += p(va + float64(i)*h)
	}
	return w * h
}

// Otto takes the gas round the cycle with k steps on each adiabat, and
// returns the work out, the heat in and the heat out, in joules.
func Otto(k int) (w, qh, qc float64) {
	n := P1 * V1 / (R * T1)
	cv := n * R / (Gamma - 1)
	v2 := V1 / Ratio
	t2 := T1 * math.Pow(Ratio, Gamma-1)
	t4 := T3 / math.Pow(Ratio, Gamma-1)
	p3 := n * R * T3 / v2
	w = Adiabat(P1, V1, V1, v2, k) + Adiabat(p3, v2, v2, V1, k)
	qh = cv * (T3 - t2)
	qc = cv * (t4 - T1)
	return w, qh, qc
}

// endregion
