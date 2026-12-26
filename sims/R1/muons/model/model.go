// Package model is the model of the muons simulation: cosmic-ray muons that cross a column of air, lose energy
// in it and decay on the way, with time dilation and without it. The command in the folder above writes the data of
// the figures of R1, Chapter 3, with it.
//
// Energies are kinetic energies in MeV, momenta in MeV/c, columns of matter in g/cm^2, lengths in m and densities
// in g/cm^3.
package model

import "math"

// The muon, the electron and the constants of the Bethe formula (the Particle Data Group, 2024): the mass M and
// the mean life Tau of the muon at rest, the speed of light C, the mass Me of the electron, K = 4 pi N_A r_e^2 m_e
// c^2 in MeV cm^2/mol, and for dry air the ratio ZA of the charge to the mass number and the mean excitation energy
// I in MeV.
const (
	M   = 105.6583755
	Tau = 2.1969811e-6
	C   = 299792458.0
	Me  = 0.51099895
	K   = 0.307075
	ZA  = 0.49919
	I   = 85.7e-6
)

// Momentum is the momentum of a muon of the kinetic energy t.
func Momentum(t float64) float64 { e := t + M; return math.Sqrt(e*e - M*M) }

// Kinetic is the kinetic energy of a muon of the momentum p.
func Kinetic(p float64) float64 { return math.Hypot(p, M) - M }

// Loss is the mean loss of energy of a muon of the kinetic energy t in air, in MeV cm^2/g, by the Bethe formula.
// It leaves out the density effect, which is below one percent in a gas under 10 GeV.
func Loss(t float64) float64 {
	g := (t + M) / M
	b2 := 1 - 1/(g*g)
	bg2 := b2 * g * g
	r := Me / M
	tmax := 2 * Me * bg2 / (1 + 2*g*r + r*r)
	return K * ZA / b2 * (0.5*math.Log(2*Me*bg2*tmax/(I*I)) - b2)
}

// Length is the mean distance in m that a muon of the kinetic energy t covers before it decays: beta gamma c tau
// when its clock runs slow by gamma, and beta c tau when it does not.
func Length(t float64, dilated bool) float64 {
	p := Momentum(t)
	if dilated {
		return p / M * C * Tau
	}
	return p / (t + M) * C * Tau
}

// Path is a straight path through air: the column x in g/cm^2 that a muon crosses, at the density rho. Lossless
// leaves out the loss of energy, as in the decay of a muon of one speed.
type Path struct {
	X, Rho   float64
	Lossless bool
}

// Cross takes a muon of the kinetic energy t along the path in n steps. It returns the kinetic energy at the end
// and the chance that the muon has not decayed, or ok = false when it stops in the air. Each step uses the energy
// at its middle (the midpoint rule).
func (q Path) Cross(t float64, dilated bool, n int) (end, survive float64, ok bool) {
	dx := q.X / float64(n)
	dl := dx / q.Rho / 100 // the length of a step in m
	lnp := 0.0
	for i := 0; i < n; i++ {
		tm := t
		if !q.Lossless {
			tm = t - 0.5*dx*Loss(t)
			if tm <= 0 {
				return 0, 0, false
			}
			t -= dx * Loss(tm)
			if t <= 0 {
				return 0, 0, false
			}
		}
		lnp -= dl / Length(tm, dilated)
	}
	return t, math.Exp(lnp), true
}

// Vertical is the vertical intensity of muons at sea level in /(cm^2 s sr GeV/c) at the momentum p in GeV/c, by
// the fit of Reyna (2006) to the measured spectra. The fit is made for p above 1 GeV/c; below it the program
// uses the same formula, which falls off fast, so the slowest muons are a guess.
func Vertical(p float64) float64 {
	y := math.Log10(p)
	return 0.00253 * math.Pow(p, -(0.2455+1.288*y-0.2555*y*y+0.0209*y*y*y))
}

// Intensity is the intensity at the momentum p in GeV/c and the zenith angle whose cosine is c, by the same fit.
func Intensity(p, c float64) float64 { return c * c * c * Vertical(p*c) }

// Slab takes a muon of the kinetic energy t through a thin layer of x g/cm^2, such as a floor of concrete, in n
// steps. The loss of energy in concrete is close to that in air, and the time in the layer is too short for decays.
// It returns ok = false when the muon stops.
func Slab(t, x float64, n int) (end float64, ok bool) {
	dx := x / float64(n)
	for i := 0; i < n && x > 0; i++ {
		tm := t - 0.5*dx*Loss(t)
		if tm <= 0 {
			return 0, false
		}
		if t -= dx * Loss(tm); t <= 0 {
			return 0, false
		}
	}
	return t, true
}

// Site is a place for the detector at the height H in m above the lower one, with the air of density Rho between
// them. Above is the matter in g/cm^2 above the lower place, such as a floor or a roof, in addition to the air.
// Threshold is the kinetic energy that a muon needs to pass both slabs of the detector.
type Site struct{ H, Rho, Above, Threshold float64 }

// Prediction is the rate of counts at the lower place over the rate at the upper one, with time dilation, without
// it, with time dilation and no loss of energy, and the fraction of the muons that stop on the way.
type Prediction struct {
	Top                            float64 // the rate at the upper place, in /(cm^2 s), for a flat detector
	Dilated, Newton, NoLoss, Stops float64
}

// cross takes a muon through the air and then through the matter above the lower place, at the zenith angle whose
// cosine is c. It is ok when the muon keeps more than the threshold.
func (s Site) cross(path Path, t float64, dilated bool, c float64) (end, survive float64, ok bool) {
	e, sv, ok := path.Cross(t, dilated, Steps)
	if ok && s.Above > 0 {
		e, ok = Slab(e, s.Above/c, Steps)
	}
	if !ok || e <= s.Threshold {
		return 0, 0, false
	}
	return e, sv, true
}

// The grid of the sums: NTheta angles from the zenith to the horizon, and NP momenta spaced evenly in log10 p from
// PLow to PHigh GeV/c. Steps is the number of steps along each path.
const (
	NTheta = 30
	NP     = 300
	PLow   = 0.05
	PHigh  = 1000
	Steps  = 40
)

// Predict sums the spectrum at the upper place over the momenta and the angles. A muon at the zenith angle theta
// crosses the air Rho H/cos(theta) and the matter Above/cos(theta). Each bin counts at the lower place with its chance of survival, if
// it keeps more than the threshold. A flat detector sees a muon at theta with the weight cos(theta) dOmega.
func (s Site) Predict() Prediction {
	var out Prediction
	var dil, newt, noloss, stops float64
	lo, hi := math.Log10(PLow), math.Log10(PHigh)
	dy := (hi - lo) / NP
	dth := math.Pi / 2 / NTheta
	for j := 0; j < NTheta; j++ {
		th := (float64(j) + 0.5) * dth
		c := math.Cos(th)
		w := 2 * math.Pi * math.Sin(th) * c * dth
		path := Path{X: s.Rho * s.H * 100 / c, Rho: s.Rho}
		bare := Path{X: path.X, Rho: s.Rho, Lossless: true}
		for k := 0; k < NP; k++ {
			p := math.Pow(10, lo+(float64(k)+0.5)*dy)
			f := Intensity(p, c) * p * math.Ln10 * dy * w
			t := Kinetic(1000 * p)
			if t <= s.Threshold {
				continue
			}
			out.Top += f
			if _, sv, ok := s.cross(path, t, true, c); ok {
				dil += f * sv
			} else {
				stops += f
			}
			if _, sv, ok := s.cross(path, t, false, c); ok {
				newt += f * sv
			}
			_, sv, _ := bare.Cross(t, true, Steps)
			noloss += f * sv
		}
	}
	out.Dilated, out.Newton, out.NoLoss, out.Stops = dil/out.Top, newt/out.Top, noloss/out.Top, stops/out.Top
	return out
}
