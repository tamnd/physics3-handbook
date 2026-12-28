// The tests of F6 Chapter 3. Each method is first tested on a model whose
// answer is known, then on the simulated data sets that the text prints,
// and last on the NIST problems of the extract against the certified values.
package nlfit

import (
	"encoding/csv"
	"encoding/json"
	"math"
	"math/rand/v2"
	"os"
	"strconv"
	"testing"
)

const extract = "../../../data/F6/nist-strd-nonlinear/extract/"

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol || math.IsNaN(got) {
		t.Errorf("%s = %.10g, want %.10g within %.2g", name, got, want, tol)
	}
}

// nist reads the observations of a NIST problem and its certified
// parameters, standard deviations and residual sum of squares.
func nist(t *testing.T, name, file string) (d Data, b, sd []float64, rss float64, starts [2][]float64) {
	t.Helper()
	f, err := os.Open(extract + file)
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		t.Fatal(err)
	}
	num := func(s string) float64 {
		v, err := strconv.ParseFloat(s, 64)
		if err != nil {
			t.Fatal(err)
		}
		return v
	}
	for _, r := range rows[1:] {
		d.X = append(d.X, num(r[0]))
		d.Y = append(d.Y, num(r[1]))
	}
	raw, err := os.ReadFile(extract + "certified.json")
	if err != nil {
		t.Fatal(err)
	}
	var c struct {
		Problems map[string]struct {
			Parameters []struct{ Start1, Start2, Value, Sd string }
			RSS        string `json:"residual_sum_of_squares"`
		}
	}
	if err := json.Unmarshal(raw, &c); err != nil {
		t.Fatal(err)
	}
	pr := c.Problems[name]
	for _, q := range pr.Parameters {
		b = append(b, num(q.Value))
		sd = append(sd, num(q.Sd))
		starts[0] = append(starts[0], num(q.Start1))
		starts[1] = append(starts[1], num(q.Start2))
	}
	return d, b, sd, num(pr.RSS), starts
}

// For a model that is linear in its parameters the linearised model is
// the model itself: one step of Gauss-Newton from anywhere lands on the
// least-squares line of F2, up to the rounding of the differences.
func TestLinearOneStep(t *testing.T) {
	line := func(x float64, p []float64) float64 { return p[0] + p[1]*x }
	d := Data{X: []float64{0, 1, 2, 3, 4}, Y: []float64{1.1, 2.9, 5.2, 7.1, 8.8}}
	res := GaussNewton(line, d, []float64{-40, 13}, 10)
	near(t, "intercept", res.P[0], 1.10, 1e-10) // the normal equations of F2
	near(t, "slope", res.P[1], 1.96, 1e-10)
	near(t, "after one step", res.Path[1][1], 1.96, 1e-8)
	if !res.Converged || res.Steps > 3 {
		t.Errorf("steps %d, converged %v", res.Steps, res.Converged)
	}
}

// The differences of Jacobian against the derivatives worked by hand.
func TestJacobian(t *testing.T) {
	d := Data{X: []float64{0, 0.5, 1, 2}, Y: make([]float64, 4), U: []float64{0.1, 0.1, 0.2, 0.2}}
	p := []float64{1.3, 0.8}
	J := Jacobian(Decay, d, p)
	for i, x := range d.X {
		e := math.Exp(-x / p[1])
		near(t, "dA", J[i][0], e/d.U[i], 1e-9)
		near(t, "dtau", J[i][1], p[0]*x/(p[1]*p[1])*e/d.U[i], 1e-8)
	}
}

// The simulated decay of the text: A = 1, tau = 0.8 s, readings every
// 0.1 s from 0 to 3 s, u = 0.02, rounded to 0.001 as the text prints them.
var decayY = []float64{0.989, 0.889, 0.800, 0.680, 0.612, 0.544, 0.461, 0.415, 0.366, 0.292,
	0.301, 0.249, 0.213, 0.186, 0.166, 0.160, 0.133, 0.092, 0.106, 0.101,
	0.065, 0.121, 0.039, 0.090, 0.080, 0.077, 0.051, 0.050, 0.052, 0.044, -0.026}

func decayTimes() []float64 {
	t := make([]float64, 31)
	for i := range t {
		t[i] = float64(i) / 10
	}
	return t
}

func decayData() Data {
	u := make([]float64, 31)
	for i := range u {
		u[i] = 0.02
	}
	return Data{X: decayTimes(), Y: decayY, U: u}
}

// The simulated resonance of the text: H = 1, f0 = 880 Hz, Gamma = 4 Hz,
// readings every 1 Hz from 860 to 900 Hz, u = 0.02, rounded to 0.001.
var lorentzY = []float64{-0.022, -0.012, 0.027, 0.030, 0.041, -0.022, 0.030, 0.046, 0.028, 0.041,
	0.060, 0.061, 0.064, 0.092, 0.097, 0.133, 0.182, 0.324, 0.496, 0.772,
	1.017, 0.794, 0.505, 0.300, 0.198, 0.158, 0.098, 0.061, 0.066, 0.022,
	0.035, 0.080, 0.010, 0.025, -0.005, 0.031, 0.011, 0.069, 0.002, -0.003, 0.006}

func freqs() []float64 {
	f := make([]float64, 41)
	for i := range f {
		f[i] = 860 + float64(i)
	}
	return f
}

func lorentzData() Data {
	u := make([]float64, 41)
	for i := range u {
		u[i] = 0.02
	}
	return Data{X: freqs(), Y: lorentzY, U: u}
}

// The two data sets come from Simulate with the seeds of the text.
func TestSimulated(t *testing.T) {
	d := Simulate(Decay, []float64{1, 0.8}, decayTimes(), 0.02, rand.New(rand.NewPCG(3, 800)))
	l := Simulate(Lorentz, []float64{1, 880, 4}, freqs(), 0.02, rand.New(rand.NewPCG(8, 880)))
	for i, y := range d.Y {
		near(t, "decay reading", math.Round(y*1000)/1000, decayY[i], 1e-12)
	}
	for i, y := range l.Y {
		near(t, "resonance reading", math.Round(y*1000)/1000, lorentzY[i], 1e-12)
	}
}

// region decayex
// The decay of Sections 3.1 and 3.2. The log trick drops the last reading
// and gives tau = 0.916 s. From the guess A = 0.5, tau = 2 s, Gauss-Newton
// jumps to tau < 0 and runs away; LM reaches the minimum in 7 steps.
func TestDecayExample(t *testing.T) {
	d := decayData()
	A, tau, used := LogDecay(d)
	near(t, "log A", A, 0.868, 0.0005)
	near(t, "log tau", tau, 0.916, 0.0005)
	if used != 30 {
		t.Errorf("log fit used %d readings", used)
	}
	gn := GaussNewton(Decay, d, []float64{0.5, 2}, 10)
	near(t, "GN step 1 A", gn.Path[1][0], 0.893, 0.0005)
	near(t, "GN step 1 tau", gn.Path[1][1], -0.727, 0.0005)
	if gn.Converged || gn.P[1] > -1e6 {
		t.Errorf("GN from (0.5, 2) should run away, ends at %v", gn.P)
	}
	if g := GaussNewton(Decay, d, []float64{0.9, 0.9}, 10); !g.Converged || g.Steps != 6 {
		t.Errorf("GN from (0.9, 0.9): %d steps, converged %v", g.Steps, g.Converged)
	}
	lm := LM(Decay, d, []float64{0.5, 2})
	if !lm.Converged || lm.Steps != 7 || lm.Refused != 3 {
		t.Errorf("LM: %d steps, %d refused, converged %v", lm.Steps, lm.Refused, lm.Converged)
	}
	near(t, "A", lm.P[0], 0.9996, 0.00005)
	near(t, "tau", lm.P[1], 0.8003, 0.00005)
	near(t, "chi2", lm.Chi2, 33.45, 0.005)
	near(t, "lambda of step 1", lm.Lambdas[0], 1, 1e-12)
	near(t, "lambda of step 7", lm.Lambdas[6], 1e-6, 1e-18)
	V, err := Covariance(Decay, d, lm.P, false)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "u(A)", math.Sqrt(V[0][0]), 0.0126, 0.00005)
	near(t, "u(tau)", math.Sqrt(V[1][1]), 0.0153, 0.00005)
	near(t, "corr", Correlation(V, 0, 1), -0.665, 0.0005)
}

// endregion

// Toy experiments: the nonlinear fit scatters about the true tau with
// the spread that Covariance gives, and the log trick is biased and
// scatters four times as much.
func TestDecayToys(t *testing.T) {
	r := rand.New(rand.NewPCG(4, 4))
	const toys = 2000
	var s1, s2, p1, p2, l1, l2 float64
	for k := 0; k < toys; k++ {
		e := Simulate(Decay, []float64{1, 0.8}, decayTimes(), 0.02, r)
		q := LM(Decay, e, []float64{0.5, 2})
		if !q.Converged {
			t.Fatal("toy did not converge")
		}
		V, _ := Covariance(Decay, e, q.P, false)
		pull := (q.P[1] - 0.8) / math.Sqrt(V[1][1])
		_, lt, _ := LogDecay(e)
		s1, s2 = s1+q.P[1], s2+q.P[1]*q.P[1]
		p1, p2 = p1+pull, p2+pull*pull
		l1, l2 = l1+lt, l2+lt*lt
	}
	sd := func(a, b float64) float64 { return math.Sqrt(b/toys - a*a/toys/toys) }
	near(t, "mean tau", s1/toys, 0.8001, 0.00005)
	near(t, "sd tau", sd(s1, s2), 0.0152, 0.00005)
	near(t, "mean pull", p1/toys, -0.02, 0.005)
	near(t, "sd pull", sd(p1, p2), 0.99, 0.005)
	near(t, "mean log tau", l1/toys, 0.776, 0.0005)
	near(t, "sd log tau", sd(l1, l2), 0.059, 0.0005)
}

// region lorentzex
// The resonance of Section 3.3: the fit, the correlation of the height
// and the width, Q = f0/Gamma with its uncertainty, and the curvature of
// chi2/2 worked in full against J^T J.
func TestLorentzExample(t *testing.T) {
	d := lorentzData()
	res := LM(Lorentz, d, []float64{0.8, 879, 6})
	if !res.Converged {
		t.Fatal("no convergence")
	}
	H, f0, G := res.P[0], res.P[1], res.P[2]
	near(t, "H", H, 0.9991, 0.00005)
	near(t, "f0", f0, 880.018, 0.0005)
	near(t, "Gamma", G, 3.991, 0.0005)
	near(t, "chi2", res.Chi2, 39.26, 0.005)
	V, _ := Covariance(Lorentz, d, res.P, false)
	near(t, "u(H)", math.Sqrt(V[0][0]), 0.0159, 0.00005)
	near(t, "u(f0)", math.Sqrt(V[1][1]), 0.0320, 0.00005)
	near(t, "u(Gamma)", math.Sqrt(V[2][2]), 0.0901, 0.00005)
	near(t, "corr(H, Gamma)", Correlation(V, 0, 2), -0.706, 0.0005)
	near(t, "corr(f0, Gamma)", Correlation(V, 1, 2), 0, 0.001)
	Q := f0 / G
	uQ := Q * math.Sqrt(V[1][1]/(f0*f0)+V[2][2]/(G*G)-2*V[1][2]/(f0*G))
	near(t, "Q", Q, 220.5, 0.05)
	near(t, "u(Q)", uQ, 4.98, 0.005)
	W, err := Inverse(Curvature(Lorentz, d, res.P))
	if err != nil {
		t.Fatal(err)
	}
	for j := range W {
		if r := math.Sqrt(W[j][j] / V[j][j]); r < 0.98 || r > 1.02 {
			t.Errorf("full curvature against J^T J for p%d: ratio %.4f", j, r)
		}
	}
}

// endregion

// Toys of the resonance: the scatter of the fitted H and Gamma has the
// spreads and the correlation of the covariance matrix.
func TestLorentzToys(t *testing.T) {
	r := rand.New(rand.NewPCG(6, 6))
	const toys = 2000
	var g1, g2, h1, h2, hg float64
	for k := 0; k < toys; k++ {
		e := Simulate(Lorentz, []float64{1, 880, 4}, freqs(), 0.02, r)
		q := LM(Lorentz, e, []float64{0.8, 879, 6})
		if !q.Converged || q.P[2] < 0 {
			t.Fatal("toy", k, q.P)
		}
		g1, g2 = g1+q.P[2], g2+q.P[2]*q.P[2]
		h1, h2 = h1+q.P[0], h2+q.P[0]*q.P[0]
		hg += q.P[0] * q.P[2]
	}
	sg, sh := math.Sqrt(g2/toys-g1*g1/toys/toys), math.Sqrt(h2/toys-h1*h1/toys/toys)
	near(t, "sd Gamma", sg, 0.090, 0.0005)
	near(t, "sd H", sh, 0.0160, 0.00005)
	near(t, "corr", (hg/toys-g1*h1/toys/toys)/(sg*sh), -0.69, 0.005)
}

// region eckerle
// Eckerle4 of NIST: from the second start both methods find the certified
// values; from the first, neither does. The standard deviations of NIST
// are those of Covariance scaled by chi2/(n - m).
func TestEckerle4(t *testing.T) {
	d, b, sd, rss, starts := nist(t, "Eckerle4", "eckerle4.csv")
	for _, res := range []Result{LM(Eckerle4, d, starts[1]), GaussNewton(Eckerle4, d, starts[1], 100)} {
		if !res.Converged {
			t.Fatal("no convergence from start 2")
		}
		for j := range b {
			if lre := -math.Log10(math.Abs(res.P[j]-b[j]) / math.Abs(b[j])); lre < 8 {
				t.Errorf("b%d = %.12g, certified %.12g", j+1, res.P[j], b[j])
			}
		}
		near(t, "RSS", res.Chi2, rss, 1e-13)
	}
	lm := LM(Eckerle4, d, starts[1])
	V, _ := Covariance(Eckerle4, d, lm.P, true)
	for j := range sd {
		near(t, "sd", math.Sqrt(V[j][j])/sd[j], 1, 1e-6)
	}
	U, _ := Covariance(Eckerle4, d, lm.P, false)
	near(t, "unscaled u(b3), u = 1", math.Sqrt(U[2][2]), 6.92, 0.005)
	near(t, "corr(b1, b2)", Correlation(V, 0, 1), 0.577, 0.0005)
	g1, l1 := GaussNewton(Eckerle4, d, starts[0], 100), LM(Eckerle4, d, starts[0])
	if g1.Converged || l1.Converged || l1.Steps != 1000 {
		t.Errorf("start 1: GN %v, LM %v after %d steps", g1.Converged, l1.Converged, l1.Steps)
	}
	near(t, "LM RSS from start 1", l1.Chi2, 0.4982, 0.00005)
	near(t, "LM width from start 1", l1.P[1], 5265, 1)
}

// endregion

// A grid of 48 starts for Eckerle4, b1 = 1.5: Gauss-Newton reaches the
// certified minimum from 16, LM from 47.
func TestEckerle4Starts(t *testing.T) {
	d, b, _, _, _ := nist(t, "Eckerle4", "eckerle4.csv")
	found := func(r Result) bool { return r.Converged && math.Abs(r.P[2]-b[2]) < 1e-6 }
	var gn, lm int
	for _, w := range []float64{2, 3, 4, 6, 8, 10} {
		for _, c := range []float64{430, 440, 445, 450, 455, 460, 470, 480} {
			p0 := []float64{1.5, w, c}
			if found(GaussNewton(Eckerle4, d, p0, 100)) {
				gn++
			}
			if found(LM(Eckerle4, d, p0)) {
				lm++
			}
		}
	}
	if gn != 16 || lm != 47 {
		t.Errorf("GN found the minimum from %d starts, LM from %d", gn, lm)
	}
}

// The residual sum of squares of a flat line at the mean transmittance,
// near which LM stops from the first start.
func TestEckerle4Flat(t *testing.T) {
	d, _, _, _, _ := nist(t, "Eckerle4", "eckerle4.csv")
	m := 0.0
	for _, y := range d.Y {
		m += y / float64(len(d.Y))
	}
	s := 0.0
	for _, y := range d.Y {
		s += (y - m) * (y - m)
	}
	near(t, "mean", m, 0.0758, 0.00005)
	near(t, "flat RSS", s, 0.4985, 0.00005)
}

// ringData returns the 61 readings of the damped sine of sec:nlf-traps:
// Ring with A = 1 and f = 2 Hz at t = 0, 0.05, ..., 3 s, with u = 0.05,
// rounded to 0.001.
func ringData() Data {
	r := rand.New(rand.NewPCG(3, 7))
	x := make([]float64, 61)
	for i := range x {
		x[i] = 0.05 * float64(i)
	}
	d := Simulate(Ring, []float64{1, 2}, x, 0.05, r)
	for i := range d.Y {
		d.Y[i] = math.Round(d.Y[i]*1000) / 1000
	}
	return d
}

// region trap
// The damped sine from two starts. LM goes downhill from where it starts:
// from f = 1.5 Hz it finds the true frequency, from f = 3.5 Hz it stops at
// a false minimum, where the chi-square is 38 times larger.
func TestRingStarts(t *testing.T) {
	d := ringData()
	good := LM(Ring, d, []float64{0.5, 1.5})
	bad := LM(Ring, d, []float64{0.5, 3.5})
	if !good.Converged || !bad.Converged {
		t.Fatal("a fit did not converge")
	}
	near(t, "A", good.P[0], 1.0398, 0.00005)
	near(t, "f", good.P[1], 2.0074, 0.00005)
	near(t, "chi2", good.Chi2, 64.12, 0.005)
	near(t, "false A", bad.P[0], 0.1277, 0.00005)
	near(t, "false f", bad.P[1], 3.4693, 0.00005)
	near(t, "false chi2", bad.Chi2, 2419.2, 0.05)
}

// endregion

// The profile of the chi-square over f, with A at its best for each f (a
// straight-line fit through the origin), has three minima from 0.5 to
// 4.5 Hz, and LM from any A reaches the one whose valley holds the start.
func TestRingMap(t *testing.T) {
	d := ringData()
	if good := LM(Ring, d, []float64{0.5, 1.5}); good.Steps != 10 {
		t.Errorf("LM from f = 1.5 Hz took %d steps", good.Steps)
	}
	if bad := LM(Ring, d, []float64{0.5, 3.5}); bad.Steps != 19 {
		t.Errorf("LM from f = 3.5 Hz took %d steps", bad.Steps)
	}
	profile := func(f float64) float64 {
		var sy, sg float64
		for i, x := range d.X {
			g := math.Exp(-x) * math.Cos(2*math.Pi*f*x)
			sy += d.Y[i] * g
			sg += g * g
		}
		return Chi2(Ring, d, []float64{sy / sg, f})
	}
	var mins, humps []float64
	for k := 1; k < 4000; k++ {
		f := 0.5 + 0.001*float64(k)
		a, b, c := profile(f-0.001), profile(f), profile(f+0.001)
		if b < a && b < c {
			mins = append(mins, f)
		}
		if b > a && b > c {
			humps = append(humps, f, b)
		}
	}
	if len(mins) != 3 || len(humps) != 4 {
		t.Fatalf("minima %v, humps %v", mins, humps)
	}
	near(t, "first minimum", mins[0], 2.007, 0.0005)
	near(t, "second minimum", mins[1], 3.469, 0.0005)
	near(t, "third minimum", mins[2], 4.183, 0.0005)
	near(t, "first hump", humps[0], 3.180, 0.0005)
	near(t, "its chi2", humps[1], 2430.7, 0.05)
	near(t, "second hump", humps[2], 3.824, 0.0005)
	near(t, "chi2 with A = 0", Chi2(Ring, d, []float64{0, 2}), 2455.2, 0.05)
	third := LM(Ring, d, []float64{0.5, 4.2})
	near(t, "third A", third.P[0], 0.1525, 0.00005)
	near(t, "third chi2", third.Chi2, 2403.9, 0.05)
	V, err := Covariance(Ring, d, LM(Ring, d, []float64{0.5, 1.5}).P, false)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "u(A)", math.Sqrt(V[0][0]), 0.0213, 0.00005)
	near(t, "u(f)", math.Sqrt(V[1][1]), 0.0050, 0.00005)
	Vb, err := Covariance(Ring, d, LM(Ring, d, []float64{0.5, 3.5}).P, false)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "false u(f)", math.Sqrt(Vb[1][1]), 0.0406, 0.00005)
	for _, A := range []float64{0.1, 0.5, 1, 1.5} {
		for k := 0; k <= 40; k++ {
			f := 0.5 + 0.1*float64(k)
			want := 2.0074
			switch {
			case f > 3.85:
				want = 4.1826
			case f > 3.15:
				want = 3.4693
			}
			res := LM(Ring, d, []float64{A, f})
			if !res.Converged || math.Abs(res.P[1]-want) > 0.0001 {
				t.Errorf("start A = %g, f = %g: f = %.4f, want %.4f", A, f, res.P[1], want)
			}
		}
	}
}

// region mgh09
// MGH09 from the first start: LM crawls along a valley for 192 steps.
// From the second start Gauss-Newton converges to a false minimum.
func TestMGH09Traps(t *testing.T) {
	d, b, _, rss, st := nist(t, "MGH09", "mgh09.csv")
	l := LM(MGH09, d, st[0])
	if !l.Converged || l.Steps != 192 || l.Refused != 193 {
		t.Errorf("LM: %v after %d steps, %d refused", l.Converged, l.Steps, l.Refused)
	}
	near(t, "RSS after 10 steps", Chi2(MGH09, d, l.Path[10]), 0.00191, 0.000005)
	near(t, "RSS after 140 steps", Chi2(MGH09, d, l.Path[140]), 0.000714, 0.0000005)
	near(t, "RSS at the end", l.Chi2, rss, 1e-14)
	g := GaussNewton(MGH09, d, st[1], 1000)
	if !g.Converged || g.Steps != 97 {
		t.Errorf("GN: %v after %d steps", g.Converged, g.Steps)
	}
	near(t, "false RSS", g.Chi2, 4.2367e-4, 5e-8)
	for j, want := range []float64{0.225356, -0.414754, -0.024453, -0.177970} {
		near(t, "false b", g.P[j], want, 5e-7)
	}
	if again := LM(MGH09, d, g.P); again.Steps != 0 {
		t.Errorf("LM moved from the false minimum in %d steps", again.Steps)
	}
	_ = b
}

// endregion

// The valley of MGH09 in more detail, and the false minimum: a true
// minimum, since the leading minors of the curvature are all positive,
// with a pole of the model between the readings at x = 0.25 and 0.5.
func TestMGH09Detail(t *testing.T) {
	d, b, _, _, st := nist(t, "MGH09", "mgh09.csv")
	l := LM(MGH09, d, st[0])
	near(t, "RSS at the start", Chi2(MGH09, d, l.Path[0]), 897.55, 0.005)
	near(t, "RSS after 3 steps", Chi2(MGH09, d, l.Path[3]), 0.0104, 0.00005)
	near(t, "RSS after 50 steps", Chi2(MGH09, d, l.Path[50]), 0.00164, 0.000005)
	near(t, "RSS after 160 steps", Chi2(MGH09, d, l.Path[160]), 0.000308, 0.0000005)
	m2, m3 := 0.0, 0.0
	for _, p := range l.Path {
		m2, m3 = math.Max(m2, p[1]), math.Max(m3, p[2])
	}
	near(t, "largest b2", m2, 167.9, 0.05)
	near(t, "largest b3", m3, 181.0, 0.05)
	g := GaussNewton(MGH09, d, st[1], 1000)
	H := Curvature(MGH09, d, g.P)
	for k := 1; k <= 4; k++ {
		A := make([][]float64, k)
		for i := range A {
			A[i] = append([]float64(nil), H[i][:k]...)
		}
		det := 1.0
		for c := 0; c < k; c++ {
			for i := c + 1; i < k; i++ {
				q := A[i][c] / A[c][c]
				for j := c; j < k; j++ {
					A[i][j] -= q * A[c][j]
				}
			}
			det *= A[c][c]
		}
		if det <= 0 {
			t.Errorf("leading minor %d = %g", k, det)
		}
	}
	p := g.P
	near(t, "pole", (-p[2]+math.Sqrt(p[2]*p[2]-4*p[3]))/2, 0.4343, 0.00005)
	near(t, "zero", -p[1], 0.4148, 0.00005)
	V, err := Covariance(MGH09, d, b, true)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "r(b2, b4)", Correlation(V, 1, 3), 0.989, 0.0005)
}

// least returns the smallest number of digits over the parameters.
func least(p, b []float64) float64 {
	m := 11.0
	for j := range b {
		m = math.Min(m, Digits(p[j], b[j]))
	}
	return m
}

// region nist
// Three NIST problems from both starts: the digits that LM and
// Gauss-Newton share with the certified values, the least over the
// parameters, and the scaled standard deviations of LM to 1e-6.
func TestNIST(t *testing.T) {
	cases := []struct {
		name, file string
		f          Model
		lm, gn     [2]float64
	}{
		{"Misra1a", "misra1a.csv", Misra1a, [2]float64{9.6, 9.6}, [2]float64{10.5, 11}},
		{"Thurber", "thurber.csv", Thurber, [2]float64{7.4, 7.6}, [2]float64{0, 8.5}},
		{"MGH09", "mgh09.csv", MGH09, [2]float64{8.1, 7.3}, [2]float64{0, 0}},
	}
	for _, c := range cases {
		d, b, sd, rss, st := nist(t, c.name, c.file)
		for k := 0; k < 2; k++ {
			l := LM(c.f, d, st[k])
			g := GaussNewton(c.f, d, st[k], 1000)
			near(t, c.name+" LM digits", least(l.P, b), c.lm[k], 0.05)
			near(t, c.name+" GN digits", least(g.P, b), c.gn[k], 0.05)
			if Digits(l.Chi2, rss) < 10 {
				t.Errorf("%s: RSS %.10g, certified %.10g", c.name, l.Chi2, rss)
			}
			V, err := Covariance(c.f, d, l.P, true)
			if err != nil {
				t.Fatal(err)
			}
			for j := range sd {
				near(t, c.name+" sd ratio", math.Sqrt(V[j][j])/sd[j], 1, 1e-6)
			}
		}
	}
}

// endregion

// How each run of TestNIST ends: the steps of LM, taken and refused, and
// whether Gauss-Newton converged.
func TestNISTRuns(t *testing.T) {
	cases := []struct {
		name, file string
		f          Model
		steps, ref [2]int
		gn         [2]bool
	}{
		{"Misra1a", "misra1a.csv", Misra1a, [2]int{37, 5}, [2]int{32, 0}, [2]bool{true, true}},
		{"Thurber", "thurber.csv", Thurber, [2]int{40, 30}, [2]int{42, 31}, [2]bool{false, true}},
		{"MGH09", "mgh09.csv", MGH09, [2]int{192, 33}, [2]int{193, 35}, [2]bool{false, true}},
	}
	for _, c := range cases {
		d, _, _, _, st := nist(t, c.name, c.file)
		for k := 0; k < 2; k++ {
			l := LM(c.f, d, st[k])
			g := GaussNewton(c.f, d, st[k], 1000)
			if !l.Converged || l.Steps != c.steps[k] || l.Refused != c.ref[k] || g.Converged != c.gn[k] {
				t.Errorf("%s start %d: LM %v %d steps %d refused, GN %v", c.name, k+1, l.Converged, l.Steps, l.Refused, g.Converged)
			}
		}
	}
	// Gauss-Newton on Thurber from the first start never settles, and on
	// MGH09 from the first start it stops after 50 steps, where the
	// sum of squares has grown past a million.
	d, _, _, _, st := nist(t, "MGH09", "mgh09.csv")
	g := GaussNewton(MGH09, d, st[0], 1000)
	if g.Steps != 50 || g.Chi2 < 1e6 {
		t.Errorf("GN on MGH09: %d steps, RSS %g", g.Steps, g.Chi2)
	}
}

// region misra
// Misra1a from the first start of NIST, by LM: 37 steps taken and 32
// refused, 30 of the steps taken with lambda = 0.01.
func TestMisra1a(t *testing.T) {
	d, b, _, _, st := nist(t, "Misra1a", "misra1a.csv")
	l := LM(Misra1a, d, st[0])
	slow := 0
	for _, lambda := range l.Lambdas {
		if lambda == 0.01 {
			slow++
		}
	}
	if !l.Converged || l.Steps != 37 || l.Refused != 32 || slow != 30 {
		t.Errorf("%v: %d steps, %d refused, %d at 0.01", l.Converged, l.Steps, l.Refused, slow)
	}
	near(t, "RSS at the start", Chi2(Misra1a, d, l.Path[0]), 10780, 0.5)
	near(t, "b1 after 1 step", l.Path[1][0], 674.17, 0.005)
	near(t, "RSS after 3 steps", Chi2(Misra1a, d, l.Path[3]), 19.86, 0.005)
	near(t, "b1 after 30 steps", l.Path[30][0], 280.09, 0.005)
	near(t, "RSS after 30 steps", Chi2(Misra1a, d, l.Path[30]), 1.808, 0.0005)
	near(t, "b1", l.P[0], b[0], 1e-7)
	near(t, "digits", least(l.P, b), 9.6, 0.05)
}

// endregion

// Gauss-Newton on Misra1a from the first start: its first step throws b1
// to -3767, yet it converges in 8 steps.
func TestMisra1aGN(t *testing.T) {
	d, _, _, _, st := nist(t, "Misra1a", "misra1a.csv")
	g := GaussNewton(Misra1a, d, st[0], 100)
	near(t, "b1 after 1 step", g.Path[1][0], -3767, 0.5)
	if !g.Converged || g.Steps != 8 {
		t.Errorf("GN: %v after %d steps", g.Converged, g.Steps)
	}
}

const glass = "../../../data/F6/phone-resonance/extract/"

// region glass
// The lab: the simulated spectrum of the held glass, 41 bins within 60 Hz
// of its highest one, fitted by Line. The readings have no stated
// uncertainty, so the covariance is scaled.
func TestGlass(t *testing.T) {
	d, err := ReadCSV(glass+"held.csv", 725, 845)
	if err != nil {
		t.Fatal(err)
	}
	res := LM(Line, d, []float64{22.66, 785.16, 10})
	V, err := Covariance(Line, d, res.P, true)
	if err != nil || !res.Converged || len(d.X) != 41 {
		t.Fatal("the fit failed")
	}
	f0, G := res.P[1], res.P[2]
	Q := f0 / G
	uQ := Q * math.Sqrt(V[1][1]/(f0*f0)+V[2][2]/(G*G)-2*V[1][2]/(f0*G))
	tau := 1 / (math.Pi * G)
	near(t, "a0", res.P[0], 23.14, 0.005)
	near(t, "f0", f0, 783.85, 0.005)
	near(t, "Gamma", G, 12.20, 0.005)
	near(t, "u(a0)", math.Sqrt(V[0][0]), 0.115, 0.0005)
	near(t, "u(f0)", math.Sqrt(V[1][1]), 0.049, 0.0005)
	near(t, "u(Gamma)", math.Sqrt(V[2][2]), 0.105, 0.0005)
	near(t, "s", math.Sqrt(res.Chi2/38), 0.167, 0.0005)
	near(t, "Q", Q, 64.25, 0.005)
	near(t, "u(Q)", uQ, 0.55, 0.005)
	near(t, "tau (ms)", 1000*tau, 26.09, 0.005)
	near(t, "u(tau) (ms)", 1000*tau*math.Sqrt(V[2][2])/G, 0.22, 0.005)
}

// endregion

// The residuals of the lab fit: 24 of the 41 are positive, in 25 runs.
func TestGlassResiduals(t *testing.T) {
	d, err := ReadCSV(glass+"held.csv", 725, 845)
	if err != nil {
		t.Fatal(err)
	}
	r := Residuals(Line, d, LM(Line, d, []float64{22.66, 785.16, 10}).P)
	pos, runs := 0, 1
	for i := range r {
		if r[i] > 0 {
			pos++
		}
		if i > 0 && (r[i] > 0) != (r[i-1] > 0) {
			runs++
		}
	}
	if pos != 24 || runs != 25 {
		t.Errorf("%d positive, %d runs", pos, runs)
	}
	near(t, "first bin", d.X[0], 726.562, 0.0005)
	near(t, "last bin", d.X[40], 843.750, 0.0005)
}

// exactLine is the amplitude spectrum of the whole ring, not only near its
// peak: a0 Gamma f0 / sqrt((f0^2 + Gamma^2/4 - f^2)^2 + Gamma^2 f^2).
func exactLine(f float64, p []float64) float64 {
	h := p[2] / 2
	q := p[1]*p[1] + h*h - f*f
	return p[0] * p[2] * p[1] / math.Sqrt(q*q+p[2]*p[2]*f*f)
}

// The same spectrum without the noise of the room, by the discrete
// Fourier transform of fetch.py: Line puts the centre 0.08 Hz low, the
// exact line finds it, and on the noisy spectrum the exact line gives
// 783.93 Hz.
func TestGlassExact(t *testing.T) {
	const fs, n, t0, tau = 48000.0, 16384, 0.02, 1 / (math.Pi * 12)
	x := make([]float64, n)
	for i := range x {
		if s := float64(i) / fs; s >= t0 {
			x[i] = 0.3 * math.Exp(-(s-t0)/tau) * math.Sin(2*math.Pi*784*(s-t0))
		}
	}
	var d Data
	for k := 248; k <= 288; k++ {
		var re, im float64
		for i, v := range x {
			a := -2 * math.Pi * float64(k) * float64(i) / n
			re += v * math.Cos(a)
			im += v * math.Sin(a)
		}
		d.X = append(d.X, float64(k)*fs/n)
		d.Y = append(d.Y, 2000*math.Hypot(re, im)/n)
	}
	near(t, "first bin", d.X[0], 726.562, 0.0005)
	approx := LM(Line, d, []float64{22.66, 785.16, 10})
	near(t, "f0 by Line", approx.P[1], 783.92, 0.005)
	near(t, "Gamma by Line", approx.P[2], 12.00, 0.005)
	exact := LM(exactLine, d, []float64{22.66, 785.16, 10})
	near(t, "f0 by the exact line", exact.P[1], 784.000, 0.0005)
	near(t, "Gamma by the exact line", exact.P[2], 12.000, 0.0005)
	held, err := ReadCSV(glass+"held.csv", 725, 845)
	if err != nil {
		t.Fatal(err)
	}
	e := LM(exactLine, held, []float64{22.66, 785.16, 10})
	V, err := Covariance(exactLine, held, e.P, true)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "f0", e.P[1], 783.935, 0.0005)
	near(t, "u(f0)", math.Sqrt(V[1][1]), 0.049, 0.0005)
	near(t, "Gamma", e.P[2], 12.20, 0.005)
}

// The glass held by its stem: its peak is narrower than one bin, and the
// fit fails. LM uses up its 1000 steps, the width falls below 0.01 Hz and
// the height climbs past 38 000.
func TestGlassFree(t *testing.T) {
	d, err := ReadCSV(glass+"free.csv", 731, 851)
	if err != nil {
		t.Fatal(err)
	}
	res := LM(Line, d, []float64{162.3, 791.02, 10})
	if res.Converged || res.Steps != 1000 || len(d.X) != 41 {
		t.Errorf("%v after %d steps, %d bins", res.Converged, res.Steps, len(d.X))
	}
	if res.P[2] > 0.01 || res.P[0] < 38000 {
		t.Errorf("Gamma = %g, a0 = %g", res.P[2], res.P[0])
	}
	near(t, "s", math.Sqrt(res.Chi2/38), 2.81, 0.005)
}
