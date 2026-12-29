// The samplers of the simulation mcmc, the same as those of examples/F6/mcmc: the Metropolis algorithm with a
// Gaussian proposal, the Metropolis-Hastings algorithm with a proposal that is not symmetric, the kernel of the
// algorithm on a finite space, and the stretch move of an ensemble of walkers. The posteriors are those of F6
// Chapter 4: a Poisson mean and the distance moduli of the type Ia supernovae of DES-SN5YR.
package main

import (
	"bufio"
	"errors"
	"math"
	"math/rand/v2"
	"os"
	"sort"
	"strconv"
	"strings"
)

// LogPost is the log of a posterior density up to a constant.
type LogPost func(x []float64) float64

// Metropolis runs n steps of the Metropolis algorithm on logPost from x0. Each step proposes
// y = x + step*N(0, 1) in every coordinate and accepts it with the probability min(1, p(y)/p(x)).
// It returns the chain, one point a step, and the number of proposals accepted.
func Metropolis(logPost LogPost, x0, step []float64, n int, rng *rand.Rand) ([][]float64, int) {
	x := append([]float64(nil), x0...)
	lp := logPost(x)
	chain := make([][]float64, n)
	acc := 0
	for t := range chain {
		y := make([]float64, len(x))
		for i := range y {
			y[i] = x[i] + step[i]*rng.NormFloat64()
		}
		ly := logPost(y)
		if math.Log(rng.Float64()) < ly-lp { // the evidence cancels in ly - lp
			x, lp = y, ly
			acc++
		}
		chain[t] = x // a refused step repeats the old point
	}
	return chain, acc
}

// MetropolisLog samples a positive parameter with the proposal y = mu*exp(s*N(0, 1)). This
// proposal is not symmetric: the ratio q(mu | y)/q(y | mu) is y/mu, and the Hastings ratio
// multiplies p(y)/p(mu) by it. With hastings false the chain leaves the factor out.
func MetropolisLog(logPost func(float64) float64, mu0, s float64, n int, hastings bool,
	rng *rand.Rand) ([]float64, int) {
	mu, lp := mu0, logPost(mu0)
	chain := make([]float64, n)
	acc := 0
	for t := range chain {
		y := mu * math.Exp(s*rng.NormFloat64())
		ly := logPost(y)
		r := ly - lp
		if hastings {
			r += math.Log(y / mu)
		}
		if math.Log(rng.Float64()) < r {
			mu, lp = y, ly
			acc++
		}
		chain[t] = mu
	}
	return chain, acc
}

// Kernel returns the transition matrix of the Metropolis-Hastings algorithm on a finite space,
// for the target pi and the proposal matrix q: a move from i to j != i has the probability
// q[i][j] min(1, pi[j] q[j][i] / (pi[i] q[i][j])), and the chain stays at i with the rest.
func Kernel(pi []float64, q [][]float64) [][]float64 {
	n := len(pi)
	p := make([][]float64, n)
	for i := range p {
		p[i] = make([]float64, n)
		stay := 1.0
		for j := range p[i] {
			if j != i && q[i][j] > 0 {
				p[i][j] = q[i][j] * math.Min(1, pi[j]*q[j][i]/(pi[i]*q[i][j]))
				stay -= p[i][j]
			}
		}
		p[i][i] = stay
	}
	return p
}

// Step returns the distribution of a chain one step after the distribution f, for the
// transition matrix p: the sum over i of f[i] p[i][j].
func Step(f []float64, p [][]float64) []float64 {
	g := make([]float64, len(f))
	for i := range p {
		for j := range p[i] {
			g[j] += f[i] * p[i][j]
		}
	}
	return g
}

// Stretch moves an ensemble of walkers by the stretch move of Goodman and Weare. Each walker k
// in turn picks another walker j at random and proposes y = x_j + z (x_k - x_j), where z has the
// density proportional to 1/sqrt(z) on [1/a, a]. In d dimensions the move is accepted with the
// probability min(1, z^(d-1) p(y)/p(x_k)). It returns the walkers after each sweep and the moves
// accepted.
func Stretch(logPost LogPost, walkers [][]float64, sweeps int, a float64,
	rng *rand.Rand) ([][][]float64, int) {
	nw, d := len(walkers), len(walkers[0])
	x, lp := make([][]float64, nw), make([]float64, nw)
	for k := range x {
		x[k] = append([]float64(nil), walkers[k]...)
		lp[k] = logPost(x[k])
	}
	out, acc := make([][][]float64, sweeps), 0
	for s := range out {
		for k := range x {
			j := rng.IntN(nw - 1) // any walker but k
			if j >= k {
				j++
			}
			u := 1 + (a-1)*rng.Float64()
			z := u * u / a // z from g(z), by the inverse of its distribution
			y := make([]float64, d)
			for i := range y {
				y[i] = x[j][i] + z*(x[k][i]-x[j][i])
			}
			ly := logPost(y)
			if math.Log(rng.Float64()) < float64(d-1)*math.Log(z)+ly-lp[k] {
				x[k], lp[k] = y, ly
				acc++
			}
		}
		out[s] = append([][]float64(nil), x...)
	}
	return out, acc
}

// Flatten joins the walkers of the sweeps from burn on into one list of points.
func Flatten(sweeps [][][]float64, burn int) [][]float64 {
	var pts [][]float64
	for _, w := range sweeps[burn:] {
		pts = append(pts, w...)
	}
	return pts
}

// Mean returns the mean of each coordinate of the points.
func Mean(pts [][]float64) []float64 {
	m := make([]float64, len(pts[0]))
	for _, p := range pts {
		for i, v := range p {
			m[i] += v
		}
	}
	for i := range m {
		m[i] /= float64(len(pts))
	}
	return m
}

// Cov returns the covariance matrix of the points, with n - 1 in the denominator.
func Cov(pts [][]float64) [][]float64 {
	m := Mean(pts)
	d := len(m)
	c := make([][]float64, d)
	for i := range c {
		c[i] = make([]float64, d)
	}
	for _, p := range pts {
		for i := range c {
			for j := range c[i] {
				c[i][j] += (p[i] - m[i]) * (p[j] - m[j])
			}
		}
	}
	for i := range c {
		for j := range c[i] {
			c[i][j] /= float64(len(pts) - 1)
		}
	}
	return c
}

// SD returns the standard deviation of coordinate i, and Corr the correlation of i and j.
func SD(pts [][]float64, i int) float64 { return math.Sqrt(Cov(pts)[i][i]) }

func Corr(pts [][]float64, i, j int) float64 {
	c := Cov(pts)
	return c[i][j] / math.Sqrt(c[i][i]*c[j][j])
}

// Column returns coordinate i of the points.
func Column(pts [][]float64, i int) []float64 {
	v := make([]float64, len(pts))
	for t, p := range pts {
		v[t] = p[i]
	}
	return v
}

// Quantile returns the quantile p of the values, by linear interpolation of the sorted values.
func Quantile(v []float64, p float64) float64 {
	s := append([]float64(nil), v...)
	sort.Float64s(s)
	h := p * float64(len(s)-1)
	i := int(h)
	if i >= len(s)-1 {
		return s[len(s)-1]
	}
	return s[i] + (h-float64(i))*(s[i+1]-s[i])
}

// Accept is the acceptance rate of the Metropolis algorithm on a standard normal target
// with a Gaussian proposal of width s, once the chain is in the target: (2/pi) arctan(2/s).
func Accept(s float64) float64 { return 2 / math.Pi * math.Atan(2/s) }

// Jump returns the mean squared jump of a chain in coordinate i: the mean of (x_{t+1} - x_t)^2.
func Jump(pts [][]float64, i int) float64 {
	s := 0.0
	for t := 1; t < len(pts); t++ {
		d := pts[t][i] - pts[t-1][i]
		s += d * d
	}
	return s / float64(len(pts)-1)
}

// Gauss returns the log density, up to a constant, of a normal distribution in d dimensions
// with mean 0, standard deviations 1 and the same correlation r between coordinates 0 and 1;
// the other coordinates are independent.
func Gauss(r float64) LogPost {
	return func(x []float64) float64 {
		q := (x[0]*x[0] - 2*r*x[0]*x[1] + x[1]*x[1]) / (1 - r*r)
		for _, v := range x[2:] {
			q += v * v
		}
		return -q / 2
	}
}

// SNPost is the posterior of the offset delta and the deceleration q0 of Chapter 4, with flat
// priors: x = (delta, q0).
func SNPost(sn []SN) LogPost {
	l := LogLikeSN(sn)
	return func(x []float64) float64 { return l(x[0], x[1]) }
}

// MuJ returns the distance modulus at z for H0 = 70 km/s/Mpc, with the deceleration q0 and
// the jerk j0, from the expansion of the luminosity distance to z^3.
func MuJ(z, q0, j0 float64) float64 {
	dl := C * z / 70 * (1 + (1-q0)*z/2 - (1-q0-3*q0*q0+j0)*z*z/6)
	return 5*math.Log10(dl) + 25
}

// Jerk is the posterior of the offset delta, the deceleration q0 and the jerk j0, with flat
// priors: x = (delta, q0, j0). Below z = 0.5 the data fix q0 and j0 badly apart, and the
// posterior is a long and thin valley along a line in the plane of q0 and j0.
func Jerk(sn []SN) LogPost {
	return func(x []float64) float64 {
		s := 0.0
		for _, p := range sn {
			r := (p.Mu - MuJ(p.Z, x[1], x[2]) - x[0]) / p.U
			s += r * r
		}
		return -s / 2
	}
}

// Bins splits the supernovae, sorted by redshift, into n bins of nearly equal size, and returns
// for each bin the residuals r = mu - Mu70(z, q0) - delta and their uncertainties.
func Bins(sn []SN, n int, delta, q0 float64) (r, u [][]float64, zmid []float64) {
	s := append([]SN(nil), sn...)
	sort.Slice(s, func(i, j int) bool { return s[i].Z < s[j].Z })
	r, u, zmid = make([][]float64, n), make([][]float64, n), make([]float64, n)
	for b := 0; b < n; b++ {
		lo, hi := b*len(s)/n, (b+1)*len(s)/n
		for _, p := range s[lo:hi] {
			r[b] = append(r[b], p.Mu-Mu70(p.Z, q0)-delta)
			u[b] = append(u[b], p.U)
		}
		zmid[b] = (s[lo].Z + s[hi-1].Z) / 2
	}
	return r, u, zmid
}

// BinPost is the posterior of one offset for each bin, with flat priors: each residual of bin b
// is Gaussian about x[b] with its uncertainty.
func BinPost(r, u [][]float64) LogPost {
	return func(x []float64) float64 {
		s := 0.0
		for b := range r {
			for i, v := range r[b] {
				d := (v - x[b]) / u[b][i]
				s += d * d
			}
		}
		return -s / 2
	}
}

// Weighted returns the weighted mean of the values and its uncertainty.
func Weighted(v, u []float64) (m, sd float64) {
	sw, swx := 0.0, 0.0
	for i := range v {
		w := 1 / (u[i] * u[i])
		sw += w
		swx += w * v[i]
	}
	return swx / sw, 1 / math.Sqrt(sw)
}

// SN is one supernova of the Hubble diagram: its redshift, its distance modulus and the uncertainty of it.
type SN struct {
	Z, Mu, U float64
}

// ReadSN reads the Hubble diagram of DES-SN5YR, the columns zHD, MU and MUERR_FINAL, and keeps the
// supernovae with zHD below zmax.
func ReadSN(path string, zmax float64) ([]SN, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	sc := bufio.NewScanner(f)
	if !sc.Scan() {
		return nil, errors.New("empty file")
	}
	col := map[string]int{}
	for i, name := range strings.Split(sc.Text(), ",") {
		col[name] = i
	}
	for _, name := range []string{"zHD", "MU", "MUERR_FINAL"} {
		if _, ok := col[name]; !ok {
			return nil, errors.New("no column " + name)
		}
	}
	var out []SN
	for sc.Scan() {
		r := strings.Split(sc.Text(), ",")
		get := func(name string) float64 {
			v, _ := strconv.ParseFloat(r[col[name]], 64)
			return v
		}
		s := SN{Z: get("zHD"), Mu: get("MU"), U: get("MUERR_FINAL")}
		if s.Z < zmax {
			out = append(out, s)
		}
	}
	return out, sc.Err()
}

// C is the speed of light in km/s.
const C = 299792.458

// Mu70 returns the distance modulus at z for H0 = 70 km/s/Mpc, with the deceleration q0 and the jerk 1.
func Mu70(z, q0 float64) float64 { return MuJ(z, q0, 1) }

// LogLikeSN returns ln L(delta, q0) up to a constant: each modulus is Gaussian about Mu70(z, q0) + delta
// with its own uncertainty.
func LogLikeSN(sn []SN) func(delta, q0 float64) float64 {
	return func(delta, q0 float64) float64 {
		s := 0.0
		for _, p := range sn {
			r := (p.Mu - Mu70(p.Z, q0) - delta) / p.U
			s += r * r
		}
		return -s / 2
	}
}

// LogPoisson returns ln P(k | mu) of a Poisson count k > 0.
func LogPoisson(k int, mu float64) float64 {
	if mu <= 0 {
		return math.Inf(-1)
	}
	lg, _ := math.Lgamma(float64(k) + 1)
	return float64(k)*math.Log(mu) - mu - lg
}

// BatchErr returns the Monte Carlo error of the mean of a chain by batch means: the chain is cut into
// nb batches, and the error is the standard deviation of the batch means over sqrt(nb).
func BatchErr(v []float64, nb int) float64 {
	n := len(v) / nb
	m := make([]float64, nb)
	all := 0.0
	for b := range m {
		for _, x := range v[b*n : (b+1)*n] {
			m[b] += x
		}
		m[b] /= float64(n)
		all += m[b]
	}
	all /= float64(nb)
	s := 0.0
	for _, x := range m {
		s += (x - all) * (x - all)
	}
	return math.Sqrt(s / float64(nb-1) / float64(nb))
}
