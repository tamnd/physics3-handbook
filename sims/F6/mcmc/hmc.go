// The samplers and posteriors of part 2 of F6 Chapter 5, the same as those of examples/F6/mcmc: Hamiltonian
// Monte Carlo, the statistic R-hat of Gelman and Rubin, the damped sine of F6 Chapter 3, and flat Lambda-CDM
// on the Hubble diagram of DES-SN5YR compressed with its full covariance.
package main

import (
	"bufio"
	"errors"
	"fmt"
	"math"
	"math/rand/v2"
	"os"
	"sort"
	"strconv"
	"strings"
)

// M70 is the absolute magnitude that DES-SN5YR subtracts from the peak magnitudes, which gives H0 = 70
// km/s/Mpc. MSH0ES is the magnitude that the SH0ES team calibrated with Cepheids, and USH0ES its uncertainty.
const (
	M70    = -19.3232
	MSH0ES = -19.253
	USH0ES = 0.027
)

// Grad is the gradient of the log of a posterior density.
type Grad func(x []float64) []float64

// HMC runs n steps of Hamiltonian Monte Carlo on logPost, whose gradient is grad. The coordinate i is
// measured in units of scale[i]. Each step draws a momentum from N(0, 1) for each coordinate and follows
// the motion with the energy H = -ln p(x) + |p|^2/2 by l leapfrog steps of the length eps. It accepts the
// end of the trajectory with the probability min(1, exp(-dH)), where dH is the error of the energy. It
// returns the chain, the number of trajectories accepted and the error dH of each.
func HMC(logPost LogPost, grad Grad, x0, scale []float64, eps float64, l, n int,
	rng *rand.Rand) ([][]float64, int, []float64) {
	d := len(x0)
	x := append([]float64(nil), x0...)
	lp, g := logPost(x), grad(x)
	chain, dH, acc := make([][]float64, n), make([]float64, n), 0
	for t := range chain {
		p := make([]float64, d)
		h0 := -lp
		for i := range p {
			p[i] = rng.NormFloat64()
			h0 += p[i] * p[i] / 2
		}
		y, gy := append([]float64(nil), x...), g
		for s := 0; s < l; s++ { // the leapfrog: a half kick, a drift, a half kick
			for i := range p {
				p[i] += eps / 2 * scale[i] * gy[i]
				y[i] += eps * scale[i] * p[i]
			}
			gy = grad(y)
			for i := range p {
				p[i] += eps / 2 * scale[i] * gy[i]
			}
		}
		ly := logPost(y)
		h1 := -ly
		for i := range p {
			h1 += p[i] * p[i] / 2
		}
		dH[t] = h1 - h0
		if math.Log(rng.Float64()) < -dH[t] { // a trajectory with dH <= 0 is always accepted
			x, lp, g = y, ly, gy
			acc++
		}
		chain[t] = x
	}
	return chain, acc, dH
}

// Trajectory returns the l+1 points of one leapfrog trajectory from x with the momentum p, as in HMC.
func Trajectory(grad Grad, x, p, scale []float64, eps float64, l int) [][]float64 {
	y, q := append([]float64(nil), x...), append([]float64(nil), p...)
	out := [][]float64{append([]float64(nil), y...)}
	g := grad(y)
	for s := 0; s < l; s++ {
		for i := range q {
			q[i] += eps / 2 * scale[i] * g[i]
			y[i] += eps * scale[i] * q[i]
		}
		g = grad(y)
		for i := range q {
			q[i] += eps / 2 * scale[i] * g[i]
		}
		out = append(out, append([]float64(nil), y...))
	}
	return out
}

// GaussGrad is the gradient of Gauss(r), in any number of dimensions.
func GaussGrad(r float64) Grad {
	return func(x []float64) []float64 {
		g := make([]float64, len(x))
		g[0] = -(x[0] - r*x[1]) / (1 - r*r)
		g[1] = -(x[1] - r*x[0]) / (1 - r*r)
		for i := 2; i < len(x); i++ {
			g[i] = -x[i]
		}
		return g
	}
}

// JerkGrad is the gradient of Jerk, from the derivatives of MuJ.
func JerkGrad(sn []SN) Grad {
	k := 5 / math.Ln10
	return func(x []float64) []float64 {
		g := make([]float64, 3)
		q0, j0 := x[1], x[2]
		for _, p := range sn {
			z := p.Z
			s := 1 + (1-q0)*z/2 - (1-q0-3*q0*q0+j0)*z*z/6
			r := (p.Mu - MuJ(z, q0, j0) - x[0]) / (p.U * p.U)
			g[0] += r
			g[1] += r * k * (-z/2 + (1+6*q0)*z*z/6) / s
			g[2] += r * k * (-z * z / 6) / s
		}
		return g
	}
}

// RHat returns the potential scale reduction of Gelman and Rubin for coordinate i of m chains of n
// points each: W is the mean of the variances within the chains, B/n the variance of their means, and
// R = sqrt(((n-1)/n W + B/n)/W). It is near 1 when the chains agree.
func RHat(chains [][][]float64, i int) float64 {
	m, n := len(chains), len(chains[0])
	means, w := make([]float64, m), 0.0
	for c, ch := range chains {
		for _, p := range ch {
			means[c] += p[i]
		}
		means[c] /= float64(n)
		s := 0.0
		for _, p := range ch {
			s += (p[i] - means[c]) * (p[i] - means[c])
		}
		w += s / float64(n-1) / float64(m)
	}
	mm := 0.0
	for _, v := range means {
		mm += v / float64(m)
	}
	b := 0.0
	for _, v := range means {
		b += (v - mm) * (v - mm) * float64(n) / float64(m-1)
	}
	v := float64(n-1)/float64(n)*w + b/float64(n)
	return math.Sqrt(v / w)
}

// SplitRHat cuts each chain into its first and second halves and returns RHat of the 2m halves: a chain
// that drifts has halves that disagree.
func SplitRHat(chains [][][]float64, i int) float64 {
	var halves [][][]float64
	for _, ch := range chains {
		h := len(ch) / 2
		halves = append(halves, ch[:h], ch[h:2*h])
	}
	return RHat(halves, i)
}

// RingSet is a set of readings of the damped sine: the times, the readings and their uncertainties.
type RingSet struct{ X, Y, U []float64 }

// Ring is the damped sine of F6 Chapter 3, A e^-t cos(2 pi f t), with p = (A, f).
func Ring(t float64, p []float64) float64 {
	return p[0] * math.Exp(-t) * math.Cos(2*math.Pi*p[1]*t)
}

// RingData returns the 61 readings of the damped sine of Chapter 3: Ring with A = 1 and f = 2 Hz at
// t = 0, 0.05, ..., 3 s, with u = 0.05, rounded to 0.001.
func RingData() RingSet {
	r := rand.New(rand.NewPCG(3, 7))
	d := RingSet{X: make([]float64, 61), Y: make([]float64, 61), U: make([]float64, 61)}
	for i := range d.X {
		d.X[i] = 0.05 * float64(i)
		d.Y[i] = math.Round((Ring(d.X[i], []float64{1, 2})+0.05*r.NormFloat64())*1000) / 1000
		d.U[i] = 0.05
	}
	return d
}

// RingPost is the posterior of the amplitude A and the frequency f of the damped sine, with flat priors.
func RingPost(d RingSet) LogPost {
	return func(x []float64) float64 {
		s := 0.0
		for i, t := range d.X {
			r := (d.Y[i] - Ring(t, x)) / d.U[i]
			s += r * r
		}
		return -s / 2
	}
}

// RingProfile returns the chi-square of the damped sine at the frequency f with the amplitude at its best,
// and that amplitude.
func RingProfile(d RingSet, f float64) (chi2, a float64) {
	sy, sm, syy := 0.0, 0.0, 0.0
	for i, t := range d.X {
		m := Ring(t, []float64{1, f})
		w := 1 / (d.U[i] * d.U[i])
		sy += d.Y[i] * m * w
		sm += m * m * w
		syy += d.Y[i] * d.Y[i] * w
	}
	return syy - sy*sy/sm, sy / sm
}

// Inverse returns the inverse of a square matrix by Gauss-Jordan elimination with partial pivoting.
func Inverse(a [][]float64) ([][]float64, error) {
	n := len(a)
	m := make([][]float64, n)
	for i := range m {
		m[i] = make([]float64, 2*n)
		copy(m[i], a[i])
		m[i][n+i] = 1
	}
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(m[r][c]) > math.Abs(m[p][c]) {
				p = r
			}
		}
		if m[p][c] == 0 {
			return nil, errors.New("singular matrix")
		}
		m[c], m[p] = m[p], m[c]
		for j := range m[c] {
			if j != c {
				m[c][j] /= m[c][c]
			}
		}
		m[c][c] = 1
		for r := range m {
			if r != c && m[r][c] != 0 {
				f := m[r][c]
				for j := range m[r] {
					m[r][j] -= f * m[c][j]
				}
			}
		}
	}
	inv := make([][]float64, n)
	for i := range inv {
		inv[i] = m[i][n:]
	}
	return inv, nil
}

// HubbleData is a Hubble diagram: the redshifts in rising order, the distance moduli and their covariance.
type HubbleData struct {
	Z, Mu []float64
	Cov   [][]float64
}

func readRows(path string) ([][]string, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	var rows [][]string
	sc := bufio.NewScanner(f)
	sc.Buffer(make([]byte, 1<<20), 1<<20)
	for sc.Scan() {
		if line := strings.TrimSpace(sc.Text()); line != "" {
			rows = append(rows, strings.Split(line, ","))
		}
	}
	return rows, sc.Err()
}

func floats(s []string) ([]float64, error) {
	v := make([]float64, len(s))
	for i, w := range s {
		x, err := strconv.ParseFloat(w, 64)
		if err != nil {
			return nil, err
		}
		v[i] = x
	}
	return v, nil
}

// ReadNodes reads the 20 nodes of the Hubble diagram of DES-SN5YR (nodes.csv, the columns z and mu) and their
// covariance (nodes-cov.csv, a matrix without a header), which carries the systematic uncertainties.
func ReadNodes(nodes, cov string) (HubbleData, error) {
	var h HubbleData
	rows, err := readRows(nodes)
	if err != nil {
		return h, err
	}
	if len(rows) < 3 || rows[0][0] != "z" {
		return h, errors.New("nodes: no header z,mu")
	}
	for _, r := range rows[1:] {
		v, err := floats(r)
		if err != nil || len(v) != 2 {
			return h, fmt.Errorf("nodes: bad row %v", r)
		}
		h.Z, h.Mu = append(h.Z, v[0]), append(h.Mu, v[1])
	}
	rows, err = readRows(cov)
	if err != nil {
		return h, err
	}
	if len(rows) != len(h.Z) {
		return h, fmt.Errorf("nodes: %d rows of covariance for %d nodes", len(rows), len(h.Z))
	}
	for _, r := range rows {
		v, err := floats(r)
		if err != nil || len(v) != len(h.Z) {
			return h, fmt.Errorf("nodes: bad row of covariance")
		}
		h.Cov = append(h.Cov, v)
	}
	return h, nil
}

// ReadHD reads all the supernovae of the Hubble diagram of DES-SN5YR, with the diagonal covariance of their
// uncertainties MUERR_FINAL alone. The modulus moves by -5 log10((1+zHEL)/(1+zHD)), as for the nodes, so that
// it is that of the distance (1+z) D_C(z) at z = zHD.
func ReadHD(path string) (HubbleData, error) {
	var h HubbleData
	rows, err := readRows(path)
	if err != nil {
		return h, err
	}
	if len(rows) < 2 {
		return h, errors.New("hd: empty file")
	}
	col := map[string]int{}
	for i, name := range rows[0] {
		col[name] = i
	}
	type sn struct{ z, mu, u float64 }
	var s []sn
	for _, r := range rows[1:] {
		var v [4]float64
		for k, name := range []string{"zHD", "zHEL", "MU", "MUERR_FINAL"} {
			j, ok := col[name]
			if !ok || j >= len(r) {
				return h, fmt.Errorf("hd: no column %s", name)
			}
			if v[k], err = strconv.ParseFloat(r[j], 64); err != nil {
				return h, err
			}
		}
		s = append(s, sn{v[0], v[2] - 5*math.Log10((1+v[1])/(1+v[0])), v[3]})
	}
	sort.Slice(s, func(i, j int) bool { return s[i].z < s[j].z })
	h.Cov = make([][]float64, len(s))
	for i, p := range s {
		h.Z, h.Mu = append(h.Z, p.z), append(h.Mu, p.mu)
		h.Cov[i] = make([]float64, len(s))
		h.Cov[i][i] = p.u * p.u
	}
	return h, nil
}

// MuFlat returns the distance moduli at the rising redshifts z in a flat universe of matter and a
// cosmological constant, with the matter density om and H0 = 70 km/s/Mpc: mu = 5 log10(D_L/10 pc), with
// D_L = (1+z) (c/H0) int_0^z dz'/E(z') and E(z) = sqrt(om (1+z)^3 + 1 - om). The integral runs by
// Simpson's rule on 8 slices between each redshift and the one before.
func MuFlat(z []float64, om float64) []float64 {
	e := func(x float64) float64 { return 1 / math.Sqrt(om*(1+x)*(1+x)*(1+x)+1-om) }
	mu := make([]float64, len(z))
	dc, prev := 0.0, 0.0
	for k, zk := range z {
		h := (zk - prev) / 8
		s := e(prev) + e(zk)
		for i := 1; i < 8; i++ {
			s += float64(2+2*(i%2)) * e(prev+float64(i)*h)
		}
		dc += s * h / 3
		prev = zk
		mu[k] = 5*math.Log10((1+zk)*C/70*dc) + 25
	}
	return mu
}

// LabPost is the posterior of the matter density, H0 and the absolute magnitude M of a type Ia supernova:
// x = (om, H0, M). The moduli of the data were made with M = M70, which gives H0 = 70; a supernova with the
// true magnitude M has the modulus mu + M70 - M, which must equal MuFlat(z, om) - 5 log10(H0/70). The
// residuals are weighted by the inverse of the covariance. The priors are flat in om between 0 and 1 and
// in H0 between 50 and 100, and Gaussian in M, -19.253 +- 0.027, from the Cepheids of SH0ES.
func LabPost(h HubbleData) (LogPost, error) {
	ci, err := Inverse(h.Cov)
	if err != nil {
		return nil, err
	}
	n := len(h.Z)
	r := make([]float64, n)
	return func(x []float64) float64 {
		om, h0, m := x[0], x[1], x[2]
		if om <= 0 || om >= 1 || h0 <= 50 || h0 >= 100 {
			return math.Inf(-1)
		}
		mf := MuFlat(h.Z, om)
		shift := m - M70 - 5*math.Log10(h0/70)
		for k := range r {
			r[k] = h.Mu[k] - mf[k] - shift
		}
		chi2 := 0.0
		for i := range r {
			s := 0.0
			for j := range r {
				s += ci[i][j] * r[j]
			}
			chi2 += r[i] * s
		}
		pm := (m - MSH0ES) / USH0ES
		return -(chi2 + pm*pm) / 2
	}, nil
}

// DiagPost is LabPost for a Hubble diagram whose covariance is diagonal, without the inverse of the matrix.
func DiagPost(h HubbleData) LogPost {
	n := len(h.Z)
	w := make([]float64, n)
	for i := range w {
		w[i] = 1 / h.Cov[i][i]
	}
	return func(x []float64) float64 {
		om, h0, m := x[0], x[1], x[2]
		if om <= 0 || om >= 1 || h0 <= 50 || h0 >= 100 {
			return math.Inf(-1)
		}
		mf := MuFlat(h.Z, om)
		shift := m - M70 - 5*math.Log10(h0/70)
		chi2 := 0.0
		for k := range w {
			d := h.Mu[k] - mf[k] - shift
			chi2 += d * d * w[k]
		}
		pm := (m - MSH0ES) / USH0ES
		return -(chi2 + pm*pm) / 2
	}
}
