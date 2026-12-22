// Package model is the model of the simulation taylor of F3: the partial sums of the Taylor series about 0 of sin x,
// cos x, e^x, (1 + x)^p and ln(1 + x), the bound of Lagrange on their remainders, and the period of a pendulum at any
// amplitude by the arithmetic-geometric mean, by the midpoint rule and by its two series. The command in the folder
// above writes the data of F3, Chapter 2 with it, and the WebAssembly bundle of F3 runs it in the moving figures of
// the site (docs/plan/52-webassembly.md).
package model

import (
	"errors"
	"math"
)

// Func is one of the five series of F3, Chapter 2 (eq:ser-sin, eq:ser-cos, eq:ser-exp, eq:ser-binomial and
// eq:ser-log).
type Func int

const (
	Sin Func = iota
	Cos
	Exp
	Binomial // (1 + x)^p
	Log      // ln(1 + x)
)

// Funcs are the five functions in their order.
var Funcs = []Func{Sin, Cos, Exp, Binomial, Log}

// Names are the names of the functions, in the order of Func.
var Names = []string{"sin", "cos", "exp", "binomial", "log"}

// ErrDomain is the error of an x where the function or its series has no value: x <= -1 for (1 + x)^p and ln(1 + x).
var ErrDomain = errors.New("x is outside the domain of the function")

// MaxOrder is the largest order of a partial sum: the sums of the text need at most 1000 terms.
const MaxOrder = 100000

// ok is true for a function, an order and an x that the series takes.
func ok(f Func, n int, x float64) bool {
	if f < Sin || f > Log || n < 0 || n > MaxOrder || math.IsNaN(x) || math.IsInf(x, 0) {
		return false
	}
	return (f != Binomial && f != Log) || x > -1
}

// Terms gives the terms of the series of f about 0, from the power 0 to the power n: the term k is c_k x^k. For
// Binomial, p is the power; the other functions do not use it.
func Terms(f Func, p float64, n int, x float64) ([]float64, error) {
	if !ok(f, n, x) || math.IsNaN(p) || math.IsInf(p, 0) {
		return nil, ErrDomain
	}
	t := make([]float64, n+1)
	switch f {
	case Sin, Cos, Exp:
		// x^k/k! by t_k = t_(k-1) x/k, with the signs of the cycle of four for sin and cos.
		u := 1.0
		for k := 0; k <= n; k++ {
			if k > 0 {
				u *= x / float64(k)
			}
			switch {
			case f == Exp:
				t[k] = u
			case f == Sin && k%2 == 1:
				t[k] = u * float64(1-2*((k/2)%2))
			case f == Cos && k%2 == 0:
				t[k] = u * float64(1-2*((k/2)%2))
			}
		}
	case Binomial:
		// C(p, k) x^k by c_k = c_(k-1) (p - k + 1)/k.
		u := 1.0
		for k := 0; k <= n; k++ {
			if k > 0 {
				u *= (p - float64(k-1)) / float64(k) * x
			}
			t[k] = u
		}
	case Log:
		u := 1.0
		for k := 1; k <= n; k++ {
			u *= x
			t[k] = u / float64(k)
			if k%2 == 0 {
				t[k] = -t[k]
			}
		}
	}
	return t, nil
}

// Sum is the Taylor polynomial of order n of f about 0 at x: the sum of the terms from the power 0 to the power n.
func Sum(f Func, p float64, n int, x float64) (float64, error) {
	t, err := Terms(f, p, n, x)
	if err != nil {
		return 0, err
	}
	s := 0.0
	for _, v := range t {
		s += v
	}
	return s, nil
}

// Sums gives the Taylor polynomials of the orders 0 to n at x, each one the sum of the one before and one term.
func Sums(f Func, p float64, n int, x float64) ([]float64, error) {
	t, err := Terms(f, p, n, x)
	if err != nil {
		return nil, err
	}
	s := 0.0
	for k, v := range t {
		s += v
		t[k] = s
	}
	return t, nil
}

// Exact is the value of f at x.
func Exact(f Func, p, x float64) (float64, error) {
	if !ok(f, 0, x) {
		return 0, ErrDomain
	}
	switch f {
	case Sin:
		return math.Sin(x), nil
	case Cos:
		return math.Cos(x), nil
	case Exp:
		return math.Exp(x), nil
	case Binomial:
		return math.Pow(1+x, p), nil
	default:
		return math.Log1p(x), nil
	}
}

// Bound is the bound of eq:ser-remainder-bound on the remainder of the Taylor polynomial of order n at x:
// M |x|^(n+1)/(n + 1)!, where M is the largest size of the derivative of order n + 1 of f between 0 and x. The
// derivatives of sin and cos are at most 1 in size; that of e^x is largest at the larger end; that of ln(1 + x) is
// n!/(1 + t)^(n+1), largest at the end nearer -1; that of (1 + x)^p is p(p - 1)...(p - n) (1 + t)^(p-n-1), largest at
// one of the two ends. The polynomial of sin of an odd order n is also that of the order n + 1, as is the polynomial of
// cos of an even order, so for those the bound is that of the order n + 1, which is smaller: |x|^3/6 for sin x = x.
func Bound(f Func, p float64, n int, x float64) (float64, error) {
	if !ok(f, n, x) {
		return 0, ErrDomain
	}
	if (f == Sin && n%2 == 1) || (f == Cos && n%2 == 0) {
		n++
	}
	ax := math.Abs(x)
	switch f {
	case Sin, Cos, Exp:
		// |x|^(n+1)/(n + 1)!, built by products so that it does not overflow before it underflows.
		u := 1.0
		for k := 1; k <= n+1; k++ {
			u *= ax / float64(k)
		}
		if f == Exp {
			u *= math.Exp(math.Max(0, x))
		}
		return u, nil
	case Log:
		return math.Pow(ax/(1+math.Min(0, x)), float64(n+1)) / float64(n+1), nil
	default:
		// |C(p, n + 1)| |x|^(n+1) times the larger of (1 + t)^(p-n-1) at t = 0 and t = x.
		u := 1.0
		for k := 1; k <= n+1; k++ {
			u *= math.Abs(p-float64(k-1)) / float64(k) * ax
		}
		return u * math.Max(1, math.Pow(1+x, p-float64(n)-1)), nil
	}
}

// Radius is the radius of convergence of the series of f about 0: infinite for sin, cos, e^x and for (1 + x)^p with a
// whole p >= 0 (a polynomial), and 1 for ln(1 + x) and the other powers, set by the point x = -1.
func Radius(f Func, p float64) float64 {
	switch {
	case f == Log, f == Binomial && !(p >= 0 && p == math.Trunc(p)):
		return 1
	}
	return math.Inf(1)
}

// Reach is the first x > 0, on a grid of the step h up to xmax, where the Taylor polynomial of order n of f is tol
// away from f, found by bisection between two points of the grid; it is xmax if there is none.
func Reach(f Func, p float64, n int, tol, h, xmax float64) (float64, error) {
	if !ok(f, n, 0) || !(tol > 0) || !(h > 0) || !(xmax > h) || xmax/h > 1e7 {
		return 0, ErrDomain
	}
	gap := func(x float64) float64 {
		s, _ := Sum(f, p, n, x)
		e, _ := Exact(f, p, x)
		return math.Abs(s-e) - tol
	}
	for x := h; x <= xmax; x += h {
		if gap(x) >= 0 {
			lo, hi := x-h, x
			for i := 0; i < 60; i++ {
				mid := (lo + hi) / 2
				if gap(mid) >= 0 {
					hi = mid
				} else {
					lo = mid
				}
			}
			return hi, nil
		}
	}
	return xmax, nil
}

// AGM gives the arithmetic-geometric mean of a > 0 and b > 0 (eq:ser-agm), and the pairs (a_k, b_k) of the steps
// until the two agree to the rounding of float64.
func AGM(a, b float64) (float64, [][2]float64) {
	steps := [][2]float64{{a, b}}
	for i := 0; i < 60 && a != b; i++ {
		c := (a + b) / 2
		d := math.Sqrt(a * b)
		if c == a && d == b {
			break
		}
		a, b = c, d
		steps = append(steps, [2]float64{a, b})
	}
	return a, steps
}

// ErrAmplitude is the error of an amplitude that is not in 0 <= theta0 < pi.
var ErrAmplitude = errors.New("the amplitude must be at least 0 and less than pi")

func amplitude(theta0 float64) bool { return theta0 >= 0 && theta0 < math.Pi }

// Ratio is the exact ratio T/T0 of the period of a pendulum released at the amplitude theta0 (in radians) to the period
// of small swings, 1/AGM(1, cos(theta0/2)) of eq:ser-period-agm.
func Ratio(theta0 float64) (float64, error) {
	if !amplitude(theta0) {
		return 0, ErrAmplitude
	}
	m, _ := AGM(1, math.Cos(theta0/2))
	return 1 / m, nil
}

// Midpoint is the ratio T/T0 by the midpoint rule with n points: the mean over phi from 0 to pi/2 of the integrand
// 1/sqrt(1 - kappa^2 sin^2 phi) of eq:ser-period-integral, with kappa = sin(theta0/2).
func Midpoint(theta0 float64, n int) (float64, error) {
	if !amplitude(theta0) || n < 1 || n > 10_000_000 {
		return 0, ErrAmplitude
	}
	k2 := math.Pow(math.Sin(theta0/2), 2)
	s := 0.0
	for i := 0; i < n; i++ {
		sp := math.Sin((float64(i) + 0.5) * math.Pi / 2 / float64(n))
		s += 1 / math.Sqrt(1-k2*sp*sp)
	}
	return s / float64(n), nil
}

// KappaCoefficient is the coefficient of kappa^(2k) in the series of T/T0 in kappa (eq:ser-period-kappa): the square
// of 1·3·...·(2k - 1)/(2·4·...·2k), the binomial coefficient of (1 - u)^(-1/2) times the mean of sin^(2k) over a
// quarter turn. It is 1, 1/4, 9/64, 25/256, ...
func KappaCoefficient(k int) float64 {
	c := 1.0
	for j := 1; j <= k; j++ {
		c *= float64(2*j-1) / float64(2*j)
	}
	return c * c
}

// KappaSeries is the sum of the terms k = 0 to terms - 1 of the series of T/T0 in kappa = sin(theta0/2).
func KappaSeries(theta0 float64, terms int) (float64, error) {
	if !amplitude(theta0) || terms < 1 || terms > MaxOrder {
		return 0, ErrAmplitude
	}
	k2 := math.Pow(math.Sin(theta0/2), 2)
	s, u := 0.0, 1.0
	for k := 0; k < terms; k++ {
		s += KappaCoefficient(k) * u
		u *= k2
	}
	return s, nil
}

// AmplitudeCoefficients are the coefficients of theta0^0, theta0^2, theta0^4 and theta0^6 in the series of T/T0 in
// the amplitude (eq:ser-period-series).
var AmplitudeCoefficients = []float64{1, 1.0 / 16, 11.0 / 3072, 173.0 / 737280}

// AmplitudeSeries is the series of T/T0 in theta0 up to the correction of the given order: 0 is T = T0, 1 adds
// theta0^2/16, 2 adds 11 theta0^4/3072 and 3 adds 173 theta0^6/737280.
func AmplitudeSeries(theta0 float64, order int) (float64, error) {
	if !amplitude(theta0) || order < 0 || order >= len(AmplitudeCoefficients) {
		return 0, ErrAmplitude
	}
	s, u := 0.0, 1.0
	for _, c := range AmplitudeCoefficients[:order+1] {
		s += c * u
		u *= theta0 * theta0
	}
	return s, nil
}

// SeriesError is how much longer the exact period is than the series in theta0 up to the correction of the given
// order, as a fraction of the series: exact/series - 1. It is positive because each series falls short. For the order 0
// it is T/T0 - 1, the fraction by which the period is longer than T0.
func SeriesError(theta0 float64, order int) (float64, error) {
	s, err := AmplitudeSeries(theta0, order)
	if err != nil {
		return 0, err
	}
	r, _ := Ratio(theta0)
	return r/s - 1, nil
}

// Limit is the amplitude in radians up to which the series of the given order is within tol of the exact period, by
// bisection on SeriesError, which grows with the amplitude.
func Limit(order int, tol float64) (float64, error) {
	if order < 0 || order >= len(AmplitudeCoefficients) || !(tol > 0 && tol < 1) {
		return 0, ErrAmplitude
	}
	lo, hi := 0.0, math.Pi*(1-1e-12)
	for i := 0; i < 100; i++ {
		mid := (lo + hi) / 2
		if e, _ := SeriesError(mid, order); e < tol {
			lo = mid
		} else {
			hi = mid
		}
	}
	return lo, nil
}

// Swing gives theta/theta0 at the times i h, i = 0 to steps, for a pendulum released from rest at the amplitude
// theta0 > 0, by RK4 on d^2 theta/dt^2 = -(2 pi)^2 sin theta, with the time in units of the period of small swings T0.
func Swing(theta0, h float64, steps int) ([]float64, error) {
	if !amplitude(theta0) || theta0 == 0 || !(h > 0 && h <= 0.1) || steps < 1 || steps > 1_000_000 {
		return nil, ErrAmplitude
	}
	w2 := 4 * math.Pi * math.Pi
	th, om := theta0, 0.0
	out := make([]float64, steps+1)
	out[0] = 1
	for i := 0; i < steps; i++ {
		k1t, k1o := om, -w2*math.Sin(th)
		k2t, k2o := om+h/2*k1o, -w2*math.Sin(th+h/2*k1t)
		k3t, k3o := om+h/2*k2o, -w2*math.Sin(th+h/2*k2t)
		k4t, k4o := om+h*k3o, -w2*math.Sin(th+h*k3t)
		th += h / 6 * (k1t + 2*k2t + 2*k3t + k4t)
		om += h / 6 * (k1o + 2*k2o + 2*k3o + k4o)
		out[i+1] = th / theta0
	}
	return out, nil
}

// Turn is the time of the first turning point after the release, where the angular speed changes sign from negative to
// positive: one period of the swing, by RK4 with the step h and the zero of the speed found on the last step by the
// cubic of Hermite. With h = 1e-3 it agrees with Ratio to about 1e-12.
func Turn(theta0, h float64) (float64, error) {
	if !amplitude(theta0) || theta0 == 0 || !(h > 0 && h <= 0.1) {
		return 0, ErrAmplitude
	}
	w2 := 4 * math.Pi * math.Pi
	acc := func(th float64) float64 { return -w2 * math.Sin(th) }
	th, om, t := theta0, 0.0, 0.0
	half := false // true once the pendulum has passed the far turning point, where om goes from negative to positive
	for i := 0; i < 1e8 && t < 100; i++ {
		k1t, k1o := om, acc(th)
		k2t, k2o := om+h/2*k1o, acc(th+h/2*k1t)
		k3t, k3o := om+h/2*k2o, acc(th+h/2*k2t)
		k4t, k4o := om+h*k3o, acc(th+h*k3t)
		nth := th + h/6*(k1t+2*k2t+2*k3t+k4t)
		nom := om + h/6*(k1o+2*k2o+2*k3o+k4o)
		if !half && om < 0 && nom >= 0 {
			half = true
		} else if half && om > 0 && nom <= 0 {
			// The speed is a cubic in time on the step, with the values om, nom and the slopes acc(th), acc(nth).
			s := bisect(func(u float64) float64 { return hermite(om, nom, k1o*h, acc(nth)*h, u) }, 0, 1)
			return t + s*h, nil
		}
		th, om, t = nth, nom, t+h
	}
	return 0, ErrAmplitude
}

// hermite is the cubic of Hermite on 0 <= u <= 1 with the values y0, y1 and the slopes d0, d1 (per unit of u).
func hermite(y0, y1, d0, d1, u float64) float64 {
	u2, u3 := u*u, u*u*u
	return (2*u3-3*u2+1)*y0 + (u3-2*u2+u)*d0 + (-2*u3+3*u2)*y1 + (u3-u2)*d1
}

// bisect finds a zero of g between lo and hi, where g changes sign.
func bisect(g func(float64) float64, lo, hi float64) float64 {
	glo := g(lo)
	for i := 0; i < 80; i++ {
		mid := (lo + hi) / 2
		if gm := g(mid); (gm > 0) == (glo > 0) {
			lo, glo = mid, gm
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}
