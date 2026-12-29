// Package model is the model of the doppler simulation: the Doppler factor and the aberration of light from a source
// that moves at the speed beta c along the +x axis of the frame S of a receiver, as in R1, Chapter 10. The source is
// at rest in the frame S'. Angles are in radians and are measured from the +x axis, the direction of motion of the
// source: theta in S, the frame of the receiver, and theta' in S', the frame of the source.
package model

import "math"

// Gamma is the Lorentz factor 1/sqrt(1 - beta^2).
func Gamma(beta float64) float64 { return 1 / math.Sqrt(1-beta*beta) }

// Factor is the Doppler factor f/f0 of light that travels at the angle theta in the frame of the receiver,
// 1/(gamma (1 - beta cos theta)) (eq:dop-angle).
func Factor(beta, theta float64) float64 { return 1 / (Gamma(beta) * (1 - beta*math.Cos(theta))) }

// FactorSource is the Doppler factor of light that the source sends at the angle thetaS in its own frame,
// gamma (1 + beta cos theta') (eq:dop-angle-source).
func FactorSource(beta, thetaS float64) float64 { return Gamma(beta) * (1 + beta*math.Cos(thetaS)) }

// Line is the factor along the line of motion, sqrt((1 + beta)/(1 - beta)) (eq:dop-factor), with beta < 0 for a
// source that recedes.
func Line(beta float64) float64 { return math.Sqrt((1 + beta) / (1 - beta)) }

// Aberrate is the angle in S of a ray that leaves the source at the angle thetaS in S' (eq:dop-aberration and
// eq:dop-aberration-sin). It takes the angle from both its cosine and its sine, so it keeps the side of the axis.
func Aberrate(beta, thetaS float64) float64 {
	d := 1 + beta*math.Cos(thetaS)
	return math.Atan2(math.Sin(thetaS)/(Gamma(beta)*d), (math.Cos(thetaS)+beta)/d)
}

// Unaberrate is the angle in S' of a ray that travels at the angle theta in S: the same formula with -beta.
func Unaberrate(beta, theta float64) float64 { return Aberrate(-beta, theta) }

// NoShift is the angle theta_0 in S at which the frequency does not change, acos((1 - 1/gamma)/beta)
// (eq:dop-no-shift). At beta = 0 it is 90 degrees.
func NoShift(beta float64) float64 {
	if beta == 0 {
		return math.Pi / 2
	}
	return math.Acos((1 - 1/Gamma(beta)) / beta)
}

// Headlight is the angle in S of the rays that the source sends at right angles in its own frame, acos(beta): half
// of the photons that a source sends evenly in its own frame travel inside this cone (eq:dop-headlight).
func Headlight(beta float64) float64 { return math.Acos(beta) }

// Apparent is the apparent speed across the sky, in units of c, of a blob that moves at beta c at the angle theta
// to the line of sight toward the observer, beta sin theta/(1 - beta cos theta).
func Apparent(beta, theta float64) float64 {
	return beta * math.Sin(theta) / (1 - beta*math.Cos(theta))
}

// MostApparent is the largest apparent speed, gamma beta, and the angle acos(beta) at which a blob reaches it.
func MostApparent(beta float64) (speed, theta float64) { return Gamma(beta) * beta, math.Acos(beta) }

// Photon is the four-momentum (E/c, px, py, pz) of a photon, in any unit.
type Photon [4]float64

// NewPhoton is a photon of the energy e/c that travels at the angle theta in the x-y plane.
func NewPhoton(e, theta float64) Photon {
	return Photon{e, e * math.Cos(theta), e * math.Sin(theta), 0}
}

// Boost is the photon in a frame that moves at beta c along +x (eq:fvc-boost). It is the route of der:dop-angle,
// done on the components, and the tests use it as a check of the formulas above.
func (p Photon) Boost(beta float64) Photon {
	g := Gamma(beta)
	return Photon{g * (p[0] - beta*p[1]), g * (p[1] - beta*p[0]), p[2], p[3]}
}

// Angle is the angle of the photon from the +x axis, in the x-y plane.
func (p Photon) Angle() float64 { return math.Atan2(p[2], p[1]) }

// Mass2 is (E/c)^2 - p^2, zero for a photon.
func (p Photon) Mass2() float64 { return p[0]*p[0] - p[1]*p[1] - p[2]*p[2] - p[3]*p[3] }

// IvesMean is the mean of the wavelengths of the forward and the backward lines over the wavelength at rest,
// (1/Factor(0) + 1/Factor(pi))/2. It is gamma exactly: the shift of the mean is that of a slow clock
// (eq:dop-mean-shift).
func IvesMean(beta float64) float64 { return (1/Factor(beta, 0) + 1/Factor(beta, math.Pi)) / 2 }
