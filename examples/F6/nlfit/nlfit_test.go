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
	if g := GaussNewton(Decay, d, []float64{0.9, 0.9}, 10); !g.Converged || g.Steps != 7 {
		t.Errorf("GN from (0.9, 0.9): %d steps, converged %v", g.Steps, g.Converged)
	}
	lm := LM(Decay, d, []float64{0.5, 2})
	if !lm.Converged || lm.Steps != 7 || lm.Refused != 12 {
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
			if lre := -math.Log10(math.Abs(res.P[j]-b[j]) / math.Abs(b[j])); lre < 9 {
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
