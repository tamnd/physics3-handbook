package model

import (
	"math"
	"testing"
)

const deg = math.Pi / 180

func sum(t *testing.T, f Func, p float64, n int, x float64) float64 {
	t.Helper()
	s, err := Sum(f, p, n, x)
	if err != nil {
		t.Fatal(err)
	}
	return s
}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g to %g", name, got, want, tol)
	}
}

// The error of each partial sum is no larger than the bound of Lagrange, for the five functions, the orders 0 to 30
// and a grid of x inside the domain, with the rounding of float64 on top.
func TestErrorBelowBound(t *testing.T) {
	powers := []float64{0.5, -0.5, -1, 2.5, 3, -2.5}
	for _, f := range Funcs {
		ps := []float64{0}
		if f == Binomial {
			ps = powers
		}
		for _, p := range ps {
			for n := 0; n <= 30; n++ {
				for i := -36; i <= 60; i++ {
					x := float64(i) / 20 // -1.8 to 3
					if (f == Binomial || f == Log) && x <= -0.95 {
						continue
					}
					s, err := Sum(f, p, n, x)
					if err != nil {
						t.Fatal(err)
					}
					e, _ := Exact(f, p, x)
					b, _ := Bound(f, p, n, x)
					if err := math.Abs(s - e); err > b*(1+1e-12)+1e-14*math.Max(1, math.Abs(e)) {
						t.Errorf("%s p=%g n=%d x=%g: error %.3e above the bound %.3e", Names[f], p, n, x, err, b)
					}
				}
			}
		}
	}
}

// The partial sums tend to the functions inside the radius of convergence and do not outside it.
func TestConvergence(t *testing.T) {
	for _, c := range []struct {
		f    Func
		p, x float64
	}{{Sin, 0, 10}, {Cos, 0, -8}, {Exp, 0, 5}, {Exp, 0, -5}, {Binomial, 0.5, 0.9}, {Binomial, -1, -0.5}, {Log, 0, 0.9}, {Log, 0, -0.5}, {Binomial, 3, 7}} {
		e, _ := Exact(c.f, c.p, c.x)
		near(t, Names[c.f]+" with 200 terms", sum(t, c.f, c.p, 200, c.x), e, 1e-9*math.Max(1, math.Abs(e)))
	}
	if Radius(Sin, 0) != math.Inf(1) || Radius(Log, 0) != 1 || Radius(Binomial, 0.5) != 1 || Radius(Binomial, 3) != math.Inf(1) {
		t.Error("the radii of convergence")
	}
	// At x = 1.5 the terms of ln(1 + x) grow, so the partial sums move away from ln 2.5.
	prev := 0.0
	for _, n := range []int{5, 10, 20, 40} {
		d := math.Abs(sum(t, Log, 0, n, 1.5) - math.Log(2.5))
		if d <= prev {
			t.Errorf("ln(1 + 1.5) with %d terms: the error %.3g does not grow", n, d)
		}
		prev = d
	}
	if _, err := Sum(Log, 0, 3, -1); err != ErrDomain {
		t.Error("ln(1 + x) at x = -1 gives no error")
	}
}

// The numbers of sec:ser-taylor.
func TestTaylorSection(t *testing.T) {
	terms, _ := Terms(Binomial, 0.5, 3, 0.02)
	for k, w := range []float64{1, 0.01, -5e-5, 5e-7} {
		near(t, "the terms of sqrt(1.02)", terms[k], w, 1e-15)
	}
	s := sum(t, Binomial, 0.5, 2, 0.02)
	near(t, "sqrt(1.02) to x^2", s, 1.00995, 1e-12)
	near(t, "its square", s*s, 1.019999, 1e-6)
	near(t, "sqrt(1.02)", math.Sqrt(1.02), 1.0099505, 1e-7)
	near(t, "e^0.1 with four terms", sum(t, Exp, 0, 3, 0.1), 1.105167, 5e-7)
	near(t, "e^0.1", math.Exp(0.1), 1.105171, 5e-7)
	terms, _ = Terms(Exp, 0, 4, 3)
	for k, w := range []float64{1, 3, 4.5, 4.5, 3.375} {
		near(t, "the terms of e^3", terms[k], w, 1e-14)
	}
	e8 := sum(t, Exp, 0, 7, 3)
	near(t, "e^3 with eight terms", e8, 19.85, 5e-3)
	near(t, "e^3", math.Exp(3), 20.09, 5e-3)
	near(t, "its error in percent", 100*(1-e8/math.Exp(3)), 1.2, 0.05)
	near(t, "the error of order 5 in percent", 100*(1-sum(t, Exp, 0, 5, 3)/math.Exp(3)), 8.4, 0.05)
	near(t, "ln 1.5", math.Log(1.5), 0.405465, 5e-7)
	if e := math.Abs(sum(t, Log, 0, 15, 0.5) - math.Log(1.5)); e > 1e-6 || math.Abs(e-6.5e-7) > 5e-9 {
		t.Errorf("ln 1.5 with 15 terms: error %.3g, want 6.5e-7", e)
	}
	if e := math.Abs(sum(t, Log, 0, 14, 0.5) - math.Log(1.5)); e < 1e-6 {
		t.Errorf("ln 1.5 with 14 terms: error %.3g, want more than 1e-6", e)
	}
	near(t, "ln 2 with 10 terms", sum(t, Log, 0, 10, 1), 0.6456, 5e-5)
	near(t, "ln 2 with 1000 terms", sum(t, Log, 0, 1000, 1), 0.6926, 5e-5)
	near(t, "ln 2", math.Log(2), 0.693147, 5e-7)
	for i, w := range []float64{0.3925, 1.0425, 1.7614, 2.5017} {
		r, err := Reach(Sin, 0, 2*i+1, 0.01, 1e-3, 2*math.Pi)
		if err != nil {
			t.Fatal(err)
		}
		near(t, "the reach of sin", r, w, 5e-5)
	}
}

// The numbers of sec:ser-error.
func TestErrorSection(t *testing.T) {
	near(t, "the error of sin 0.5 to x", 0.5-sum(t, Sin, 0, 25, 0.5), 0.0206, 5e-5)
	b, _ := Bound(Sin, 0, 1, 0.5)
	near(t, "its bound", b, 0.0208, 5e-5)
	b, _ = Bound(Cos, 0, 2, 0.5)
	near(t, "the bound of cos 0.5 to x^2", b, 0.0026, 5e-5)
	for _, r := range []struct{ deg, rad, sin, err, lead float64 }{
		{5, 0.0873, 0.0872, 0.13, 0.13}, {10, 0.1745, 0.1736, 0.51, 0.51}, {14, 0.2443, 0.2419, 1.00, 1.00},
		{20, 0.3491, 0.3420, 2.06, 2.03}, {30, 0.5236, 0.5000, 4.72, 4.57},
	} {
		th := r.deg * deg
		near(t, "the angle", th, r.rad, 5e-5)
		near(t, "the sine", sum(t, Sin, 0, 30, th), r.sin, 5e-5)
		near(t, "the error in percent", 100*(th-math.Sin(th))/math.Sin(th), r.err, 5e-3)
		near(t, "theta^2/6 in percent", 100*th*th/6, r.lead, 5e-3)
	}
	// The relative error of sin x = x, (x - sin x)/sin x, grows with x; its limits by bisection.
	limit := func(tol float64) float64 {
		lo, hi := 0.0, 1.0
		for i := 0; i < 100; i++ {
			mid := (lo + hi) / 2
			if s := sum(t, Sin, 0, 25, mid); (mid-s)/s >= tol {
				hi = mid
			} else {
				lo = mid
			}
		}
		return lo / deg
	}
	near(t, "the 1 percent limit of sin x = x", limit(0.01), 13.99, 5e-3)
	near(t, "the 0.1 percent limit", limit(0.001), 4.4, 0.05)
	near(t, "the leading estimate in radians", math.Sqrt(0.06), 0.245, 5e-4)
	near(t, "the leading estimate in degrees", math.Sqrt(0.06)/deg, 14.0, 0.05)
	for i, w := range []float64{1.7e-4, 8.3e-8, 2.0e-11} {
		e := math.Abs(sum(t, Sin, 0, 2*i+1, 0.1) - math.Sin(0.1))
		near(t, "the error at 0.1, as a fraction of the text", e/w, 1, 0.025)
	}
	near(t, "cos 0.5 to x^2", sum(t, Cos, 0, 2, 0.5), 0.875, 0)
	near(t, "cos 0.5", math.Cos(0.5), 0.87758, 5e-6)
	b, _ = Bound(Log, 0, 15, 0.5)
	near(t, "0.5^16/16", b, 9.5e-7, 5e-9)
}

// The exact ratio of the table of sec:ser-pendulum, by the AGM, by the midpoint rule with 8 points and by the turning
// point of RK4; and the two series of the table.
func TestPeriodTable(t *testing.T) {
	for _, r := range []struct{ deg, exact, s1, s2, longer float64 }{
		{10, 1.001907, 1.001904, 1.001907, 0.19}, {30, 1.017409, 1.017135, 1.017404, 1.74},
		{60, 1.073182, 1.068539, 1.072845, 7.32}, {90, 1.180341, 1.154213, 1.176012, 18.03},
	} {
		th := r.deg * deg
		ex, err := Ratio(th)
		if err != nil {
			t.Fatal(err)
		}
		near(t, "the exact ratio", ex, r.exact, 5e-7)
		near(t, "the percent longer", 100*(ex-1), r.longer, 5e-3)
		s1, _ := AmplitudeSeries(th, 1)
		s2, _ := AmplitudeSeries(th, 2)
		near(t, "the series to theta^2", s1, r.s1, 5e-7)
		near(t, "the series to theta^4", s2, r.s2, 5e-7)
		m, _ := Midpoint(th, 8)
		near(t, "the midpoint rule with 8 points", m, ex, 1e-9)
		tu, err := Turn(th, 1e-3)
		if err != nil {
			t.Fatal(err)
		}
		near(t, "the period of RK4", tu, ex, 1e-10*ex)
	}
	for _, d := range []float64{150, 170} {
		ex, _ := Ratio(d * deg)
		tu, _ := Turn(d*deg, 1e-3)
		near(t, "the period of RK4 at a large amplitude", tu, ex, 1e-9*ex)
	}
	for i, d := range []float64{30, 90, 150} {
		ex, _ := Ratio(d * deg)
		near(t, "the means of fig:ser-integrand", ex, []float64{1.017, 1.180, 1.762}[i], 5e-4)
	}
}

// The series in kappa tends to the exact ratio, from below, at every amplitude below 180 degrees.
func TestKappaSeries(t *testing.T) {
	for k, w := range []float64{1, 0.25, 9.0 / 64, 25.0 / 256} {
		near(t, "the coefficient", KappaCoefficient(k), w, 1e-16)
	}
	near(t, "kappa at 30 degrees", math.Sin(15*deg), 0.258819, 5e-7)
	s3, _ := KappaSeries(30*deg, 3)
	near(t, "three terms at 30 degrees", s3, 1.017378, 5e-7)
	for _, d := range []float64{10, 30, 60, 90, 120, 150, 170} {
		ex, _ := Ratio(d * deg)
		prev := 0.0
		for _, n := range []int{1, 2, 5, 20, 100, 2000} {
			s, _ := KappaSeries(d*deg, n)
			if !(s >= prev && s <= ex*(1+1e-15)) {
				t.Errorf("%g degrees, %d terms: %.12g, want above %.12g and below %.12g", d, n, s, prev, ex)
			}
			prev = s
		}
		near(t, "2000 terms", prev, ex, 1e-8*ex)
	}
}

// The example at thirty degrees, the limits of each order, the AGM steps at 90 degrees, the clock and the check.
func TestPendulumNumbers(t *testing.T) {
	th := 30 * deg
	near(t, "theta0", th, 0.5236, 5e-5)
	near(t, "theta0^2/16", AmplitudeCoefficients[1]*th*th, 0.017135, 5e-7)
	near(t, "11 theta0^4/3072", AmplitudeCoefficients[2]*math.Pow(th, 4), 0.000269, 5e-7)
	e, _ := SeriesError(th, 2)
	if e <= 0 || e > 5e-6 {
		t.Errorf("the series to theta^4 at 30 degrees is off by %.3g, want below 5 parts in a million", e)
	}
	for _, c := range []struct {
		order     int
		tol, want float64
		digits    float64
	}{
		{0, 0.001, 7.2, 0.05}, {0, 0.01, 22.8, 0.05}, {1, 0.001, 42, 0.5}, {1, 0.01, 74, 0.5},
		{2, 0.001, 73, 0.5}, {2, 0.01, 106, 0.5},
	} {
		l, err := Limit(c.order, c.tol)
		if err != nil {
			t.Fatal(err)
		}
		near(t, "the limit", l/deg, c.want, c.digits)
		if e, _ := SeriesError(l, c.order); math.Abs(e-c.tol) > 1e-12 {
			t.Errorf("the error at the limit is %.3g, want %g", e, c.tol)
		}
	}
	m, steps := AGM(1, math.Cos(45*deg))
	if len(steps) < 4 {
		t.Fatalf("%d steps", len(steps))
	}
	for i, w := range [][2]float64{{1, 0.707107}, {0.853553, 0.840896}, {0.847225, 0.847201}, {0.8472131, 0.8472131}} {
		near(t, "the AGM steps a", steps[i][0], w[0], 5e-7)
		near(t, "the AGM steps b", steps[i][1], w[1], 5e-7)
	}
	if math.Abs(steps[3][0]-steps[3][1]) > 1e-10*m {
		t.Errorf("three steps at 90 degrees agree to %.3g, want ten digits", steps[3][0]-steps[3][1])
	}
	_, steps = AGM(1, math.Cos(85*deg))
	if a := steps[5]; math.Abs(a[0]-a[1]) > 1e-15 {
		t.Errorf("five steps at 170 degrees agree to %.3g, want the rounding", a[0]-a[1])
	}
	a1 := (1 + math.Cos(30*deg)) / 2
	near(t, "1/a1 at 60 degrees", 1/a1, 1.0717968, 5e-8)
	near(t, "the clock in s a day", (math.Pow(4*deg, 2)-math.Pow(3*deg, 2))/16*86400, 11.5, 0.05)
}

// fig:ser-swing-apart: at 3.3 T0 the pendulum at 90 degrees has made 2.8 of its own periods and is half a period
// behind the one at 10 degrees; the swing of RK4 has the period of the AGM.
func TestSwing(t *testing.T) {
	r90, _ := Ratio(90 * deg)
	r10, _ := Ratio(10 * deg)
	near(t, "the periods at 3.3 T0", 3.3/r90, 2.7958, 5e-5)
	near(t, "the lag", 3.3/r10-3.3/r90, 0.4979, 5e-5)
	x, err := Swing(90*deg, 1e-3, 5000)
	if err != nil || len(x) != 5001 || x[0] != 1 {
		t.Fatalf("swing: %v, %d points", err, len(x))
	}
	// One exact period after the release the pendulum is back at its amplitude.
	i := int(math.Round(r90 / 1e-3))
	if math.Abs(x[i]-1) > 1e-5 {
		t.Errorf("theta/theta0 after one period is %.8g, want 1", x[i])
	}
	for _, v := range x {
		if v > 1+1e-9 || v < -1-1e-9 {
			t.Fatalf("theta/theta0 = %.12g, out of -1 to 1", v)
		}
	}
	if _, err := Swing(math.Pi, 1e-3, 10); err != ErrAmplitude {
		t.Error("an amplitude of 180 degrees gives no error")
	}
}
