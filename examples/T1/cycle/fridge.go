package cycle

// Saturated isobutane (R600a) from the NIST Chemistry WebBook, the rows of
// data/T1/nist-webbook-fluids/extract/isobutane.csv that T1 Chapter 9 uses, an
// example of the problem exr:frg-cycle-program.
type Sat struct {
	T      float64 // K
	P      float64 // MPa
	Hl, Sl float64 // the liquid: kJ/kg and kJ/(kg K)
	Hv, Sv float64 // the vapour: kJ/kg and kJ/(kg K)
}

var Isobutane = []Sat{
	{243.15, 0.046622, 133.68, 0.74369, 514.40, 2.3095},
	{248.15, 0.058427, 144.43, 0.78738, 520.99, 2.3048},
	{253.15, 0.072477, 155.30, 0.83064, 527.61, 2.3013},
	{258.15, 0.089053, 166.29, 0.87351, 534.26, 2.2989},
	{263.15, 0.10845, 177.40, 0.91601, 540.93, 2.2975},
	{268.15, 0.13098, 188.63, 0.95816, 547.63, 2.2969},
	{273.15, 0.15696, 200.00, 1.0000, 554.34, 2.2972},
	{303.15, 0.40472, 271.24, 1.2458, 594.57, 2.3123},
	{313.15, 0.53121, 296.28, 1.3263, 607.80, 2.3211},
}

// At returns the row of Isobutane at the temperature t, in K.
func At(t float64) (Sat, bool) {
	for _, r := range Isobutane {
		if r.T > t-0.005 && r.T < t+0.005 {
			return r, true
		}
	}
	return Sat{}, false
}

// region fridge
// Cycle takes isobutane round the ideal vapour-compression cycle, with the
// evaporator at c and the condenser at h. The vapour leaves the evaporator
// saturated, the compressor keeps its entropy, the liquid leaves the
// condenser saturated, and the throttle keeps its enthalpy. Cycle returns the
// heat from the box and the work, in kJ/kg, and their ratio K_fr.
func Cycle(c, h Sat) (qc, w, k float64) {
	x2 := (c.Sv - h.Sl) / (h.Sv - h.Sl) // vapour after the compressor
	h2 := h.Hl + x2*(h.Hv-h.Hl)
	qc = c.Hv - h.Hl // h1 - h4, with h4 = h3
	w = h2 - c.Hv    // h2 - h1
	return qc, w, qc / w
}

// Throttle returns the entropy that the throttle makes in each kg of fluid,
// in kJ/(kg K), and the cooling that it costs, T_c times that, in kJ/kg.
func Throttle(c, h Sat) (ds, lost float64) {
	x4 := (h.Hl - c.Hl) / (c.Hv - c.Hl)
	s4 := c.Sl + x4*(c.Sv-c.Sl)
	ds = s4 - h.Sl
	return ds, c.T * ds
}

// endregion
