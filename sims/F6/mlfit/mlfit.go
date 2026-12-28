package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strconv"
)

// Model returns the value of a model at x for the parameters p.
type Model func(x float64, p []float64) float64

// Data are readings Y at the points X with the uncertainties U; with U nil
// every reading has the uncertainty 1.
type Data struct{ X, Y, U []float64 }

func residuals(f Model, d Data, p []float64) []float64 {
	r := make([]float64, len(d.X))
	for i, x := range d.X {
		r[i] = d.Y[i] - f(x, p)
		if d.U != nil {
			r[i] /= d.U[i]
		}
	}
	return r
}

// Chi2 is the sum of the squared scaled residuals.
func Chi2(f Model, d Data, p []float64) float64 {
	s := 0.0
	for _, v := range residuals(f, d, p) {
		s += v * v
	}
	return s
}

// jacobian takes the derivatives of f(x_i)/u_i by central differences
// with the step 6e-6 times the size of each parameter.
func jacobian(f Model, d Data, p []float64) [][]float64 {
	J := make([][]float64, len(d.X))
	for i := range J {
		J[i] = make([]float64, len(p))
	}
	q := append([]float64(nil), p...)
	for j := range p {
		h := 6e-6 * math.Abs(p[j])
		if h == 0 {
			h = 6e-6
		}
		for i, x := range d.X {
			q[j] = p[j] + h
			up := f(x, q)
			q[j] = p[j] - h
			J[i][j] = (up - f(x, q)) / (2 * h)
			if d.U != nil {
				J[i][j] /= d.U[i]
			}
		}
		q[j] = p[j]
	}
	return J
}

// normal returns J^T J and J^T r.
func normal(J [][]float64, r []float64) ([][]float64, []float64) {
	m := len(J[0])
	A, g := make([][]float64, m), make([]float64, m)
	for a := range A {
		A[a] = make([]float64, m)
		for i := range J {
			g[a] += J[i][a] * r[i]
			for b := 0; b < m; b++ {
				A[a][b] += J[i][a] * J[i][b]
			}
		}
	}
	return A, g
}

// solve solves A x = b by Gaussian elimination with partial pivoting.
func solve(A [][]float64, b []float64) ([]float64, error) {
	m := len(b)
	M := make([][]float64, m)
	for i := range M {
		M[i] = append(append([]float64(nil), A[i]...), b[i])
	}
	for c := 0; c < m; c++ {
		k := c
		for i := c + 1; i < m; i++ {
			if math.Abs(M[i][c]) > math.Abs(M[k][c]) {
				k = i
			}
		}
		if M[k][c] == 0 || math.IsNaN(M[k][c]) {
			return nil, errors.New("mlfit: singular matrix")
		}
		M[c], M[k] = M[k], M[c]
		for i := c + 1; i < m; i++ {
			q := M[i][c] / M[c][c]
			for j := c; j <= m; j++ {
				M[i][j] -= q * M[c][j]
			}
		}
	}
	x := make([]float64, m)
	for i := m - 1; i >= 0; i-- {
		s := M[i][m]
		for j := i + 1; j < m; j++ {
			s -= M[i][j] * x[j]
		}
		x[i] = s / M[i][i]
	}
	return x, nil
}

// small reports whether no step moves a parameter by more than tol of its size.
func small(delta, p []float64, tol float64) bool {
	for j := range p {
		if math.Abs(delta[j]) > tol*(math.Abs(p[j])+tol) {
			return false
		}
	}
	return true
}

// Fit is the end of a fit.
type Fit struct {
	P              []float64
	Chi2           float64
	Steps, Refused int
	Converged      bool
}

// GaussNewton takes up to max undamped steps from p0.
func GaussNewton(f Model, d Data, p0 []float64, max int) Fit {
	p := append([]float64(nil), p0...)
	res := Fit{}
	for res.Steps < max {
		A, g := normal(jacobian(f, d, p), residuals(f, d, p))
		delta, err := solve(A, g)
		if err != nil {
			break
		}
		res.Steps++
		for j := range p {
			p[j] += delta[j]
		}
		if small(delta, p, 1e-8) {
			res.Converged = true
			break
		}
	}
	res.P, res.Chi2 = p, Chi2(f, d, p)
	return res
}

// LM fits by Levenberg-Marquardt from p0, as in examples/F6/nlfit: lambda
// starts at 1e-3, falls tenfold after a step that lowers chi2 and grows
// tenfold after one that is refused; the fit stops when a step would move
// no parameter by more than 1e-8 of its size, after 1000 steps, or when
// lambda passes 1e20.
func LM(f Model, d Data, p0 []float64) Fit {
	p := append([]float64(nil), p0...)
	lambda, chi2 := 1e-3, Chi2(f, d, p)
	res := Fit{}
	for res.Steps < 1000 && !res.Converged && lambda < 1e20 {
		A, g := normal(jacobian(f, d, p), residuals(f, d, p))
		for lambda < 1e20 {
			B := make([][]float64, len(A))
			for a := range A {
				B[a] = append([]float64(nil), A[a]...)
				B[a][a] *= 1 + lambda
			}
			delta, err := solve(B, g)
			if err != nil {
				lambda *= 10
				continue
			}
			if small(delta, p, 1e-8) {
				res.Converged = true
				break
			}
			q := make([]float64, len(p))
			for j := range p {
				q[j] = p[j] + delta[j]
			}
			c := Chi2(f, d, q)
			if c >= chi2 || math.IsNaN(c) {
				lambda *= 10
				res.Refused++
				continue
			}
			p, chi2 = q, c
			res.Steps++
			lambda /= 10
			break
		}
	}
	res.P, res.Chi2 = p, chi2
	return res
}

// Covariance returns (J^T J)^-1, scaled by chi2/(n - m) when scale is true.
func Covariance(f Model, d Data, p []float64, scale bool) ([][]float64, error) {
	A, _ := normal(jacobian(f, d, p), make([]float64, len(d.X)))
	m := len(p)
	V := make([][]float64, m)
	for j := 0; j < m; j++ {
		e := make([]float64, m)
		e[j] = 1
		col, err := solve(A, e)
		if err != nil {
			return nil, err
		}
		for i := range col {
			if V[i] == nil {
				V[i] = make([]float64, m)
			}
			V[i][j] = col[i]
		}
	}
	s2 := 1.0
	if scale {
		s2 = Chi2(f, d, p) / float64(len(d.X)-m)
	}
	for a := range V {
		for b := range V[a] {
			V[a][b] *= s2
		}
	}
	return V, nil
}

// Digits is the log relative error -log10(|v - c|/|c|) of NIST, from 0 to 11.
func Digits(v, c float64) float64 {
	if v == c {
		return 11
	}
	return math.Max(0, math.Min(11, -math.Log10(math.Abs(v-c)/math.Abs(c))))
}

// The models of the NIST problems.
var models = map[string]Model{
	"Misra1a": func(x float64, b []float64) float64 { return b[0] * (1 - math.Exp(-b[1]*x)) },
	"Thurber": func(x float64, b []float64) float64 {
		return (b[0] + b[1]*x + b[2]*x*x + b[3]*x*x*x) / (1 + b[4]*x + b[5]*x*x + b[6]*x*x*x)
	},
	"MGH09": func(x float64, b []float64) float64 { return b[0] * (x*x + x*b[1]) / (x*x + x*b[2] + b[3]) },
}

// difficulty is the level of difficulty that NIST gives each problem.
var difficulty = map[string]string{"Misra1a": "lower", "Thurber": "higher", "MGH09": "higher"}

// Problem is a NIST problem with its certified values.
type Problem struct {
	Name       string
	D          Data
	B, Sd      []float64
	RSS        float64
	Starts     [2][]float64
	Difficulty string
}

// ReadProblem reads the readings of a NIST problem from name.csv (lower
// case) in dir and its certified values from certified.json.
func ReadProblem(dir, name string) (Problem, error) {
	pr := Problem{Name: name}
	f, err := os.Open(filepath.Join(dir, lower(name)+".csv"))
	if err != nil {
		return pr, err
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return pr, err
	}
	for _, r := range rows[1:] {
		x, err1 := strconv.ParseFloat(r[0], 64)
		y, err2 := strconv.ParseFloat(r[1], 64)
		if err1 != nil || err2 != nil {
			return pr, errors.New("mlfit: bad row in " + name)
		}
		pr.D.X, pr.D.Y = append(pr.D.X, x), append(pr.D.Y, y)
	}
	raw, err := os.ReadFile(filepath.Join(dir, "certified.json"))
	if err != nil {
		return pr, err
	}
	var c struct {
		Problems map[string]struct {
			Parameters []struct{ Start1, Start2, Value, Sd string }
			RSS        string `json:"residual_sum_of_squares"`
		}
	}
	if err := json.Unmarshal(raw, &c); err != nil {
		return pr, err
	}
	p, ok := c.Problems[name]
	if !ok {
		return pr, errors.New("mlfit: no certified values for " + name)
	}
	num := func(s string) float64 {
		v, e := strconv.ParseFloat(s, 64)
		if e != nil {
			err = e
		}
		return v
	}
	for _, q := range p.Parameters {
		pr.B = append(pr.B, num(q.Value))
		pr.Sd = append(pr.Sd, num(q.Sd))
		pr.Starts[0] = append(pr.Starts[0], num(q.Start1))
		pr.Starts[1] = append(pr.Starts[1], num(q.Start2))
	}
	pr.RSS, pr.Difficulty = num(p.RSS), difficulty[name]
	return pr, err
}

func lower(s string) string {
	b := []byte(s)
	for i, c := range b {
		if c >= 'A' && c <= 'Z' {
			b[i] = c + 'a' - 'A'
		}
	}
	return string(b)
}

// Run is one fit of a NIST problem from one start.
type Run struct {
	Problem, Method   string
	Start             int
	Converged         bool
	Steps, Refused    int
	Digits, RSSDigits float64
	SdDigits          float64 // the least digits of the scaled standard deviations, LM only
}

// FitProblem fits a problem from both starts by LM and Gauss-Newton.
func FitProblem(pr Problem) []Run {
	f := models[pr.Name]
	var out []Run
	least := func(p []float64) float64 {
		m := 11.0
		for j := range pr.B {
			m = math.Min(m, Digits(p[j], pr.B[j]))
		}
		return m
	}
	for k := 0; k < 2; k++ {
		l := LM(f, pr.D, pr.Starts[k])
		run := Run{pr.Name, "LM", k + 1, l.Converged, l.Steps, l.Refused, least(l.P), Digits(l.Chi2, pr.RSS), 0}
		if V, err := Covariance(f, pr.D, l.P, true); err == nil {
			run.SdDigits = 11
			for j := range pr.Sd {
				run.SdDigits = math.Min(run.SdDigits, Digits(math.Sqrt(V[j][j]), pr.Sd[j]))
			}
		}
		g := GaussNewton(f, pr.D, pr.Starts[k], 1000)
		rssd := 0.0
		if !math.IsNaN(g.Chi2) {
			rssd = Digits(g.Chi2, pr.RSS)
		}
		out = append(out, run, Run{pr.Name, "GN", k + 1, g.Converged, g.Steps, 0, least(g.P), rssd, 0})
	}
	return out
}

// NewtonPeak finds the centre m of a Cauchy (Lorentzian) density of known
// half width gamma that makes the likelihood of the events x largest, by
// Newton's method on -ln L(m) = sum ln(1 + z_i^2), z_i = (x_i - m)/gamma,
// from the median. It returns m, the uncertainty 1/sqrt(curvature of
// -ln L) and the number of steps.
func NewtonPeak(x []float64, gamma, start float64) (m, u float64, steps int) {
	m = start
	for steps < 100 {
		var d1, d2 float64
		for _, v := range x {
			z := (v - m) / gamma
			d1 += -2 * z / (1 + z*z) / gamma
			d2 += 2 * (1 - z*z) / ((1 + z*z) * (1 + z*z)) / (gamma * gamma)
		}
		if d2 <= 0 {
			break
		}
		step := -d1 / d2
		m += step
		steps++
		if math.Abs(step) < 1e-10*gamma {
			break
		}
	}
	var d2 float64
	for _, v := range x {
		z := (v - m) / gamma
		d2 += 2 * (1 - z*z) / ((1 + z*z) * (1 + z*z)) / (gamma * gamma)
	}
	return m, 1 / math.Sqrt(d2), steps
}

// median returns the median of x.
func median(x []float64) float64 {
	y := append([]float64(nil), x...)
	for i := 1; i < len(y); i++ {
		for j := i; j > 0 && y[j] < y[j-1]; j-- {
			y[j], y[j-1] = y[j-1], y[j]
		}
	}
	n := len(y)
	if n%2 == 1 {
		return y[n/2]
	}
	return (y[n/2-1] + y[n/2]) / 2
}

// Lorentz is the resonance curve H / (1 + (2(f - f0)/Gamma)^2).
func Lorentz(f float64, p []float64) float64 {
	z := 2 * (f - p[1]) / p[2]
	return p[0] / (1 + z*z)
}

// Pulls returns the pulls of the peak position in toys of two kinds. ML:
// n events from a Cauchy density with centre 880 Hz and half width 2 Hz,
// fitted by NewtonPeak. LM: the resonance of F6 Chapter 3, H = 1,
// f0 = 880 Hz, Gamma = 4 Hz, read every 1 Hz from 860 to 900 Hz with
// u = 0.02, fitted by LM from (0.8, 879, 6).
func Pulls(toys, n int, r *rand.Rand) (ml, lm []float64) {
	for k := 0; k < toys; k++ {
		x := make([]float64, n)
		for i := range x {
			x[i] = 880 + 2*math.Tan(math.Pi*(r.Float64()-0.5))
		}
		m, u, _ := NewtonPeak(x, 2, median(x))
		ml = append(ml, (m-880)/u)
	}
	freqs := make([]float64, 41)
	for i := range freqs {
		freqs[i] = 860 + float64(i)
	}
	for k := 0; k < toys; k++ {
		d := Data{X: freqs, Y: make([]float64, 41), U: make([]float64, 41)}
		for i, f := range freqs {
			d.Y[i] = Lorentz(f, []float64{1, 880, 4}) + 0.02*r.NormFloat64()
			d.U[i] = 0.02
		}
		res := LM(Lorentz, d, []float64{0.8, 879, 6})
		V, err := Covariance(Lorentz, d, res.P, false)
		if err != nil || !res.Converged {
			lm = append(lm, math.NaN())
			continue
		}
		lm = append(lm, (res.P[1]-880)/math.Sqrt(V[1][1]))
	}
	return ml, lm
}

// MeanSd returns the mean and the standard deviation of x.
func MeanSd(x []float64) (float64, float64) {
	var s, s2 float64
	for _, v := range x {
		s += v
	}
	m := s / float64(len(x))
	for _, v := range x {
		s2 += (v - m) * (v - m)
	}
	return m, math.Sqrt(s2 / float64(len(x)-1))
}
